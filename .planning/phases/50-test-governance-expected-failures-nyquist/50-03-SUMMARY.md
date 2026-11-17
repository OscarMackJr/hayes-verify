---
phase: 50-test-governance-expected-failures-nyquist
plan: 03
subsystem: test-governance
tags: [crash-matrix, pins, crlf, frame-introspection, fail-closed]
requires: [50-02]
provides:
  - "_expected_enumeration_labels, which fails closed off (win32, 3.12) (D50-05, T-44-118)"
  - "_frame_introspection widened by the debugger-module import, breakpoint name and traceback attribute rules (D50-06, T-44-119)"
  - "CRLF_WORKING_TREE_ALLOWLIST, used by pin_problems and _head_blob_drift (D50-07, T-44-120)"
  - "test_every_pinned_file_has_its_opening_blob_at_head (IN41-05 HEAD leg)"
affects: [tests/test_run_service_crash_matrix.py, tests/test_run_service_pins.py]
key-files:
  created: []
  modified:
    - tests/test_run_service_crash_matrix.py
    - tests/test_run_service_pins.py
decisions:
  - "Ledger row 14 (agent reading, not a ruling): the whole loop moved into _head_blob_drift"
  - "Ledger row 15 (agent reading, not a ruling): the crash matrix imports test_run_service_pins as pins"
metrics:
  completed: 2026-11-06
  tasks: "3 of 3 committed; plan-end run 2 (floor) not performed because of the stop"
status: STOPPED (template rule 13 / S11: a runtime denial after Task 3's commit)
requirements-completed: [HTST-01]
---

# Phase 50 Plan 03: crash-matrix gate items and pins Summary

This plan covers D50-05, D50-06, D50-07 with IN41-05, and R50-04/R50-08. The enumeration label check
now fails by name off win32 CPython 3.12. The frame sweep also flags `pdb`/`bdb` imports, the name
`breakpoint` and `traceback` as an attribute. CR-stripped blob matching is limited to the seven
measured CRLF src paths, both in `pin_problems` and in the crash-matrix HEAD-blob comparison. Every
pinned path's HEAD blob is checked against its opening blob. Each new test has an in-memory negative
control.

## STOP (report; the executor rules on nothing)

**What happened.** After Task 3's commit (`66140ce14d`), while plan-end run 1 was in flight, the
runtime's PreToolUse guard (`scripts/claude_hooks/guard.py`) denied a read-only line-number lookup.
The command was a `grep -n` over `tests/test_run_service_pins.py` and
`tests/test_run_service_crash_matrix.py`, plus a `tail` of the run's output file. Its search
pattern contained the literal text `^import pytest`. The denial read, verbatim:
`DENIED: Use ./.venv/Scripts/python.exe -m pytest, never bare pytest.`

**What was done.** Under template rule 13 and the dispatch's stop list, nothing further was
attempted. The command was not retried in any form. Run 1, already alive, was allowed to finish and
its result was read, because the dispatch forbids ending the turn while a run is alive. **Plan-end
run 2 was not started.** That run is `tests/test_suite_shard_partition.py` plus
`tests/test_lint_line_length_regression.py`, writing `$SP/r50-03-floor.txt`. The S13 shard-floor
measurement was not taken either. **The shard-6 floor `1666` is therefore unmeasured.** Nothing
after the three task commits was committed.

**Still open, for the orchestrator:** plan-end run 2 and the S13 floor command. Also open is the
line-length regression run after Task 3's commit (S8). It ran after Tasks 1 and 2, but not after
Task 3.

## Baseline

- `P0` = `1bf1de537d`; `N0` = `268`; venv python processes before start `0`.
- S1: `hayes_verify` resolves to `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`, and
  Python is 3.12.10.
- Backups (S3) were taken in the scratchpad:
  - `p50-03-crash.bak`, sha256 `bdca0dfd...0c0`, the P0 crash matrix;
  - `p50-03-pins.bak`, sha256 `6eea178e...255`, the P0 pins file;
  - `p50-03-crash-t1.bak`, sha256 `41d73dad...470`, the crash matrix at `33e369cce0`.

  No revert was needed.

## Commits

| Task | Commit | Files (`git show --name-status --format= HEAD`) | Porcelain after |
|------|--------|-------------------------------------------------|-----------------|
| 1 | `33e369cce0` test(50-03): the enumeration label set fails closed off win32 3.12, and the frame sweep flags debugger, breakpoint and traceback attribute spellings (D50-05, D50-06, R50-04) | `M tests/test_run_service_crash_matrix.py` | 268 |
| 2 | `bd54f9159b` test(50-03): CRLF is tolerated only for the seven allowlisted pinned paths, and every pinned HEAD blob equals its opening blob (D50-07, IN41-05, R50-04) | `M tests/test_run_service_pins.py` | 268 |
| 3 | `66140ce14d` test(50-03): the crash-matrix HEAD-blob comparison strips CRLF only for the seven allowlisted paths (D50-07, R50-04) | `M tests/test_run_service_crash_matrix.py` | 268 |

The following held after each commit:
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gave `EXIT=0`.
- The conftest and `__init__` check printed `0`.
- `sha256sum CLAUDE.md` gave `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`.
- `CLAUDE.md` and `tests/demo3_run_request_draft.py` both showed ` M`, and neither was staged.
- `git diff --quiet HEAD -- .planning/STATE.md` gave `EXIT=0` before each commit.

After Task 3:
- `git ls-files --eol -- src | grep -c "w/crlf"` printed `7`.
- `git diff --quiet P0 HEAD -- src schemas scripts pyproject.toml .gitignore tests/suite_shards.json
  tests/v6_closing_packet.py` gave `EXIT=0`.
- The `HEAD_SRC_LISTING_BODY` diff count was `0`.
- `grep -c "pins.CRLF_WORKING_TREE_ALLOWLIST"` printed `4`.

## Runs (final summary line verbatim, read from the file, never through a pipe)

| Run | Output | Final summary line | Required |
|-----|--------|--------------------|----------|
| Task 1 crash matrix | `$SP/r50-03-t1.txt` | `693 passed in 341.13s (0:05:41)` | `693 passed` |
| Task 1 line length | `$SP/r50-03-t1-len.txt` | `8 passed in 3.02s` | 0 failed |
| Task 2 pins + retained_gates | `$SP/r50-03-t2.txt` | `22 passed in 46.17s` (pins 8, retained_gates 14 PASSED lines) | `22 passed` |
| Task 2 line length (S8) | `$SP/r50-03-t2-len.txt` | `8 passed in 3.24s` | 0 failed |
| Plan-end 1: all 39 `tests/test_run_service_*.py` | `$SP/r50-03-all.txt` | `1413 passed in 616.15s (0:10:16)` | 0 failed, 0 errors |
| Plan-end 2: shard partition + line length | `$SP/r50-03-floor.txt` | **not run (stop)** | 0 failed |

`$SP` is
`C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\f94c4009-e147-462f-8f4a-cafd953e9b5c\scratchpad\50-03`.

Named PASSED lines were present for:
- **Task 1:** `test_the_enumeration_pins_and_the_independent_tree_reader_hold`,
  `test_the_enumeration_label_set_fails_closed_off_win32_3_12`,
  `test_the_widened_frame_rules_are_load_bearing` and
  `test_no_other_tracked_src_module_introspects_frames`.
- **Task 2:** `test_a_planted_drift_is_reported`, `test_the_crlf_allowlist_is_load_bearing`,
  `test_every_pinned_file_has_its_opening_blob_at_head`,
  `test_every_pinned_file_has_its_blob_at_the_v6_opening_commit` and
  `test_the_pin_file_holds_no_literal_blob_list_and_spawns_no_process`.
- **Plan-end 1:** `test_every_swept_src_file_matches_its_head_blob`,
  `test_the_head_blob_allowlist_is_load_bearing`,
  `test_no_swept_src_file_holds_a_cr_after_crlf_stripping`,
  `test_the_head_src_listing_runs_only_git_ls_tree` and
  `test_the_tracked_src_listing_runs_only_git_ls_files`.

In plan-end run 1, the crash matrix had 694 PASSED lines and pins had 8. Both match the predicted
collected counts of 694 and 8.

## Floor figures

- **Shard-6 floor: not measured.** S13 was not run because of the stop. The predicted value is
  `1666`, which is 1661 plus 5 new test functions: crash matrix +3, pins +2.
- The new test function count is 5, measured from the defs added: crash matrix
  `test_the_enumeration_label_set_fails_closed_off_win32_3_12`,
  `test_the_widened_frame_rules_are_load_bearing` and
  `test_the_head_blob_allowlist_is_load_bearing`; pins `test_the_crlf_allowlist_is_load_bearing`
  and `test_every_pinned_file_has_its_opening_blob_at_head`. None is parametrized or skipped.

## Measured figures against 50-PREREGISTRATION.md (all equal)

These were measured read-only by `$SP/p50-03-measure.py`, which loads the modules in memory, and by
git.

| Figure | Measured | Pre-registered |
|--------|----------|----------------|
| `git ls-files --eol -- src` w/crlf | 7, the § D seven in sorted order | 7 (§ D) |
| src `.py` at HEAD; raw match; strip-only; drift with allowlist | 83; 76; 7 (`== CRLF_WORKING_TREE_ALLOWLIST`: True); `[]` | 83; 76/7/0 (§ D) |
| pinned set; raw/strip/drift; strip-only all allowlisted | 45; 40/5/0; True | 45; 40/5/0 (§ D) |
| `pin_problems` over the real pinned set | `[]` | `[]` |
| pinned HEAD blob != opening blob | 0 of 45 | 0 of 45 (§ D) |
| widened frame sites over non-entry tracked src modules | 0 over 82 | 0 over 82 (§ E) |
| `FRAME_INTROSPECTION_NAMES` / `'breakpoint' in` / `TRACKED_SRC_FRAME_REACH` / samples | `21 False () 33` | `21 False () 33` |
| 33 samples one site each | True | 33 of 33 |
| pins text rule (40-hex count, process word present) | `1 False` | `1 False` |
| `git diff -U0 P0 HEAD -- tests/test_run_service_pins.py \| grep -c '^-[^-]'` | `4` | `4` |
| crash matrix collected / pins collected | 694 / 8 | 694 / 8 (§ B) |

## Q8 ledger, each row with its HEAD (`66140ce14d`) file:line

| # | Where at HEAD |
|---|---------------|
| 1 | crash matrix `:8513-8514`: `expected = _expected_enumeration_labels(sys.platform, sys.version_info[:2])` then `assert set(ENUMERATION_CODE_AT_IMPORT) == expected`. This is one assertion against the function. The value is bound to a local first, so that the call and its arguments stay on one line under 100 columns |
| 2 | crash matrix `:8508-8511` (docstring: "labelled as measured on win32 CPython 3.12 (any other platform and version fails by name, D50-05)") |
| 3 | crash matrix `:8482-8495` (`ENUMERATION_LABELS_WIN32_312`, the nine of P0 `:8488-8496`); `:8498` `_expected_enumeration_labels` |
| 4 | crash matrix `:8523` `test_the_enumeration_label_set_fails_closed_off_win32_3_12` |
| 5 | crash matrix `:9110-9113` (`DEBUGGER_MODULES`, `BREAKPOINT_NAME`, `TRACEBACK_ATTRIBUTE`); the three rules are at `:9184-9194` |
| 5a | crash matrix `:9154-9159` (`_frame_introspection` docstring, citing D50-06 and R50-08) |
| 6 | crash matrix `:9147-9149` (three samples, 30 to 33) |
| 7 | crash matrix `:9232` `test_the_widened_frame_rules_are_load_bearing` |
| 8 | crash matrix `:9077-9080` (comment); `:9208-9210` (test docstring) |
| 9 | pins `:43-53` (`CRLF_WORKING_TREE_ALLOWLIST`, seven paths sorted, comment citing D50-07 and T-44-120) |
| 10 | pins `:86` |
| 11 | pins `:164-166` |
| 12 | pins `:7-9` (module docstring) |
| 13 | pins `:202` `test_the_crlf_allowlist_is_load_bearing`; `:233` `test_every_pinned_file_has_its_opening_blob_at_head` |
| 14 | crash matrix `:8755` `_head_blob_drift`; `:8794-8797` its call with `pins.CRLF_WORKING_TREE_ALLOWLIST`; `assert drifted == [], drifted` kept |
| 15 | crash matrix `:39` `import test_run_service_pins as pins` |
| 16 | crash matrix `:8692-8696` (44-20 section comment); `:8783-8785` (test docstring); `:8954-8956` (44-21 comment) |
| 17 | crash matrix `:8949-8951` (44-21 clause, past tense, then "D50-07 limits the CR-stripped match to the seven allowlisted paths."); `:9259-9261` (44-22 sentence, same treatment) |
| 18 | crash matrix `:8800` `test_the_head_blob_allowlist_is_load_bearing` |

### Removed lines of `tests/test_run_service_pins.py` (P0 to HEAD, 4)

```
-set on disk equals the set at that commit. A working-tree CRLF is read as LF only where the
-committed blob holds no CR, so a checkout's line endings are not drift and a real CR change is.
-        if b"\r" not in committed[path]:
-    assert pin_problems(pinned, committed, crlf_only) == []
```

These are `:7` and `:8` (row 12), `:72` (row 10) and `:150` (row 11).

## RED evidence (S18, in memory; no file disarmed on disk)

The script is `$SP/p50-03-red.py`. It loads each test module with
`importlib.util.spec_from_file_location` and rebinds the new rule on the module object. It calls the
new test, then restores the rule and calls the test again. Output, verbatim:

`p50-03-red-t1.txt`, run at `33e369cce0`'s content (re-run after Task 2 with the same results):
```
[D50-05 disarmed (P0 stand-in)] FAILED: Failed: DID NOT RAISE <class 'AssertionError'>
    at outcomes.py:177 in fail: raise Failed(msg=reason, pytrace=pytrace)
[D50-05 restored] PASSED
[D50-06 disarmed DEBUGGER_MODULES only] FAILED: AssertionError: import pdb
    at test_run_service_crash_matrix.py:9196 in test_the_widened_frame_rules_are_load_bearing: assert len(_frame_introspection(ast.parse(source))) == 1, source
[D50-06 disarmed BREAKPOINT_NAME only] FAILED: AssertionError: breakpoint()
    at test_run_service_crash_matrix.py:9196 in test_the_widened_frame_rules_are_load_bearing: assert len(_frame_introspection(ast.parse(source))) == 1, source
[D50-06 disarmed TRACEBACK_ATTRIBUTE only] FAILED: AssertionError: logging.traceback.walk_stack(None)
    at test_run_service_crash_matrix.py:9196 in test_the_widened_frame_rules_are_load_bearing: assert len(_frame_introspection(ast.parse(source))) == 1, source
[D50-06 disarmed all three] FAILED: AssertionError: import pdb
    at test_run_service_crash_matrix.py:9196 in test_the_widened_frame_rules_are_load_bearing: assert len(_frame_introspection(ast.parse(source))) == 1, source
    disarmed sample 'pdb': []
    disarmed sample 'breakpoint': []
    disarmed sample 'traceback-attribute': []
[D50-06 restored] PASSED
    samples: 33, each one site: True
RESULT: OK
```
(Line 9196 is the line number in the uncommitted Task 2 working state, where the run was made. The
crash matrix was byte-identical to `33e369cce0` at the time.)

`p50-03-red-t2.txt`:
```
[(record only, not a RED) module constant rebound to every pinned path] FAILED: StopIteration
    at test_run_service_pins.py:210 in test_the_crlf_allowlist_is_load_bearing: other = next(
[D50-07 pins disarmed (pin_problems sees allowlist = every pinned path)] FAILED: AssertionError
    at test_run_service_pins.py:226 in test_the_crlf_allowlist_is_load_bearing: assert pin_problems(pair, pair_committed, working) == [
[D50-07 pins restored] PASSED
[IN41-05 disarmed (HEAD map with schemas/aa4_sealed_run_record.schema.json altered)] FAILED: AssertionError
    at test_run_service_pins.py:241 in test_every_pinned_file_has_its_opening_blob_at_head: assert [p for p in sorted(pinned) if at_head.get(p, (None, None))[1] != pinned[p]] == []
[IN41-05 restored] PASSED
RESULT: OK
```

`p50-03-red-t3.txt`:
```
[D50-07 crash matrix disarmed (allowlist = every path)] FAILED: AssertionError
    at test_run_service_crash_matrix.py:8821 in test_the_head_blob_allowlist_is_load_bearing: assert _head_blob_drift(tmp_path, files, blobs, real) == [planted]
[D50-07 crash matrix restored] PASSED
RESULT: OK
```

**Disclosure on the pins RED (agent reading, not a ruling).** Task 2's text says the RED script
"rebinds `CRLF_WORKING_TREE_ALLOWLIST` on the loaded module to every pinned path". Rebinding the
module constant itself makes the test unable to choose a non-allowlisted path. It then raises
`StopIteration` at the `next(...)` that selects the path, which is not a named check. That line is
recorded above as "record only, not a RED". For the RED itself, the script rebinds `pin_problems` in
memory to a copy whose globals hold the allowlist as every pinned path. This is the rule's P0
behaviour as `pin_problems` sees it, while the test chooses its paths from the real allowlist. The
test's `pin_problems` report assertion (`:226`) then fails for its own reason. The test's own second
half rebinds the module constant through `monkeypatch` and asserts `[]`, and it passes in every run.

## Deviations and disclosures

1. **Ledger rows 14 and 15 (agent readings, not rulings), as the plan requires.**
   - Row 14: the whole loop of P0 `:8741-8748` moved into `_head_blob_drift(root, files, blobs,
     allowlist)`, with `import hashlib` moved into the helper, not only the ruled `:8745-8747`
     comparison.
   - Row 15: the crash matrix imports `test_run_service_pins as pins`, following the precedent of
     `tests/test_run_service_retained_gates.py:38`.
2. **Supporting lines outside the ledger's named items** (no assertion, pin or prose):
   - `import pytest` was added to the pins file at `:30` for the `pytest.MonkeyPatch` annotation of
     the new test.
   - The load-bearing test in the crash matrix rebinds through `monkeypatch.setitem(globals(), ...)`,
     the "module's globals" of the plan text, rather than `monkeypatch.setattr` on a module object.
   - `test_the_enumeration_label_set_fails_closed_off_win32_3_12` also asserts
     `len(ENUMERATION_LABELS_WIN32_312) == 9`.
   - `test_the_head_blob_allowlist_is_load_bearing` uses, as its "copy", the CR-stripped
     working-tree bytes of `src/hayes_verify/aa4_live_runtime.py`, written under `tmp_path` at both
     paths and read only.
3. **Comment reflow.** Rewriting the named passages re-wrapped lines that share a physical line with
   them. These are the 44-20 comment's "Standing hazard" line and the 44-22 comment's "If a src
   file ..." line. Their words are unchanged.
4. **The stop above.** One runtime denial occurred. Plan-end run 2 and the S13 floor are not
   performed.

No other prose was found false during execution (S24). One judgement was made and is surfaced here
rather than settled. The 44-22 comment's "the blob test is unchanged (T-44-107b)" was read as
describing what 44-22 changed, a historical statement, and was left unedited. The orchestrator may
wish to confirm that reading.

## Threat surface

There is no new network, auth, file-write or schema surface. The new tests write only under
`tmp_path`. The pins file still starts no process and holds one 40-hex literal.

## Self-Check

- Commits `33e369cce0`, `bd54f9159b` and `66140ce14d` exist on `planning/aa4-d8-milestone`.
- Both modified files are present.
- The plan-end floor check is **not performed** (stop).

## Self-Check: FAILED (incomplete because of the stop: plan-end run 2 and the S13 floor were not run)

## Orchestrator section (after the stop)

Written by the orchestrator. It rules on nothing; the rulings it cites are the developer's.

- **The denied grep was not rerun in any form.** The checks the plan still owed did not need it.
- **Plan-end run 2, run by the orchestrator:**
  `tests/test_suite_shard_partition.py tests/test_lint_line_length_regression.py` gave
  `19 passed in 33.07s` (`$SP/50-03/r50-03-floor.txt`).
- **S13 floor, run by the orchestrator:** the plan's command printed
  `[('shard-1', 8), ('shard-2', 746), ('shard-3', 751), ('shard-4', 896), ('shard-5', 806), ('shard-6', 1666)]`.
  Shard-6 is `1666`, as registered.
- **R50-10, the developer's ruling** in `50-RULINGS-EXECUTE.md`: "Rewrite in a small follow-up
  commit (Recommended)". The 44-22 comment at `tests/test_run_service_crash_matrix.py:9264-9266`
  now says the blob test was "unchanged by 44-22 (T-44-107b); D50-07 later limited its CR
  stripping". That rewrap is 3 lines for 3, comment only, with no assertion changed. It was
  committed alone at `ab55473886`.
- **Runs after the edit:**
  - the crash matrix gave `694 passed in 487.64s (0:08:07)`, with 0 FAILED and 0 ERROR;
  - line length on the committed file gave `8 passed in 13.47s`.
- **Porcelain** is 268 after each commit (269 with this SUMMARY uncommitted).

## Self-Check (orchestrator): PASSED. The plan-end checks the executor's stop left open are done, and every figure equals 50-PREREGISTRATION.md.