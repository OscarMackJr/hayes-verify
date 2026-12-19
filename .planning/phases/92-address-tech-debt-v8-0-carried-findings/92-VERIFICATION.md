---
phase: 92-address-tech-debt-v8-0-carried-findings
verified: 2026-12-19T19:28:31Z
status: passed
score: 12/12 must-haves verified
overrides_applied: 0
accepted_residuals:
  - node: "tests/test_planning_record_frontmatter.py::test_new_summaries_carry_a_requirements_completed_list"
    ruling: "R92-E01 (92-RUN-RULINGS.md, c7aee2f5d1), developer selection \"Accept\""
    cause: "the word \"partial\" in 92-05-SUMMARY.md frontmatter lines 10 and 31"
carried:
  - "CR92-WR-01, CR92-WR-02, CR92-IN-01..05 (92-REVIEW.md, Critical 0), carried under R86-STOP-01 per D92-03"
---

# Phase 92: Address Tech Debt: v8.0 Carried Findings, Verification Report

**Phase Goal:** Each item the v8.0 milestone audit raised for a developer ruling (AUD80-1..6,
`.planning/v8.0-MILESTONE-AUDIT.md`) is fixed with a named test, carried, or accepted by a recorded developer
ruling, before the v8.0 close.
**Verified:** 2026-12-19T19:28:31Z
**Status:** passed
**Re-verification:** No. This is the initial verification. PLAN_BASE dfb6edff31, HEAD 63a0bcdd10, 25 commits.

Every check below was run by the verifier against the tree and git history. No SUMMARY claim is counted as
evidence.

## Goal Achievement

### Observable Truths

| # | Truth (source) | Status | Evidence |
|---|----------------|--------|----------|
| 1 | Every AUD80 id and every finding id named in AUD80-1 has one disposition row, checked by a named command (D92-10) | VERIFIED | The verifier ran `./.venv/Scripts/python.exe -I C:/temp/v80-p92/92-disposition-check.py .planning/v8.0-MILESTONE-AUDIT.md <PH>/92-DISPOSITION.md`. Output: `IDS 45 MISSING 0 [] EXTRA 0 [] COUNTS True`, exit 0. The script's sha256 is 539dd6b1…5692, which matches the CHECK_SHA in the table. |
| 2 | Every FIXED or PINNED row names a test that exists (D92-06, D92-10) | VERIFIED | All 28 distinct backticked `test_*` names in 92-DISPOSITION.md exist as exactly one `def` under `tests/`. The verifier counted each one with grep. |
| 3 | CR91-WR-01: `Cs` is refused, the tests were RED first, and Co/Cn were not added (D92-01) | VERIFIED | `demo6_console_records.py:253` reads `frozenset({"Cc", "Cf", "Cs"})`. The RED commit dfd8c7960b touches tests only and precedes the fix commit 50a276f2f6. The spot run of `test_an_approval_with_a_lone_surrogate_approver_is_a_problem` passed. |
| 4 | AUD80-2: the crash pin was updated, its check is load-bearing, and the governance order is correct (D92-02, R92-02, R92-S2) | VERIFIED | 1cb9a50ecf is the first Phase 92 commit (its parent is dfb6edff31). It changes only 92-RULINGS.md, which holds the `R92-02` heading. The next commit is 7b85162a2d, whose subject names R92-02 and which changes only the crash matrix. bbc385c523 adds the `POST_69_CHAIN` row `(CRASH, "7b85162a2d…", "R92-02")` and the `RULING_FILES` entry (`test_ems_v2_output_regen.py:195,208`). In the FROZEN92 shard output, both crash nodes and `test_the_entry_reach_allowlist_is_load_bearing` show PASSED. They also passed in the verifier's own spot run. |
| 5 | AUD80-3: one review round, with Criticals gated (D92-03) | VERIFIED | 92-REVIEW.md (9238a9b46b) records critical 0, warning 2, info 5. No gap plan was required. |
| 6 | CR91-WR-02 has a held-result test for a different run id (D92-04) | VERIFIED | `test_a_held_result_for_another_run_id_is_not_shown` and the load-bearing companion both exist (17a88a8011). |
| 7 | The D92-05 CHECK91 accepts are recorded and no CHECK91 byte changed | VERIFIED | R92-01 is in 92-RULINGS.md. `git diff --quiet dfb6edff31 HEAD -- 91-PREREG-CHECK.py.txt` exits 0. The table carries all 15 CR91C/CR91R ids. The "18" figure is disclosed as covering those 15 ids. |
| 8 | D92-06: 14 items fixed and 1 accepted, each per its sitting ruling (R92-S1..S4) | VERIFIED | `_ConsoleServer` is at `demo6_console_server.py:1005` and is used at :1032. The disposition rows map to R92-S1 (accept), R92-S3 (six exemptions, pinned by `test_the_forbidden_reach_exemptions_are_exactly_the_ruled_pairs`, which passed in the spot run) and R92-S4 (partial fix, disclosed). The comment-only items cite the `92-astequal.py` AST_EQUAL inspection. |
| 9 | D92-07 and D92-08: G2I-03 cites D89-02, and R7-IN-01..06 plus SECTION-E are accepted under R92-03 | VERIFIED | Both appear as disposition rows. R92-03 is quoted verbatim in 92-RULINGS.md. |
| 10 | D92-09: the RCKEY-02 list is pinned and `demo5_read_model.py` is unchanged | VERIFIED | `git diff --quiet dfb6edff31 HEAD -- src/hayes_verify/demo5_read_model.py` exits 0. The pin tests (7f542ecd10) passed in the spot run. |
| 11 | D92-11: AUD80-4 and AUD80-5 are noted for the v8.0 close, with no record edited | VERIFIED | The rows say NOTED with destination "v8.0 close note". `git diff --quiet dfb6edff31 HEAD -- .planning/phases/91-human-journey-checkpoint-end-suite` exits 0. The diff name list contains only Phase 92 records, demo6 src files and tests. |
| 12 | D92-12: only the touched shards were re-run at a frozen commit, with FINDINGS 0 and the crash node passing | VERIFIED | 92-RUN-RECORD.md shows shards 3, 4 and 6 at FROZEN92 305ad58be9 with `FINDINGS 0`. The scratch outputs in `C:/temp/v80-p92/run/pass-92` hold 8 FAILED lines. Each one is a FROZEN1 PRE row (R66-C01, R66-C09..C12), a RULED row (R91-E01/E02), or R92-E01. |

**Score:** 12/12 truths verified

### Commit and record ordering (D92-13)

- C92R 1cb9a50ecf is alone (1 file) and is the first commit after dfb6edff31.
- The R92-02 crash commit 7b85162a2d comes after it.
- The sitting record d310123be8 was committed alone, before planning.
- The run-time ruling c7aee2f5d1 was committed alone.

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Disposition completeness | the disposition command above | `IDS 45 MISSING 0 [] EXTRA 0 [] COUNTS True` | PASS |
| Crash pin, surrogate, RCKEY-02, server class and exemption nodes | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock …` (7 node ids), output in `C:/temp/v80-p92/92-verify-spot.txt` | `21 passed in 10.67s`, exit 0 | PASS |

### Probe Execution

The phase declares no `probe-*.sh`. The probe step is skipped.

### Requirements Coverage

The phase has no requirement ids, and REQUIREMENTS.md does not change. `git diff` shows that REQUIREMENTS.md is
untouched.

### Accepted residual (not a gap)

- `tests/test_planning_record_frontmatter.py::test_new_summaries_carry_a_requirements_completed_list` is red in
  shard 3.
- The cause is the word "partial" in two lines of the 92-05-SUMMARY.md frontmatter (lines 10 and 31).
- The developer ruled it "Accept" as R92-E01 (92-RUN-RULINGS.md, c7aee2f5d1).
- It is not one of the 45 ids. It was not fixed, and 92-05-SUMMARY.md was not edited.

### Carried (not gaps)

These are the D92-03 review findings, carried to the v8.0 close under R86-STOP-01. None is a Critical.

- CR92-WR-01: `server_close` can block without limit on an idle connection. This bears on R92-S4.
- CR92-WR-02: `post_69_tree` cannot admit a second ruled edit of the same path.
- CR92-IN-01..05: see 92-DISPOSITION.md.

### Disclosures carried forward

- The R90-P2 exemption set was widened (R92-S3).
- CR89-IN-06 is only a partial fix: the exit code after Ctrl-C stays 0.
- RCKEY-02 row 9 is pinned as measured.
- The `post_69_tree` design was an agent pick.
- The CHECK91 figure "18" covers 15 ids.
- The console src changed after the walked commit d3507359ea, with no re-walk. This is a v8.0 close note.
- src readers outside the touched shards were not re-run (T-92-65, accepted under D92-12).

### Anti-Patterns

No unreferenced TBD, FIXME or XXX marker was introduced in the Phase 92 src changes. This was checked within the
diff scope of the five demo6 src files.

### Human Verification Required

None. Every ruling this phase needed was performed by the developer and recorded: R92-01..03, R92-S1..S4 and
R92-E01.

### Gaps Summary

There are no gaps. All 45 ids are disposed, every named test exists, the ordering and no-change constraints hold,
and the governed touched-shard run classifies FINDINGS 0. The R92-E01 red is a ruled, accepted residual, and the
CR92 findings are carried by rule.

---

_Verified: 2026-12-19T19:28:31Z_
_Verifier: Claude (gsd-verifier)_
