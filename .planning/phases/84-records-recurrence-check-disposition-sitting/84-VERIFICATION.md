---
phase: 84-records-recurrence-check-disposition-sitting
verified: 2026-12-12T22:40:26Z
status: passed
score: 4/4 must-haves verified
overrides_applied: 0
re_verification: false
---

# Phase 84: Records, Recurrence Check & Disposition Sitting Verification Report

**Phase Goal:** Before the first SUMMARY of a v7.2 phase is committed, a forward recurrence check enforces three
rules: SUMMARY `requirements-completed`, the Nyquist VALIDATION state of passed phases, and real `verified:`/`reviewed:`
instants. It applies from phase 84 on, under a literal floor. One record retires AUD71-1..4, with each extent
re-measured by a committed read-only check, and no cited file is edited. At a blocking `checkpoint:human-verify`, the
developer rules on each of the 15 items the research proposes as ACCEPT-BY-RULING. Each is asked through the
orchestrator's own `AskUserQuestion` and is never auto-approved (Q4, Q6, Q8). (ROADMAP.md lines 3842-3866.)

**Verified at:** 2026-12-12T22:40:26Z, at HEAD f1ae178269 (R84-E3 recorded)
**Result:** passed
**Re-verification:** No. This is the initial verification; no earlier 84-VERIFICATION.md exists.

Every figure below comes from commands this verifier ran itself. Scratch output is under `C:/temp/v72-p84/v-*`
(`v-debt-st.txt`, `v-debt-cr.txt`, `v-debt-measure.txt`, `v-sit-st.txt`, `v-sit-cr.txt`, `v-sit-routes.txt`,
`v-askscan.txt`), and pytest output is in `84-verify-pre.txt`. SUMMARY claims were not taken as evidence.

## Goal Achievement

### Observable Truths (ROADMAP success criteria, the contract)

| # | Truth | Result | Evidence |
|---|-------|--------|----------|
| 1 | SC1 / CDREC-01: The recurrence file passes. `FIRST_CHECKED_PHASE == 84` is asserted literally. Each rule's in-memory load-bearing leg fires and clears when its rule is dropped. The file's add commit precedes the first `84-*-SUMMARY.md` commit. The file is assigned to a shard, and `tests/test_suite_shard_partition.py` passes. | VERIFIED | A combined run of `tests/test_planning_record_frontmatter.py` and `tests/test_suite_shard_partition.py` gave `21 passed in 17.34s`, EXIT 0. The file collects 10 tests (4 HEAD rules, `test_r_sum_is_load_bearing`, `test_r_val_is_load_bearing`, `test_r_inst_is_load_bearing[a/b/c]`, `test_the_floor_is_load_bearing`). It holds `FIRST_CHECKED_PHASE: Final = 84` at :56 and `assert FIRST_CHECKED_PHASE == 84` at :622. Each leg runs `judge(PINNED, 79)` with the rule present, then `_without(rules, id)` in memory; nothing is disarmed on disk. The add commit a9caac1cb3 touches one file only. It is an ancestor of the add commit of all six SUMMARYs (`git rev-list $A` contains it, count 1 each) and differs from all of them; the first SUMMARY is 7baab62ea6. The file is listed under `shard-1` in `tests/suite_shards.json` and has an estimates entry (30a6c959fa). |
| 2 | SC2 / CDREC-02: The record-debt check, run as `./.venv/Scripts/python.exe -B`, prints figures equal to the record's and `PROBLEMS 0`. No v7.1 SUMMARY, VALIDATION, VERIFICATION or REVIEW file differs from 7a31b0fd21. | VERIFIED | `--measure` printed 24 `FIGURE` lines, and a `diff` against the record's `FIGURE` lines was empty (FIGURES_EQUAL). `--check-record .planning/v7.2-RECORD-DEBT-RULINGS.md --sitting <PH>/84-SITTING-RULINGS.md` exited 0 with `RETIRED 4 OPEN 0`, `ITEMS 4` and `PROBLEMS 0`. `--self-test` gave `SELF-TEST 24/24`, exit 0, and its draft is the frozen blob `a80ff30636c0ccd4556eabc83341b3badcbcd9ba` (CR-01 closed). The V71 command gave `V71_DIFF=0`, `38`, `FROZEN_DIFF=0`, and the working tree has no diff on that pathspec. The record was committed alone at a80ff30636 (with its check) and finalised alone at 1d6ed5a44f. |
| 3 | SC3 / CDDISP-01: The sitting record holds, for each of the 15 items, the question, the options in order, the verbatim selection and the relay path. Its check prints `UNRULED 0` and `PROBLEMS 0`. No selection is agent-authored, and a partial ruling closes only what it names. | VERIFIED | `--check-record` gave `ASKS 1`, `ACCEPT 16`, `DECLINE 0`, `SECTIONS 16`, `UNRULED 0`, `PROBLEMS 0`, exit 0, and `--self-test` gave `SELF-TEST 39/39`. All 16 sections (the 15 items plus the extra ask CHECK83-PIN) carry the question, both options in order, a quoted selection and the relay line. The record was committed alone at 93e438c85c, has not changed since, and is byte-equal (`cmp`) to the scratch copy. **No selection is agent-authored:** an independent read-only scan of the orchestrator's session transcript found four main-session (`isSidechain=false`) `AskUserQuestion` calls at 16:53, 17:16, 17:22 and 17:23 UTC with headers AUD71-1..4, 7a..7d, 7e..7g + CR83-IN-03, and CR83G-IN-02 + V79-W1/W2 + CHECK83-PIN. Each tool_result's answer equals the record's selection, and each question's options equal the record's labels in order: `MATCHED 16/16`. The partial-ruling and follow-up rules are enforced by the SIT84 legs for CR-07 (base section first, follow-ups in order, no follow-up overriding an offered label). |
| 4 | SC4 / CDDISP-02: Every declined item names the phase where it becomes a FIX: Phase 85 for code or tests, Phase 86 for a checker. | VERIFIED | No item was declined (`DECLINE 0`, `ROUTE85 0`, `ROUTE86 0`), and `--routes` printed `ROUTES 0`, exit 0. The routing leg exists and is tested: the self-test includes `ok --routes over form A` and the S.route plants. Every one of the 16 Decline options in the record and the packet names its phase and fix: 16 of 16 lines match the routed Decline pattern for Phase 85/86. |

**Score:** 4/4 success criteria verified.

### Plan must-haves (84-01..84-06), beyond the success criteria

| Plan | Must-have | Result | Evidence |
|------|-----------|--------|----------|
| 84-01 | D84-05: committed blobs only | VERIFIED | `View` reads `tree_at(commit)` through `reader.walk_blobs`/`read_blob_bytes`, and history through one `git log` and `cat-file --batch`. No working-tree read. |
| 84-01 | D84-14: 84-01-SUMMARY `requirements-completed: [CDREC-01]` | VERIFIED | It is at :26, and the R-SUM HEAD test is green. |
| 84-02 | D84-12: AUD71-1 two counts, 6 and 8, archive 7 | VERIFIED | `FIGURE AUD71-1 RULE-E 6 ...`, `RULE-N 8 ...`, `ARCHIVE 7` |
| 84-02 | D84-06/07/09: packet holds 16 entries P84-01..P84-16 | VERIFIED | The packet has 16 `### P84-NN` headings; P84-16 is CHECK83-PIN. |
| 84-03 | the sitting held by the orchestrator, at most 4 per call, never auto-approved | VERIFIED | It ran as 4 calls of 4 questions each in the main session (transcript scan above). |
| 84-04 | debt states set only from R84-01..04; VALIDATION approved before any passed VERIFICATION; no box ticked | VERIFIED | `RETIRED 4 OPEN 0`. 84-VALIDATION.md frontmatter reads `status: approved`, `nyquist_compliant: true`, `wave_0_complete: true` (last set ad335e065f), and no 84-VERIFICATION.md existed before this one. The REQUIREMENTS.md count of ticked `CD` boxes is 0. |
| 84-05 | CR-01..07 closed additively | VERIFIED | CR-01: DEBT72 draft pinned to a80ff30636, self-test 24/24. CR-02/03: `normalised_status`, `VALIDATION_STATUS_WORD` and `coarse_verification`, with the val/ver plants in `test_r_val_is_load_bearing`. CR-04: `INST_NO_KEY_ALLOWED` and `unallowed_unjudged`. CR-05: midnight judged on the parsed instant, with plants. CR-06/07: the S.relay and S.section_id legs in SIT84, self-test 39/39. 84-REVIEW-GAPS.md confirms six of seven closed; the seventh was closed by 84-06. |
| 84-06 | CR84G-CR-01 and CR84G-WR-01 | VERIFIED | `is_midnight` now judges both the value's own offset and `astimezone(UTC)`, with the `inst-midnight-utc-in-offset` plant. The floor test takes its count from `coarse_verification(...)[0]` (:643), and no `"status: passed" in` substring scan remains (count 0). The test file still collects 10. |

### Required Artifacts

| Artifact | Expected | Result | Details |
|----------|----------|--------|---------|
| `tests/test_planning_record_frontmatter.py` | R-SUM/R-VAL/R-INST, floor, load-bearing legs | VERIFIED | 807 lines, substantive. Wired into shard-1 and suite_estimates.json. 10 passed. |
| `tests/suite_shards.json`, `tests/suite_estimates.json` | shard assignment | VERIFIED | Entry at shard-1; the partition test passes. |
| `.planning/v7.2-RECORD-DEBT-CHECK.py.txt` (DEBT72) | re-measures AUD71-1..4 with a self-test | VERIFIED | 24/24, FIGURES 24, PROBLEMS 0 |
| `.planning/v7.2-RECORD-DEBT-RULINGS.md` | one record retiring AUD71-1..4 | VERIFIED | 24 FIGURE lines equal to `--measure`. States derived from R84-01..04. |
| `<PH>/84-SITTING-PACKET.md` | 16 entries | VERIFIED | P84-01..P84-16 |
| `<PH>/84-SITTING-CHECK.py.txt` (SIT84) | UNRULED/PROBLEMS with a routing leg | VERIFIED | 39/39. UNRULED 0, PROBLEMS 0, ROUTES 0. |
| `<PH>/84-SITTING-RULINGS.md` | 16 verbatim rulings | VERIFIED | Committed alone at 93e438c85c; matches the transcript 16/16. |
| `<PH>/84-VALIDATION.md` | compliant (D84-02) | VERIFIED | approved / true / true |

### Key Link Verification

| From | To | Via | Result | Details |
|------|----|-----|--------|---------|
| recurrence test | committed phase records | `walk_blobs` at `head_commit()` | WIRED | `_head_judgement()` judges HEAD with floor 84; the phase-84 directory is enumerated. |
| recurrence test | suite | `tests/suite_shards.json` shard-1 | WIRED | Partition test green |
| DEBT72 `--check-record` | sitting record | `--sitting <PH>/84-SITTING-RULINGS.md` | WIRED | `RETIRED 4` derived from R84-01..04 Accept |
| SIT84 `--check-record` | packet | `--packet <PH>/84-SITTING-PACKET.md` | WIRED | `SECTIONS 16`, options compared with the packet |
| sitting record | developer | orchestrator `AskUserQuestion` | WIRED | Transcript match 16/16, all main-session |

### Data-Flow Trace (Level 4)

Not applicable: the phase renders no dynamic UI data. The checks' figures were traced to HEAD blobs instead
(`--measure` against the record: equal).

### Behavioral Spot-Checks

| Behavior | Command | Output | Result |
|----------|---------|--------|--------|
| recurrence + partition | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_planning_record_frontmatter.py tests/test_suite_shard_partition.py` (background) | `21 passed in 17.34s`, EXIT 0 | PASS |
| DEBT72 self-test | `./.venv/Scripts/python.exe -B .planning/v7.2-RECORD-DEBT-CHECK.py.txt --self-test` | `SELF-TEST 24/24`, exit 0 | PASS |
| DEBT72 check-record | `... --check-record .planning/v7.2-RECORD-DEBT-RULINGS.md --sitting <PH>/84-SITTING-RULINGS.md` | `RETIRED 4 OPEN 0`, `ITEMS 4`, `PROBLEMS 0`, exit 0 | PASS |
| DEBT72 figures = record | `--measure` FIGURE lines diffed against the record's FIGURE lines | empty diff | PASS |
| SIT84 self-test | `./.venv/Scripts/python.exe -B <PH>/84-SITTING-CHECK.py.txt --self-test` | `SELF-TEST 39/39`, exit 0 | PASS |
| SIT84 check-record | `... --check-record <PH>/84-SITTING-RULINGS.md --packet <PH>/84-SITTING-PACKET.md` | `UNRULED 0`, `PROBLEMS 0`, exit 0 | PASS |
| SIT84 routes | `... --routes <PH>/84-SITTING-RULINGS.md --packet <PH>/84-SITTING-PACKET.md` | `ROUTES 0`, exit 0 | PASS |
| V71 frozen records | the V71 command of 84-01-PLAN.md § Fixed values | `V71_DIFF=0`, `38`, `FROZEN_DIFF=0` | PASS |
| SC1 ordering | `git rev-list <SUMMARY add commit> \| grep -cx a9caac1cb3...` for each 84-0N-SUMMARY | 1 for each of six, all distinct | PASS |

### Probe Execution

None declared: the phase declares no `scripts/*/tests/probe-*.sh`. The `.py.txt` checks above stand in for probes and
were run by this verifier.

### Requirements Coverage

| Requirement | Source Plans | Description | Result | Evidence |
|-------------|--------------|-------------|--------|----------|
| CDREC-01 | 84-01, 84-05, 84-06 | forward recurrence check before the first phase-84 SUMMARY | SATISFIED | Truth 1 |
| CDREC-02 | 84-02, 84-04, 84-05 | one record, extents re-measured by a committed check, no cited file edited | SATISFIED | Truth 2 |
| CDDISP-01 | 84-02, 84-03, 84-04, 84-05 | the developer rules every proposed acceptance at a blocking sitting | SATISFIED | Truth 3 |
| CDDISP-02 | 84-02, 84-03, 84-04 | a declined item becomes a FIX routed to Phase 85/86 | SATISFIED | Truth 4 (no declines; routing leg present and tested) |

Every ID in the plan frontmatter is one of the four. REQUIREMENTS.md maps exactly these four to Phase 84 (lines
150-153). None is orphaned. The boxes remain unticked for the orchestrator to tick by hand.

**SUMMARY `requirements-completed` presence (a missing-field check, not only a wrong value):** all six
84-0N-SUMMARY.md files carry exactly one flow-list `requirements-completed:` line. 84-01 has `[CDREC-01]`; 84-02 has
`[]` with `requirements-contributed: [CDREC-02, CDDISP-01, CDDISP-02]`; 84-03 has `[]` with `requirements-contributed:
[CDDISP-01, CDDISP-02]`; 84-04 has `[CDREC-02, CDDISP-01, CDDISP-02]`; 84-05 has `[CDREC-01, CDREC-02, CDDISP-01]`;
84-06 has `[CDREC-01]`. Every ID appears in its own plan's `requirements:` list.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| (phase files) | none | TBD/FIXME/XXX | none | None found in the test file, DEBT72, SIT84, the three records, VALIDATION or the six SUMMARYs. |
| (phase code) | none | TODO/HACK/PLACEHOLDER | none | None found |

### Carried findings (by ruling)

These review findings are disclosed here. They are **not** gaps of Phase 84. Each was carried to Phase 85 by a
developer ruling asked through the orchestrator's own `AskUserQuestion` in the main session (84-EXECUTION-RULINGS.md).
The verifier confirmed each ruling's selection in the session transcripts.

Carried by **R84-E1** (selection "Gap plan now (Recommended)", whose option text says "WR/IN findings go to Phase 85"),
from 84-REVIEW.md:

- WR-01: a secondary R-INST file carrying both keys is judged on the first key only
- WR-02: R-SUM cannot see a dropped or partially-done requirement expressed without the word "contribut"
- WR-03: SIT84 never checks the "Question as asked" against the packet
- WR-04: `--check-record` trusts an unvalidated packet, so a decline can be counted as an accept with no route
- WR-05: DEBT72 `D.selection_copy` misses selection text that is not double-quoted
- WR-06: DEBT72 derives a state from any selection that begins "Accept" or "Decline", including one SIT84 refuses
- WR-07: DEBT72's V71 file count reads the index, not HEAD
- IN-01: an instant that matches `INSTANT` but is not a real date raises instead of reporting
- IN-02: clause (c) does not see 7-9 hex sha citations or uppercase hex
- IN-03: SIT84 does not compare the section heading's `header "..."` with the packet HEADER
- IN-04: the scope regexes ignore lowercase names and nested paths in both the rule and its coarse cross-check
- IN-05: DEBT72 and SIT84 judge the record files at the paths given on the command line

Carried by **R84-E2** (selection "Gap plan 84-06 now (Recommended)", whose option text says "IN-01 goes to Phase 85"),
from 84-REVIEW-GAPS.md:

- CR84G-IN-01: `PLACEHOLDER_SUFFIXES` is now dead weight in `rule_inst_a`

Carried by **R84-E3** (selection "Verify now, carry to 85 (Recommended)"), from 84-REVIEW-GAPS-2.md:

- CR84G2-WR-01: `is_midnight` raises OverflowError on extreme instants that `parse_instant` accepts, so `judge` aborts
  instead of reporting (a). It fails closed.
- CR84G2-WR-02: the own-offset leg of `is_midnight` is not load-bearing; a UTC-only mutant passes every test
- CR84G2-WR-03: the CR84G-WR-01 fix has no committed test; at HEAD the changed assertion compares 0 with 0
- CR84G2-IN-01: floor-test lines :645 and :650 are the same assertion, and `coarse_verification` runs twice
- CR84G2-IN-02: the 84-05 docstring paragraph describes 84-06 behaviour

Verifier note on CR84G2-WR-03: before this file, no phase >= 84 VERIFICATION existed, so the floor test's `val` count
was 0 = 0 at HEAD. Once this file is committed with a passed status, both sides become 1. That is the first real
exercise of the 84-06 assertion; the post-commit recurrence run (D84-14) records the result.

### Human Verification Required

None. The one judgement no test can settle, the sitting, was performed by the developer. The verifier confirmed it
from the orchestrator's main-session `AskUserQuestion` results (16/16 match) and did not take the record's own relay
line as proof.

### Gaps Summary

No gaps. All four success criteria hold:

- The recurrence check exists, passes, is floored literally at 84, has load-bearing legs and predates every phase-84
  SUMMARY.
- The debt record's figures equal a fresh re-measurement, with `PROBLEMS 0`, and no v7.1 record or frozen checker
  changed.
- The sitting record carries 16 verbatim developer selections, each matching the orchestrator's own `AskUserQuestion`
  result, and prints `UNRULED 0` and `PROBLEMS 0`.
- Nothing was declined, and every Decline option names its Phase 85 or Phase 86 fix.

The 18 findings carried to Phase 85 by R84-E1/E2/E3 are listed above and are not counted as gaps.

_Verified: 2026-12-12T22:40:26Z_
_Verifier: Claude (gsd-verifier)_
