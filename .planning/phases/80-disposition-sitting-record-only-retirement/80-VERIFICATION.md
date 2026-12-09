---
phase: 80-disposition-sitting-record-only-retirement
verified: 2026-12-09T23:30:00Z
status: passed
score: 3/3 roadmap success criteria verified (SC2's "no selection is agent-authored" rests on the record and the relay line, not on this verifier)
overrides_applied: 0
---

# Phase 80: Disposition Sitting & Record-Only Retirement Verification Report

**Phase Goal:** One record retires the Q4 record-only debt and states the measured extent of each item. At a blocking
`checkpoint:human-verify` the developer rules on each of the 32 ACCEPT-BY-RULING rows, plus the IN-07 sub-points,
the Phase 79 baseline findings, R72-E23 and the real-render pin question.
**Verified:** 2026-12-09 at HEAD 1e28792229
**Status:** passed
**Re-verification:** No. This is the initial verification.

All figures below were re-run read-only by this verifier with `./.venv/Scripts/python.exe -B`. None is taken from
SUMMARY.md or from the `C:/temp/v71-p80` scratch files.

## Goal Achievement

### Observable Truths (ROADMAP SC1-SC3, merged with the plan must_haves)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | SC1 / CLREC-01: the phases 65-78 diff is empty, and the debt check's figures equal the record's | VERIFIED | `git diff --quiet 45ea4b20c0 HEAD -- '.planning/phases/6[5-9]*' '.planning/phases/7[0-8]*'` gives exit 0. DEBTCHECK `--measure` gives EXIT 0 and `FIGURES 45`. The record's `FIGURE` lines diff empty against the measured lines (RECORD_EQ_MEASURE). `--check-record ... --sitting ...` gives EXIT 0, `ITEMS 10`, `PROBLEMS 0` |
| 2 | CLREC-01: the record names each of the ten items, cites its own ruling id, and copies no ruling text | VERIFIED | `### META-66`..`### AUD67-5` appear in D.item order, each with `**Ruling:** R80-01`..`R80-10` and `**State:** RETIRED`. The record has 0 `Selection (verbatim)` lines. `## Disclosures` holds V79-W1, V79-W2 and the v6.6 ZERO instants. `## Measured at` names parent 530f6d740a |
| 3 | SC1 extents re-derived independently | VERIFIED | My own script over the SUMMARY frontmatter reproduces META-66 57/43/7/7, AUD67-3 31/21/2/8 and AUD70-1 21/17/4/0. The dispatch check (sha256 prefix `f2b7de2505e4c95e`) prints `PLANS 31` and `PROBLEMS 7`. `71-09-disposition.py` is tracked 0 times. 71-VERIFICATION.md has 2 lines containing `PROBLEMS 1` |
| 4 | SC2 / CLDISP-01: the sitting record holds, for each question, the question, the options in order, the verbatim selection and the relay path. Its check prints `ROWS 32` and `PROBLEMS 0` | VERIFIED (format) | SITCHECK `--check-record` gives EXIT 0, `ROWS 32`, `ASKS 8`, `PROBLEMS 0`. My independent count is SECTIONS 40, SELECTIONS 40, RELAY 40, QUESTIONS 40, OPTION headers 40. Each of R80-01..40 has exactly one primary section, with no follow-ups. Every selection is an offered label: Accept (Recommended) 34, Fix in Phase 82 (Recommended) 4, Close (Recommended) 1, Phase 81 last verify (Recommended) 1 |
| 5 | SC2: no selection is agent-authored, and a partial ruling closes only what it names | RESTS ON RECORD (not verified by me) | The answers came from the developer through the orchestrator's own AskUserQuestion. This verifier cannot observe that and does not rule on it. The evidence is the record's relay line, present in all 40 sections, and the 80-02 SUMMARY statement. Mechanically: SITCHECK `S.agent_marker` and `S.not_offered` report clean, and there is no partial or free-text answer to bound |
| 6 | SC2: OA-SYNTH is confirmed closed and not asked | VERIFIED | The preamble line cites f925311a6a and e904ffacef, and both resolve as commits. No section names OA-SYNTH, V79-W1 or V79-W2 (SITCHECK `S.oasynth` and `S.disclosure` clean) |
| 7 | SC3 / CLDISP-02: every declined row and every "fix" finding names its later phase and named test in ROADMAP.md and REQUIREMENTS.md, both edited by hand | VERIFIED | `--routes` gives EXIT 0 and `ROUTES 4`, P80-33..36, all PHASE 82, with `PIN 81 RULING R80-40`. No row was declined, so 82.1 is not needed. Each ROUTE row id and node is present in ROADMAP § Phase 82 (Goal bullet, `CLRS-03` added to Requirements, SC4 naming all four nodes) and in REQUIREMENTS CLRS-03 (each node with its R80-NN) plus a Traceability row `CLRS-03 / Phase 82 / Pending` |
| 8 | R80-40 pin sentence is in ROADMAP Phase 81 SC3 and in CLD5-04 | VERIFIED | "Ruled at the Phase 80 sitting (R80-40): in Phase 81's last verify set." appears once in ROADMAP (under SC3, line 3729) and once in REQUIREMENTS (under CLD5-04) |
| 9 | Row coverage still adds to 65 | VERIFIED | 3 + 16 + 13 = 32 FIX, plus 32 accepted, plus 1 closed = 65. The new paragraph derives accepted as 32 - 0 routed rows |
| 10 | The checks were fixed before the sitting and are unchanged since | VERIFIED | C80-K b2b2398a91 was committed at 16:39:26. C80-S 1f7073b217 was committed at 17:36:26, after the last answer. KDIFF=0 (C80-K..HEAD over both checks and the packet), SDIFF=0 (C80-S..HEAD over the record), and `cmp` shows the scratch and repository copies are equal |

**Score:** 3/3 SCs verified, with truth 5 resting on the human-checkpoint record as noted.

### Check legs exist and fire (missing-field audit)

- **SITCHECK** `SUBIDS` contains all 15 sub-ids the plan names: S.packet_ids, packet_shape, packet_marker, unruled,
  section_id, selection_count, not_offered, agent_marker, relay, counts, options_drift, route, oasynth, disclosure and
  bytes. `--self-test` re-run gives EXIT 0 and `SELF-TEST 23/23`. It has one `ok` per sub-id plant, forms A, B and C,
  both follow-up cases, and the interpreter guard across all five modes.
- **DEBTCHECK** `SUBIDS` contains all 8: D.figure, figure_missing, item, ruling, state, phases_diff, dispatch and
  bytes. `--self-test` re-run gives EXIT 0 and `SELF-TEST 16/16`. Every sub-id has a plant, plus the selection-copy
  plant, 4 bucket cases (including `[]  # comment` as EMPTY) and the interpreter guard across 3 modes.
- `--check-packet` gives EXIT 0, `PACKET 40 ROWS 32` and `PROBLEMS 0`.

### Required Artifacts

| Artifact | Status | Details |
|---|---|---|
| `80-SITTING-PACKET.md` | VERIFIED | 40 entries, check-packet clean, unchanged since C80-K |
| `.planning/v7.1-RECORD-DEBT-CHECK.py.txt` | VERIFIED | `measure`, `--check-record` and `--self-test` work. It runs the dispatch check with its sha256 pinned |
| `.planning/v7.1-DISPOSITION-CHECK.py.txt` | VERIFIED | `check_record` reads the packet. All modes work |
| `80-SITTING-RULINGS.md` | VERIFIED (format) | 40 sections, relay line in each |
| `.planning/v7.1-RECORD-DEBT-RULINGS.md` | VERIFIED | contains `### AUD67-5`; figures equal the measurement |

### Commit isolation

| Commit | Files (`git show --name-status --format=`) | Status |
|---|---|---|
| C80-K b2b2398a91 | A packet, A DISPOSITION-CHECK, A RECORD-DEBT-CHECK | only its own |
| C80-S 1f7073b217 | A 80-SITTING-RULINGS.md | only its own |
| C80-D 1ef10626b7 | A .planning/v7.1-RECORD-DEBT-RULINGS.md | only its own |
| C80-R 4d68946cdd | M REQUIREMENTS.md, M ROADMAP.md | only its own; diff limited to the routing and pin additions |

There are no uncommitted changes in the phase directory, ROADMAP, REQUIREMENTS, STATE or `.planning/v7.1-*`.
ROADMAP line endings: LF 3937, CRLF 3937, bare CR 2 (as before). REQUIREMENTS has 0 CR.

### Requirements Coverage

| Requirement | Status | Evidence |
|---|---|---|
| CLREC-01 | SATISFIED | Truths 1-3 |
| CLDISP-01 | SATISFIED (format verified; human ruling rests on record) | Truths 4-6 |
| CLDISP-02 | SATISFIED | Truths 7-9 |

The checkboxes and the Traceability rows of all three still read Pending. Ticking them is the orchestrator's job at
close, not a gap here.

### Threat models (CLAUDE.md § Threat models)

I read the last `<threat_model>` block of each plan. Every `mitigate` row names an executable check or a blocking
human checkpoint, and T-80-SC is `accept` with a rationale. T-80-04, T-80-34, T-80-35 and T-80-36 are enforced by
scratch scripts (`80-01-rehearse.py`, `80-03-routecheck.py`) that live outside the repository. They were created by
tasks in the same plan, so the rule is met, but they are not durable (see Info).

### Anti-Patterns

There are no TBD, FIXME or XXX markers in the debt record, either check, the packet or the sitting record.

### Warnings and info (none blocking)

- **W-80-V1 (disclosed by 80-02):** the 80-02 verify's `grep -c '^UNRULED '` cannot match, because SITCHECK prints
  `PROBLEM S.unruled UNRULED P80-NN`. The figure 36 was confirmed with a different grep. The verify command is
  wrong; the check itself is fine.
- **Info:** DEBTCHECK's second `D.dispatch` leg (output lacks `PLANS`/`PROBLEMS`) and SITCHECK's `git cat-file`
  leg of `S.oasynth` have no plants of their own. Each sub-id fires through another leg, so every sub-id is
  proved, but not every leg within a sub-id.
- **Info:** the 80-02 mechanics deviated from the plan: an append script instead of a Write-tool rewrite, and a
  byte copy instead of a Write. The prefix sha256 log and `cmp` cover both.
- **Info:** P80-39 (R72-E23) was flagged MOVED in the packet because `tests/suite_shards.json` changed at C79-M. This
  is disclosed, and the Close option uses the measured 3584.91 s.
- **Info:** the rehearsal and routecheck scripts live only in `C:/temp/v71-p80`. They are not committed, so they
  cannot be re-run from the repository.

### Human Verification

No new item. The sitting (80-02 Task 2) and the routing checkpoint (80-03 Task 3, selection "Commit the routing
(Recommended)") were developer checkpoints relayed by the orchestrator. They rest on the record and the relay line,
and this verifier does not rule on them.

---

_Verified: 2026-12-09_
_Verifier: Claude (gsd-verifier)_
