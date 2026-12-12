---
phase: 84-records-recurrence-check-disposition-sitting
plan: 02
subsystem: planning-records
tags: [CDREC-02, CDDISP-01, CDDISP-02, debt-check, sitting-packet, sitting-check, routing-leg]
requires:
  - phase: 84-01
    provides: "tests/test_planning_record_frontmatter.py (the recurrence test run after this SUMMARY)"
provides:
  - ".planning/v7.2-RECORD-DEBT-CHECK.py.txt (DEBT72): AUD71-1..4 re-measured from HEAD blobs; --measure, --check-draft, --check-record, --self-test"
  - ".planning/v7.2-RECORD-DEBT-RULINGS.md: draft record, 24 FIGURE lines, four states pending R84-01..R84-04"
  - "84-SITTING-PACKET.md: 16 entries P84-01..P84-16 with measured evidence and routed Decline options"
  - "84-SITTING-CHECK.py.txt (SIT84): packet and sitting-record check with routing leg S.route, --questions, --routes"
affects: [84-03, 84-04, 85, 86]
tech-stack:
  added: []
  patterns:
    - "checks read HEAD blobs through git cat-file --batch, never the working tree"
    - "answered-form rehearsal over the committed packet and the committed draft, in memory"
key-files:
  created:
    - .planning/v7.2-RECORD-DEBT-CHECK.py.txt
    - .planning/v7.2-RECORD-DEBT-RULINGS.md
    - .planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt
    - .planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-PACKET.md
    - .planning/phases/84-records-recurrence-check-disposition-sitting/84-02-SUMMARY.md
  modified: []
key-decisions:
  - "The packet quotes CHECK83 at HEAD as measured (PROBLEMS 7), not the planner's expected 6 nor D84-09's 1"
requirements-completed: []
requirements-contributed: [CDREC-02, CDDISP-01, CDDISP-02]
duration: 45min
completed: 2026-12-12
---

# Phase 84 Plan 02: Debt check, draft record, sitting packet and sitting check Summary

**DEBT72 re-measures AUD71-1..4 from HEAD blobs and reproduces all 24 pre-registered FIGURE lines; the draft debt
record carries them with four states pending R84-01..R84-04; the 16-entry sitting packet and SIT84 (with the
CDDISP-02 routing leg) pass the packet check and every pre-registered answered form. Nothing is ruled.**

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 (C84-D) | `a80ff30636` docs(84-02): record-debt check and draft record, AUD71-1..4 re-measured at HEAD (CDREC-02) | `A .planning/v7.2-RECORD-DEBT-CHECK.py.txt`, `A .planning/v7.2-RECORD-DEBT-RULINGS.md` |
| 2 (C84-K) | `4494856c24` docs(84-02): sitting packet (16 entries) and sitting check with routing leg (CDDISP-01, CDDISP-02) | `A 84-SITTING-CHECK.py.txt`, `A 84-SITTING-PACKET.md` |
| 3 | this commit, docs(84-02): summary | `A 84-02-SUMMARY.md` |

`$SP/84-02-start.txt` holds `C84D a80ff30636` and `C84K 4494856c24`.

## Measured FIGURE lines (DEBT72 --measure, equal byte for byte to the pre-registered table)

```
FIGURE AUD71-1 SUMMARIES 24 NOKEY 7 REQUIREMENTS 17 COMPLETED 0
FIGURE AUD71-1 RULE-E 6 83-01 83-02 83-03 83-05 83-08 83-09
FIGURE AUD71-1 RULE-N 8 83-01 83-02 83-03 83-05 83-06 83-07 83-08 83-09
FIGURE AUD71-1 ARCHIVE 7
FIGURE NYQ 79 missing
FIGURE NYQ 80 missing
FIGURE NYQ 81 approved/true/true
FIGURE NYQ 82 approved/true/true
FIGURE NYQ 83 draft/false/false
FIGURE INST 79-VERIFICATION 2026-12-09T21:10:00Z SET SETTER 7802c71546 LATE CITED 10 4 0
FIGURE INST 80-VERIFICATION 2026-12-09T23:30:00Z SET SETTER 7e14005019 LATE CITED 10 9 0
FIGURE INST 81-REVIEW 2026-12-09T00:00:00Z ZERO SETTER 46e480d53e OK CITED 1 1 1
FIGURE INST 81-VERIFICATION 2026-12-09T23:00:00Z SET SETTER bdfd297845 OK CITED 1 1 1
FIGURE INST 82-REVIEW-GAPS 2026-12-10T00:00:00Z ZERO SETTER c756ac77df OK CITED 2 1 1
FIGURE INST 82-REVIEW 2026-12-10T20:02:02Z SET SETTER e943400566 OK CITED 1 1 0
FIGURE INST 82-VERIFICATION 2026-12-10T23:50:00Z SET SETTER 9aecb4430a OK CITED 12 12 0
FIGURE INST 83-REVIEW-2 2026-12-11T00:00:00Z ZERO SETTER 633f2e3ca7 OK CITED 2 2 2
FIGURE INST 83-REVIEW 2026-12-11T00:00:00Z ZERO SETTER 7fa55d3f29 OK CITED 1 1 1
FIGURE INST 83-VERIFICATION 2026-12-11T00:00:00Z ZERO SETTER 4b6203e35f OK CITED 7 7 6
FIGURE INST 83-REVIEW-RULINGS UNJUDGED
FIGURE AUD71-4 C63 FILES 1 83-VERIFICATION
FIGURE AUD71-4 CLASS83-PRE 11 R66 10 R71-E1 1
FIGURE AUD71-4 THREAT-ROWS 39 MITIGATE 38
FIGURE V71 FILES 38 DIFF_EXIT 0 FROZEN_EXIT 0
FIGURES 24
```

`grep '^FIGURE ' | diff - $SP/84-02-expected-figures.txt` printed nothing (`FIGURES_EQUAL`). D84-12: RULE-E 6,
RULE-N 8, ARCHIVE 7; the record states all three with their rules and DEBT72's `D.archive` enforces it.

## Check outputs (each `./.venv/Scripts/python.exe -B`, exit 0)

| Run | Task 1/2 | At C84-K (Task 3) |
|-----|----------|-------------------|
| DEBT72 `--measure` | 24 FIGURE lines, `FIGURES 24` | identical bytes |
| DEBT72 `--check-draft` REC72 | `ITEMS 4`, `PROBLEMS 0` | identical bytes |
| DEBT72 `--self-test` | `SELF-TEST 23/23` | identical bytes |
| SIT84 `--check-packet` | `ENTRIES 16`, `ROWS 15`, `ASKS 1`, `PROBLEMS 0` | identical bytes |
| SIT84 `--questions` | 4 `CALL` lines (P84-01..04, 05..08, 09..12, 13..16), `QUESTIONS 16` | -- |
| SIT84 `--self-test` | `SELF-TEST 33/33` | identical bytes |

DEBT72 self-test: every sub-id (`D.figure`, `D.figure_missing`, `D.item`, `D.ruling`, `D.state`,
`D.selection_copy`, `D.v71_diff`, `D.frozen`, `D.archive`, `D.bytes`) fires alone on its in-memory plant; debt forms
A `RETIRED 4 OPEN 0 PROBLEMS 0`, B `0 4 0`, C `2 2 0`, P2 `PROBLEMS 2` (D.ruling on R84-03 and R84-04); the
interpreter leg refuses `C:/elsewhere/python.exe` in all four modes.

SIT84 self-test: the committed packet is clean; forms A/B/C/D/P reproduce FORM_TRUTH exactly
(`16 15 1 16 0 0 0 16 0 0`, `16 15 1 0 16 11 5 16 0 0`, `16 15 1 8 8 5 3 16 0 0`, `16 15 1 16 0 0 0 17 0 0`,
`4 4 0 4 0 0 0 4 12 12`); form P prints 12 `PROBLEM S.unruled P84-NN` lines and no line starting `UNRULED P84`;
every S.* sub-id fires alone on its plant (S.route three ways: a ROUTE name that differs from the Decline
description, a label phase that differs from ROUTE, and a declined entry whose packet entry has no ROUTE line);
`--routes` refuses form P (exit 1), prints `ROUTES 16` over form B and `ROUTES 0` over form A; the interpreter leg
refuses in all five modes.

V71 (Task 3, `$SP/84-02-v71.txt`): `V71_DIFF=0`, `38`, `FROZEN_DIFF=0`.

## Evidence re-measure (Task 2), expected vs measured

| Evidence | Expected (plan) | Measured |
|----------|-----------------|----------|
| CHECK83 `--check-record` at HEAD | `PROBLEMS 6` | `PROBLEMS 7`, exit 1 (quoted as measured, Pitfall 2) |
| CHECK83 `--check-record --at aa49d2aa72` | `PROBLEMS 0`, exit 0 | `PROBLEMS 0`, exit 0 |
| CHECK79 `--check-record` | `PROBLEMS 1` | `PROBLEMS 1`, exit 1: `PROBLEM sources: tests/suite_shards.json sha256 98f1163c68400c1f2d3a053a618c6613a3a4359a93b8296a0725e09b7f3f057f != 724a88ce3eca84022f84b575cc0ca9158cd25778d23239319dfd50f2ec5a678d` |
| ENDCHK `--check .planning/v7.1-DISPOSITION.md` | `ROWS 65`, `EXTRA 37`, `PROBLEMS 0` | equal, exit 0 |
| `grep -c R79-03 SUITE-MEASURE-PHASE-79.json` | 0 | 0 |
| sha256 `80-01-rehearse.py` | `3e5f738f...daf3` | equal |
| sha256 `80-03-routecheck.py` | `7c2d01f1...5c65` | equal |
| `grep -c "_limitation_hits: PlantedError"` driver test | 1 | 1 |
| test name in `v7.1-DISPOSITION.md` | 1 | 1 |

CHECK83 at HEAD prints seven problems: the five research lines (measured at 668539db5c, before 84-01) plus
`PROBLEM sources: tests/suite_shards.json sha256 98f1163c... != 2cf1402e...` and
`PROBLEM manifest_at_freeze differs from the manifest`. Both new lines come from 84-01's `30a6c959fa`, the only
commit since 668539db5c that touched `tests/suite_shards.json`: CHECK83 reads the manifest's `collected` list for its
`manifest_at_freeze` comparison (83-PREREG-CHECK.py.txt:422-428), and 84-01 bumped `collected`. The planner
expected one new line; there are two.

Every cited file:line anchor of the 16 entries was confirmed with `grep -n`/`sed -n` (83-VERIFICATION.md:15 and
:16, 79-VERIFICATION.md:95, 80-VERIFICATION.md:97-99, 81-VERIFICATION.md:178-180, 83-03-SUMMARY.md:44-45; DEBTCHECK
:106/:367, SITCHECK S.oasynth :235/:469-474, ENDCHK :58/:653, demo5_real_render.py :286/:301, driver test
:622/:635); outputs in `$SP/84-02-evidence.txt`.

## D84-09 errata

D84-09 quotes `PROBLEMS 1` for CHECK83 at HEAD. The packet's `## Errata` states the measured `PROBLEMS 7` with its
causes (REQUIREMENTS.md replaced at `1d0fa4a0d6`; `tests/suite_shards.json` changed by 84-01) and that 84-CONTEXT.md
is not edited. P84-16's evidence line carries `PROBLEMS 7` and `--at aa49d2aa72` `PROBLEMS 0`.

## Route totals

Phase 85: 11 (P84-01..07, 10, 11, 12, 15). Phase 86: 5 (P84-08, 09, 13, 14, 16). `grep -c '^- ROUTE 2: 85 '` = 11,
`'^- ROUTE 2: 86 '` = 5.

## Picks (each an agent pick (not a ruling))

- Entry order P84-01..16 and the four calls 01-04 | 05-08 | 09-12 | 13-16: from the plan table; agent pick (not a ruling).
- GROUP names CDREC, AUD71-7, REVIEW, V79, EXTRA: agent pick (not a ruling).
- The corrections-record vehicle `.planning/v7.2-RECORD-DEBT-CORRECTIONS.json` for record-only Declines: agent pick (not a ruling).
- Test and plant names in the Decline options: agent pick (not a ruling).
- The packet's sentences avoid the banned words, so P84-05's evidence describes the 80-02 grep ("anchors at line
  start, but SITCHECK prints each missing-ruling line after a PROBLEM prefix") instead of quoting the tally word:
  agent pick (not a ruling).
- Form D's follow-up free text "keep it for now, fix the wording later" (no banned word): agent pick (not a ruling).

## Names marked (proposed), for REQUIREMENTS § Enforcement

`test_the_record_debt_corrections_cover_every_declined_item`, `test_the_committed_scratch_copies_match_their_recorded_sha256`
and `test_new_plans_name_the_write_tool_rule` in `tests/test_v72_record_debt_corrections.py` (proposed);
`.planning/v7.2-RECORD-DEBT-CORRECTIONS.json`, `.planning/v7.2-SCRATCH-80-01-rehearse.py.txt`,
`.planning/v7.2-SCRATCH-80-03-routecheck.py.txt` (proposed); plants `tally: output lacking its TALLY line` and
`source pins are judged at the frozen commit` in `86-PREREG-CHECK.py.txt`, `closed evidence commit does not resolve`
and `pin regex without a match is a problem` in `v7.2-END-DISPOSITION-CHECK.py.txt` (proposed). The existing test
`test_a_claim_values_failure_is_a_hit_not_a_traceback` is named for P84-12.

## Deviations from Plan

None in scope or files. Two measured differences, neither a STOP under the plan's rules:

1. **CHECK83 at HEAD is `PROBLEMS 7`, the plan expected 6.** The plan quotes CHECK79/CHECK83 counts as measured; the
   packet and this SUMMARY state both values and the cause (above).
2. **SIT84 S.packet_ids plant:** the first plant (renaming an entry heading) also tripped `S.packet_shape`, because
   the QUESTION check embeds the heading id. Replaced, before commit, with a plant that drops entry P84-05, which
   fires `S.packet_ids` alone. No figure, form tuple or packet text changed.

No ruling was asked or recorded. STATE.md, ROADMAP.md and REQUIREMENTS.md are untouched; nothing is ticked.

## Known Stubs

None. The debt record's four `UNRULED -- pending R84-0n` states are the plan's draft form, finalised by 84-04.

## Self-Check: PASSED

Files exist: the four created files and this SUMMARY. Commits `a80ff30636` and `4494856c24` are in `git log`.
Porcelain count after each commit: 266.
