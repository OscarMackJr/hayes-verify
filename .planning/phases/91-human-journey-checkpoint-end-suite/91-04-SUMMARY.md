---
phase: 91-human-journey-checkpoint-end-suite
plan: 04
subsystem: end-suite classifier (CHECK91)
tags: [classifier, prereg-check, RCEND-02, tdd]
requires: [91-03]
provides: [CHECK91 (91-PREREG-CHECK.py.txt), C91C]
affects: [91-05 pre-registration, 91-06/91-07 classification]
tech-stack:
  added: []
  patterns: ["checker built from the predecessor's bytes, constants only, each change RED first"]
key-files:
  created:
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-04-SUMMARY.md
  modified: []
requirements-completed: []
requirements-contributed: [RCEND-02]
key-decisions:
  - "RECORD_FILES names the record alone (closes the R2P-01 cause for v8.0) -- agent pick (not a ruling)"
  - "fixed_ledger_path stays PH86/86-FIXED-LEDGER.json -- agent pick (not a ruling)"
  - "REF79_SECONDS untouched (defined, never read) -- agent pick (not a ruling)"
  - "RUN_HEAD_RE accepts R91 additively, R83/R86 still accepted -- agent pick (not a ruling)"
  - "Five self-test fixture lines re-pointed -- developer ruling R91-C04, not an agent pick"
metrics:
  completed: 2026-12-18
---

# Phase 91 Plan 04: CHECK91 from CHECK86 bytes Summary

CHECK91 is CHECK86's HEAD bytes with only these changes: the header, the § Fixed values constants, the additive
`RUN_HEAD_RE`, the `P86.` -> `P91.` sub-id prefix, six new `p91` self-test cases, and five self-test fixture lines
re-pointed under developer ruling R91-C04. It reached RED 151/157 and then GREEN 157/157. The diff audit puts every
changed line in a category (`DIFF_OTHER 0`), and the HEAD derivation matches the v7.2 baseline (`DERIVE_OK`).

## Commits

| Commit | What |
|--------|------|
| f1ff08337c | R91-C04 ruling record (orchestrator, before this resumption) |
| e1689213c81487f582d4f8c0a3ac75adcf96c33b (C91C) | `docs(91-04): CHECK91 from CHECK86 bytes, re-pointed at the v7.2 baseline and the Phase 91 record (RCEND-02)`, a single `A` line for `PH/91-PREREG-CHECK.py.txt` |
| (this commit) | `docs(91-04): summary` |

## Fixed values

- CHECK86 (`PH86/86-PREREG-CHECK.py.txt`) sha256 `be7cd22765d3baac04fd69e296d660cf66f73b3ca119c89d95362258f8754c82`.
  It was read, never edited: `CHECK86_DIFF=0` both before and after C91C.
- CHECK91 sha256 at C91C: `3023411c99186a393dc5c99ce0028b203baf1cd72fb1f940cf43e54ca93ecbfd` (blob 4e908a463f).
  Before the five ruled edits it was `4b3ee0bea541188c8adb6b07bd43f4f0bb3b9abad35f020b1635f65892d20cbf`.
- `WREG_SHA` (`git show HEAD:PH86/86-WREG-END.txt`) is `2de8b7ee5b6f04ed444ec3616876c7effc4cd5fa22c179d7bffb14439252af3f`,
  and CHECK91 uses it as `BASELINE_SHA256`.
- Step 0 (`$SP/91-04-start.txt`): PLAN_BASE 6898a77c22, N0 266, PROC 0, CHECK86_CLEAN 0, CHECK86_SELFTEST
  `SELF-TEST 151/151`, P86_COUNT 166, REF79_USES 1, PINS OK, SITTING_CLOSED 0, NOCHECK91 1, `STEP0 OK`.

## RED then GREEN

- **RED** (`$SP/91-04-red.txt`, `EXIT=1`): `SELF-TEST 151/157`. Exactly the six `p91` cases fail, each by an
  expectation mismatch (no Traceback, NameError or KeyError):
  - `p91 record kind`: got `['v72 P86.record', 'v80 P86.record']`, want `['v72 P91.record']`
  - `p91 run-ruling heading`: got `heading is not a run-ruling heading: ## R91-E01 ...`, want `R91-E01=Accept:...`
  - `p91 baseline pin`: got `['ends False', 'sha True']`, want `['ends True', 'sha True']`
  - `p91 freeze names the record alone`: got `['2', 'False', 'False']`, want `['1', 'True']`
  - `p91 sub-id`: got `['P86.red_unregistered']`, want `['P91.red_unregistered']`
  - `p91 phase`: got `['91 P86.record']`, want `['86 P91.record']`
- **Sub-id replacement** (`$SP/91-04-subid.txt`): `BEFORE P86. 166 P91. 3`, `AFTER P86. 0 P91. 169`, `SUBID_OK`.
  The three P91. occurrences before the replacement belong to the new cases.
- **First GREEN** (`$SP/91-04-green.txt`, `EXIT=1`): `SELF-TEST 126/157`. This was a STOP (see Deviations).
- **GREEN after R91-C04** (`$SP/91-04-green2.txt`, `EXIT=0`): `SELF-TEST 157/157`.

## Diff audit (`$SP/91-04-diff2.txt`, `EXIT=0`)

`COUNTS {'constant': 22, 'header': 9, 'regex': 5, 'selftest_fixture': 10, 'selftest_new': 34, 'subid': 144}`.
The 144 subid lines change only `P86.` to `P91.`. The 34 selftest_new lines are the six new cases, all added (`+`).
Every other changed line, verbatim:

```
header       - # 86-PREREG-CHECK (CHECK86) -- plans 86-03 and 86-04 (CDEND-01; D79-04, D86-04..D86-07): the
header       - # checker that judges the v7.2 end six-shard suite against the pre-registration 86-PREREG.json.
header       - # Created from the bytes of 7a31b0fd21:83-PREREG-CHECK.py.txt, which is read, never edited.
header       + # 91-PREREG-CHECK (CHECK91) -- plan 91-04 (RCEND-02; D91-15; D86-04..D86-07 unchanged): the
header       + # checker that judges the v8.0 end six-shard suite against the pre-registration 91-PREREG.json.
header       + # Created from the bytes of 6898a77c22:86-PREREG-CHECK.py.txt, which is read, never edited.
header       + # 91-04 changes (constants only): PH91; PHASE "91"; BASELINE_REL/BASELINE_SHA256 (86-WREG-END.txt);
header       + # RECORD_KIND; RUN_RULINGS; RECORD_FILES (the record alone); P2_REL; PASS2_ALLOWED; the re-run
header       + # registration path; RUN_HEAD_RE also accepts R91; the sub-id prefix P86 -> P91; six p91 cases.
constant     - BASELINE_REL = PH83 + "/83-WREG-END.txt"
constant     - BASELINE_SHA256 = "b60cf40bfd01a334ba7d57295b19edda047501e130cd0605eaef99391fb22f15"
constant     - RECORD_KIND = "V72_P86_PREREGISTRATION"
constant     - RUN_RULINGS = PH86 + "/86-RUN-RULINGS.md"
constant     - RECORD_FILES = (PH86 + "/86-PREREG.json", PH86 + "/86-PREREG-CHECK.py.txt")
constant     + PH91 = ".planning/phases/91-human-journey-checkpoint-end-suite"
constant     + BASELINE_REL = PH86 + "/86-WREG-END.txt"
constant     + BASELINE_SHA256 = "2de8b7ee5b6f04ed444ec3616876c7effc4cd5fa22c179d7bffb14439252af3f"
constant     + RECORD_KIND = "V80_P91_PREREGISTRATION"
constant     + PHASE = "91"
constant     + RUN_RULINGS = PH91 + "/91-RUN-RULINGS.md"
constant     + RECORD_FILES = (PH91 + "/91-PREREG.json",)
constant     - P2_REL = PH86 + "/86-PREREG-PASS2.json"
constant     + P2_REL = PH91 + "/91-PREREG-PASS2.json"
constant     -                  PH86 + "/86-ASSIGNMENT-WEIGHTS-PASS2.json", P2_REL)
constant     +                  PH91 + "/91-ASSIGNMENT-WEIGHTS-PASS2.json", P2_REL)
regex        - # plan 86-08 (WR-01): R83 and R86 run-ruling headings are accepted (planner pick, not a ruling)
regex        - RUN_HEAD_RE = re.compile(r"^## (R8[36]-E\d\d[a-z]?) -- ")
regex        + # plan 86-08 (WR-01): R83 and R86 run-ruling headings are accepted (planner pick, not a ruling);
regex        + # plan 91-04: R91 headings too, additively (agent pick, not a ruling)
regex        + RUN_HEAD_RE = re.compile(r"^## (R(?:8[36]|91)-E\d\d[a-z]?) -- ")
constant     -             or rec.get("phase") != "86":
constant     +             or rec.get("phase") != PHASE:
constant     -     rel = PH86 + f"/86-RERUN-PASS{k}.json"
constant     +     rel = PH91 + f"/91-RERUN-PASS{k}.json"
constant     -         "phase": "86", "plan_base": "3" * 40,
constant     +         "phase": PHASE, "plan_base": "3" * 40,
selftest_fixture -          bind(RUN_RULINGS, syn_gitf(rb.replace(b'"phase": "86"', b'"phase": "99"'))),
selftest_fixture +          bind(RUN_RULINGS, syn_gitf(rb.replace(b'"phase": "91"', b'"phase": "99"'))),
selftest_fixture -     p2_rel = PH86 + "/86-PREREG-PASS2.json"
selftest_fixture -     w_rel = PH86 + "/86-ASSIGNMENT-WEIGHTS-PASS2.json"
selftest_fixture +     p2_rel = P2_REL
selftest_fixture +     w_rel = PH91 + "/91-ASSIGNMENT-WEIGHTS-PASS2.json"
selftest_fixture -     bl_rel = PH83 + "/83-WREG-END.txt"
selftest_fixture +     bl_rel = BASELINE_REL
selftest_fixture -          ["b60cf40bfd01a334ba7d57295b19edda047501e130cd0605eaef99391fb22f15"])
selftest_fixture +          ["2de8b7ee5b6f04ed444ec3616876c7effc4cd5fa22c179d7bffb14439252af3f"])
SELFTEST_FIXTURE_DETAIL new 5 old 5 distinct 10
SELFTEST_FIXTURE 5
DIFF_OTHER 0
DIFF_OK
```

The `selftest_fixture` category (R91-C04) matches only those ten exact (sign, text) pairs; nothing looser counts. The
audit also checks that exactly five old lines and five new lines fall in it.

## Derivation probe (`$SP/91-04-derive2.txt`, `EXIT=0`)

`RED_IDS R66-C01 R66-C02 R66-C03 R66-C04 R66-C05 R66-C06 R66-C09 R66-C10 R66-C11 R66-C12 R71-E1`, `RED 11`,
`TIMEOUT 2`, `ABSENT 3`, `SKIP 1`, `WATCH 1`, `DERIVE_PINS []`, `BASELINE_NODES 10117`,
`BASELINE_FAILED 13 PRE_RULED_FAILED 13`, `BASELINE_FAILED_AGREE True`, `BASELINE_PIN_OK`, `DERIVE_OK`.

## Agent picks (not rulings)

- RECORD_FILES names the record alone. This is an agent pick (not a ruling). It closes the R2P-01 cause for v8.0:
  CHECK91 lands in its own earlier commit C91C, and 91-05 checks its bytes at the freeze.
- The fixed ledger stays `PH86/86-FIXED-LEDGER.json`. Agent pick (not a ruling).
- `REF79_SECONDS` is untouched (defined, never read). Agent pick (not a ruling).
- `RUN_HEAD_RE` accepts R91 additively, and R83/R86 headings stay valid. Agent pick (not a ruling).
- Not taken, and not asked: the cheaper alternative of running CHECK86 through a seam that rebinds its constants.
- The header names the prefix change as "P86 -> P91" without the dot. This keeps the file's `P86.` count at 0
  (`grep -c 'P86\.'` gives 0).

## Deviations from Plan

### First-dispatch STOP at GREEN (126/157)

The first executor applied every § Fixed values change. The self-test then read `SELF-TEST 126/157` (EXIT=1), with
31 inherited cases failing (pass-2, derived, classify and freeze --pass 2 cases; see `$SP/91-04-green.txt`). Nothing
was committed, and the executor stopped at HEAD 6898a77c22. The cause was five self-test fixture lines that still held
v7.2 values and were not in the plan's list (line numbers in CHECK91):

1. :1706: the run-rulings fixture's `rb.replace(b'"phase": "86"', ...)` target. The synthetic record now carries
   `"phase": PHASE` ("91"), so the replace no longer matched.
2. :1907: `p2_rel = PH86 + "/86-PREREG-PASS2.json"`, which must equal `P2_REL`.
3. :1908: `w_rel = PH86 + "/86-ASSIGNMENT-WEIGHTS-PASS2.json"`, which must be the `PASS2_ALLOWED` weights path.
4. :2154: `bl_rel = PH83 + "/83-WREG-END.txt"`, the old baseline path, which must be `BASELINE_REL`.
5. :2209: the old baseline sha literal `b60cf40b...2f15`, which must be `WREG_SHA`.

An in-memory probe (`$SP/91-04-probe-selftest-literals.txt`) applied the five edits and got 157/157 with no rule body
changed. Writing the edits to the file would have made the plan's audit read DIFF_OTHER 5, which is a dispatch STOP,
so the question went to the developer.

### Plan defect

§ Fixed values listed the self-test's `PH86` literals at :1901 and :1902 (CHECK86 numbering; :1907/:1908 in CHECK91)
as "synthetic or the real v7.2 ledger paths" to keep. They are not synthetic. They are the pass-2 fixture paths, and
the inherited pass-2 cases compare them with `P2_REL` and `PASS2_ALLOWED`. The plan also missed :1706, :2154 and
:2209. The other kept literals (plan :1696, :1819, :2386) stayed as they were, and the self-test passes with them.

### Developer ruling R91-C04

Recorded in `PH/91-CHECKPOINT-CHECK91-RULING.md`, record commit f1ff08337c. The orchestrator asked it through its
own AskUserQuestion; no subagent asked, relayed or answered it. Selection (verbatim): **"Re-point the five fixture
lines"**. Free-text notes: none. It covers exactly the five edits above and the sixth diff-audit category
`selftest_fixture`. It changes no rule body and no other STOP rule. This resumption applied exactly those five edits
with the Edit tool and nothing else.

## Observations for the CHECK91 review round (not acted on)

- Some inherited self-test case labels still say "v7.1 end-suite record" (for example `classify: the bound baseline
  is the v7.1 end-suite node record`), while the bound baseline is now 86-WREG-END.txt, the v7.2 record. These are
  label strings only. Changing them was outside the ruling.

## Self-Check: PASSED

- CHECK91 at C91C e1689213c8 (single `A` line), and the SUMMARY is at this path.
- f1ff08337c and e1689213c8 are both in `git log`.
