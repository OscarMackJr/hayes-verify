---
phase: 58-re-verification-of-phases-52-53-55-to-r2-files
plan: 01
subsystem: records
tags: [re-verification, record-check, self-test, LVER-01]
provides: ["58-R2-CHECK.py.txt, the record check (R0-R8, --self-test, --pending-ok, --from-worktree)"]
affects: [58-02, 58-03, 58-04, 58-05, 58-06]
key-files: {created: [58-R2-CHECK.py.txt, 58-01-SUMMARY.md], modified: []}
key-decisions: ["see Decisions Made"]
requirements-completed: []
duration: 15min
completed: 2026-11-20
---

Dispatch rule: .planning/v6.3-DISPATCH-RULE.md

# Phase 58 Plan 01: 58-R2-CHECK.py.txt Summary

**This plan commits the record check `58-R2-CHECK.py.txt` alone (C1), before any -R2 file or transcript exists. It has
legs R0-R8, which enforce LVER-01 SC1-SC4, D58-01 and D58-02, and an in-memory self-test that prints SELF-TEST 29/29.
At C1, strict mode reports exactly the four absences (PROBLEMS 4) and `--pending-ok` reports PROBLEMS 0.**

## Identifiers

- P0 = `3ba3ac0f14aa0cd29a7c6e88bef1f041aff1234d` (descends from 441be7a590: `git rev-list HEAD | grep -cx` printed 1 for both)
- PLAN_BASE = `d6bf7b7532f4f114e179f0550c96cb9c5990c328` (measured at the start of Task 1; the orchestrator's tracking commit after P0)
- N0 = 268 (`git status --porcelain | wc -l`); `git diff --name-only | wc -l` = 9; `git diff | sha256sum` =
  `d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62` (all as pre-registered)
- C1 = `a1115c6913a9236627c29b5a17f51075806eacd8`: one `A` line, the check; its parent is PLAN_BASE

## PRE files (sha256 measured before use, all equal to the pins)

- `cites-52.md` `b68a91774a9c6439822a169cec7a6a90ac363f51772f2afd354c553a38b2c73c`
- `cites-53.md` `183bc5944bec343f55dac5ddfcff3bee92e52bb28beafd48182e893a0187718f`
- `cites-55.md` `29cda3d673844483be8dcbc90c80e8df83af1ec719b4b9d1abf01b7ea84c3545`

The check's PIN_CITES, joined with LF and ending in LF, are byte-equal to each PRE file (2668, 3028 and 1762 bytes).
The source has 0 non-ASCII bytes and 0 CR bytes. The three TOKENS key sets are disjoint.

## Re-measured facts (all equal to the plan's context; nothing differed)

- Last 56-directory commit `bc6046c19550108de2b09e039019331df801c314`; last 57-directory commit
  `b09e182116fbc1702befa25782febe4d763a9e32`.
- Originals: identical at BASE and HEAD, 0 CR. 52 has 15966 bytes and sha256 `6c86461e...`, 53 has 18116 and
  `f0fa14f4...`, 55 has 16834 and `ad7704a5...`. Human items (fm, body): 52 (2, 2), 53 (2, 2), 55 (1, 1). Token drift
  against every pinned count: none in any of the three.
- ROADMAP success-criteria counts: 52 has 4, 53 has 5, 55 has 5.
- RED and COMPANION measurements are printed as INFO lines by the check; they are verbatim below. The first K4 line of
  52-RECORDS measured `ROADMAP line count 2752 at HEAD, 2596 at base`; that number is not pinned. The eleven distinct
  subprocess runs took about 20 s in total.

## Task 1: pre-file figures from the worktree (check uncommitted, HEAD = PLAN_BASE)

`$SCRATCH/58-01-pre-wt.txt` (strict, exit 1):

```
INFO red 52 52-RECORDS-CHECK.py.txt exit 1 last PROBLEMS 2
INFO companion 52 52-METADATA-CHECK.py.txt --base 3c698a02d19c17778fa5a493c7e0d95c22a69932 exit 0 last PROBLEMS 0
INFO companion 52 52-R3-CHECK.py.txt exit 0 last PROBLEMS 0
INFO companion 52 57-NA-CHECK.py.txt --end HEAD exit 0 last PROBLEMS 0
INFO companion 52 56-ROADMAP-LINES.py.txt --check exit 0 last PROBLEMS 0
INFO red 53 53-XF-CHECK.py.txt exit 1 last PROBLEMS 7
INFO companion 53 53-XF-CHECK.py.txt --base 0b2b9d636da6d9a042c8c7daef7568b1caf4c7dd --end 91a02ba001 exit 0 last PROBLEMS 0
INFO companion 53 57-CHECKPOINT-NYQ-CHECK.py.txt --require-performed --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end HEAD exit 0 last PROBLEMS 0
INFO red 55 55-GATE-CHECK.py.txt exit 1 last PROBLEMS 1
INFO companion 55 55-GATE-CHECK.py.txt --end 1ec1ad6674 exit 0 last PROBLEMS 0
INFO companion 55 55-EMS-CHECK.py.txt exit 0 last PROBLEMS 0
INFO companion 55 57-CHECKPOINT-NYQ-CHECK.py.txt --require-performed --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end HEAD exit 0 last PROBLEMS 0
PROBLEM R2 58-52-VERIFICATION-R2.md absent at d6bf7b7532
PROBLEM R2 58-53-VERIFICATION-R2.md absent at d6bf7b7532
PROBLEM R2 58-55-VERIFICATION-R2.md absent at d6bf7b7532
PROBLEM R7 58-52-ITEM2-RUN.txt absent at d6bf7b7532
STATUS 52 absent 53 absent 55 absent
PROBLEMS 4
```

`$SCRATCH/58-01-pending-wt.txt` (`--pending-ok`, exit 0): the same twelve INFO lines, then

```
PENDING 58-52-VERIFICATION-R2.md absent
PENDING 58-53-VERIFICATION-R2.md absent
PENDING 58-55-VERIFICATION-R2.md absent
PENDING 58-52-ITEM2-RUN.txt absent
STATUS 52 absent 53 absent 55 absent
PROBLEMS 0
```

A short `--base d37e54d481` prints USAGE and exits 2. The verify one-liner printed `TASK1_OK`.

## Task 2: self-test and the pre-file figures at C1

`$SCRATCH/58-01-self.txt` (`--self-test`, exit 0):

```
c0 baseline ok
c1 pending ok
c2 pair-world ok
c3 upstream-red-handled ok
m1 armed caught disarmed missed restored caught
m2 armed caught disarmed missed restored caught guard is_sub stubbed missed restored caught
m3 armed caught disarmed missed restored caught
m4 armed caught disarmed missed restored caught
m5 armed caught disarmed missed restored caught guard tok_count stubbed missed restored caught
m6 armed caught disarmed missed restored caught
m7 armed caught disarmed missed restored caught
m8 armed caught disarmed missed restored caught
m9 armed caught disarmed missed restored caught
m10 armed caught disarmed missed restored caught
m11 armed caught disarmed missed restored caught
m12 armed caught disarmed missed restored caught guard green stubbed missed restored caught
m13 armed caught disarmed missed restored caught
m14 armed caught disarmed missed restored caught
m15 armed caught disarmed missed restored caught
m16 armed caught disarmed missed restored caught
m17 armed caught disarmed missed restored caught guard items stubbed missed restored caught
m18 armed caught disarmed missed restored caught guard in_history stubbed missed restored caught
m19 armed caught disarmed missed restored caught guard has_token stubbed missed restored caught
m20 armed caught disarmed missed restored caught
m21 armed caught disarmed missed restored caught
m22 armed caught disarmed missed restored caught
m23 armed caught disarmed missed restored caught
m24 armed caught disarmed missed restored caught guard tok_count stubbed missed restored caught
m25 armed caught disarmed missed restored caught
SELF-TEST 29/29
```

A scratch probe (outside the repository; it imports the check with `runpy` and does not change it) printed the
armed problems of each mutant, to show that each is caught for its intended reason and not incidentally:

- m2: the W52-01 q quote is not in the gate blob, for both the pin and the -R2.
- m3: an s cite has no earlier q of 53-2 at 1291dac3fd.
- m4: `source not a developer ruling`.
- m6: line 1 is not the D58-01 command.
- m7 and m25: `pytest_exit 0 with a non-green body`.
- m8: line 5 is not the sha256 line.
- m12: `closed 52-2 without a green transcript`.
- m16: `score k 5 is not the VERIFIED count 4`.
- m17: `R0 55 human items (0, 1)`.
- m22: `R5 53 37d86385cf 0/2 in the disclosures section`.
- m23: `W52-01 9/10`.
- m24: `Q23 pin drift 3/4`.

`$SCRATCH/58-01-pre.txt` (strict at C1, exit 1): the same twelve INFO lines as Task 1 (byte-equal, apart from the
absence lines), then

```
PROBLEM R2 58-52-VERIFICATION-R2.md absent at a1115c6913
PROBLEM R2 58-53-VERIFICATION-R2.md absent at a1115c6913
PROBLEM R2 58-55-VERIFICATION-R2.md absent at a1115c6913
PROBLEM R7 58-52-ITEM2-RUN.txt absent at a1115c6913
STATUS 52 absent 53 absent 55 absent
PROBLEMS 4
```

`$SCRATCH/58-01-pending.txt` (`--pending-ok` at C1, exit 0): the twelve INFO lines, then

```
PENDING 58-52-VERIFICATION-R2.md absent
PENDING 58-53-VERIFICATION-R2.md absent
PENDING 58-55-VERIFICATION-R2.md absent
PENDING 58-52-ITEM2-RUN.txt absent
STATUS 52 absent 53 absent 55 absent
PROBLEMS 0
```

A short `--base` exits 2, and the source holds no basetemp literal. The verify one-liner printed `TASK2_OK`.

## Changes to Task 1 code after `$SCRATCH/58-01-legs.txt`

No leg changed after Task 1. `diff 58-01-legs.txt 58-R2-CHECK.py.txt` reports only `1005a1006,1441`, which is a
pure insertion with 0 `<` lines. The legs copy is 1007 lines (sha256 `0c24524f...`); C1 is 1443 lines (sha256
`e49252ec...`). The self-test block, starting with the marker line `# --- self-test (plan 58-01 Task 2) ---`, sits
between `main()` and the final two-line `if __name__ == "__main__":` guard rather than strictly after it. That guard
has to execute after `self_test` is defined, so the block cannot go below it.

One edit was made inside Task 1, before the legs copy was taken. The INFO companion line was changed to drop a
double space when a companion has no arguments. It was cosmetic, and it came before any figure was pinned.

## Task Commits

1. **Task 1** (loader, guards, legs R0-R8, report, main): uncommitted by design; lands in C1.
2. **Task 2** (self-test; C1): `a1115c6913a9236627c29b5a17f51075806eacd8`, `docs(58-01): 58-R2-CHECK.py.txt -- -R2
   record check, legs R0-R8, SELF-TEST 29/29 (LVER-01 SC1-SC4; D58-01, D58-02)`.
3. **Task 3** (this SUMMARY): `docs(58-01): plan summary`, committed alone after C1.

## Decisions Made

- The self-test block is inserted between the marker line and the final two-line main guard, because the guard must
  run after `self_test` is defined. No Task 1 line was changed.
- R3 and the companion rows match tokens with a private whole-token helper (`_whole`), not `GUARDS["has_token"]`. This
  keeps the callers of `has_token` to exactly R2 and R7, as the plan states.
- R4 tests q-uniqueness as "more than one occurrence", after the `is_sub` test. A stubbed `is_sub` therefore fully
  disarms the q leg, which the m2 guard leg needs. A q quote that is missing is still reported by `is_sub` itself.
- The check prints the twelve RED and COMPANION measurements as `INFO` lines; the eleven distinct runs are cached by argv.

## Deviations from Plan

**1. [Rule 1 - Bug] SUMMARY frontmatter pushed the dispatch-rule line past line 20**
- **Found during:** Task 3 verify. The first run failed at `head -n 20 ... | grep -qx 'Dispatch rule: ...'`, because
  the line sat at line 29. Every other step of that run passed: scope, originals, both `cmp` pairs, and
  56-DISPATCH-CHECK with `PROBLEMS 0`.
- **Fix:** The frontmatter was compacted and the dispatch-rule line moved above the title. This was a second SUMMARY
  commit, not an amend.
- **Files modified:** 58-01-SUMMARY.md only.

There were no other deviations. The placement of the self-test block before the main guard is recorded above. It does
not change behaviour: the marker occurs once, and no Task 1 line was changed.

## Known Stubs

None. The `EV58_FULL_SHA` placeholder in PIN_CITES is intentional: it is resolved at check time to the
transcript's last commit (plan 58-02).

## Self-Check: PASSED

- The check exists at C1 `a1115c6913`; `git show --name-status` gives one `A` line.
- This SUMMARY is written to the permitted path.
- The Task 3 verify (scope, the three originals, the porcelain and diff-sha `cmp` pairs, `56-DISPATCH-CHECK`) is run
  after this file is committed and is reported to the orchestrator.
