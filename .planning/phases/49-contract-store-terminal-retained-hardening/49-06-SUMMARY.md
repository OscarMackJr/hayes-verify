---
phase: 49-contract-store-terminal-retained-hardening
plan: 06
subsystem: phase gate (D49-12) and hardening record
tags: [D49-12, R49-03, R49-06, D49-08-C-02, HCON-01, HCON-02, HSTO-01, HSTO-02, HTRM-01, HTRM-02, HRET-01, HRET-02, HRET-03]
status: COMPLETE (resumed after stop 1; ruling R49-06)
requires: [49-05]
key-files:
  created:
    - .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md
    - .planning/phases/49-contract-store-terminal-retained-hardening/49-RECORD-CHECK.py.txt
  modified: []
commits: [f8662d2902]
decisions:
  - "None made. The gate is judged under R49-03 plus R49-06 (developer rulings); the list layout of the carried items is an agent reading, labelled as such in the record."
metrics:
  tasks: 2
  files: 2
  completed: 2026-11-05
---

# Phase 49 Plan 06: D49-12 gate and hardening record Summary

The D49-12 gate ran once, in the background, and was not cut off. Its final line is
`4 failed, 2636 passed in 6863.76s (1:54:23)`.

Under R49-03 alone the gate failed. That first attempt stopped and is recorded in
`49-06-STOP-1.md`. The developer then ruled R49-06, "Accept as known (Recommended)", which
admits the two `test_demo0_terminal_determinism.py` timeout nodes. The same, unchanged output was
judged again and gives **GATE PASS, PROBLEMS 0**.

The hardening record and its completed check are committed together as `f8662d2902`. The record
check prints `PROBLEMS 0`, and the self-test prints `SELF-TEST 10/10`.

## Baseline

- `N0` = `268`. This held at the first dispatch and was re-confirmed on resume, where the count
  read 269 because the untracked check file was in place.
- `Q0` = `220e4a7c47`, the commit that added `49-PREREGISTRATION.md`.
- `G`:
  - at the gate run, HEAD was `ec0c2c37d9`;
  - on resume, HEAD was `e43bd86d93`, which adds only R49-06 and `49-06-STOP-1.md`;
  - `git diff --quiet ec0c2c37d9 HEAD -- src schemas tests` printed `EXIT=0`.
- `$SP` is
  `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\f94c4009-e147-462f-8f4a-cafd953e9b5c\scratchpad\49-06`.

## Gate

The gate output is `$SP/g49.txt`, with sha256 `d521be2e...debc26`. It is the same file in both
judgements: the gate was not rerun.

| Item | Value |
|---|---|
| Final line (verbatim) | `4 failed, 2636 passed in 6863.76s (1:54:23)` |
| Collected | 2640: 1408 run-service, 50 v6 packet, 63 v6 gate, 1119 demo0 |
| Seconds | 6863.76, post-move (not comparable, not a pass/fail figure) |
| Started / ended | `2026-11-05T19:01:27Z` / `2026-11-05T20:55:54Z` |

Four FAILED lines appear. They are given verbatim in `49-HARDENING-RECORD.md` § D49-12 gate and in
`49-06-STOP-1.md`:
- the two R49-03 nodes in `tests/test_demo0_summary.py`;
- the two R49-06 nodes in `tests/test_demo0_terminal_determinism.py`, each failing with
  `subprocess.TimeoutExpired` at 180 s.

No `ERROR` line appears after the summary header.

The same run passed:
- the pins `test_every_pinned_file_has_its_blob_at_the_v6_opening_commit`;
- `test_the_transport_is_byte_unchanged`;
- both v6 files, 50 and 63 tests;
- all 1408 run-service tests.

The 25 slowest durations are verbatim in `49-06-STOP-1.md`.

`--gate "$SP/g49.txt"` after R49-06, unpiped:

```
FAILED NODE tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
FAILED NODE tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
FAILED NODE tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
FAILED NODE tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
GATE PASS
PROBLEMS 0
EXIT=0
```

EMS, from `$SP/p49-06-ems-before.txt` and `$SP/p49-06-ems-after.txt`. Both files read identically:

```
EMS path exists: True
EMS HEAD: 953901077f2a04fb3c7e335dfce392ca89950d3e
EMS branch: feature/ems-aa3-archive-applicability-authority
EMS untracked count: 255
```

## The check

The check changed in two ways after R49-06, and in no others:
- `ALLOWED_FAILURES` gained exactly the two R49-06 node ids, with a comment that cites R49-06;
- the problem text now reads "failure outside R49-03 and R49-06".

Task 2 then added:
- `QUOTES`: the seven planned quotes, plus R49-06's selected option. The R49-06 quote is
  `49-RULINGS-EXECUTE.md:79`; its digest `d407608a59166978` was measured from the committed file,
  and it occurs once there.
- `ITEMS`: the 34 ids.
- The record rules.
- Self-test cases m1-m4.

The negative controls are kept and still fail the gate:
- g2 has a third, non-allowed failure;
- g4 has an `ERROR` line.

The three check outputs at HEAD `f8662d2902`:
- with no argument: `PROBLEMS 0`, `EXIT=0`;
- `--self-test`:
  ```
  OK  g1 problems=[]
  OK  g2 problems=['failure outside R49-03 and R49-06: tests/test_run_service_entry.py::test_other']
  OK  g3 problems=['no final summary line (cut-off run)']
  OK  g4 problems=['error line: ERROR tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value - RuntimeError: setup']
  OK  g5 problems=[]
  OK  g6 problems=[]
  OK  m1 problems=['quote missing from record: R49-03']
  OK  m2 problems=['item without file:line: CR45-I3']
  OK  m3 problems=['agent-readings heading missing']
  OK  m4 problems=['quote missing from source: R49-03']
  SELF-TEST 10/10
  EXIT=0
  ```
- `--gate`: as shown above.

These three outputs were also pasted into the record, and a re-run after the paste gave the same
results.

## Record

`49-HARDENING-RECORD.md` holds, in order:
1. the eight verbatim quotes;
2. the execution rulings R49-04, R49-05 and R49-06, cited;
3. the run ids before and after;
4. the 34 carried items, each with its HEAD `path:line` and named test or record;
5. C-02;
6. the six accept rows;
7. F1-F7;
8. the items per shard;
9. the gate;
10. T-49-13;
11. the open questions;
12. the agent readings.

Points of detail:
- **C-02.** Leg 4 is cited at `tests/test_run_service_replay.py:678`, with its cause at `:686`.
  The drift from 49-03's `:677` is stated as found, by content.
- **GC43-IN-05.** Cited under R49-04 to `tests/test_run_service_duplicate.py:414` and to
  `src/hayes_verify/run_service_entry.py:1728`.
- **Debt carried to the Phase 51 gate.** The R49-03 provenance pair, and the two determinism
  timeout nodes.
- **Item layout.** The list-per-item layout is labelled "agent reading, not a ruling".

Lines were located with `$SP/p49-06-locate.py`. Its two outputs, `$SP/p49-06-locate.txt` at
`ec0c2c37d9` and `$SP/p49-06-locate-2.txt` at `e43bd86d93`, are identical.

## Acceptance checks

- S15 measurements:
  - the record gives `0 360 True`;
  - the check gives `0 221 True`, and none of its lines exceeds 100 columns;
  - the record's only lines over 100 columns are verbatim gate-output quote lines.
- T-49-13: `git diff --quiet 220e4a7c47 HEAD -- .gitignore pyproject.toml generated contracts
  scripts tests/__init__.py tests/suite_shards.json ':(glob)**/conftest.py'` printed `EXIT=0`.
- T-49-46: `git diff --quiet 220e4a7c47 HEAD --` over the phase 43, 45, 46 and 47 directories
  printed `EXIT=0`.
- `git diff --quiet HEAD~1 HEAD -- src schemas tests` printed `EXIT=0`.
- `git show --name-status --format= HEAD` printed exactly the two `A` lines, for the record and the
  check.
- After the commit:
  - the porcelain count is `268` (= N0);
  - rule 9 gives `EXIT=0` and `0`;
  - the STATE.md diff gave `EXIT=0` before the commit;
  - S7: the CLAUDE.md sha256 is `0555b210...3ee2`, and both files show ` M`, unstaged.
- Venv python processes: `0`. No test was run on resume.
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched, and no gsd-sdk helper was called.
  `49-06-STOP-1.md` was not touched.

## Figures that differ (information)

- R49-06's preamble says the orchestrator's solo run of `tests/test_demo0_terminal_determinism.py`
  passed "the file's other 11 nodes". In this gate's `-rA` list the file has **12** PASSED nodes,
  listed in `$SP/g49.txt`. Its other 12 nodes all passed. This figure does not enter the R49-06
  judgement, which admits only the two named nodes.
- The run took 1:54:23, which is inside the plan's range of 1.5 to 2.5 h.

## Deviations from Plan

1. **Stop 1 and R49-06.** The gate failed R49-03. The plan's verify line expected `GATE PASS` under
   R49-03 alone, so this is a stop, recorded in `49-06-STOP-1.md`. The resume applied only what
   R49-06 authorizes.
2. **The record carries an eighth quote, R49-06,** and an "Execution rulings carried" section.
   Both are per the resume instruction.
3. **The carried items are a list, not a table.** S15's 100-column limit forced this. It is
   labelled as an agent reading in the record.
4. **Waiting on the gate.** While the gate ran, the executor waited with a read-only waiter
   (`$SP/wait-g49.py`), as documented in `49-06-STOP-1.md`.

## Known Stubs

None.

## Self-Check: PASSED

- Commit `f8662d2902` exists, and both files it adds are on disk.
- `$SP/g49.txt`, `$SP/p49-06-ems-before.txt` and `$SP/p49-06-ems-after.txt` exist.
- This SUMMARY is uncommitted. With it, the porcelain count is 269 = N0 + 1.
