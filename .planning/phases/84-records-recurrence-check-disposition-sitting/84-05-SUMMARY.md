---
phase: 84-records-recurrence-check-disposition-sitting
plan: 05
subsystem: planning-records
tags: [CDREC-01, CDREC-02, CDDISP-01, gap-closure, recurrence-check, sitting-check, debt-check]
requires:
  - phase: 84-04
    provides: "84-VALIDATION.md, the ruled debt record (1d6ed5a44f), the sitting record (93e438c85c)"
  - phase: 84-review
    provides: "84-REVIEW.md CR-01..CR-07 (f6179207ad); execution ruling R84-E1 (6b2c1e81bb)"
provides:
  - "DEBT72 --self-test reads its draft from the a80ff30636 blob: SELF-TEST 24/24 (CR-01)"
  - "SIT84 per-section relay and follow-up structure legs: SELF-TEST 39/39 (CR-06, CR-07)"
  - "recurrence test: normalised statuses, bare-word R-VAL, key-less secondary R-INST (a), parsed midnight, independent VERIFICATION count (CR-02..CR-05)"
  - "84-VALIDATION.md self-test rows state what runs at the gap-fix commits"
affects: [84-verification, 85]
tech-stack:
  added: []
  patterns:
    - "plants judged in a loop collecting every uncaught label, then one assertion (the RED line lists every label)"
    - "a self-test input read from a pinned commit's blob, never the working tree"
key-files:
  created:
    - .planning/phases/84-records-recurrence-check-disposition-sitting/84-05-SUMMARY.md
  modified:
    - .planning/v7.2-RECORD-DEBT-CHECK.py.txt
    - .planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt
    - tests/test_planning_record_frontmatter.py
    - .planning/phases/84-records-recurrence-check-disposition-sitting/84-VALIDATION.md
key-decisions:
  - "G1-G10 applied as the plan names them; each is an agent pick (not a ruling)"
  - "R-VAL keeps D84-02's 'other than draft' rule plus a bare-word leg; no status allowlist (G3)"
requirements-completed: [CDREC-01, CDREC-02, CDDISP-01]
duration: 40min
completed: 2026-12-12
---

# Phase 84 Plan 05: Gap closure of CR-01..CR-07 Summary

**DEBT72's self-test now judges the frozen a80ff30636 draft (24/24), SIT84 refuses a section with no relay line and
every follow-up that does not settle a free-text answer (39/39), and the recurrence test judges normalised statuses,
key-less secondary review files and midnight in any spelling. Each new leg was RED at BASE by a FAIL line or an
assertion. 84-VALIDATION.md now records what the gates print at the gap-fix commits.**

## Commits

| Step | Commit | Message | Name-status |
|------|--------|---------|-------------|
| Task 1 (DEBT72) | `55082d8268` | fix(84-05): DEBT72 self-test reads the draft from a80ff30636 (CDREC-02; CR-01) | `M .planning/v7.2-RECORD-DEBT-CHECK.py.txt` |
| Task 1 (SIT84) | `517b88a519` | fix(84-05): SIT84 ties relay and follow-up sections to their ruling (CDDISP-01; CR-06, CR-07) | `M PH/84-SITTING-CHECK.py.txt` |
| Task 2 (RECUR) | `68f4c80464` | fix(84-05): recurrence rules normalise status, judge key-less secondaries and parsed midnight (CDREC-01; CR-02..CR-05) | `M tests/test_planning_record_frontmatter.py` |
| Task 3 (VALIDATION) | `07f9f31d6b` | docs(84-05): validation self-test rows corrected to the gap-fix commits (CR-01, D84-02) | `M PH/84-VALIDATION.md` |
| Task 3 (SUMMARY) | this commit | docs(84-05): summary | `A PH/84-05-SUMMARY.md` |

PH = `.planning/phases/84-records-recurrence-check-disposition-sitting`. Porcelain after every commit: 266 (PORC0 266).

## Ruling carried out

R84-E1, selection (verbatim): "Gap plan now (Recommended)". Option text (verbatim): "Stop before verification; next
/gsd-plan-phase 84 --gaps closes CR-01..07 (fixes additive, with in-memory plants) and corrects the VALIDATION claim,
then verify. Precedent: 82-04 closed CR82-CR-01/02 the same way. WR/IN findings go to Phase 85."

| Finding | Requirement | Decision | Closed by |
|---------|-------------|----------|-----------|
| CR-01 | CDREC-02 | D84-05 | DEBT72 `DRAFT_COMMIT` blob read; 84-VALIDATION.md rows corrected |
| CR-02 | CDREC-01 | D84-02 | `normalised_status` and `VALIDATION_STATUS_WORD` in `rule_val` |
| CR-03 | CDREC-01 | D84-02 | `normalised_status` in `View.passed_phases`; `coarse_verification` in the floor test |
| CR-04 | CDREC-01 | D84-03, D84-04 | key-less secondary file is an (a) problem outside `INST_NO_KEY_ALLOWED`; `unallowed_unjudged` floor guard |
| CR-05 | CDREC-01 | D84-04 clause (a) | `is_midnight` on the parsed instant |
| CR-06 | CDDISP-01 | D84-10 | SIT84 zero-relay section is `S.relay` |
| CR-07 | CDDISP-01 | D84-10 | SIT84 base first, suffix order, non-last answers quoted, unbanned and not an offered label |

## Agent picks

- G1, plants in existing tests only (no new test function; collects 10; shard and estimates files unchanged): agent pick (not a ruling).
- G2, misses-list RED (one assertion over the list of uncaught labels): agent pick (not a ruling).
- G3, no status allowlist for VALIDATION; normalise and refuse empty, `draft` or a non-bare word: agent pick (not a ruling).
- G4, known VERIFICATION statuses `("passed", "gaps_found", "human_needed")` in the coarse count: agent pick (not a ruling).
- G5, `INST_NO_KEY_ALLOWED` holds the one full path of 83-REVIEW-RULINGS.md: agent pick (not a ruling).
- G6, CR-06 as a zero-relay leg, so the existing `S.counts` case keeps its expectation: agent pick (not a ruling).
- G7, CR-07 reuses `S.section_id`, `S.not_offered` and `S.agent_marker`; `SUBIDS` unchanged: agent pick (not a ruling).
- G8, DEBT72 freeze case asserting 4 UNRULED states in the draft; count becomes 24: agent pick (not a ruling).
- G9, `requirements-completed: [CDREC-01, CDREC-02, CDDISP-01]`; no box ticked: agent pick (not a ruling).
- G10, module helpers `coarse_verification` and `unallowed_unjudged`, called at HEAD/84 and at PINNED/79: agent pick (not a ruling).

## Pre-registered figures (orchestrator / planner vs executor)

Reproduced at dispatch HEAD `a70645c621` (BASE; the four edited files equal those at 78d4606581) before any edit,
except the PINNED/HEAD rows, which were reproduced after the two Task 1 commits and before any test edit (those
commits touch only the two `.py.txt` checks, which the recurrence test does not read).

| Figure | Pre-registered | Executor |
|--------|----------------|----------|
| DEBT72 `--self-test` at BASE | `SELF-TEST 9/23`, exit 1 | `SELF-TEST 9/23`, exit 1 |
| SIT84 `--self-test` at BASE | `SELF-TEST 33/33`, exit 0 | `SELF-TEST 33/33`, exit 0 |
| RECUR at BASE | `10 passed`, exit 0 | `10 passed in 15.61s`, exit 0 |
| porcelain | 266 | 266 |
| `hayes_verify.__file__` | this repository's src | `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` |
| DEBT72 self-test over the `DRAFT_COMMIT` blob | 23/23 over the old case set | 24/24 with the G8 case added |
| `judge(HEAD, 84)` | 0 problems; sum 4, val 0, inst 1; unjudged `[]`; only 84-REVIEW.md `2026-12-12T17:36:46Z` primary | identical |
| `judge(PINNED, 79)` unjudged | `[83-REVIEW-RULINGS.md path]` | identical |
| PINNED midnight files | the five of `INST_TARGETS["a"]` | identical |
| PINNED statuses | VERIFICATION 79..83 `passed`; VALIDATION 79, 80 missing, 81, 82 `approved`, 83 `draft` | identical |
| PINNED 82 line counts | each exactly once | 1, 1, 1, 1 |
| BASE overlay plants | only plain `status: draft` caught; every other val, ver, gaps and midnight plant not caught | identical; the three gaps plants move 82-REVIEW-GAPS to unjudged |
| BASE bare-word plants | `status: \|` and `status: !!str draft` not caught | identical |
| `--collect-only` RECUR | `10 tests collected` | `10 tests collected` at BASE and after the fix |
| Rehearsal of proposed rules | 0 new problems at HEAD/84 and PINNED/79 | `HEAD/84: base 0 new 0 added 0 removed 0`; `PINNED/79: base 56 new 56 added 0 removed 0` |
| `coarse_verification` | HEAD/84 `(0, [])`; PINNED/79 `(5, [])`, judge val 5 | identical |
| `ver-unknown-complete` | `(4, [82-VERIFICATION path])` | identical |
| `coarse-quoted-passed` | coarse 5, BASE judged val 4, 5 after fix | coarse 5, base 4, new 5 |
| `unallowed_unjudged` disarm leg | unjudged `[82-REVIEW-GAPS, 83-REVIEW-RULINGS]`, not allowlisted `[82-REVIEW-GAPS]` | identical |
| Light set | `99 passed` | `99 passed in 137.76s` |

## RED (verbatim)

DEBT72, `C:/temp/v72-p84/84-05-debt-red.txt`, exit 1, Traceback count 0:

```
FAIL draft clean: got ['D.state'] want []
FAIL draft is the frozen a80ff30636 blob: 4 UNRULED states: got ['0'] want ['4']
FAIL form B: got ['RETIRED 4 OPEN 0 PROBLEMS 4'] want ['RETIRED 0 OPEN 4 PROBLEMS 0']
FAIL form C: got ['RETIRED 4 OPEN 0 PROBLEMS 2'] want ['RETIRED 2 OPEN 2 PROBLEMS 0']
FAIL D.figure: got ['D.figure', 'D.state'] want ['D.figure']
FAIL D.figure_missing: got ['D.figure_missing', 'D.state'] want ['D.figure_missing']
FAIL D.item: got ['D.item', 'D.state'] want ['D.item']
FAIL D.state: got [] want ['D.state']
FAIL D.selection_copy: got ['D.selection_copy', 'D.state'] want ['D.selection_copy']
FAIL D.selection_copy: quoted label: got ['D.selection_copy', 'D.state'] want ['D.selection_copy']
FAIL D.v71_diff: got ['D.state', 'D.v71_diff'] want ['D.v71_diff']
FAIL D.v71_diff: vacuous pathspec: got ['D.state', 'D.v71_diff'] want ['D.v71_diff']
FAIL D.frozen: got ['D.frozen', 'D.state'] want ['D.frozen']
FAIL D.archive: got ['D.archive', 'D.state'] want ['D.archive']
FAIL D.bytes: got ['D.bytes', 'D.state'] want ['D.bytes']
SELF-TEST 9/24
```

SIT84, `C:/temp/v72-p84/84-05-sit-red.txt`, exit 1, Traceback count 0:

```
FAIL S.relay: a relay line moved to another section: got [] want ['S.relay']
FAIL S.section_id: a follow-up overrides an offered label: got [] want ['S.section_id']
FAIL S.section_id: a follow-up with no base: got [] want ['S.section_id']
FAIL S.section_id: follow-up suffix out of order: got [] want ['S.section_id']
FAIL S.agent_marker: banned word in a base free-text answer: got [] want ['S.agent_marker']
FAIL S.not_offered: unquoted base free-text answer: got [] want ['S.not_offered']
SELF-TEST 33/39
```

RECUR, `C:/temp/v72-p84/84-05-recur-red.txt`, exit 1, `2 failed, 1 passed in 14.29s`, error-class grep 0,
AssertionError grep 4:

```
E       AssertionError: plants not caught: ['val-quoted-draft', 'val-commented-draft', 'val-capital-draft', 'ver-double-quoted-passed', 'ver-single-quoted-passed', 'ver-commented-passed', 'ver-capital-passed', 'val-block-scalar', 'val-tagged-draft', 'coarse-quoted-passed']
E           AssertionError: plants not caught: ['inst-no-key', 'inst-reviewed_at', 'inst-capital-Reviewed', 'inst-midnight-ms-Z', 'inst-midnight-minus-zero', 'inst-midnight-tenths-Z']
FAILED tests/test_planning_record_frontmatter.py::test_r_val_is_load_bearing
FAILED tests/test_planning_record_frontmatter.py::test_r_inst_is_load_bearing[a]
```

`test_the_recurrence_floor_is_pinned` passed at BASE, as expected (its new lines are guards, vacuous at BASE).

## GREEN

| Run | Exit | Line |
|-----|------|------|
| DEBT72 `--self-test` (`84-05-debt-green.txt`) | 0 | `SELF-TEST 24/24` |
| DEBT72 `--check-record REC72 --sitting PH/84-SITTING-RULINGS.md` | 0 | `RETIRED 4 OPEN 0`, `ITEMS 4`, `PROBLEMS 0` |
| SIT84 `--self-test` (`84-05-sit-green.txt`) | 0 | `SELF-TEST 39/39` |
| SIT84 `--check-packet PACKET` | 0 | `PROBLEMS 0` |
| SIT84 `--check-record PH/84-SITTING-RULINGS.md --packet PACKET` | 0 | `ITEMS 16`, `ROWS 15`, `ASKS 1`, `ACCEPT 16`, `DECLINE 0`, `ROUTE85 0`, `ROUTE86 0`, `SECTIONS 16`, `UNRULED 0`, `PROBLEMS 0` |
| SIT84 `--routes` | 0 | `ROUTES 0` |
| RECUR three node ids (`84-05-recur-green.txt`) | 0 | `3 passed in 15.34s` |
| RECUR whole file (`84-05-recur-file.txt`) | 0 | `10 passed in 15.93s` |
| RECUR `--collect-only` | 0 | `10 tests collected in 0.13s` |
| ruff check RECUR (this file only, no `--fix`) | - | `All checks passed!` |
| Light set (84-01 Task 3 command) | 0 | `99 passed in 137.76s (0:02:17)` |
| RECUR after the VALIDATION commit (`84-05-postval.txt`) | 0 | `10 passed in 15.76s` |

Removed lines against BASE: DEBT72 1 (the working-tree draft read), SIT84 0, RECUR exactly the three named lines
(the `passed_phases` comparison, the `rule_val` condition, the `rule_inst_a` placeholder condition); removed-assert
count 0. Forbidden-fragment greps 0 and 0. `SHARDS_DIFF=0`.

RECUR single-file runtime: `10 passed in 15.93s` at the fix commit and `15.76s` after the VALIDATION commit, beside
the 84-01 estimate of 12.47 s in `tests/suite_estimates.json` (not edited, G1).

## Rules added

- RULE 1: DEBT72 self-test reads its draft from the DRAFT_COMMIT blob, never the working tree -> CR-01
- RULE 2: R-VAL judges the normalised status (no comment, quotes or case) and refuses empty or draft -> CR-02
- RULE 3: R-VAL refuses a normalised VALIDATION status that is not a bare word -> CR-02
- RULE 4: passed_phases counts a VERIFICATION as passed on its normalised status -> CR-03
- RULE 5: coarse_verification counts passed VERIFICATIONs independently and refuses an unknown status -> CR-03
- RULE 6: R-INST (a) refuses a secondary REVIEW/VERIFICATION file with no verified:/reviewed: line -> CR-04
- RULE 7: the floor test refuses any unjudged inst file outside INST_NO_KEY_ALLOWED (unallowed_unjudged) -> CR-04
- RULE 8: R-INST (a) refuses a midnight instant judged on the parsed value in any zone or precision -> CR-05
- RULE 9: SIT84 refuses a sitting section with no relay line -> CR-06
- RULE 10: SIT84 refuses a P84 number whose first section is not the base section -> CR-07
- RULE 11: SIT84 refuses follow-up suffixes out of the order a, b, ... -> CR-07
- RULE 12: SIT84 refuses a non-last answer that is unquoted, carries a banned word or is an offered label -> CR-07

## Pin census

As pre-registered: no test or record pins the bytes, sha256 or blob id of any of the four edited files. No missed
pin surfaced: every gate above is green, including the light set's shard-partition, six-tools, manifest, sweep and
line-length tests. DEBT72's `D.frozen` leg diffs only the five v7.1 checkers.

## Observation for the orchestrator (G3; reported, not fixed)

The bare non-draft VALIDATION status words `planned`, `partial`, `active` and `not-applicable` (measured repo-wide at
BASE) still pass R-VAL, because D84-02 defines the rule as "status other than draft" and an allowlist would be a new
rule no ruling made (threat T-84-67, accept). No Phase 84 record is affected: 84-VALIDATION.md is `approved`.

## Hand-off note for the orchestrator's verification step

- 84-VERIFICATION.md and any 84-REVIEW*.md carry a full UTC instant from `date -u +%Y-%m-%dT%H:%M:%SZ`, written after
  every commit they cite, never midnight in any spelling (`.000Z`, `-00:00`, `.0Z` included).
- A secondary REVIEW/VERIFICATION file always carries its `reviewed:`/`verified:` key.
- The VERIFICATION status is one of passed, gaps_found, human_needed.
- The recurrence test runs after each such commit (D84-14).
- Disclosure (i): after the CR-03 fix, a VERIFICATION at HEAD spelled `status: "passed"` fails the existing
  substring-based `judged["val"] == coarse_passed` line of the floor test (fail-closed). Write it unquoted.
- Disclosure (ii), a CR-07 residual for Phase 85: a base answer that is a case or whitespace variant of an offered
  label counts as free text. This is outside CR-07's Fix text and is not fixed here.

WR-01..WR-07 and IN-01..IN-05 are untouched and go to Phase 85 under R84-E1.

## Deviations from Plan

1. **[Rule 1 - Bug] RED evidence truncated.** pytest's `-q` output truncated the first RED run's `E` lines to the
   first label (`Left contains 10 more items, first extra item: 'val-quoted-draft'`), so the label lists could not be
   checked as G2 intends. I added a failure message, `f"plants not caught: {missed}"`, to the two new `missed`
   assertions. These are new lines only. Then I re-ran RED. The second run gave the same `2 failed, 1 passed` and
   printed the full lists. The first run is kept at `C:/temp/v72-p84/84-05-recur-red-first.txt`.
2. **[Rule 3 - Blocking] ruff FURB167 on new code.** The first draft of `coarse_verification` passed `re.S`. It now
   uses an inline `(?s)` flag. The fix was made by hand with the Edit tool, never `--fix`. `ruff format --check`
   reports the file as unformatted, but that layout was there at BASE (`INSTANT`, `INST_TARGETS`). Format is not
   part of the lint contract, so the file was not reformatted.
3. **Collision-check timing.** The PINNED/HEAD collision rows were reproduced after the two Task 1 commits. Those
   commits touch only the `.py.txt` checks, and the recurrence test does not read them. The three orchestrator rows
   were reproduced at BASE before any edit.

No denied command and no forbidden command was attempted. No requirement box was ticked, and no tracking helper was
called. STATE.md, ROADMAP.md, REQUIREMENTS.md, the sitting record, the packet, REC72, 84-CONTEXT.md and every v7.1
record and checker are untouched. No VERIFICATION or REVIEW file was written.

## Self-Check: PASSED

The four modified files are at HEAD. Commits `55082d8268`, `517b88a519`, `68f4c80464` and `07f9f31d6b` are in
`git log`. The post-SUMMARY recurrence run, both self-tests and the V71 command are recorded after this commit in
`C:/temp/v72-p84/84-05-post.txt` and `84-05-v71.txt`. The test reads HEAD, so this file cannot quote them.
