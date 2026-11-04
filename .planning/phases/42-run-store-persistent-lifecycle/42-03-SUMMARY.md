---
phase: 42-run-store-persistent-lifecycle
plan: 03
subsystem: run-service run store (write paths and rejected-request journal)
tags: [run-store, journal, LIFE-02, LIFE-03, LIFE-05, SC1, SC4, D42-06, D42-12, D42-13, D42-14, D42-15, D42-17, D42-19, D42-20, R42-02, R42-03, R42-04, shard-6, phase-gate]
requires: [42-01, 42-02]
provides:
  - "tests/test_run_service_store_records.py: SC1 write-once manifest, acceptance write order and chain, append guards with in-memory legs, caller errors, read-back, schema agreement on disk"
  - "tests/test_run_service_store_journal.py: SC4 one entry per refusal and no run, no authorization consumed, no rewrite of a past entry, builder/schema agreement, verify_journal plants, tail limit, journal legs, R42-03 authorization id"
affects: [tests/suite_shards.json, tests/suite_estimates.json]
tech-stack:
  added: []
  patterns:
    - "race driver: an in-memory rebinding of one store predicate whose wrapper writes a plant into the test's own tmp_path store, then calls the original saved at import time (so wrappers never stack)"
    - "append and journal legs return the refusal code or the name written, so a disarmed run shows either the publish or a later check"
key-files:
  created:
    - tests/test_run_service_store_records.py
    - tests/test_run_service_store_journal.py
  modified:
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "The genesis-mismatch plant is a four-entry journal built by the builder chained from a non-genesis digest, so only entry 1's citation is wrong. That is the construction that gives the pre-registered single finding"
  - "The duplicated-entry plant's second sequence-2 entry uses another reason code, so it has its own file name, mirroring 42-01's second 0002-BLOCKED"
  - "The SC4 consumption test uses a non-empty ledger frozenset({OTHER_AUTHORIZATION_ID}), because CPython's empty frozenset is a singleton and an identity check on it would be vacuous"
requirements: [LIFE-02, LIFE-03, LIFE-05]
metrics:
  completed: 2026-10-19
  duration: "about 2 h 20 min, including the 1 h 48 min phase-gate sweep"
  tasks: 3
  files: 4
requirements-completed: [LIFE-03, LIFE-05]
---

# Phase 42 Plan 03: Run-store write paths and the rejected-request journal Summary

The store's write paths and the whole rejected-request journal are now proven by two new shard-6
test files. A second manifest write is refused and the first manifest stays byte-identical (SC1).
An accepted request writes the manifest, then three chained events, in the ruled order. Appends
refuse an illegal step, a broken log and a taken sequence, and each of those checks is
load-bearing. A refusal at any stage writes exactly one chained journal entry, creates no run and
consumes nothing (SC4). A past journal entry cannot be rewritten, and an altered one is reported
and blocks every later journal append. The phase gate failed only on the four expected ids.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 | `8a16d4e2c5` | test(42-03): SC1 write-once manifest, acceptance order and chain, append guards and caller errors on shard-6 |
| 2 | `fffe111a41` | test(42-03): rejected-request journal -- SC4 one entry per refusal, no run, no rewrite; builder agreement and legs on shard-6 |
| 3 | none | Phase gate: results only, recorded here (freeze, no repository file edited) |

Name-status audits (`git show --name-status --format= HEAD`):
- A: `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `A tests/test_run_service_store_records.py`.
- B: `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `A tests/test_run_service_store_journal.py`.

`git log -2` after B showed B directly above A.

## Tripwires and counts

- N0, the porcelain count at the start, was **268**. It was 268 after commit A, after commit B,
  before the phase gate, and after the phase gate.
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gave `EXIT=0` after A,
  after B and after the gate.
- No `conftest.py`, `tests/conftest.py` or `tests/__init__.py` exists (count `0`).
- Both new files have 0 CR, 0 tab and 0 non-ASCII bytes, and no physical line over 100 columns.
  ruff check and ruff format report nothing on either file.
- Shard-6 edits: `git diff --numstat` gave `1 0` for `tests/suite_shards.json` and `5 0` for
  `tests/suite_estimates.json` in each commit. Shard-6 `collected` and `seconds` are unchanged.
  The rows are in sorted position: `..._store_gates.py`, `..._store_journal.py`,
  `..._store_records.py`.
- Task 1 greps on the records file:
  - `^def test_` gives `11`;
  - `0005-BLOCKED` gives `0`; `0005-FAILED.json` gives `3`; `0004-BLOCKED.json` gives `2`;
  - `CreateJunction|symlink|_make_junction` gives `0`;
  - the SC1 test name gives `1`;
  - `with .* as monkeypatch` gives `0`.
- Task 2 greps on the journal file:
  - `^def test_` gives `14`;
  - `CreateJunction|symlink|_make_junction` gives `0`;
  - the two SC4 test names give `1` each;
  - `with .* as monkeypatch` gives `0`.
- Neither file spells a forbidden token from the standing rules: count `0` for each.

## Summary lines (verbatim)

`$SP` = `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\bcd33ae8-6438-4cee-bc04-25e03cae835c\scratchpad`.

| Run | File | Summary line |
|-----|------|--------------|
| Records file, first run (`-rA`) | `$SP/p03-records-first.txt` | `1 failed, 12 passed in 4.82s` (see Deviations, item 1) |
| Records file alone (estimate) | `$SP/records-single.txt` | `13 passed in 1.68s` |
| Task 1 verify plus partition and six-tools files, before commit A | `$SP/p03-records-verify.txt` | `105 passed in 43.80s` |
| Journal file, first run (`-rA`) | `$SP/p03-journal-first.txt` | `15 passed in 14.22s` |
| Journal file alone (estimate) | `$SP/journal-single.txt` | `15 passed in 0.73s` |
| Task 2 verify plus partition and six-tools files, before commit B | `$SP/p03-journal-verify.txt` | `95 passed in 39.63s` |
| Post-commit-B run (line-length gate, manifest untracked pin, partition, six-tools) | `$SP/journal-post.txt` | `45 passed in 46.48s` |
| Task 3 verify (eight files, `-rA`) | `$SP/p03-task3-verify.txt` | `120 passed in 46.24s` |
| Phase gate (`-rA`) | `$SP/phase-gate.txt` | `4 failed, 1702 passed in 6527.84s (1:48:47)` |

Estimate entries added: `tests/test_run_service_store_records.py` 1.68 / `"13 passed in 1.68s"`,
and `tests/test_run_service_store_journal.py` 0.73 / `"15 passed in 0.73s"`.

## Phase gate

Command: the plan's Task 3 file list, `-q -rA -p tests.aa4_suite_netblock`, in the background into
`$SP/phase-gate.txt`, started 2026-10-19T00:50:45Z. The run reached its final summary line.

Scratch-script output (`$SP/check_post_b.py`, the plan 42-01 shape):

```
SUMMARY 4 failed, 1702 passed in 6527.84s (1:48:47)
FAILED ['tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist']
UNEXPECTED []
ERRORS []
```

All four failures are in `EXPECTED_FAILED_IDS`, and they are the same four ids as in 42-01's and
42-02's sweeps: the two live-EMS-HEAD provenance ids, and the two `S13_TIMEOUT_IDS`.

End-state checks, verbatim:
- `grep -c "assert len(outside) == 56" tests/test_demo1a_profile_boundaries.py`: `1`.
- `grep -c "assert len(outside - new_since_phase_23) == 35" ...`: `1`.
- The four run-service names grep: `4`. `new_since_phase_23` holds 21 names, ending
  `run_service_lifecycle.py`, `run_service_request.py`, `run_service_chain.py`,
  `run_service_store.py`. The tripwire file was last changed by `7ea422521b` (42-02).
- `ls src/hayes_verify/run_service_*.py schemas/run_service_*.json | wc -l`: `9`.
- `tests/test_run_service_pins.py`: 6 PASSED lines in the gate output, 0 FAILED. The D41-15
  certified set is byte-unchanged.
- `PASSED tests/test_run_service_store.py::test_the_link_teardown_removes_every_registered_link_and_only_the_link`
  is in the `-rA` output (count `1`).
- `tests/test_run_service_gates.py::test_service_modules_spell_no_discovery_token_and_no_outcome_token`:
  PASSED (T-42-17).
- The two new files: 28 PASSED lines in the gate, 0 failed.
- Rule-9 baseline after the gate: porcelain `268`, `EXIT=0`, conftest count `0`.

Link counts (`$SP/link_count.py`):
- `$SP/phase-gate-links-before.txt`: `links_and_junctions_under_pytest_temp 47`.
- `$SP/phase-gate-links-after.txt`: `links_and_junctions_under_pytest_temp 192`.

**The two counts are not equal** (see Deviations, item 2).

## Pre-registered figures, as confirmed

Every pre-registered figure and tuple reproduced on the first run. There was no developer stop.

- The tripwire stood at 56 / 21 names / 35 before and after this plan.
- The stage drivers each gave their code:
  - request `42`: `SVC_REQUEST_NOT_AN_OBJECT`, stage 1;
  - profile digest `OTHER_DIGEST`: `SVC_PROFILE_DIGEST_MISMATCH`, stage 2;
  - `consumed_ids=frozenset({VALID_REQUEST["run_authorization_id"]})`:
    `SVC_AUTHORIZATION_ALREADY_CONSUMED`, stage 3.

  Each wrote `000001-<CODE>.json` and nothing else.
- Event names after an acceptance: `0001-RECEIVED.json`, `0002-VALIDATED.json`,
  `0003-AUTHORIZED.json`. The publish order was `manifest.json`, then those three. The first
  journal entry for request `42` is `000001-SVC_REQUEST_NOT_AN_OBJECT.json`.
- Transitions, every one on the pre-registered list (B1):
  - Run 1 gave `0004-CONSUMED.json`, then `0005-FAILED.json`.
  - Run 2 gave `0004-BLOCKED.json`.
  - Run 3 gave `0004-CONSUMED.json` through `0007-SEALED.json`.
  - These were refused `STORE_TRANSITION_ILLEGAL`, writing nothing: CONSUMED -> SEALED,
    CONSUMED -> BLOCKED, AUTHORIZED -> SEALED (the leg driver), FAILED -> FAILED,
    FAILED -> ACQUIRING, BLOCKED -> CONSUMED and BLOCKED -> FAILED.
  - FAILED from CONSUMED and BLOCKED from AUTHORIZED without a terminal digest each raised
    ValueError from `event_for`, writing nothing.
- `verify_journal` tuples on a four-entry journal, each exactly as pre-registered:
  - clean `()`;
  - #2 removed `(('JOURNAL_ENTRY_MISSING', 2),)`;
  - 2 and 3 swapped `(('JOURNAL_ENTRY_REORDERED', 2),)`;
  - #2 altered (another instant, re-canonicalised) `(('JOURNAL_ENTRY_ALTERED', 2),)`;
  - entry 1 citing a non-genesis digest `(('JOURNAL_GENESIS_MISMATCH', 1),)`;
  - a second sequence-2 entry appended at the end `(('JOURNAL_ENTRY_DUPLICATED', 2),)`;
  - #2 with its stage changed `(('JOURNAL_ENTRY_MALFORMED', 2), ('JOURNAL_ENTRY_MISSING', 2))`;
  - the last entry altered `()`; the tail dropped `()` (R42-04).
- Builder/schema agreement over 40 labelled cases: the disagreements are exactly
  `entered_at_utc:calendar_invalid` and the six `entered_at_utc:<OUT_OF_RANGE label>`, each
  `(False, True)`. `reason_code:trailing_newline` is `(False, False)`. The `authorization_id`
  newline form is rejected by the schema, and the builder records None for it, which validates
  (I1).
- The journal reason codes are exactly the 20 refusal codes (12 / 3 / 5 by stage). The clock code
  is absent from `STAGE_OF_CODE`, and the schema enum equals the list.

## Planted-control, race-driver and disarm-leg evidence

**Planted controls in the committed tests** (all written only inside the test's own `tmp_path`
store):
- A fork `0002-BLOCKED.json` (valid builder bytes) makes the next append refuse
  `STORE_LOG_NOT_INTACT`, writing nothing.
- `.record-x.tmp` and `notes.txt` planted in `events/` are not returned by `read_run`.
- An altered past journal entry gives `(('JOURNAL_ENTRY_ALTERED', 2),)`. The next refusal then
  raises `STORE_JOURNAL_NOT_INTACT`, and the journal still holds exactly three files.
- `store._publish_exclusive` over an existing journal entry raises `STORE_RECORD_EXISTS`, and the
  entry's bytes are unchanged.
- With `os.link` raising `PermissionError`, `write_manifest` raises `STORE_WRITE_FAILED`. The
  detail names `PermissionError` and not the message, and no manifest or `.record-` name is left.

**Race drivers** (in-memory rebinding through the `monkeypatch` parameter):
- `store._step_legal` was wrapped to write `0004-FAILED.json` into the run's `events/`. The
  CONSUMED append then raised `STORE_SEQUENCE_TAKEN`, and no `0004-CONSUMED.json` exists.
- `store._journal_intact` was wrapped to write `000002-SVC_REQUEST_NOT_AN_OBJECT.json`. The next
  refusal then raised `STORE_JOURNAL_SEQUENCE_TAKEN`.

**Load-bearing legs, committed** (`test_each_append_check_is_load_bearing`, three cases, and
`test_each_journal_check_is_load_bearing`, two cases). Each reads `before == code`. With its
predicate rebound to `True`, the result differs:
- `STORE_LOG_NOT_INTACT`: the append proceeds to `0005-CONSUMED.json`.
- `STORE_TRANSITION_ILLEGAL`: the append publishes `0004-SEALED.json`.
- `STORE_SEQUENCE_TAKEN`: the append publishes `0004-CONSUMED.json`.
- `STORE_JOURNAL_NOT_INTACT`: a fourth entry is published.
- `STORE_JOURNAL_SEQUENCE_TAKEN`: the later exclusive publish refuses, `STORE_RECORD_EXISTS`.

After `monkeypatch.undo()`, each reads the code again on a fresh store. The leg-table tests are
clean with three and two legs, and each reports its planted duplicate and its planted missing leg.

**Behaviour-test disarm legs** (`$SP/p03_disarm_check.py`, output `$SP/p03-disarm.txt`). Each ran
one process per run, rebinding in memory through a pytest plugin, with tests selected by node id.
No tracked file was edited. Each leg read armed exit 0, then disarmed exit 1, then restored exit 0:
- `store._publish_exclusive` rebound to an overwriting write: RED for
  `test_a_second_manifest_write_is_refused_and_the_first_is_unchanged` and
  `test_a_past_journal_entry_cannot_be_rewritten` (`DID NOT RAISE StoreRefusedError`).
- `run_service_request.evaluate_request` rebound to accept everything: RED for
  `test_each_refusal_stage_appends_one_journal_entry_and_no_run` and
  `test_a_refusal_consumes_no_authorization` (a refused request reaches `manifest_for`).
- `run_service_chain.verify_journal` rebound to always return `()`: RED for
  `test_verify_journal_reports_each_planted_defect` and
  `test_a_past_journal_entry_cannot_be_rewritten`.

No RED was an ImportError (count `0` in the disarm output).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] A test expectation I added, not a pre-registered one, was mis-derived**
- **Found during:** Task 1, the first run of the records file.
- **Issue:** `test_append_refuses_a_broken_log_and_a_taken_sequence` also asserts what
  `verify_chain` reports over the forked log. The plan does not pre-register that tuple. I first
  wrote `(('CHAIN_EVENT_DUPLICATED', 2),)`, copying 42-01's tuple, where the duplicate is appended
  at the end of the tuple. The store reads events in name order, so the fork `0002-BLOCKED`
  precedes `0002-VALIDATED` and is the first event at sequence 2. The algorithm therefore also
  reports event 3's broken link and BLOCKED -> AUTHORIZED.
- **Fix:** The expectation is now
  `(('CHAIN_EVENT_DUPLICATED', 2), ('CHAIN_EVENT_ALTERED', 2), ('CHAIN_TRANSITION_ILLEGAL', 3))`,
  with a comment giving the name-order reason. The plan's own assertion
  (`STORE_LOG_NOT_INTACT`, writing nothing) was unaffected. No pre-registered value was changed.
- **Files modified:** `tests/test_run_service_store_records.py`, before commit A.
- **Commit:** `8a16d4e2c5`.

### Reported, not tuned

**2. The `.pytest-temp` link counts before and after the gate differ (47 vs 192).** The plan
expected them to be equal. Of the 192 links, 186 are pytest's own `*current` symlinks, which pytest
rewrites in the fixed basetemp every session, as 42-02 reported. The other 6 come from two
pre-existing files in the gate list, not from any Phase 42 file:
- `test_out_dir_confinement_refus0\case27\link`, from `tests/test_demo3_fixture_run_seal.py`;
- five under `test_the_real_evidence_check_r2\` (`dangling_root`, `linked_root`,
  `linked_inside\...\more`, `linked_parent\demo1a_runs`, `linked_run\...`), from
  `tests/test_aa4_run_record_sink.py`.

42-02's run (b) did not include those two files, which is why it saw 0 links other than
`*current`. This plan's two files make no link (grep `0` each). T-42-20's enforcing check,
`test_the_link_teardown_removes_every_registered_link_and_only_the_link`, PASSED in the gate. The
plan names the counts as recorded evidence only. These leftovers are out of scope, so they are
recorded here, not fixed. As the memory note on in-repo basetemp leftovers warns, a dangling
`dangling_root` can matter to whole-repository walkers.

**3. A process was still alive after the gate.** `ps -W | grep -i venv | grep -ic "pytho[n]"`
printed `1` after the gate completed. That process is WINPID 156660, created 2026-10-18 21:58:04
local, parent 155480. Its command line is `.venv\Scripts\python.exe
C:/temp/standars/hayes-verify/scripts/claude_hooks/guard.py`. It is a guard-hook instance, not a
test process. It was left alone and was still present when this file was written.

### Additions under Claude's discretion (no plan conflict)

- The SC1 test also asserts that `events/` is empty after each refused second write.
- The acceptance test also asserts the event sequences `[1, 2, 3]`. The run-3 append test also
  checks `verify_chain == ()`, and that SEALED carries the terminal digest and no reason code.
- The SC4 stage test also checks each entry's reason code, sequence, genesis citation, instant,
  submitted digest and authorization id.
- The body-exclusion check runs over every string leaf of `VALID_REQUEST` other than the
  authorization id, not only the target URL and the commit.

## Threat Flags

None. This plan adds tests only; no new filesystem, network or trust-boundary surface. Every
`mitigate` row's named test exists with that exact name in the tree:
- T-42-01, -33, -34, -06, -35 and -36 are in `tests/test_run_service_store_records.py`.
- T-42-14, -13, -37, -12, -38, -39 and -40 are in `tests/test_run_service_store_journal.py`.
- The rows citing 42-01/42-02 tests, `test_run_service_pins.py` and `test_run_service_gates.py`
  all passed in the gate.

## Known Stubs

None.

## TDD Gate Compliance

Tasks 1 and 2 carry `tdd="true"`, but the code under test was committed by 42-01 and 42-02, so
these are characterisation tests and no `feat(...)` commit follows them. The RED evidence is the
planted controls, the committed in-memory legs and the three behaviour-test disarm legs above,
each shown red and then restored green.

## Self-Check: PASSED

- Both created files exist, each with 0 CR bytes.
- `8a16d4e2c5` and `fffe111a41` are present in `git log`.
- No pytest process was running when this file was written. The one venv python process is the
  guard hook (Deviations, item 3).
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched.
