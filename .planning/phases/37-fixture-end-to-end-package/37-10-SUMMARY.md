---
phase: 37-fixture-end-to-end-package
plan: 10
subsystem: fixture-entry
tags: [gap-closure, output-confinement, authority-binding, CR37-C1, CR37-C2, CR37-W8]
requires: [37-09]
provides:
  - "output location refused by filesystem identity over two path forms, and every non-local location refused (CR37-C1)"
  - "launcher accepts only the bound authority document (CR37-C2)"
  - "launcher-level protected-tree refusal test (CR37-W8)"
affects:
  - src/hayes_verify/demo3_fixture_run.py
  - src/hayes_verify/fixture_package_launcher.py
key-files:
  modified:
    - src/hayes_verify/demo3_fixture_run.py
    - src/hayes_verify/fixture_package_launcher.py
    - tests/test_demo3_fixture_run_seal.py
    - tests/test_demo3_fixture_run_launcher.py
    - .planning/phases/37-fixture-end-to-end-package/37-RED-OBSERVATIONS.md
requirements-completed: []
duration: about 2h 15m
completed: 2026-10-10
---

# Phase 37 Plan 10: CR37-C1 and CR37-C2 gap closure Summary

Two additive checks close the two Critical findings of the Phase 37 close review: the fixture entry
now decides an output location by filesystem identity over the path as given and as the certified
writer resolves it, and refuses every non-local location; the launcher now accepts resolved records
only when every record cites the bound blob at the pin and the bytes the repository returns for that
blob hash to the blob id.

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 CR37-C1 (and CR37-W8 test gap) | 36cdeb5cc7 | entry, seal tests, launcher tests, ledger (all M) |
| 2 CR37-C2 | c09f4a077e | launcher, launcher tests, ledger (all M) |
| 3 frozen bytes, two command runs, regression set | 89aed450cf | ledger (M) |

Base `$B0` was e2090f6d7841ffbe5812ab958a316fbdac9f8383. `git diff --numstat` against it: entry 56
added 0 removed; launcher 52 added 0 removed; seal tests 381 added 0 removed; launcher tests 402
added 0 removed. Porcelain count 266 after every commit.

## What was built

CR37-C1, in `src/hayes_verify/demo3_fixture_run.py`: `_identity_of`, `_identity_walk_forms`,
`_identity_reaches_protected` and `_resolved_location_is_not_local`, called by name from two
statements inside `_output_outside_protected_trees`. An identity that cannot be read, a filesystem
identity of zero, and any output whose writer-resolved form is not a drive-letter path are refused
with the existing code `OUTPUT_UNDER_PROTECTED_TREE`. No import was added; the existing text
comparison is untouched.

CR37-C2, in `src/hayes_verify/fixture_package_launcher.py`: `BOUND_AUTHORITY_BLOB`,
`EMS_AUTHORITY_NOT_BOUND`, `_git_blob_id`, `_citations_bound`, `_authority_bytes_bound`, and two
checks after the resolver loop and outside its `try`, so the refusal keeps its own code. The
certified reader and resolver were not edited.

## Share and symlink forms (observed on this machine)

    SHARE_FORM observed
    SYMLINK_FORM observed

The localhost administrative share was reachable, and a directory symlink to the share spelling of
`<root>/evidence/x` could be created. All seven share spellings, the checker's `L/sub` form and the
junction-below form were exercised and refused. The `127.0.0.1` and extended-share spellings were
among them. Mapped network drives, `subst` drives and a volume mounted inside a protected tree were
reasoned, not tested.

## RED observations (all quoted verbatim in the ledger)

Ten captures, `red_gate.py` printed `RED_VALID 10`. Each failed on its `PLANT_ACCEPTED` assertion
with the plant accepted, before the source edit:

- seal: share spelling (`completed+changed`), blind-text identity (`completed+changed`), identity leg
  (armed `completed+changed`), resolved-form leg (junction-below plant `completed+changed`), network
  leg (share-independent plant read `refused:OUTPUT_ROOT_ABSENT`), unreadable identity
  (`completed+changed`)
- launcher: protected tree under its own root (share form read `OUTPUT_ROOT_ABSENT`), forged
  repositories A, B and C all exit 0 with a package written, citation leg and content leg both
  `armed status 0`

Each new check has a disarm-and-restore leg that was run and passed: `entry._identity_reaches_protected`,
`entry._identity_walk_forms`, `entry._resolved_location_is_not_local`, `launcher._citations_bound`,
`launcher._authority_bytes_bound` (three readings each, in the ledger). No new check was proved by an
import or attribute error; the tests were written so the first failure before the fix is the
accepted plant.

## Half table

| Repository | citations bound | bytes bound |
|------------|-----------------|-------------|
| A (reviewer's) | False | False |
| B (bound id named, blob replaced) | True | False |
| C (A plus genuine blob unreferenced) | False | True |
| D (replaced pin over genuine blob) | True | True |
| real EMS checkout | True | True |

Repository D's package: sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3,
33734 bytes, byte-equal to the committed golden.

## Launcher command, run twice

Both runs: exit 0, empty stderr, one stdout line, directory holding only `FIXTURE_RUN_PACKAGE.json`,
33734 bytes, sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3, read from disk
and equal to the committed golden.

## Regression run

Seventeen named files, one background run, its own summary line:

    282 passed in 1398.43s (0:23:18)

The eleven named tests were read as PASSED in the `-rA` lines. Also run: the three-file run
(seal, launcher, entry) `69 passed in 715.79s (0:11:55)` after Task 1; the launcher file
`19 passed in 419.22s (0:06:59)` after Task 2; the consumption-record sweep node `1 passed` after each
of Tasks 1 and 2.

The three-shard full suite and the full `tests/test_demo0_*.py` pass were NOT run by this plan. They
are the orchestrator's.

The nine frozen artifacts hash to their registered values (`FROZEN_UNCHANGED 9`) and
`git diff --quiet e2090f6d78 HEAD -- tests/demo3_run_fixtures docs/demo3` exits 0. The five P5
readings hold: `EXIT=0`, `0`, `EVIDENCE_UNCHANGED 28`, E0 1, G0 3.

## Deviations from plan

None to the plan's mechanism. Two small test-side items, both inside my own new lines:

- The first capture of the launcher W8 RED failed on an assertion that had no `PLANT_ACCEPTED`
  message and `red_gate.py` rejected it. I added the message to that assertion in the same new test
  and re-ran; the second capture is the one in the ledger. The plant (a share spelling of an absent
  protected child read `OUTPUT_ROOT_ABSENT`) is the same. Disclosed in the ledger.
- Two lines of the new Task 2 tests were over 100 columns; split before the first run.

No existing line or assertion of the four code files was removed or changed. No P14 stop occurred.
No command was denied. I used one short foreground wait in the first minutes of the run (a
`sleep 20`) before reading that foreground sleep is to be avoided; it was not repeated. No forbidden
git verb was attempted.

## Known Stubs

None.

## Threat Flags

| Flag | File | Description |
|------|------|-------------|
| threat_flag: network-loopback | tests/test_demo3_fixture_run_seal.py, tests/test_demo3_fixture_run_launcher.py | the share-form tests use the operating system's file-sharing loopback to this machine only (`localhost`, `127.0.0.1`); no other host, no Python socket. The share was reachable (SHARE_FORM observed) |

## Carried for the developer

1. The certified reader honours replace refs for every caller. The launcher is protected; the
   `demo1a_*` and `demo1b_*` callers of the same reader are as they were. Whether
   `core.useReplaceRefs=false` joins `GIT_CONFIG_OVERRIDES` is a developer ruling on a certified file,
   which this plan did not edit. The CR37-C2 root cause therefore remains for every other caller.
2. A repository with refs/replace/<pin> pointing at a commit whose tree holds the genuine bound blob at the authority path passes both checks, so a repository that does not hold the pin is still accepted in that one case; only the blob id and the blob bytes reach a record, so the package is byte-identical to the golden.
   The launcher does not re-hash the commit or tree objects. Repository D shows the package equals the
   golden.
3. The verification read happens after the resolver's reads. A replace ref added and removed between
   them by someone with write access to the EMS checkout during the run is not detected.
4. Every network output location is now refused, a legitimate one included, with the code
   `OUTPUT_UNDER_PROTECTED_TREE`, which misnames the reason. No entry code was added because the 10
   and 7 leg-count assertions would have had to change. With the repository checked out on a mapped
   or network drive every test output under `.pytest-temp` and the recorded golden command are
   refused, so the Phase 37 suite and the launcher command require a local checkout. `subst` drives,
   mapped drives and a volume mounted inside a protected tree are reasoned, not tested.
5. CR37-W1 to CR37-W7 and CR37-I1 to CR37-I10 are untouched. The gap between the output check and the
   write is CR37-W1, and a git read that times out leaves the launcher as a traceback, in the class of
   CR37-W4.

No checkpoint was performed and none was needed: the plan has none, and nothing in it is a developer
ruling.

## Self-Check: PASSED

- Commits exist: 36cdeb5cc7, c09f4a077e, 89aed450cf (checked with `git show --name-status`).
- Files exist: the four code files and the ledger, each modified; this SUMMARY uncommitted.
- RED gate: `RED_VALID 10`. Nine frozen digests: `FROZEN_UNCHANGED 9`. Regression: 282 passed.
- STATE.md, ROADMAP.md and REQUIREMENTS.md untouched; porcelain count 266 before this SUMMARY.
