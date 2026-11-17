---
phase: 48-entry-seal-path
plan: 03
subsystem: run-service entry seal path (records)
status: complete
tags: [hseal-01, hseal-04, hseal-07, d48-08]
requires: [48-01, 48-02]
key-files:
  created:
    - .planning/phases/48-entry-seal-path/48-SEAL-PATH-RECORD.md
    - .planning/phases/48-entry-seal-path/48-PIN-DELTA-CHECK.py.txt
  modified: []
metrics:
  completed: 2026-11-04
  tasks_completed: 2
  tasks_total: 2
requirements-completed: [HSEAL-01, HSEAL-07]
---

# Phase 48 Plan 03: Gate and Seal-Path Record Summary

The D48-08 gate ran once, in the background and uncut: `1487 passed in 928.25s (0:15:28)`. The
phase record quotes every ruling byte for byte, R48-07..10 included. An executable check with a
negative control shows that the crash-matrix seal pin changed in exactly one commit,
`aea8725498`. An agent wrote this record. It rules on nothing.

## N0 and G

- `N0` = 268. After the commit the porcelain count was 268, and 269 with this uncommitted SUMMARY.
- `G` = `3547d8b27e`.
- Before the launch:
  - the venv process count was 0;
  - the interpreter check printed `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`;
  - `git diff --quiet -- src schemas tests/test_run_service_crash_matrix.py` printed `EXIT=0`.
- After the notice: the process count was 0 and the porcelain count was 268.

## Commits

| Commit | Subject | Files |
|---|---|---|
| `199ee615b2` | docs(48-03): record the seal-path rulings, the D44-14 agreement and the single pin commit (HSEAL-01, HSEAL-04, HSEAL-07) | `A 48-PIN-DELTA-CHECK.py.txt`, `A 48-SEAL-PATH-RECORD.md` |

After the commit:
- `git diff --quiet HEAD~1 HEAD -- src schemas tests` printed `EXIT=0`;
- `git diff --quiet 4fb4473fe3 HEAD --` over the 43, 44, 46 and 47 phase dirs printed `EXIT=0`;
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` printed `EXIT=0`;
- the conftest/`__init__` count was 0;
- STATE.md, ROADMAP.md and REQUIREMENTS.md had no diff;
- `sha256sum CLAUDE.md` printed `0555b210...3ee2`;
- `CLAUDE.md` and `tests/demo3_run_request_draft.py` show ` M` and were never staged.

## D48-08 gate (`$SP/g48.txt`)

- Final line, verbatim: `1487 passed in 928.25s (0:15:28)`. The verify command printed that
  line and `EXIT=0`, judged unpiped.
- Collected: 1487. `-q` prints no collected header, so this is the sum of the final line's counts.
  The `-rA` list holds 1487 PASSED lines over 41 files.
- The 39 run-service files total 1374. That equals 48-02's all-run figure.
  - `tests/test_run_service_pins.py`: 6 PASSED.
  - `tests/test_v6_closing_packet.py`: 50 PASSED.
  - `tests/test_v6_closing_gate.py`: 63 PASSED.
  - The crash matrix: 691 PASSED.
- 0 FAILED, 0 ERROR.
- The per-file counts and the PASSED evidence per named test are in the record, § D48-08 gate and
  § D44-14.
- The slowest test was 77.83 s, the setup of
  `test_run_service_applicability_pin.py::test_the_pinned_records_equal_a_fresh_resolution`. All
  25 durations are in `$SP/g48.txt` lines 29-54.

## Check outputs

```
FILE COMMITS 1
PIN COMMIT aea8725498371a14b89873e623b0406bea0d1776
PIN COMMITS 1
QUOTES 15
PROBLEMS 0
```
`EXIT=0`. `--self-test` prints `BASELINE PROBLEMS 0`, m1-m5 each `MATCHED` with its own problem
text, and `SELF-TEST 5/5`, `EXIT=0`. The output was re-run after it was pasted into the record and
again after the commit, and was identical each time (cmp).

S13:
- record `0 404 True`;
- check `0 433 True`;
- the check's longest line is 99.
- Record lines over 100 columns are only quote lines, which the builder audited.

## Figures that differ from § Pre-registered ground truth

- **Handler count 4, not 3** (R48-09, R48-10). The record states 2 -> 3 (D48-03, `9d0cf6312e`),
  then 3 -> 4 (R48-10, `f1fe2d4639`). These are handler-count pins, so they do not count against
  the pin-delta check. `PIN COMMITS 1` holds as registered.
- **Items added: 48-02 added 11, not 10; the total is 35, not 34** (R48-09). The extra item is
  `test_an_uncoded_error_in_the_verify_input_check_falls_through_and_seals_failed`.
- **AST floor** (no figure was pre-registered): re-measured at `G` with `$SP/exec4803-floor.py`:
  1627, against 1735 recorded, so the headroom is 108. That equals 48-02's figure.
- Every other figure matched as registered:
  - P0;
  - the P0 pin ending;
  - the Design B values at HEAD;
  - the 41 files;
  - the gate's 928 s, inside the quoted 15-60 min range;
  - all nine QUOTES, at their planned line numbers, lengths and sha256 prefixes, each occurring
    once in its source.

## Deviations

1. **[R48-07..10, per the dispatch] QUOTES extended from 9 to 15.** The record must quote
   R48-07..10, so their four selected-option lines were added to the check's QUOTES list. Each
   was measured at its source line:
   - `48-RULINGS-EXECUTE.md:22`, `:48`, `:62`, `:88`;
   - sha256 prefixes `b1d9207821f34322`, `8913fbd4a2b1968e`, `bbbf7c8dd766e8d5`,
     `3ef8e209a21beffa`;
   - each occurs once in its source.

   Task 2 (B) section 2 copies R48-03's question line (`48-RULINGS-PLAN.md:40`,
   `22d92b9ad40f0ac9`) and its selection line (`:47`, `88079ead6a36d873`) byte for byte, so those
   two lines were added too. Without them, those long lines would be neither checked nor under the
   S13 exemption. The nine pre-registered entries are unchanged.
2. **[R48-10] Record § Code and exit** states the handler count as 4 at HEAD, with both steps.
   The plan's text says 2 -> 3.
3. **[R48-09] Record § Items added per shard** gives 48-02 as 11 and the total as 35. The plan
   says 10 and 34.
4. **Check addition.** The real run also asserts that the one pin commit is `aea8725498`. The plan
   names that hash in its acceptance criterion; this makes it executable.
5. **[R48-08] Script files.** Every check ran from a scratchpad script (`exec4803-*.py`). No
   command named a guarded literal, and there were no denials.
6. **Tooling.** The record was assembled by `$SP/exec4803-build-record.py` from a draft. Quote
   bytes were copied from the check, which reads them from source and asserts each digest. Gate
   evidence was copied from `g48.txt`. No quote was typed by hand. One first-pass build carried
   17 CRs from the captured Windows stdout. They were caught by the S13 measure before any commit,
   and the builder was fixed to strip them.

## Known Stubs

None.

## Threat Flags

None. The check runs only `git rev-list` and `git show`, through argument lists.

## Self-Check

- FOUND: `.planning/phases/48-entry-seal-path/48-SEAL-PATH-RECORD.md`,
  `.planning/phases/48-entry-seal-path/48-PIN-DELTA-CHECK.py.txt`; commit `199ee615b2`.

## Self-Check: PASSED
