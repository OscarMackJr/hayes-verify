---
phase: 47-governance-records-debt-closed-by-record
plan: 02
subsystem: governance-records
tags: [hgov-03, requirements-completed, validation-fix, debt-disposition]
requires: ["47-01"]
provides:
  - 27 v6.0 requirements-completed ids in the frontmatter of 12 SUMMARY files
  - 43-VALIDATION.md:65 names the current missing-source test (W3 / GC43-IN-08)
  - 47-METADATA-CHECK.py.txt (coverage and mapping check, --self-test)
affects: [51]
tech-stack:
  added: []
  patterns: [byte-level insert-only edits with reverse assertion, check run by path as .py.txt]
key-files:
  created:
    - .planning/phases/47-governance-records-debt-closed-by-record/47-METADATA-CHECK.py.txt
  modified:
    - 12 v6.0 SUMMARY files (one inserted frontmatter line each)
    - .planning/phases/43-terminal-records-the-run-entry/43-VALIDATION.md
    - .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
    - .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-ALL-CHECK.py.txt (R47-02)
decisions:
  - "R1/R2 mapping of the 27 ids to 12 SUMMARY files (agent reading, not a ruling)"
requirements: [HGOV-03]
requirements-completed: [HGOV-03]
metrics:
  completed: 2026-11-04
  tasks: 3
  files: 16
---

# Phase 47 Plan 02: SUMMARY metadata and the 43-VALIDATION.md test name (HGOV-03) Summary

The 27 v6.0 requirement ids that no `requirements-completed` key carried are now in the frontmatter
of the 12 SUMMARY files pinned by the plan, one inserted line per file and no other byte changed.
`43-VALIDATION.md:65` now names
`test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate`, and the GC43-IN-08 row
reads `FIXED IN 47 (D47-06)`. Coverage is 31/31, both record checks print `PROBLEMS 0`, and the five
governance test files read `137 passed`.

Agent-written. It rules on nothing.

## N0

`git status --porcelain | wc -l` printed **268** at start. It printed 268 after each of the three
commits, before the test launch and after the completion notice. It reads 269 with this uncommitted
SUMMARY.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 | 63ce485153 | docs(47-02): add the 27 missing requirements-completed ids to 12 v6.0 SUMMARY files (HGOV-03, D47-05) |
| R47-02 | de7e38d968 | docs(47-02): give the m5 self-test leg an OPEN baseline for GC43-IN-08 (R47-02) |
| 2 | 7e16f65ce2 | docs(47-02): name the renamed missing-source test in 43-VALIDATION.md (HGOV-03, D47-06) |
| 3 | (none) | outputs in scratchpad and in this SUMMARY |

(The ruling record itself, 2d994a6ee3, was committed by the orchestrator.)

## The mapping rule (agent reading, not a ruling)

The rule and the mapping it gives, including SHARD-01..04 -> 40-08, are the planner's reading of
D47-05: agent reading, not a ruling. The developer did not rule on it; it is stated so it can be
corrected.

- **R1.** Where the phase VERIFICATION's requirements table names source plans for the id (phases
  41, 42, 45, 46), the highest-numbered plan it names.
- **R2.** Where it names none (phases 40, 43, 44), the phase's last-executed plan: 43-14 and 44-24
  (the highest-numbered SUMMARY of each phase), and 40-08, which executed after 40-09 (its
  `requires:` names `"40-09"`).

| SUMMARY | ids inserted | rule |
|---|---|---|
| 40-08 | SHARD-01, SHARD-02, SHARD-03, SHARD-04 | R2 |
| 41-02 | LIFE-01 | R1 |
| 41-03 | SVC-01, SVC-03, SVC-05 | R1 |
| 41-04 | SVC-04 | R1 |
| 42-02 | LIFE-04 | R1 |
| 42-03 | LIFE-03, LIFE-05 | R1 |
| 42-04 | LIFE-02 | R1 |
| 43-14 | SVC-02, TERM-01, TERM-02, TERM-03, TERM-04 | R2 |
| 44-24 | IDEM-01..IDEM-06 | R2 |
| 45-07 | SHARD-05 | R1 |
| 46-07 | SGATE-01 | R1 |
| 46-08 | SGATE-02 | R1 |

`47-METADATA-CHECK.py.txt` re-derives R1 from each VERIFICATION row and R2 from the phase dirs; it
raised no rule problem at RED or after the edit.

## Task 1

RED baseline before any SUMMARY edit (saved as `exec4702-meta-red.txt`):

```
IDS v6.0=31 covered=4
MISSING IDEM-01 IDEM-02 IDEM-03 IDEM-04 IDEM-05 IDEM-06 LIFE-01 LIFE-02 LIFE-03 LIFE-04 LIFE-05 SGATE-01 SGATE-02 SHARD-01 SHARD-02 SHARD-03 SHARD-04 SHARD-05 SVC-01 SVC-02 SVC-03 SVC-04 SVC-05 TERM-01 TERM-02 TERM-03 TERM-04
PROBLEM <id> absent from <plan>   (27 lines, one per pinned id)
PROBLEM union of lists differs from the 31 ids
PROBLEMS 28
EXIT=1
```

`--self-test` before the edit: `SELF-TEST 2/2`, `EXIT=0`.

After the inserts:

```
IDS v6.0=31 covered=31
MISSING 
PROBLEMS 0
EXIT=0
m1 caught: SHARD-01 absent from 40-08
m2 caught: TERM-01 present in 43-13, pinned to 43-14
SELF-TEST 2/2
EXIT=0
```

The insert script asserted every pinned pre-state (0 CR, line 1 `---`, closing line, line count, no
existing key) and, per file, that removing the inserted line gives back the original bytes.
`git diff --numstat HEAD~1 HEAD` over the SUMMARY glob: 12 lines, all `1	0	`. The tracking diff
`git diff --quiet 829a95ebb3 HEAD -- ` (four tracking files) prints `EXIT=1` only because the
orchestrator's own tracking commits (dd00c055e1, 0f7b951abc) lie in the range; 63ce485153 names none
of them, and `.planning/milestones/v6.0-REQUIREMENTS.md` alone prints `EXIT=0`. Check file: `0 207
True`, longest line 96, no tab.

sha256 before -> after:

| file | before | after |
|---|---|---|
| 40-08 | cd2c418094f7c49a6626d3389ca29aef563c82199362be6b6f38c7974a1ac176 | aae9337fd6410aff639d3853e5c5310c101536a3b1a6223164055c718fbab20e |
| 41-02 | ffa817d7d0eb27eb8001c274dedfff91d38a8304fd97ca026b5f4248b69965e7 | 04bb91b04f9cbe7c10605c97f250615465803c984b162cb563ec7c8580a56d06 |
| 41-03 | 941a03cfd66c58450fa8450bf3078283dee05361ae9750719a40a809c732a3a7 | ca299fc949ae7205e5c8a88d76eeebeebf4a4e493a1d3095a72785d1cba325e5 |
| 41-04 | 3103be32c9ee99899aefcac44c0d6f3a907b519da80f7519e6648f8cd92e5fff | 7c59f83f6f2ca5f8ba0bd7ce99c214db3404126452b2300515dff7484e866d74 |
| 42-02 | fecd6d317f87153f332c0b106cf5de54962ba4fe818c6a3addb9360712d2f7ef | e6d14c563babd93529ef3909c6fe659d66f57196e4977c186e8edbab942563e4 |
| 42-03 | d59d8ea672ecc1be38826d71d7a43b2a6b2013c8e8d6de69c876ec04d5cca59f | f455551396fb31bd686694b728e5e93318c9f99e2dd7fa339a2adfa56752e21e |
| 42-04 | a2d20a33df60166cf282aa33aa3d7597b5af8d6ee81242b17fbafd6bba3ef5fc | c1aa58626c3edfe262a6ba024c5bf9929261909bfd61398dcb578b7a5791c036 |
| 43-14 | 5e817f6a052c390747305bc521b821cf81ff951d8c7d9960ada21a2c573bcc7d | 2dd85e67fa7911b36b2fe0c887929596eb5200df180bac37044114190b4ab338 |
| 44-24 | 4dfcd1f3e0c4ab39509ceed15857cf56729cbb90508d7d47681d0937de7fbe6e | 630c90ccac6afaf73145b30f16ac506b8a7ddeda72309436dcf097192f018add |
| 45-07 | abf7fc3117a49c0484b0b56d42e620bc7c02fd4b4a0dd292f02ddbf46d577551 | 1abefdab9a798ed2b9c7763f939168e24e8491a011fc852de8e96679a1f210ed |
| 46-07 | caa94cdc1b69f0114311cf7dacb12f511c7cecdd1db36513d5938bea80c000c1 | c4eeeaabdba758cc4bb6aeef50e30a63bf67c062428e4c54f117c8ff436e4468 |
| 46-08 | 9a21b37b423717bc69582b4269feff63f885d6482e0ad3c74a25abcd93a8f935 | a21af050f01c5e1aa2668559579bf71b163d63d13688cf38b07375f6bfeabe37 |

## Task 2

- `grep -n` printed `191:def test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate(`.
- `43-VALIDATION.md` sha256 a7c6d23a...1204 -> 891d47e6...16b0. Verify one-liner:
  `(109, 0, 0, 1, True)`, exit 0. numstat `1	1	`.
- `47-DEBT-DISPOSITION.md` line 260, 344 lines both before and after; sha256 975a04c6...1275 ->
  3934daef...464d. numstat `1	1	`. The row now reads
  ``| `GC43-IN-08` | W3 | FIXED IN 47 (D47-06) | 47 | `.planning/phases/43-terminal-records-the-run-entry/43-VALIDATION.md:65` |``.
- `git show --name-status --format= HEAD` (7e16f65ce2): exactly the two `M` lines.

## Task 3: phase checks (verbatim from `exec4702-phase-checks.txt`)

```
(1) git diff --quiet 829a95ebb3 HEAD -- src schemas tests pyproject.toml .gitignore
EXIT=0
(2) git diff --quiet 829a95ebb3 HEAD -- .planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md
EXIT=0
(2) git hash-object .planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md
6de48d7211c95dfedc017f5e04a99a8aa6ee85a7
EXIT=0
(3) surface
CHANGED 23
OUTSIDE []
EXIT=0
(4a) 47-DEBT-ALL-CHECK.py.txt
ENTRIES packet=67 record=67 missing=0 extra=0
IDS expanded=107 record=107 missing=0 extra=0 duplicates=0
OWNERS 47 closed: 4; 47 fixed: 1; 48: 2; 49: 26; 50: 36; 51 gate: 35; 51 gate (no clear owner): 3; total 107
PROBLEMS 0
EXIT=0
(4a') 47-DEBT-ALL-CHECK.py.txt --self-test
m1 caught: id missing: CR40-04
m2 caught: id extra: ZZ-00
m3 caught: D47-03: T-43-13 is not OPEN with Owner 51 gate
m4 caught: missing heading: ## Owner readings (agent reading, not a ruling)
m5 caught: D47-06: GC43-IN-08 is FIXED IN 47 but 43-VALIDATION.md is not in its post-state
SELF-TEST 5/5
EXIT=0
(4b) 47-METADATA-CHECK.py.txt
IDS v6.0=31 covered=31
MISSING 
PROBLEMS 0
EXIT=0
(4b') 47-METADATA-CHECK.py.txt --self-test
m1 caught: SHARD-01 absent from 40-08
m2 caught: TERM-01 present in 43-13, pinned to 43-14
SELF-TEST 2/2
EXIT=0
(6) sha256sum CLAUDE.md
0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2 *CLAUDE.md
 M CLAUDE.md
 M tests/demo3_run_request_draft.py
```

(4a) and (4a') are the re-run of `47-DEBT-ALL-CHECK.py.txt` and its `--self-test` after Task 2's row
edit. The record's own `## Check output` section stays as of the 47-01 Task 3 commit.

## Task 3: the governance run

One background process (`-p tests.aa4_suite_netblock`, no basetemp), output
`exec4702-gov-run.txt`. Venv python count `0` before the launch and `0` after the completion notice;
porcelain 268 at both points. Final summary line, verbatim:

**`137 passed in 372.66s (0:06:12)`**

Counts: passed 137, failed 0, errors 0, skipped 0. Per file (PASSED lines): partition 11,
completeness 4, signed_list 9, closing_packet 50, closing_gate 63. The plan's verify one-liner
printed the same line and exited 0.

## Deviations from Plan

- **Stop and resume (rule 14 / S11), developer ruling R47-02.** Before Task 2, a read-only rehearsal
  showed that after the planned GC43-IN-08 row flip, `47-DEBT-ALL-CHECK.py.txt --self-test` would
  read `SELF-TEST 4/5`: leg m5 built its baseline from the real record, which would then already
  read FIXED, so m5 could never be caught. The plan registered 5/5. The executor stopped with Task 1
  committed and nothing else changed. The developer ruled R47-02 "Permit the one-line fix
  (Recommended)" (recorded at 2d994a6ee3).
- **The m5 fix (de7e38d968), committed alone before Task 2.** m5's baseline is now
  `replace_row(record, "GC43-IN-08", OPEN, "47")`, so m5 tests the FIXED rule whatever the real
  row says. A literal one-line form exceeds 100 columns, so it is a minimal per-leg base, numstat
  `2	1`: one added line (`m5_base = replace_row(record, "GC43-IN-08", OPEN, "47")`) and the baseline
  line changed to `run(m5_base if name == "m5" else record, ...)`. Legs m1-m4 are unchanged. The
  script asserted that reversing the change gives back the original bytes. sha256 d57107db...f1e3 ->
  4c0d7b43...9c55. 304 -> 305 lines, `0 305 True`, longest line 99, no tab.
  Evidence: (1) before the fix, `--self-test` over the current record printed `SELF-TEST 5/5`;
  (2) after the fix and before Task 2, `SELF-TEST 5/5` and the normal run `PROBLEMS 0`; (3) after
  Task 2's row flip, `SELF-TEST 5/5` and `PROBLEMS 0` (the outputs quoted in (4a)/(4a') above). The
  in-memory rehearsal over the post-state gave 4/5 with the old baseline and 5/5 with the new one.
- Scratch outputs carry the dispatch's `exec4702-` prefix (`exec4702-meta-red.txt`,
  `exec4702-meta-shas.txt`, `exec4702-phase-checks.txt`, `exec4702-gov-run.txt`) instead of the
  plan's unprefixed names.
- No command was denied. No other figure differed from the pre-registration.

## Known Stubs

None.

## Self-Check: PASSED

- `47-METADATA-CHECK.py.txt` exists at HEAD. The commits 63ce485153, de7e38d968 and 7e16f65ce2 are
  in history.
- `sha256sum CLAUDE.md` prints `0555b210...3ee2`. CLAUDE.md and tests/demo3_run_request_draft.py are
  ` M` and were never staged.
