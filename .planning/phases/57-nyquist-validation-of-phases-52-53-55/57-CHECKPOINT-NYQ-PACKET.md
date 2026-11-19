# Phase 57 -- the Nyquist residual question packet (LNYQ-01, SC3, D57-02, D57-03)

This packet was prepared by an agent, by code (plan 57-05 Task 2, `57-CHECKPOINT-NYQ-CHECK.py.txt
--write-packet`). It rules on nothing and records no answer. Checkpoint status at this commit: NOT PERFORMED.
The orchestrator asks its questions at plan 57-06 with its own `AskUserQuestion`, pasted unchanged. No option
is labelled as the recommended one, and the packet makes no recommendation. "Keep going unattended" rules none
of these questions, and `workflow.auto_advance` does not apply. A ruling covers only the row its question
names. The record is written only by `57-CHECKPOINT-NYQ-CHECK.py.txt --render`. A typed "Other" answer is
recorded verbatim, closes nothing, is not re-asked, and is a developer stop: the orchestrator returns to the
developer. Neither 53-VALIDATION.md nor 55-VALIDATION.md is edited by any answer (D57-03).

## Planning picks (agent picks, not rulings)

- **R57-01** (MEASURED rows): 53-08-01/02 map as *measured*: judged at `1454151ad7` (pre-record `PROBLEMS 1`, `DRIFT 134`) and `91a02ba001` (`PROBLEMS 0`, `SELF-TEST 7/7`), HEAD `PROBLEMS 7` per C4; 55-06-01 and 55-09-01 as measured: `SELF-TEST 12/12`, `REHEARSE 5/5`, default `PROBLEMS 1` per the post-REC ruling. They get no question.
- **R57-02** (manual-only rows): each of the 4 manual-only rows is its own row and gets its own question even though it repeats an event already in a task row (a ruling covers only what its question named).
- **R57-03** (MIXED rows): 55-06-02, 55-08-02, 55-09-02 are asked only for their remainder.
- **R57-04** (command-cell reading): a row's class follows its Automated Command cell; behaviour-cell clauses (e.g. 53-02-02 "977 lines, 62/60") are disclosed, not mapped and not asked.

| A3 | 53-01-01 is RESIDUAL (stated `prints 2`, measured `0`) rather than MEASURED | Row inventory | one question more or fewer; developer can reclass |
| A4 | 53-08-01 is MEASURED (reproduces at `1454151ad7`) rather than RESIDUAL | Row inventory | one question more if the developer reads the cell's `--end HEAD` strictly |
| A5 | The 3 MIXED rows are asked only for their remainder; 55-06-02's remainder is the "before F" ordering and the F-time `collect-check` scratch outputs | Row inventory | the developer may want the collect-check re-run at HEAD instead (it is not pytest-heavy but is a pytest process) |
| A6 | The 4 manual-only rows each get a separate question | Plan split | 4 fewer questions if the orchestrator rules them duplicates |
| A7 | `55-EMS-CHECK --require-taken` rows stay residual though the check prints `PROBLEMS 0` | Row inventory | D57-02 names EMS Records explicitly, so low |

The orchestrator shows this section to the developer before the first call; these are agent picks and agent readings, not rulings.

## Call 1

### NYQ 53:48

- Header: NYQ 53:48
- Row: 53-VALIDATION.md:48
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 53-VALIDATION.md:48 (53-05-01), whose Automated Command cell reads "`... <#8 node> <new node>` then the FAILED_LINES / NEW_TEST_RED_MESSAGE one-liner". The committed map lists it as residual (57-NYQUIST-MAP.md:51, written by code at 040a136beb; it rules on nothing): red-observation (D57-02 names the RED observation in 53-05-01): the FAILED_LINES / NEW_TEST_RED_MESSAGE step over the #8 node and the new pin node was observed once against the pre-fix tests and no test at HEAD can re-observe it; the GREEN side is settled by row 53-VALIDATION.md:49, whose file-level runs of tests/test_governance_coverage_phase_fourteen_checkpoint.py and tests/test_governance_gate_mutation_kills.py hold test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries and test_the_fenced_example_pin_is_exact_and_a_hidden_heading_is_still_caught. The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 53:48)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 53-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 53-VALIDATION.md:48 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 53-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 53-VALIDATION.md:48 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 53-VALIDATION.md is not edited.

### NYQ 53:50

- Header: NYQ 53:50
- Row: 53-VALIDATION.md:50
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 53-VALIDATION.md:50 (53-01-01), whose Automated Command cell reads "`grep -c "^NOT PERFORMED -- awaiting"` on 53-EMS-RECORD.md prints 2". The committed map lists it as residual (57-NYQUIST-MAP.md:52, written by code at 040a136beb; it rules on nothing): one-time-state (agent reading of D57-02, research A3): the cell's grep -c of the NOT PERFORMED -- awaiting line in 53-EMS-RECORD.md was to print 2 before the EMS Records were taken; both records have since been performed, so the stated state cannot recur and no test or record check at HEAD settles it. The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 53:50)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 53-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 53-VALIDATION.md:50 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 53-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 53-VALIDATION.md:50 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 53-VALIDATION.md is not edited.

### NYQ 53:51

- Header: NYQ 53:51
- Row: 53-VALIDATION.md:51
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 53-VALIDATION.md:51 (53-01-02), whose Automated Command cell reads "`grep -c "Printed lines, exactly as printed:"` prints 1". The committed map lists it as residual (57-NYQUIST-MAP.md:53, written by code at 040a136beb; it rules on nothing): ems-record (D57-02 names the EMS Records): EMS Record 1 is the developer's own ! output on the sibling EMS tree, which no agent may run; the cell's grep count is a shape check of that record and the run itself cannot be repeated. The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 53:51)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 53-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 53-VALIDATION.md:51 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 53-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 53-VALIDATION.md:51 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 53-VALIDATION.md is not edited.

### NYQ 53:52

- Header: NYQ 53:52
- Row: 53-VALIDATION.md:52
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 53-VALIDATION.md:52 (53-06-01), whose Automated Command cell reads "`./.venv/Scripts/python.exe .planning/phases/53-.../53-BUILD-TIMING.py.txt --output "$SCRATCH/53-06-summary.json"` (background); RULE/RAISE/HASH_EQUAL one-liner; `MISSING_LINES=0`". The committed map lists it as residual (57-NYQUIST-MAP.md:54, written by code at 040a136beb; it rules on nothing): timed-build (D57-02 names the timed build sample): 53-BUILD-TIMING.py.txt timed one build (BUILD seconds=517.50) that reads the sibling EMS identity; it is not re-run in v6.3 and its sample cannot be repeated. The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 53:52)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 53-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 53-VALIDATION.md:52 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 53-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 53-VALIDATION.md:52 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 53-VALIDATION.md is not edited.

## Call 2

### NYQ 53:54

- Header: NYQ 53:54
- Row: 53-VALIDATION.md:54
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 53-VALIDATION.md:54 (53-07-01), whose Automated Command cell reads "procedure shard command over shards[2] (orchestrator, background); MATCH / UNDER_CEILING one-liner; `FINAL_IN_RECORD` >= 1 (CR-stripped, fails closed on blank), `FAILED_MISSING=0`". The committed map lists it as residual (57-NYQUIST-MAP.md:55, written by code at 040a136beb; it rules on nothing): shard-run (D57-02 names the shard-3 run): the orchestrator's shard-3 run over shards[2] (4 failed, 1188 passed in 2000.29s, recorded for 53-XF-CHECK X6) is a governed procedure run, excluded in v6.3 by Q2 and Q4, and cannot be repeated here. The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 53:54)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 53-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 53-VALIDATION.md:54 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 53-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 53-VALIDATION.md:54 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 53-VALIDATION.md is not edited.

### NYQ 53:55

- Header: NYQ 53:55
- Row: 53-VALIDATION.md:55
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 53-VALIDATION.md:55 (53-07-02), whose Automated Command cell reads "EMS one-liner prints `BLOCKS 2 EMS_EQUAL True` (False: developer ruling recorded verbatim before 53-08)". The committed map lists it as residual (57-NYQUIST-MAP.md:56, written by code at 040a136beb; it rules on nothing): ems-record (D57-02 names the EMS Records): EMS Record 2 is the developer's own ! output; the two records differ and were ruled (Disclose and continue at 37d86385cf; EMS53 Accept the outcome as recorded at R 1ec1ad6674); the comparison of a developer-run record cannot be repeated by an agent. The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 53:55)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 53-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 53-VALIDATION.md:55 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 53-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 53-VALIDATION.md:55 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 53-VALIDATION.md is not edited.

### NYQ 53:80

- Header: NYQ 53:80
- Row: 53-VALIDATION.md:80
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 53-VALIDATION.md:80 (EMS Record 1 and Record 2 (SC4)), whose Behavior cell reads "EMS Record 1 and Record 2 (SC4)" and whose Why Manual cell reads "No agent may name or run a command on the sibling EMS tree (CLAUDE.md, guard)". The committed map lists it as residual (57-NYQUIST-MAP.md:57, written by code at 040a136beb; it rules on nothing): manual-only (R57-02): EMS Record 1 and Record 2 (SC4) are the developer's own ! runs on the sibling EMS tree; the same events as rows 53-VALIDATION.md:51 and 53-VALIDATION.md:55, asked separately because a ruling covers only the row its question names. The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 53:80)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 53-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 53-VALIDATION.md:80 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 53-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 53-VALIDATION.md:80 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 53-VALIDATION.md is not edited.

### NYQ 55:66

- Header: NYQ 55:66
- Row: 55-VALIDATION.md:66
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 55-VALIDATION.md:66 (55-06-02), whose Automated Command cell reads "B1-B6 summary lines; `collect-check ... PROBLEMS 0`". The committed map lists it as residual (57-NYQUIST-MAP.md:58, written by code at 040a136beb; it rules on nothing): mixed remainder (R57-03; agent reading of D57-02, research A5): the pre-registration before F and the collect-check PROBLEMS 0 over the scratch collects taken at that commit cannot be repeated, because the ordering before F cannot recur; the B1-B6 battery files are settled by their file-level runs in 57-RUN-NODES.txt (the 26 files named in this row of the map; tests/test_v62_closing_packet.py as repaired by 7475a20f81). Only the remainder named in that reason is asked; the parts it names as settled are mapped and are not asked. The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 55:66)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 55-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 55-VALIDATION.md:66 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 55-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 55-VALIDATION.md:66 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 55-VALIDATION.md is not edited.

## Call 3

### NYQ 55:67

- Header: NYQ 55:67
- Row: 55-VALIDATION.md:67
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 55-VALIDATION.md:67 (55-07-01), whose Automated Command cell reads "`$PH/55-EMS-CHECK.py.txt --require-taken 1`". The committed map lists it as residual (57-NYQUIST-MAP.md:59, written by code at 040a136beb; it rules on nothing): ems-record (D57-02 names the EMS Records): Phase 55 EMS Record 1 is the developer's own ! output; 55-EMS-CHECK.py.txt --require-taken 1 exits 0 with last line PROBLEMS 0 in 57-RECORD-RUNS.txt, but that checks the record, not the run, which cannot be repeated. The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 55:67)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 55-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 55-VALIDATION.md:67 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 55-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 55-VALIDATION.md:67 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 55-VALIDATION.md is not edited.

### NYQ 55:68

- Header: NYQ 55:68
- Row: 55-VALIDATION.md:68
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 55-VALIDATION.md:68 (55-07-02), whose Automated Command cell reads "inline `SHARD RUN CHECK`". The committed map lists it as residual (57-NYQUIST-MAP.md:60, written by code at 040a136beb; it rules on nothing): governed-run (D57-02 names the governed six-shard run): the inline SHARD RUN CHECK reads the governed six-shard run at the frozen commit F 1d72f59bc3, which is not re-run in v6.3 (Q2, Q4) and is not per-node evidence (D57-01). The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 55:68)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 55-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 55-VALIDATION.md:68 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 55-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 55-VALIDATION.md:68 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 55-VALIDATION.md is not edited.

### NYQ 55:69

- Header: NYQ 55:69
- Row: 55-VALIDATION.md:69
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 55-VALIDATION.md:69 (55-08-01), whose Automated Command cell reads "`$PH/55-EMS-CHECK.py.txt --require-taken 2`". The committed map lists it as residual (57-NYQUIST-MAP.md:61, written by code at 040a136beb; it rules on nothing): ems-record (D57-02 names the EMS Records): Phase 55 EMS Record 2 is the developer's own ! output; 55-EMS-CHECK.py.txt --require-taken 2 exits 0 with last line PROBLEMS 0 in 57-RECORD-RUNS.txt, but the run cannot be repeated. The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 55:69)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 55-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 55-VALIDATION.md:69 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 55-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 55-VALIDATION.md:69 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 55-VALIDATION.md is not edited.

### NYQ 55:70

- Header: NYQ 55:70
- Row: 55-VALIDATION.md:70
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 55-VALIDATION.md:70 (55-08-02), whose Automated Command cell reads "`union-check --expected v62`; both v62 test files (`47 passed`); gate check `PROBLEMS 40`". The committed map lists it as residual (57-NYQUIST-MAP.md:62, written by code at 040a136beb; it rules on nothing): mixed remainder (R57-03): the union-check --expected v62 leg reads the six governed-run outputs at F, which are not repeatable (D57-02 names the governed six-shard run); the 47 passed leg is settled by the file-level runs of tests/test_v62_closing_gate.py and tests/test_v62_closing_packet.py in 57-RUN-NODES.txt, the latter as repaired by 7475a20f81 after this row's REC run printed 1 failed, 46 passed; the gate check PROBLEMS 40 was the state at REC and the default now prints PROBLEMS 1 under the post-REC ruling (55-POSTREC-RULING.md), recorded as measured (R57-01). Only the remainder named in that reason is asked; the parts it names as settled are mapped and are not asked. The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 55:70)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 55-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 55-VALIDATION.md:70 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 55-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 55-VALIDATION.md:70 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 55-VALIDATION.md is not edited.

## Call 4

### NYQ 55:72

- Header: NYQ 55:72
- Row: 55-VALIDATION.md:72
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 55-VALIDATION.md:72 (55-09-02), whose Automated Command cell reads "`$PH/55-GATE-CHECK.py.txt` at R; `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md`". The committed map lists it as residual (57-NYQUIST-MAP.md:63, written by code at 040a136beb; it rules on nothing): mixed remainder (R57-03): the gate ruling at R 1ec1ad6674 (55-CHECKPOINT-CLOSING-GATE.md) is the developer's ruling and cannot be repeated (D57-02 names the gate ruling at R); the git leg git diff --quiet 1e84ed5e89 EV -- CLAUDE.md is settled at EV. Only the remainder named in that reason is asked; the parts it names as settled are mapped and are not asked. The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 55:72)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 55-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 55-VALIDATION.md:72 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 55-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 55-VALIDATION.md:72 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 55-VALIDATION.md is not edited.

### NYQ 55:93

- Header: NYQ 55:93
- Row: 55-VALIDATION.md:93
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 55-VALIDATION.md:93 (EMS Records 1 and 2), whose Behavior cell reads "EMS Records 1 and 2" and whose Why Manual cell reads "only the developer may run the EMS command". The committed map lists it as residual (57-NYQUIST-MAP.md:64, written by code at 040a136beb; it rules on nothing): manual-only (R57-02): Phase 55 EMS Records 1 and 2 (KGATE-02, D55-06) are the developer's own ! runs; the same events as rows 55-VALIDATION.md:67 and 55-VALIDATION.md:69, asked separately because a ruling covers only the row its question names. The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 55:93)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 55-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 55-VALIDATION.md:93 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 55-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 55-VALIDATION.md:93 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 55-VALIDATION.md is not edited.

### NYQ 55:94

- Header: NYQ 55:94
- Row: 55-VALIDATION.md:94
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 55-VALIDATION.md:94 (The closing-gate ruling), whose Behavior cell reads "The closing-gate ruling" and whose Why Manual cell reads "a ruling is never agent text". The committed map lists it as residual (57-NYQUIST-MAP.md:65, written by code at 040a136beb; it rules on nothing): manual-only (R57-02): the closing-gate ruling (KGATE-03, KROUTE-01, SC5) is the developer's ruling at R 1ec1ad6674; the same event as the remainder of row 55-VALIDATION.md:72, asked separately because a ruling covers only the row its question names. The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 55:94)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 55-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 55-VALIDATION.md:94 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 55-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 55-VALIDATION.md:94 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 55-VALIDATION.md is not edited.

### NYQ 55:95

- Header: NYQ 55:95
- Row: 55-VALIDATION.md:95
- Question: Accept as a ruled residual, or carry open to the v6.3 milestone audit: row 55-VALIDATION.md:95 (The governed six-shard run), whose Behavior cell reads "The governed six-shard run" and whose Why Manual cell reads "orchestrator-only (D40-16), about 2-2.6 h". The committed map lists it as residual (57-NYQUIST-MAP.md:66, written by code at 040a136beb; it rules on nothing): manual-only (R57-02): the governed six-shard run (KGATE-02, SC4) at F 1d72f59bc3 is not re-run in v6.3 (Q2, Q4); the same event as row 55-VALIDATION.md:68, asked separately because a ruling covers only the row its question names. The class basis named in that reason is D57-02 as ruled, or an agent pick or agent reading (R57-NN, research A-NN) quoted in the Planning picks section, not a ruling on this row. If accepted, the row reads "residual, ruled (57-CHECKPOINT-NYQ.md NYQ 55:95)" in the v6.3 record; if carried, it stays open and is listed for the Phase 58 re-verification and the v6.3 milestone audit. Neither answer edits 55-VALIDATION.md. Accept this row as a developer-ruled residual, or carry it open?
- Option 1 (accept) label: Accept as ruled residual
- Option 1 (accept) description: Row 55-VALIDATION.md:95 is recorded in 57-CHECKPOINT-NYQ.md as a developer-ruled residual citing this answer ("residual, ruled"). 55-VALIDATION.md is not edited; no test or code changes.
- Option 2 (carry) label: Do not accept; carry open to the v6.3 milestone audit
- Option 2 (carry) description: Row 55-VALIDATION.md:95 is not accepted; it stays open in 57-CHECKPOINT-NYQ.md and is listed for the Phase 58 re-verification and the v6.3 milestone audit. 55-VALIDATION.md is not edited.
