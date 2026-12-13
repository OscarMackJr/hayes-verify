---
phase: 86-end-suite-disposition-closure
plan: 04
subsystem: planning-records
tags: [CDEND-01, D86-05, D86-06, CHECK86, CR83-CR-04, CR83-WR-04, pass-2, ledger, red-first]
requires: [86-03]
provides:
  - ".planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt (CHECK86) part 2: record judged at its add commit, ledger binding, pass-2 registration form and --freeze --pass 2, CR83-CR-04 and CR83-WR-04 rules"
affects: [86-05]
tech-stack:
  added: []
  patterns:
    - "Record side reached only through the GITF seam (show, diff_quiet, log_adds, rev_list, name_status, read)"
    - "RED in memory: self-test cases reached through globals().get and the harness against the 7a31b0fd21 blob"
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-04-SUMMARY.md
  modified:
    - .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt
key-decisions:
  - "--check-record reads the record at its single add commit (or --at); no add commit or no blob is REFUSED, exit 2 (planner pick, not a ruling)"
  - "Ledger JSON entries id, section A-D, kind TEST or CHECK, evidence; TEST evidence plus store_legs equals expected_pass (planner pick, not a ruling)"
  - "Pass-2 record V72_P86_PREREGISTRATION_PASS2 with pass, frozen1, pass1_record, allowed_paths; freeze commit limited to PASS2_ALLOWED (planner pick, not a ruling)"
  - "effective_problems reg_state=None skips the registration-state rule for pure callers; check_effective always supplies it (executor pick, not a ruling)"
  - "A 25th case fires P86.record; the 86-03 clean re-run registration input was completed, its want unchanged (orchestrator picks, not rulings)"
requirements-completed: []
requirements-contributed: [CDEND-01]
duration: 120min
completed: 2026-12-13
---

# Phase 86 Plan 04: CHECK83 successor part 2 (record side, pass 2, CR-04, WR-04) Summary

CHECK86 now judges a pass-1 or pass-2 record by its committed bytes at the commit that added it, binds
`expected_pass` to the fixed ledger, carries the pass-2 registration form and `--freeze <FROZEN_R> --pass 2`, and
reports every CR83-CR-04 and CR83-WR-04 plant that the 7a31b0fd21 check passed. All 58 cases from 86-03 still pass.

## Commits and hashes

- C86-P2 `5efaa0aeaea3db0d943e171abb07fb78fa20b7b4`: CHECK86 alone
  (`M .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt`).
- CHECK86 sha256 at C86-P2: `29cb87e36e928177b75ad3ceca76f63b1d2476fc6878d1ebc3035412c9d4c31e`.
- FROZEN=0: CHECK83 and ENDCHK are unchanged against 7a31b0fd21. Porcelain after the commit: 266, which equals N0.

## RED (in memory, before any rule code)

- Harness `86-04-red.py` against the 7a31b0fd21 blob: `RED-SIDE 8/8`, `GREEN-SIDE 1/9`, `SELFTEST GIT_CALLS 0`,
  `HARNESS NOT-GREEN`, EXIT=1 (Part A).
- Self-test RED (`86-04-selftest-red.txt`, Part A): EXIT=1, `SELF-TEST 54/82`, 28 `^FAIL` lines, 0
  `ImportError|SyntaxError|NameError|Traceback`, `OLD 58 RED_MISSING []`.
- Self-test RED2 (`86-04-selftest-red2.txt`, Part B, after the 25th case was added): EXIT=1, `SELF-TEST 54/83`, 29
  `^FAIL` lines, 0 import, syntax or name errors and 0 tracebacks. The new case fails at got/want level:
  `got ['absent record_problems'] want ['P86.record']`.
- RED FAIL names (25 cases plus 4 sub-ids that no case fires):
  rerun: empty ruling_ids; rerun: empty fix_commits; rerun: self-declared frozen1; rerun: fix ruling node outside the
  re-run shards; effective: duplicate COUNTED; effective: path in name; effective: uncommitted registration;
  effective: registration fails --check-rerun; record: clean synthetic pass-1 record at its add commit; record:
  expected red without a registered reason; record: source pin judged at the add commit; ledger: a FIXED test
  missing from expected_pass; ledger: an expected_pass node no ledger entry names; ledger: a store leg missing from
  expected_pass; pass-2: clean synthetic pass-2 record; pass-2: freeze commit touches a path outside the allowed four;
  pass-2: src or scripts changed between the last fix and FROZEN_R; pass-2: manifest pin judged at FROZEN_R; pass-2:
  pass-2 expected red without a reason; pass-2: node in two shards of the FROZEN_R manifest; pass-2: self-declared
  frozen1; freeze --pass 2: FREEZE_OK on the allowed four; freeze --pass 2: refused with a fifth path; classify: the
  committed pass-2 record is accepted as prereg; record: record bytes absent at its add commit; no case fires
  P86.reason_missing, P86.ledger, P86.pass2_paths and P86.record.

## GREEN

- `--self-test`: EXIT=0, last line `SELF-TEST 83/83`, 0 `^FAIL`, `OLD 58 RED_MISSING [] GREEN_MISSING []`.
- Harness 86-04: EXIT=0, every PLANT NEW equals WANT, `RED-SIDE 8/8`, `GREEN-SIDE 9/9`, `SELFTEST GIT_CALLS 0`,
  `HARNESS GREEN`.
- Harness 86-03 re-run: EXIT=0, `RED-SIDE 10/10`, `GREEN-SIDE 11/11`, `HARNESS GREEN`.
- `LONG 0 TAB 0 CR 0`, non-ASCII 0, `P83 0`, `PROBLEM_NOSUB 0`; ruff on CHECK86 alone exits 0.
- At C86-P2 the self-test and both harnesses were re-run to `86-04-k-*.txt`. Each exit is `EXIT=0` and each output is
  byte-equal to Task 2's output (`cmp`).
- No-record run `--check-record PH/86-PREREG.json`: exit 2,
  `REFUSED .planning/phases/86-end-suite-disposition-closure/86-PREREG.json is added by 0 commits, needs exactly 1`.
  No `PROBLEMS 0` line was printed.
- Credential sweep: `EXIT=0`, `1 passed`.

## Design decisions (each a planner pick, not a ruling)

- `--check-record <record> [--at <commit>]` reads the record at AT. AT is `--at` or the single `log_adds` commit.
  If there is no single add commit, or no blob at AT, the check prints `REFUSED` and exits 2. Problem lines take the
  form `PROBLEM <P86.sub> <text>`; shape problems are reported as `P86.record`. The v7.1-only derivations (CL-section
  names and SIT83 `fix_items`) are no longer called. `expected_red` with scope pass-1 is still derived from RR's 10
  REBASELINED/FAILED rows plus R71-E1, read at AT (`derive_red`).
- `P86.reason_missing`: an `expected_red` entry without a well-formed 86-03 reason.
- `P86.ledger`: each difference between the ledger's TEST evidence plus `store_legs` and the nodes of
  `expected_pass`, a malformed entry, an unreadable ledger, or `store_legs` that are not the three RENDER legs.
- The pass-2 record and the pass-2 freeze (`P86.pass2_paths`, `P86.pin`, `P86.duplicate`) are described under
  Interfaces below.
- `--classify` accepts either committed record, `86-PREREG.json` or `86-PREREG-PASS2.json`, under the 86-03
  binding. The add commit is taken from the prereg actually given.
- CR83-CR-04 (`rerun_problems`): `ruling_ids` and `fix_commits` must be non-empty, and `frozen1` must equal
  `facts["record_add"]` (each is `P86.rerun_mismatch`). Each Fix ruling's node must be in a touched test file or in
  a re-run shard (`facts["node_shard"]`); otherwise `P86.rerun_scope_unruled`. `check_rerun` supplies both facts.
- CR83-WR-04 (`effective_problems(..., reg_state=None)`): the following are each `P86.effective_mismatch`:
  - two COUNTED lines for one (pass, shard);
  - a name containing `/`, `\` or `..`, which is never looked up or opened;
  - for k >= 2, a registration that is not committed or fails its check.

  `check_effective` reads `PH86/86-RERUN-PASS<k>.json`, or `86-PREREG-PASS2.json` for an all-six pass 2 (D86-05).
  The pass-2 record is checked by `check_record`, the others by `check_rerun`. The highest pass per shard is the
  effective one (D86-06).

## Round-2 interfaces

- Record paths: `PH86/86-PREREG.json` (pass 1), `PH86/86-PREREG-PASS2.json` (pass 2),
  `PH86/86-ASSIGNMENT-WEIGHTS-PASS2.json`. `PASS2_ALLOWED` = `tests/suite_shards.json`, `tests/suite_estimates.json`,
  the weights file and the pass-2 record, in that order.
- Pass-1 key set `REC_KEYS` (24 keys): the `synthetic_rec` keys plus `fixed_ledger_path` and `store_legs`. The
  pass-2 record adds `REC_KEYS_P2`: `allowed_paths`, `frozen1`, `pass`, `pass1_record`. Each pass-2 `expected_red`
  entry has a `reason` and a `scope` of `pass-1` or `pass-2`. Pins are judged as "the blob at AT hashes to the
  record's pin". Pass 1 must pin CLASS72 and the manifest; pass 2 must also pin `tests/suite_estimates.json`.
- Pass-2 checks:
  - `frozen1` equals `log_adds(PH86/86-PREREG.json)`;
  - FROZEN_R's name-status paths are a subset of `PASS2_ALLOWED` and include the pass-2 record;
  - `diff_quiet(lastfix, FROZEN_R, ["src", "scripts"])` holds.

  Each failure is `P86.pass2_paths`. Pins are read at FROZEN_R (`P86.pin`), and a file in two shards of the
  FROZEN_R manifest is `P86.duplicate`.
- Ledger format: `{"entries": [{"id", "section" (A|B|C|D), "kind" (TEST|CHECK), "evidence"}]}`.
- `--freeze <FROZEN_R> --pass 2` prints, in order:
  - `DIFF_EXIT <0|1>`;
  - `CPR <sha>` (or `UNRESOLVED <n>`);
  - `ANC <n>`;
  - `NAMESTATUS`, followed by the name-status lines;
  - `BLOB_EQUAL <bool>` (the working tree against FROZEN_R, through the seam key `read`);
  - any `PROBLEM` lines from `record_problems`;
  - `FREEZE_OK`, printed only when everything holds (exit 0, otherwise 1).
- Seam: `GITF` gains `name_status(rev)` and `read(rel)`. `diff_quiet` also accepts `(rev, rev2, rels)`.

## CDEND-01 coverage

Across 86-03 and 86-04, each CDEND-01 finding has at least one named plant:

| Finding | Plants |
| --- | --- |
| CR83-CR-03 | P01..P04 (86-03) |
| CR83-CR-04 | P01..P04 (this plan) |
| CR83-WR-01 | P05, P06, G01 |
| CR83-WR-03 | P09 |
| CR83-WR-04 | P05..P08 (this plan) |
| CR83-IN-05 | P07, P08, G02 |
| Pass-2 form | the `pass-2:` and `freeze --pass 2:` cases |

CDEND-01 is completed by hand after verification; CDEND-02 is round 2.

## Deviations from Plan

1. **[Orchestrator pick, not a ruling] The context budget was measured against a baseline.** The context-monitor hook
   reports about 65-69% at the start of every executor. The plan's "about 60%" stop rule was therefore applied
   against that baseline: Part B was to stop before C86-P2 only at 85% or more with CHECK86 unfinished. That never
   happened. Part B started at about 70%.
2. **[Orchestrator pick, not a ruling] A 25th case fires `P86.record` (Part A hazard H1).** `P86.record` is in
   SUBIDS, but none of the § Plants cases wanted it. One in-memory case was appended to the "plan 86-04 cases" block:
   "record: record bytes absent at its add commit". It was shown RED first (`86-04-selftest-red2.txt`). The
   self-test count is therefore 83, not the plan's 82.
3. **[Orchestrator pick, not a ruling] The 86-03 case "rerun: clean registration" was given a complete input (Part
   A hazard H2).** Its want `[]` is unchanged. Its synthetic input now has:
   - `frozen1` and `fix_commits` in `rg`;
   - `record_add` and `node_shard` in `fx`;
   - in `fixrul` (the dict the re-run cases use), the Fix ruling R83-E08 carries the node `tests/a.py::test_fixed`.

   The parsed rulings `good` are unchanged, so "rulings: well-formed parse" still expects `R83-E08=Fix:None`. No new
   rule was relaxed. This follows the 86-03 precedent, where deviation 1 added a source to `synthetic_rec`.
4. **[Executor pick] `reg_state=None` skips the registration-state rule.** This applies only to pure callers, so
   the 86-03 effective cases keep their wants. `check_effective` always passes `reg_state`.

## Deferred

- `parse_run_rulings` still matches only `## R83-E\d\d` headings (Part A hazard H3). The 86-04 cases build their
  ruling dicts directly. Real `86-RUN-RULINGS.md` sections named `R86-E..` would not be parsed. This is left for
  round 2 or verification to decide.
- `rederive` and `fix_items` (v7.1-only) remain in the file but are no longer called by `check_record`.

## Self-Check: PASSED

C86-P2 `5efaa0aeae` is present in `git log`, and CHECK86 at HEAD hashes to `29cb87e3...c31e`. Every `$SP/86-04-*`
output named above exists.
