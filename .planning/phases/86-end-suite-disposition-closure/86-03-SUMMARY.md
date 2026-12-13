---
phase: 86-end-suite-disposition-closure
plan: 03
subsystem: planning-records
tags: [CDEND-01, D86-11, CHECK86, CR83-CR-03, CR83-WR-01, CR83-WR-03, CR83-IN-05, red-first]
requires: []
provides:
  - ".planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt (CHECK86) part 1: --classify bound to the committed record, file-qualified sections, registered reasons, pins at FROZEN, synthetic self-test"
affects: [86-04]
tech-stack:
  added: []
  patterns:
    - "CHECK83 7a31b0fd21 blob copied by bytes, then refactored, RED, GREEN; git reached only through the GITF seam"
    - "Harness executes the 7a31b0fd21 blob (sha256 asserted) and the working-tree CHECK86 as in-memory modules"
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt
    - .planning/phases/86-end-suite-disposition-closure/86-03-SUMMARY.md
  modified: []
key-decisions:
  - "Sub-ids P83. become P86.; new P86.reason_changed; RECORD_KIND V72_P86_PREREGISTRATION; RECORD_FILES are the 86 record and CHECK86 (planner pick, not a ruling)"
  - "GITF seam keys show, diff_quiet, log_adds, rev_list; show returns bytes (planner pick, not a ruling)"
  - "Reason grammar: exc_class (text before the first colon) and eline_sha256 of the first E line, both strict (planner pick, not a ruling)"
  - "A node named by two run rulings is ruled by neither, and is P86.ruling_malformed (executor pick, not a ruling)"
  - "The self-test counts a sub-id as fired only by a passing case (executor pick, not a ruling)"
requirements-completed: []
requirements-contributed: [CDEND-01]
duration: 75min
completed: 2026-12-13
---

# Phase 86 Plan 03: CHECK83 successor part 1 (classify side) Summary

This plan builds CHECK86 (`86-PREREG-CHECK.py.txt`) from the bytes of 7a31b0fd21:83-PREREG-CHECK.py.txt and fixes four
classify-side findings, each shown RED first by running the 7a31b0fd21 CHECK83 bytes:

- CR83-CR-03: the prereg and run rulings must be the committed files, and a node ruled twice is reported.
- CR83-WR-01: the section header regex, and sections matched by file.
- CR83-WR-03: `--baseline` is required.
- CR83-IN-05: a registered red must fail for its registered reason.

Source pins are now judged at the frozen commit. The self-test uses an in-memory synthetic record and makes no git call.
CHECK83 is unchanged. Nothing is ruled.

## Commits

| Commit | What | Files |
|---|---|---|
| f8f946b872 (C86-P1) | CHECK86, alone | `A .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt` |
| (this commit) | SUMMARY, alone | `A .planning/phases/86-end-suite-disposition-closure/86-03-SUMMARY.md` |

CHECK86 sha256 at C86-P1: `b7a28e3ab78650da5b5fdc8a5022c3be196371896555a024bcacfdb578cf81bb`.
CHECK83 is still `298380e2b5cce72616b08e5aed208ad0e7e069f6a37ebfb63ba515ccbf78fa59`. The FROZEN gate (`git diff --quiet
7a31b0fd21 HEAD -- <CHECK83> <ENDCHK>`) exited 0 in every task.

## Step 0 (`$SP/86-03-start.txt`)

- PLAN_BASE e2c8ff0325, N0 266. PLAN sha256 `982be62a...9bb`, as dispatched.
- The CHECK83, ENDCHK and CLASS72 hashes equal the plan's section Fixed values.
- 83-PREREG.json `e3f6cb97...485f`.
- 86-SITTING-RULINGS.md `b8aec474bfd76447ec6ba982c1419a6b0b4121587aef793a43b2a850c9fd2346`, recorded as the plan requires.
- The Python process count was 0.

## Ground truth by code (`$SP/86-03-prereg.txt`): every figure equals section Pre-registered ground truth

```
CHECK83_SELFTEST EXIT 0 OK 46 LAST SELF-TEST 46/46
HDR OLD 83 REVIEW 71 NEW 83 SEP 0 OLD_NOT_NEW 0
ELINE R66-C01 CLASS AssertionError P1 bbd27f2bf2ee P2 bbd27f2bf2ee SAME
ELINE R66-C02 CLASS AssertionError P1 d301f692e2fa P2 d301f692e2fa SAME
ELINE R66-C03 CLASS AssertionError P1 d301f692e2fa P2 d301f692e2fa SAME
ELINE R66-C04 CLASS AssertionError P1 919854ccdbda P2 919854ccdbda SAME
ELINE R66-C05 CLASS AssertionError P1 d77958b89fff P2 d77958b89fff SAME
ELINE R66-C06 CLASS AssertionError P1 d77958b89fff P2 d77958b89fff SAME
ELINE R66-C09 CLASS AssertionError P1 46d7811646fe P2 46d7811646fe SAME
ELINE R66-C10 CLASS assert False is True P1 73b5e9020dc6 P2 73b5e9020dc6 SAME
ELINE R66-C11 CLASS assert None is not None P1 003b9205e853 P2 003b9205e853 SAME
ELINE R66-C12 CLASS assert b'{\n  "schem...  }\n  ]\n}\n' == b'{\n  "schem...  }\n  ]\n}\n' P1 aa062e704c88 P2 aa062e704c88 SAME
ELINE R71-E1 CLASS AssertionError P1 02853b4b8b15 P2 02853b4b8b15 SAME
```

There are 11 `ELINE` lines, all `SAME`. R66-C02 and C03 share one line, and so do R66-C05 and C06. Three reds (C10, C11,
C12) have a bare `assert` E line with no colon, so under the grammar their `exc_class` is the whole text. Real headers
include `__ name __` (R66-C01) and `_ name _` (R66-C04, C11). Location lines use backslashes (`tests\x.py:N: Exc`), so
CHECK86 normalises them before comparing.

Measurement note: the first run of the measuring script looked for every node in pass-2 under its pass-1 shard name, and
10 nodes came back MISSING. Pass-2 was re-sharded (`pass-2/assign.txt`), so the script now searches all six shards of
each pass, and requires exactly one hit. The fix was to the scratch script only; no plan figure changed.

## RED

**Harness against the 7a31b0fd21 bytes** (`$SP/86-03-red.txt`, EXIT=1). At this point NEW was the byte copy.

- P00: `OLD - NEW -`.
- P01..P10: each OLD token is `-` (none contains its WANT), and NEW equals OLD.
- `RED-SIDE 10/10`, `GREEN-SIDE 1/11`, `GUARD 2/2`, `SELFTEST GIT_CALLS 0`, `HARNESS NOT-GREEN`.
- `ERROR|Traceback` count 0.

**Self-test RED** (`$SP/86-03-selftest-red.txt`, `SELF-TEST 47/58`). There are 11 `^FAIL` lines and no
`ImportError|SyntaxError|NameError|Traceback`. Every failure is at the got/want level:

- `classify: rulings from an unpinned path`, `classify: uncommitted rulings` and `classify: prereg is not the committed
  record`: got `absent binding_refusal`.
- `classify: node ruled twice`, `section: chained TimeoutExpired then AssertionError is not PRE_TIMEOUT`, `section:
  two-underscore header is found`, `classify: registered red failing for a new reason` and `classify: registered red
  failing with a new exception class`: got `[]`.
- `classify: no baseline is a usage error`: got `accepted`, plus `full argv refused`. That second token is expected:
  `--baseline` was not yet in the allowed set, so the full argv was also refused.
- `source pins are judged at the frozen commit`: got `absent frozen_pins`.
- `FAIL no case fires P86.reason_changed`.

Both guard cases (`section: same function name in two files`, `classify: real-value reasons match`) printed `ok`.

## GREEN

- Self-test (`$SP/86-03-selftest.txt`): exit 0, `SELF-TEST 58/58`, `^FAIL` count 0, `OLD 46 MISSING []`.
- Harness (`$SP/86-03-green.txt`): EXIT=0. P01..P10 have OLD `-` and NEW equal to WANT; P00 `-`. Totals are `RED-SIDE
  10/10`, `GREEN-SIDE 11/11`, `GUARD 2/2`, `SELFTEST GIT_CALLS 0`, `HARNESS GREEN`.
- File checks: `LONG 0 TAB 0 CR 0`, `P83 0`, `OLDHEAD 0`, `DISKREC 0`, non-ASCII lines 0.
- Re-run at C86-P1 (Task 3): the self-test and harness outputs are byte-identical to Task 2's (`cmp`), and both exits are 0.
- `--classify` with no other arguments: exit 2, and the last line is CHECK86's `usage:` line.
- Credential sweep: `EXIT=0`, `1 passed in 70.18s`.
- Porcelain: 267 (N0 + 1) before C86-P1, and 266 after it.

**Replaced cases: none.** All 46 CHECK83 case names print `ok` with their original wants.

## Design decisions (planner picks, not rulings)

- Sub-ids: every `P83.` becomes `P86.`, and there is a new `P86.reason_changed`. `RECORD_KIND = "V72_P86_PREREGISTRATION"`,
  `RUN_RULINGS = PH86 + "/86-RUN-RULINGS.md"`, `RECORD_FILES = (PH86/86-PREREG.json, PH86/86-PREREG-CHECK.py.txt)`.
  (planner pick, not a ruling)
- GITF seam, as listed under section Interfaces below. (planner pick, not a ruling)
- Reason grammar (CR83-IN-05). (planner pick, not a ruling)
- Section matching (CR83-WR-01): `HEADER_RE = ^_+ (?=.*[^_ ]).* _+$`. A section belongs to a node when two things hold:
  its header text equals `Class.test` or the function name, and its first `<path>:<line>: ` line (backslashes
  normalised) names the node's file. A section ends at the next HEADER_RE or banner line. (planner pick, not a ruling)
- CLI: `--classify --prereg --pass-dir --baseline --run-rulings`, all four required (exit 2 and USAGE otherwise).
  `run_classify` refuses with a `REFUSED ...` line and exit 2 in four cases:
  - the prereg's repo-relative path is not `RECORD_FILES[0]`;
  - its bytes are not `gitf["show"]("HEAD", RECORD_FILES[0])`;
  - the rulings path is not `rec["run_rulings_path"]`;
  - `gitf["diff_quiet"]("HEAD", [rulings])` is False.

  It also refuses when `log_adds(RECORD_FILES[0])` does not return exactly one commit. The baseline is read through
  `final79`. (planner pick, not a ruling)
- Pins: `frozen_pins(rec, gitf, FROZEN)` hashes each source's bytes from `gitf["show"](FROZEN, path)`, where FROZEN is
  the single add commit of the record. CLASS72 is still checked against `CLASS72_SHA256`. This is a design property, and
  it is not a fix of R84-16, which was accepted. (planner pick, not a ruling)

Executor picks (not rulings):

- A node named by two run rulings gets one `P86.ruling_malformed` finding, and neither ruling applies to it, so no
  ruling silently wins.
- A registered red with no registered reason, no locatable section or no E line is `P86.reason_changed`. That includes
  an ERROR red whose section is headed `ERROR at setup of ...`. This is strict (A6: on the v7.2 run it surfaces as a
  finding, which is the intended STOP).
- The self-test's "no case fires" check now counts a sub-id only when a passing case wants it, so a failing case that
  merely names a sub-id is no evidence that the rule fires. All 46 old cases pass, so no old outcome changes. The plan's
  expected RED count of 11 (`FAIL no case fires P86.reason_changed`) presupposes this rule.

## Interfaces 86-04 builds on

- **GITF**: a dict with these keys:
  - `show(rev, rel) -> bytes | None`: `git show rev:rel`, returning bytes.
  - `diff_quiet(rev, rels) -> bool`: `git diff --quiet rev`, `git diff --cached --quiet rev` and `ls-files --others`
    are all empty for those paths.
  - `log_adds(rel) -> list[str]`.
  - `rev_list(rev) -> list[str]`.

  Functions take `gitf=GITF`. The self-test uses `syn_gitf(head, quiet=True, frozen=None)` with `SYN_FROZEN = "f" * 40`.
- **`synthetic_rec()` keys**: base79, ceiling_seconds, expected_absent, expected_gone79, expected_pass, expected_red
  (each entry has id, node, reason, shard, source), expected_red_timeout_only, known_skips, lastfix, manifest_at_freeze,
  phase, plan_base, predictions, record_kind, reference_79, rerun_rule, run_order, run_rulings_path, schema_version,
  sources, store_paths, watch. Its reds are R66-C02 and R66-C04, using their measured E lines and real node ids, and
  `SYN_ELINES` and `SYN_NODES` add R66-C01 and C03.
- **Reason grammar**: `"reason": {"exc_class": <text before the first ':' of the E line, else the whole text>,
  "eline_sha256": <sha256 of the E line's UTF-8>}`. The E line is the first section line that starts with `E `, with `E`
  and the following whitespace removed and trailing whitespace stripped. The helpers are `reason_of(eline)`,
  `first_eline(sec)`, `section_of(text, node)` and `reason_problem(e, text)`. Round 2's pre-registration measures and
  commits the 11 reasons again. The full measured lines are in the scratch file `$SP/86-03-elines.txt`, which is not
  committed.
- **Left for 86-04 (record side, unchanged here apart from constants)**:
  - `check_record` still re-derives the v7.1 lists against `SOURCE_PINS`. Its kind, phase and rulings-path checks now
    use the 86 constants.
  - `parse_run_rulings` still matches `## R83-E\d\d` headings, so a v7.2 rulings file with other ids would be read as
    holding no rulings. That fails closed: each red would surface as a finding.
  - `check_effective` still reads `PH83/83-RERUN-PASS<k>.json`.
  - `run_freeze` and `check_effective` read the working-tree record through the new `disk_record()` helper.
  - CR83-CR-04, CR83-WR-04, the pass-2 registration form and the FIXED-evidence ledger are 86-04's.

CDEND-01 is completed only after 86-04 and verification; CDEND-02 is round 2.

## Deviations from Plan

1. **[Rule 3 - Blocking] The synthetic record also lists `tests/suite_shards.json`.**
   - The kept case `pin: source` perturbs that path's pin. With only CLASS72 in `sources`, the refactor checkpoint printed
     `FAIL pin: source` (45/46).
   - Adding the source with its CHECK83 `SOURCE_PINS` value restored 46/46. Neither the case's code nor its want changed.
2. **[Rule 3 - Blocking] `disk_record()` helper.**
   - The Task 2 check `DISKREC` counted 2. Both hits were working-tree record reads in `run_freeze` and
     `check_effective`, not in the self-test.
   - Both now go through `disk_record()`, with no change in behaviour, and DISKREC is 0.
   - The self-test never reads the record. The harness proves this independently with `SELFTEST GIT_CALLS 0`, and the
     self-test builds `synthetic_rec()` in memory. How those two modes bind the record is 86-04's.
3. **Harness adapter.**
   - For NEW, the harness points the module's `ROOT` at a scratch fake root (`$SP/86-03-root`). That root holds the
     synthetic record at `PH/86-PREREG.json`, the rulings file and a byte copy of CLASS72, so the repo-relative path
     binding can be exercised without writing into the repository. OLD keeps the real ROOT.
   - P09 runs `main` with the real ROOT on both sides, because a fake ROOT would make the interpreter guard fire.
   - The fake root is deleted at the end of the run.
4. **Measuring script.** Pass-2 was re-sharded, as described under section Ground truth. Only the scratch script changed.

## Known Stubs

None.

## Self-Check: PASSED

- `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt` exists and is committed in f8f946b872
  (`git show --name-status` shows only that `A` line).
- FROZEN=0, and CHECK83's sha256 is unchanged.
