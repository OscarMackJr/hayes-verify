---
phase: 49-contract-store-terminal-retained-hardening
plan: 05
subsystem: run-service retained set and entry seams
tags: [retained, D49-07, D49-09, D49-10, D49-11, HRET-01, HRET-02, HRET-03, HTRM-02]
status: COMPLETE (third attempt; two stops, rulings R49-04 and R49-05)
requires: [49-04]
provides:
  - provenance method must be the str "GET" (RETAINED_SET_UNREADABLE)
  - fixture-source ASCII allowlist + normalised retained segment (RETAINED_OUTER_RECORD_ABSENT / exit 35)
  - int-only index schema_version, RecursionError in _READ_ERRORS, None-directory binding refusal
  - GC43-IN-07 and R3-I2 docstring sentences (GC43-IN-05 closed by R44-14 under R49-04)
key-files:
  modified:
    - src/hayes_verify/run_service_retained.py
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_retained_gaps.py
    - tests/test_run_service_retained_gaps_two.py
    - tests/test_run_service_retained.py
decisions:
  - R49-04 "Closed by R44-14 (Recommended)": no GC43-IN-05 sentence is written
  - R49-05 "Respell with re.sub (Recommended)": line 347 uses re.sub, same predicate
commits: [a1dd8bc25d, 1f44d4219a, 094eed0d83, 4e364f44a7]
metrics:
  new_tests: 12 (3 gaps, 5 gaps_two, 4 retained) plus one extended load-bearing leg
  shard6_floor: 1661
  completed: 2026-11-05
requirements-completed: [HTRM-02, HRET-01, HRET-02, HRET-03]
---

# Phase 49 Plan 05: Retained hardening Summary

**Results.** A forged provenance `method` is now refused. So are the eight CR45R3-W1 look-alike
fixture sources, a `true` or `1.0` index version, deeply nested JSON and a None retained directory.
Each is refused with an existing code, and each has a named test and an in-memory load-bearing leg.
The GC43-IN-07 and "(SEALED and FAILED only)" docstring sentences are written. GC43-IN-05 is closed
by R44-14 under R49-04. The 45-file pin and the transport sha pin pass, the plan made none of
F1-F7, and the floor is 1661.

## Attempts and rulings

| Attempt | P0 | Outcome |
|---|---|---|
| 1 | `3db5ab5a71` | **Stop** before any edit. The planned GC43-IN-05 sentence ("unbound records answer 34 while bound records answer 33") was false at HEAD. R44-14 change 1 puts the store-root read first, and `test_run_service_duplicate.py::test_a_refused_store_root_answers_33_before_a_34_or_35_refusal` (`1 passed in 21.85s`) pins that order. Record: `49-05-STOP-1.md`. |
| — | `b92487fd9c` | **R49-04** (developer): "Closed by R44-14 (Recommended)". No GC43-IN-05 sentence; everything else as planned. |
| 2 | `b92487fd9c` | Task 1 committed as `a1dd8bc25d`. Its red set was **not empty**: `1 failed, 1395 passed in 967.69s`. `test_the_retained_module_calls_no_writing_function` flagged the three `str.replace` calls on `run_service_retained.py:347`, because `replace` is in `BANNED_CALLS`. **Stop.** Record: `49-05-STOP-2.md`. **`a1dd8bc25d` carries that red test until `1f44d4219a`.** |
| — | `20be0db555` | **R49-05** (developer): "Respell with re.sub (Recommended)". Change only line 347, with the same predicate. |
| 3 | `20be0db555` | Fix `1f44d4219a`. The red set is empty (`1396 passed`). Tasks 2-3 and the plan-end runs completed. |

N0 = 268 in every attempt. Porcelain was 268 after every commit. 0 venv python processes at each
start and at return.

## R49-04 waivers

- must_haves truth "D49-07 / HTRM-02: GC43-IN-05 ... and GC43-IN-07 ... are stated in the entry
  docstring": waived for the GC43-IN-05 half only (R49-04). GC43-IN-07 is written
  (`run_service_entry.py:93-95`).
- Success criterion "Criterion 3 (part): GC43-IN-05 and GC43-IN-07 are stated in the entry
  docstring": waived for GC43-IN-05 only (R49-04).
- No grep, `contains:` or count check names GC43-IN-05 text, so nothing else is waived.

## Task 1 (A): P0 measurement (attempt 2, P0 `b92487fd9c`)

The script is `$SP/49-05/p49-05-measure.py`. Its imports are bound to this repository's `src` by
an assert, and its figures are pre-registered literals. The output is `$SP/49-05/p49-05-before.txt`:
EXIT=0, `PROBLEMS 0 []`. Every figure is as pre-registered:

- I3: `_stage_two_arguments` with a None `retained_set_directory` raises `TypeError`.
- I4 / R3-I1: a `materialised/manifest.json` nested to depth 100000
  (`sys.getrecursionlimit() * 100`) makes `verify_retained_set` raise `RecursionError`.
- I2: the untouched set verifies, and `"schema_version": true` also verifies.
- D49-09: the `"POST"`, `"get"` and `None` method plants on RESP-0004 each verify. Each fresh set
  verifies before its plant.
- D49-10: `carries_retained_alias` is False for all eight spellings. The planned predicate is True
  for all eight.
- Information only: `fixture_run.source_slot_problems` is `[]` for every one of the eight variant
  manifests.
- Prereg E: 24 distinct `fixture:` sources, False under both the planned and the HEAD predicate.
  Prereg F: 12 files, all `GET`.
- Prereg H: `_READ_ERRORS` has 6 entries and no `RecursionError`. `decode_base64` gives `b'A'` ×5
  and `b''` for `"\n\n\n"`.

The first launch crashed printing U+0430 to the cp1252 console, which is a script I/O defect. I
added `sys.stdout.reconfigure(encoding="ascii", errors="backslashreplace")` and reran.

`--after` gave EXIT=0 and `PROBLEMS 0` both times: `p49-05-after.txt` on `a1dd8bc25d`, and
`p49-05-after-2.txt` on `1f44d4219a`, which is byte-identical (`diff` empty):

- I3 gives `RETAINED_SET_BINDING_DIFFERS`.
- I4, I2 and the three method plants give `RETAINED_SET_UNREADABLE`.
- The eight spellings are True under the alias, the planned predicate and the module predicate.
- The 24 sources are False.
- `_READ_ERRORS` has 7 entries, including `RecursionError`.

## Edits at HEAD (`4e364f44a7`), for 49-06's record

The grep of `tests/` for 30-character substrings of each replaced docstring found no pins. Imports
in both src files are unchanged (8 / 13).

`src/hayes_verify/run_service_retained.py`:
- `:149` `_FIXTURE_SOURCE_ALLOWLIST`.
- `:150-159` `_READ_ERRORS` with `RecursionError` (`:158`) and its comment.
- `:181-182` I1 sentence: "A `\\n` is removed wherever it occurs, so `"QQ=\\n="` decodes and a
  text of only newlines decodes to empty bytes (CR45-I1)."
- `:332-349` `_source_names_retained`. The R49-05 respelling is at `:347`:
  `re.sub("[._-]", "", segment.lower()) == "retained"`.
- `:352-356` `carries_retained_alias` docstring.
- `:473-476` I2. It is written as two `if`s for the 100-column limit, with the same predicate as
  the plan's.
- `:517-526` `_provenance_reads_ok`, with the method clause at `:525`.

`src/hayes_verify/run_service_entry.py`:
- `:93-95` GC43-IN-07 sentence.
- `:388-392` I3 refusal.
- `:1873-1874` "(SEALED and FAILED only)" (CR45R3-I2).

`tests/test_run_service_retained_gaps.py`:
- `:236` `RECORDED_RETAINED_RESPONSES`.
- `:245` `test_a_retained_response_with_a_forged_method_is_refused`.
- `:260` `test_provenance_method_check_is_load_bearing`.
- `:281` `test_a_none_retained_directory_is_a_binding_refusal`.

`tests/test_run_service_retained_gaps_two.py`:
- `:141` `LOOK_ALIKE_VARIANTS`, written as ASCII `​` and `а` escapes.
- `:158` `_look_alike_directory`; `:171` `_deep_set`.
- `:209` `test_source_names_retained_is_load_bearing`, with the new leg at `:233`.
- `:252` `test_fixture_source_look_alikes_are_refused`.
- `:276` `test_every_existing_fixture_source_passes_the_allowlist`.
- `:292` `test_the_alias_normaliser_docstring_states_the_allowlist`.
- `:357` `test_deeply_nested_retained_json_is_unreadable_not_a_traceback`.
- `:364` `test_the_recursion_error_conversion_is_load_bearing`.

`tests/test_run_service_retained.py`:
- `:334` `test_decode_base64_accepts_a_newline_at_any_position`.
- `:342` `test_an_index_schema_version_must_be_the_int_one`. It plants both `True` and `1.0`:
  `chain.record_bytes` is `json.dumps(indent=2, sort_keys=True)` and encodes `1.0`.
- `:355` `test_the_index_version_type_check_is_load_bearing`.
- `:378` `test_the_replay_docstring_limits_the_null_binding_rule`.

## Commits

| Commit | Files | Content |
|---|---|---|
| `a1dd8bc25d` | the two src files | Task 1 edits. **Carries the red closure test until `1f44d4219a`.** |
| `1f44d4219a` | `run_service_retained.py` | R49-05: line 347 respelled with `re.sub`; ruff clean; line is 62 columns |
| `094eed0d83` | gaps, gaps_two | Task 2: 8 new tests + the extended leg |
| `4e364f44a7` | `test_run_service_retained.py` | Task 3: 4 new tests |

After each commit, `git show --name-status --format= HEAD` listed exactly that commit's files.

## Runs

All durations are post-move and not comparable with earlier phases.

| Run | Output (`$SP/49-05/`) | Final line |
|---|---|---|
| GC43-IN-05 check (attempt 1) | `r49-05-gc43in05.txt` | `1 passed in 21.85s` |
| Task 1 (D) red set on `a1dd8bc25d` | `r49-05-red.txt` | `1 failed, 1395 passed in 967.69s (0:16:07)` (stop 2) |
| Task 1 (D) red set on `1f44d4219a` | `r49-05-red-2.txt` | `1396 passed in 609.81s (0:10:09)`; 0 FAILED/ERROR. Closure, pins, transport and D48-07 docstring tests PASSED |
| line-length gate after `1f44d4219a` | stdout | `8 passed in 10.33s` |
| Task 2 files | `r49-05-t2.txt` | `40 passed in 49.87s`; 12 required PASSED lines (8 new + 4 named existing) |
| line-length gate after `094eed0d83` | stdout | `8 passed in 2.69s` |
| Task 3 file, first | `r49-05-t3.txt` (overwritten) | `1 failed, 12 passed in 85.35s`: my own new test (see Deviations) |
| Task 3 file, after the fix | `r49-05-t3.txt` | `13 passed in 90.31s`; 4 new PASSED |
| Plan-end: every `tests/test_run_service_*.py` | `r49-05-all.txt` | **`1408 passed in 764.47s (0:12:44)`**; 0 FAILED/ERROR |
| Shard floor test + line-length regression | `r49-05-floor.txt` | `9 passed in 4.33s` |
| S13 shard-6 floor | stdout | **1661** (target 1661 = 1649 + 12) |

The plan-end run shows these as PASSED:
- `test_run_service_pins.py::test_every_pinned_file_has_its_blob_at_the_v6_opening_commit`
- `test_run_service_retained_gates.py::test_the_transport_is_byte_unchanged`
- `test_run_service_retained_gaps_two.py::test_a_blocked_retained_replay_is_not_guarded`

The count rose from 1396 to 1408, which is the 12 new tests.

## Acceptance checks

- `grep -c 'record\["method"\] == "GET"'` gives 1. `_FIXTURE_SOURCE_ALLOWLIST` gives 3.
  `in any spelling the slot check accepts` gives 0. `(SEALED and FAILED only)` gives 1.
- `git diff -U0 20be0db555 HEAD -- <the three test files> | grep -c '^-[^-]'` gives 0. No existing
  test line was removed or changed; the load-bearing test gained lines only.
- `git grep -n "as monkeypatch"` on the test files prints nothing. Every disarm is in memory
  through `pytest.MonkeyPatch()` undone in `finally`.
- All five files are ASCII (max byte 125), LF, contain no tab, and are at most 100 columns. Ruff
  is clean on each edited file.
- `git diff --quiet 20be0db555 HEAD -- src/hayes_verify/demo3_fixture_run.py schemas pyproject.toml .gitignore`
  gives EXIT=0; from `b92487fd9c` also EXIT=0.
- S7: `CLAUDE.md` sha256 is `0555b210...3ee2`. `CLAUDE.md` and `tests/demo3_run_request_draft.py`
  both show ` M` and neither was staged. STATE.md, ROADMAP.md and REQUIREMENTS.md are unchanged.
  No gsd-sdk helper was called.
- R49-01: this plan made none of F1-F7. No assertion, count or code was changed beyond D49-07
  (as narrowed by R49-04), D49-09, D49-10, D49-11 and R49-05.

## Deviations from Plan

1. **Planner's I2 form.** It is split into two `if` statements to stay within 100 columns. The
   predicate is the same.
2. **[Rule 1] Measurement script output.** The script crashed on printing U+0430 to the cp1252
   console. I fixed its stdout encoding; this was not a measurement change.
3. **[Rule 3] Escapes.** The Edit tool wrote `​` and `а` in `LOOK_ALIKE_VARIANTS` as the
   literal characters, and ruff PLE2515 caught it. I rewrote them as ASCII escapes with a
   byte-level script (`$SP/49-05/escape_fix.py`). The file's max byte is now 125.
4. **[Rule 3] Name clash.** `tests/test_run_service_retained.py` already has a loop variable named
   `entry` (ruff F402). The entry module is imported as `run_entry` so no existing line changes.
5. **[Rule 1] My own new test.** A bash heredoc collapsed `\\n` to `\n` in
   `DECODE_BASE64_NEWLINE_SENTENCE`, so `test_decode_base64_accepts_a_newline_at_any_position`
   failed once (`1 failed, 12 passed`). I fixed the literal with the Edit tool before the commit,
   and the rerun gave `13 passed`. This was the new test's own GREEN iteration, not an existing
   test going red.
6. **TDD ordering.** As the plan orders it, src (Task 1) lands before the tests (Tasks 2-3). Each
   ruled behaviour's RED evidence is its in-memory load-bearing leg plus the P0 measurement, not a
   failing-first commit.

## Known Stubs

None.

## Self-Check: PASSED

- Commits `a1dd8bc25d`, `1f44d4219a`, `094eed0d83` and `4e364f44a7` are in `git log`.
- All five modified files exist.
- Porcelain is 268 before this SUMMARY and 269 with it, uncommitted as dispatched.
- 0 venv python processes.
