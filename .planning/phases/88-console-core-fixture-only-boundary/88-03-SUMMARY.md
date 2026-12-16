---
phase: 88-console-core-fixture-only-boundary
plan: 03
subsystem: demo6-console
tags: [RCBND-02, RCBND-03, RCBND-04, console-core, review, approval, start, listing]
requires:
  - "88-01: demo6_console_records.py (builders, hand checks, spent_id_problem, CONSOLE_* codes, stage_error, record_bytes)"
  - "88-02: demo6_console.py part 1 (Workspace, open_workspace, build_sandbox, SANDBOX_FILES, _sandbox_problem, read_commit), module pin 69, shard-6 at 1762 / 10166"
provides:
  - "src/hayes_verify/demo6_console.py part 2: create_review, approve_review, start_run (entry.main under _START_LOCK, inside redirect_stdout), list_runs, _spent_id_problem, _utc_now, _mint_hex"
  - "tests/test_demo6_console_core.py: 15 collected tests, including the RCBND-02 sandbox test and its load-bearing leg"
affects: [88-04, 89, 90]
tech-stack:
  added: []
  patterns:
    - "one start at a time: a non-blocking lock; a held lock is CONSOLE_BUSY, never a queue"
    - "the run envelope captured with contextlib.redirect_stdout around entry.main(argv)"
    - "_utc_now and _mint_hex as the core's only clock and entropy, replaced in memory by tests"
key-files:
  created:
    - tests/test_demo6_console_core.py
    - .planning/phases/88-console-core-fixture-only-boundary/88-03-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console.py
    - tests/suite_shards.json
key-decisions:
  - "the review directory file names review.json, approval.json, request.json and authorization.json (agent pick (Q8), not a ruling)"
  - "the stage names review, approval, start and listing, one per public function (agent pick (Q8), not a ruling)"
  - "the spent-id check runs after the sandbox guard and before the commit read (agent pick (Q8), not a ruling)"
  - "the request and authorization are rebuilt from the checked records at each start, never trusted from disk (agent pick (Q8), not a ruling)"
  - "the envelope shape check: exactly one line whose JSON is a dict keyed by ENVELOPE_KEYS (agent pick (Q8), not a ruling)"
  - "a listing row is run_id, manifest, event_count, or run_id and refusal (agent pick (Q8), not a ruling)"
  - "the ValueError row text is: the directory name is not a run id (agent pick (Q8), not a ruling)"
  - "approve does not check spent ids; the start does (agent pick (Q8), not a ruling)"
  - "_utc_now and _mint_hex are the only clock and entropy in the core (agent pick (Q8), not a ruling)"
  - "run directories are listed sorted by the name's text, not by Windows path order (agent pick (Q8), not a ruling)"
requirements-completed: [RCBND-02]
requirements-contributed: [RCBND-03, RCBND-04]
duration: 40min
completed: 2026-12-16
---

# Phase 88 Plan 03: Console review, approval, start and listing Summary

The console core is complete as a pure Python surface with no HTTP. It creates a review with a freshly minted
`RSA-CONSOLE-<stamp>-<hex>` id and the chosen corpus. It records a write-once approval with the approver exactly as
typed. It starts one fixture run through `run_service_entry.main` with exactly fourteen tokens, under a single-flight
lock, with the envelope captured by `redirect_stdout`. It lists the store's runs through `store.read_run`. Every stage
turns an exception into the C7 form. RCBND-02 is proven both ways. The real repository's v6.7 refusal still fires. A
console start runs with the sandbox as its repository root and leaves no v6.7 record or marker there. A disarm of
`_sandbox_problem` alone lets a real-root workspace reach a recording stub of `main`. All 15 tests were RED by
assertion on the Task 1 commit. With the workspace and records files they are green: 64 passed.

## Commits

| Task | Commit | Message |
|------|--------|---------|
| 1 (RED) | f4ba5e3faf | test(88-03): console start/approve/list stubs and RED core tests; shard-6 row (RCBND-02, RCBND-03, RCBND-04; D88-03, D88-04, D88-06..D88-13, D88-15) |
| 2 (green) | fcf93e64b4 | feat(88-03): console review, write-once approval, single-flight start through main, run listing (RCBND-02, RCBND-03; D88-03, D88-04, D88-06..D88-13, D88-15) |
| 2 (fix) | 8cc74975b2 | fix(88-03): a capture that is not JSON is CONSOLE_ENVELOPE_MALFORMED, not a start stage error (deviation 3) |
| SUMMARY | this commit | docs(88-03): summary |

BASE = a4e8f98ef1300e7669af9bc17b60f0744b1d2a0d (`C:/temp/v80-p88/88-03-base.txt`). The plan file's sha256
`92bf2fc4edbfe580c3805d937cc4829f6e9ac3168d48fdf8b93935d31eef5ddd` was confirmed before Task 1. N0 = 266
(`C:/temp/v80-p88/88-03-porc0.txt`), equal to the dispatch figure. `len(outside) == 69` held at BASE
(`tests/test_demo1a_profile_boundaries.py:1590`).

`git show --name-status` of f4ba5e3faf printed exactly `M src/hayes_verify/demo6_console.py`,
`M tests/suite_shards.json` and `A tests/test_demo6_console_core.py`. Each of fcf93e64b4 and 8cc74975b2 printed exactly
`M src/hayes_verify/demo6_console.py`. numstat BASE..f4ba5e3faf: `tests/suite_shards.json` `3 2`;
`src/hayes_verify/demo6_console.py` `51 0` (insertion only).

## Decisions applied (verbatim from 88-CONTEXT.md)

- **D88-03:** **One sandbox repository root per workspace**, built once at creation, next to a single run store. It is
  a src re-implementation of the tests' `_case` (`tests/test_run_service_entry.py:279-297`), with no `tests` import.
  It holds:
  - an empty `.git/`, plus `docs/`, `evidence/`, `generated/` and `.planning/`;
  - byte copies of the five bound demo3 files;
  - **also** `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`, because `main` reads the pinned applicability
    bytes from `--repository-root` (`run_service_entry.py:2264`). The tests' `_case` does not need this file because
    they call `run`. Research should confirm the full file list that `main` reads under the root.

  The store root must pass `store.store_root_refusal` against the sandbox root. If the real bound files later drift,
  the run service's own pinned check refuses the start, and that refusal is visible. The console does not re-copy.
- **D88-04:** The core starts a run with **`run_service_entry.main(argv)`**:
  - the request and authorization JSON are written into the workspace;
  - the seven flags point at workspace files, the sandbox root, the store, the corpus, `now` and the commit;
  - `--retained-set` is never passed;
  - the single envelope line is captured with `contextlib.redirect_stdout`, under a single-flight lock.

  Every pre-check stays in service code. `main` calls `run` by its module global (`:2286`), so the RCBND-03 spy on
  `run_service_entry.run` sees the call.
- **D88-06:** **Single-flight.** A start that arrives while a run is in progress is refused with a coded "busy"
  result. Nothing is queued.
- **D88-07:** **The core catches every exception at each stage boundary** and returns a coded result in the C7 form
  `error <stage>: <ExcType>` (`.planning/v7.2-CLOSE-RULINGS.md:126-135`). The result carries no traceback, path or
  value. Phase 89 and Phase 90 render these results, so the core's contract is fixed in Phase 88.
- **D88-08:** **A fresh authorization id is minted for each review** when the review is created, in the form
  `RSA-CONSOLE-<UTC yyyymmddThhmmss>-<8 random hex>`. It must match `AUTHORIZATION_ID_PATTERN`
  (`RSA-[A-Z0-9][A-Z0-9-]{2,62}`), so the hex is uppercase. Because the id is new for each review, the console never
  meets `RUN_EXISTS` for a new review.
- **D88-09:** **Spent-id refusal before any start.** The core refuses an id that:
  - equals the v6.7 id `V67_RUN_AUTHORIZATION_ID` (read from `run_service_entry`);
  - equals the v4.1 id;
  - is already in the workspace store's ledger (`store.read_consumed_ids`).

  Its named test is `test_console_refuses_the_spent_authorization_ids` (RCBND-03). The v4.1 id must be sourced
  without importing `demo1b_*`, which is on the RCBND-01 denylist. Research picks the route and records it, for
  example a literal checked by a test against its home.
- **D88-10:** **The approver name is typed in with the approve action.** It is required, non-empty, and stored as
  given. Phase 89 escapes it at render. The core reads no environment and no OS account.
- **D88-11:** **The authorization window is 1 hour.** `window_start_utc` is the approval instant and `window_end_utc`
  is one hour later, using the schema's field names in `schemas/run_service_authorization.schema.json`. The run
  service's own start-inclusive, end-exclusive check refuses a late start. The console adds no window logic of its
  own beyond building the record.
- **D88-12:** **A new closed JSON schema for the console approval record.**
  - Fields: `record_kind` (a console approval kind), `approver`, `approved_at`, `review_id`, `authorization_id`.
  - `additionalProperties: false`, with a negative-control test proving that rejection fires.
  - The record is **write-once per review**: a second approve is refused with a code.
  - A start without an approval record is refused. The negative test for that belongs here or in Phase 89
    (RCPREP-02); the planner places it.
  - The authorization schema is unchanged.

  Research must check whether any test pins the population of `schemas/` or `docs/`, before the planner picks the
  schema's home.
- **D88-13:** **Both corpora, clean and mismatch.** The reviewer picks one at review creation, and the review records
  the choice. The run reads the corpus **from the real repo's path**, `tests/demo3_run_fixtures/<name>`, passed as
  `--fixture-dir`. This follows the precedent of `scripts/demo5_real_render.py:51`. The core never imports `tests` and
  never spells a `tests/demo3_*.py` stem (governance item 9).
- **D88-15:** **Run listing walks the workspace store's `runs/<run_id>/` directories**, and reads each one through
  `store.read_run`, so the store's own link and path checks apply. There is no second index file.

## Pre-registered figures, checked

All matched; none was measured first.

| Figure | Pre-registered | Seen |
|---|---|---|
| shard-6 / unsharded after 88-02 | `1762` / `10166` | `shard-6 1762 10166` at BASE |
| `tests/test_demo6_console_core.py` collected | `15` | `15 tests collected in 0.25s` (`88-03-collect.txt`) |
| shard-6 / unsharded after Task 1 | `1777` / `10181` | `shard-6 1777 10181 True 1` |
| module-count pin | stays `69` | `69`; post1 green |
| Task 1 RED run | exit `1`, `15 failed` | exit `1`, `15 failed in 0.63s` |
| Task 2 green run | `64 passed` | exit `0`, `64 passed in 2.98s` (final, after 8cc74975b2) |
| `entry._v67_start_refusal(<real root>)` | `SVC_AUTHORIZATION_EXPIRED` | asserted by `test_console_sandbox_root_is_never_the_repository` (green) |
| a fixture run in an outside sandbox | exit `0`, `SEALED`, sandbox `.planning/` empty, both corpora | asserted by `test_corpus_choice_clean_and_mismatch_both_seal` and the RCBND-02 test (green) |
| applicability file removed | exit `34`, `SVC_APPLICABILITY_FILE_UNREADABLE` | `docs/run_service/PINNED_APPLICABILITY_RECORDS.json 34 SVC_APPLICABILITY_FILE_UNREADABLE` |
| `demo6_console` closure | 19 tops, 20 first-party, `['hayes_verify.aa4_run_record_sink:open']` | identical (below) |

### The five bound-file reason codes (recorded; `C:/temp/v80-p88/88-03-bound.txt`)

Taken with a probe script (`C:/temp/v80-p88/88-03-bound-probe.py`). It used only a console-minted id in an outside
temporary workspace. Every removal answered exit 34 before `run`, so nothing was consumed:

```
docs/demo3/PER_CONTROL_DESIGN_RECORD.json 34 SVC_BOUND_FILE_DIGEST_MISMATCH
docs/demo3/DESIGN_RULING_RECORD.json 34 SVC_BOUND_FILE_DIGEST_MISMATCH
docs/demo3/CRITERIA_RULING_RECORD.json 34 SVC_BOUND_FILE_DIGEST_MISMATCH
docs/demo3/FIXTURE_RUN_PACKAGE.schema.json 34 SVC_BOUND_FILE_DIGEST_MISMATCH
docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json 34 SVC_BOUND_FILE_DIGEST_MISMATCH
docs/run_service/PINNED_APPLICABILITY_RECORDS.json 34 SVC_APPLICABILITY_FILE_UNREADABLE
```

A removed bound file answers `SVC_BOUND_FILE_DIGEST_MISMATCH`: the service reads a missing file as a digest mismatch.

### Closure probe (`C:/temp/v80-p88/88-03-closure.txt`, taken after green, before the module commit)

```
['__future__', 'collections', 'contextlib', 'datetime', 'errno', 'hashlib', 'hayes_verify', 'io', 'json', 'jsonschema', 'os', 'pathlib', 're', 'referencing', 'secrets', 'sys', 'tempfile', 'threading', 'typing']
19
['hayes_verify', 'hayes_verify.aa4_run_record_sink', 'hayes_verify.demo1a_assessment_package_writer', 'hayes_verify.demo1a_contracts', 'hayes_verify.demo2_evidence_acquisition', 'hayes_verify.demo2_supplied_artifact_seam', 'hayes_verify.demo3_comparison_kinds', 'hayes_verify.demo3_control_collectors', 'hayes_verify.demo3_control_evaluators', 'hayes_verify.demo3_fixture_run', 'hayes_verify.demo6_console', 'hayes_verify.demo6_console_records', 'hayes_verify.run_service_chain', 'hayes_verify.run_service_entry', 'hayes_verify.run_service_lifecycle', 'hayes_verify.run_service_recovery', 'hayes_verify.run_service_request', 'hayes_verify.run_service_retained', 'hayes_verify.run_service_store', 'hayes_verify.run_service_terminal']
20
['hayes_verify.aa4_run_record_sink:open']
```

This equals the 88-04 "core pin" row. Re-probed after the fix commit (`88-03-closure2.txt`); `cmp` printed no difference.

## RED evidence (`C:/temp/v80-p88/88-03-red.txt`, exit `1`; copied in `88-03-red-evidence.txt`)

`COLUMNS=250` was exported for every run. Summary `15 failed in 0.63s`. `^FAILED ` count `15`. Non-assertion FAILED
count `0`. The forbidden-failure grep printed `0`. This run used the final committed test file (sha256 `cb4197a23b...`)
and the committed skeleton (sha256 `280fe3b8b3...`); see deviation 5. Each FAILED line:

```
FAILED ...::test_create_review_records_the_corpus_choice_and_mints_fresh_ids - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
FAILED ...::test_an_unknown_corpus_is_refused - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_CORPUS_UNKNOWN'
FAILED ...::test_a_review_with_a_bad_target_or_commit_is_refused - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_REVIEW_INVALID'
FAILED ...::test_approval_is_write_once_and_requires_an_approver - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
FAILED ...::test_start_without_approval_is_refused - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
FAILED ...::test_start_uses_main_with_fourteen_tokens - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
FAILED ...::test_start_is_busy_while_the_lock_is_held - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
FAILED ...::test_every_stage_returns_the_c7_form - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_STAGE_ERROR'
FAILED ...::test_corpus_choice_clean_and_mismatch_both_seal - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
FAILED ...::test_a_late_start_is_refused_by_the_service_window - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
FAILED ...::test_each_sandbox_file_is_needed_by_main - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
FAILED ...::test_list_runs_reads_through_store_read_run - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
FAILED ...::test_console_sandbox_root_is_never_the_repository - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
FAILED ...::test_console_sandbox_guard_is_load_bearing - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
FAILED ...::test_a_second_start_of_a_review_is_refused_as_spent - AssertionError: assert 'CONSOLE_SKELETON' == 'CONSOLE_OK'
```

(`...` is `tests/test_demo6_console_core.py`.)

## GREEN and verify sets

- Green (`88-03-green.txt`, exit `0`): `64 passed in 2.98s`. `RED sandbox_guard_on_start AssertionError` appears once.
  The two 88-02 and five 88-01 RED leg lines also appear.
- post1 after Task 1 (`88-03-post1.txt`, exit `0`): `17 passed in 19.86s`.
- Verify set (`88-03-set.txt`, exit `0`, background): `215 passed in 92.32s`. This is the 88-02 set with
  `tests/test_demo6_console_core.py` added, plus `tests/test_aa4_suite_lint.py`, the suppression pin, for the three
  new `# noqa: BLE001` lines. An earlier run of the same set without the lint file, before the fix commit, gave
  `203 passed in 92.14s`.
- The lint pin was also run alone (`88-03-lint.txt`): `12 passed`.
- Walk (`88-03-walk.txt`): `DANGLING 0`.
- ruff on `src/hayes_verify/demo6_console.py` and `tests/test_demo6_console_core.py`: `All checks passed!`.
- Module greps: skeleton `0`; dynamic, I/O or environment call `0`; import lines `13`; `--retained` `0`;
  `entry.main(argv)` `1`; over-100-column lines `0`; tab or non-ASCII `0`. The forbidden-name grep printed `3`
  (deviation 2).
- Test-file greps: `tmp_path` `0`; `repository_root=REPO_ROOT)` `1`. That one is the `store.v67_close_marker_exists`
  call of test 13.
- Interpreter: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Porcelain after each commit: `266` (N0 `266`).

## Note for Phase 89 (research Pitfall 5)

`contextlib.redirect_stdout` is process-global. While `start_run` holds `_START_LOCK`, everything any thread writes to
`sys.stdout` goes into the start's capture buffer. Output from another thread can corrupt the envelope; the core then
refuses the start CONSOLE_ENVELOPE_MALFORMED. **The Phase 89 adapter must not write to stdout while a start holds the
lock.** In practice that means no `print`, and no stdout request logging or access log, in the adapter or its server
for the duration of a start. Send logging to stderr or a file. The core itself never prints (`print(` grep `0`).
T-88-45 stays `accept` on that basis.

## Deviations from Plan

1. **[Orchestrator correction] `requirements-contributed: [RCBND-03, RCBND-04]` sits next to
   `requirements-completed: [RCBND-02]`.** The plan says no `contribut` in the frontmatter. That cannot pass the
   ruled forward check `tests/test_planning_record_frontmatter.py` (R-SUM), which would report RCBND-03 and RCBND-04
   as `uncovered:`. This is the 88-01 deviation 4 and 88-02 deviation 1 defect. The orchestrator made this correction;
   it is not a ruling. The frontmatter `partial|not complete|contribut` grep therefore prints `1`, for that line only.
2. **[Orchestrator correction] The forbidden-name grep prints `3`, not `0`.** It is case-insensitive and includes
   `REPOSITORY_ROOT`, so it matches the keyword `repository_root=`. Every match is a `repository_root=` keyword
   argument whose value is the workspace sandbox:
   - line 118: `store.store_root_refusal(store_root=workspace.store, repository_root=workspace.sandbox)` (88-02,
     unchanged);
   - line 310: `store.read_consumed_ids(store_root=workspace.store, repository_root=workspace.sandbox)` (the
     `_spent_id_problem` body the plan prescribes);
   - line 429: `repository_root=workspace.sandbox,` in the `store.read_run` call of `list_runs`, which the plan also
     prescribes.

   No `REPO_ROOT` or `REPOSITORY_ROOT` name exists in the module, and the real root is `_REAL_ROOT`. The `main` argv
   carries `--repository-root` with `str(workspace.sandbox)`; its hyphenated spelling does not match the grep.
   `subprocess`, `git_reader`, `retained`, `consumption`, `publish_v67` and `install_network_block` all count `0`.
3. **[Rule 1 - Bug] A non-JSON capture raised instead of being refused, fixed in its own commit 8cc74975b2.** In
   fcf93e64b4, `_envelope_of` called `json.loads` on the single captured line without a guard. The plan maps a
   capture whose JSON is not an envelope to CONSOLE_ENVELOPE_MALFORMED, but a non-JSON line raised `JSONDecodeError`
   and came out as `error start: JSONDecodeError`. The fix returns None on `ValueError`. It was probed in memory:
   `_envelope_of('not json')`, `_envelope_of('[1]')` and `_envelope_of('a\nb')` all return None. It is a separate
   `fix` commit, not an amend, so the feat commit is HEAD~2 and the plan's "HEAD~1 is `M demo6_console.py`" check
   holds through the fix commit. Green (`64 passed`), the closure re-probe, the verify set (`215 passed`) and the walk
   were all repeated after it. No test pins this branch; a test is left to 88-04 or Phase 89.
4. **[Rule 1 - Bug] Run listing sorted in Windows path order, fixed before the Task 2 commit.** The first green run
   gave `1 failed, 63 passed`: `test_list_runs_reads_through_store_read_run` expects rows sorted by name. On this host,
   `sorted()` over `WindowsPath` objects ignores case, so `not-a-run` sorted ahead of `SVC-...`. The core now sorts
   with `key=lambda path: path.name`, which is the name's text. This is an agent pick (Q8), not a ruling. The test was
   not changed.
5. **[Process] RED taken with the implementation set aside, not by amend.** The implementation was written and taken
   green before the Task 1 commit, so that any test defect could be fixed before RED was committed. None was found.
   It was then saved to `C:/temp/v80-p88/88-03-impl.py` (sha256 `a90d816eee...`). The skeleton was written back from
   `C:/temp/v80-p88/88-03-skel.py`, and its sha256 `280fe3b8b3...` matched the one recorded before the implementation
   began. RED was run against it and committed. The implementation was then copied back byte-identical (sha256
   checked) and committed. No commit was amended, and no forbidden git verb was used.
6. **[Rule 3 - Blocking] `from datetime import UTC, datetime`, not `datetime, timezone`.** ruff flags
   `timezone.utc` as UP017. `_utc_now` is `datetime.now(UTC).replace(microsecond=0)`. The test file uses `UTC` too. It
   imports only the modules it uses: `contextlib`, `os` and `timezone` are unused there, and ruff F401 would flag
   them.
7. **Small helpers beyond the plan's list:** `_envelope_of`, `_start_checked` (the start's checks and the call of
   `main`, run under the lock by `start_run`), and `_NOT_A_RUN_DETAIL`. `approve_review` also treats a link at the
   approval path as existing (APPROVAL_EXISTS); that is an agent pick (Q8), not a ruling. A mismatched approval is
   refused with the fixed detail "the approval is not this review's approval". No Task 1 name, constant or signature
   changed. The three new `except Exception` lines carry `# noqa: BLE001 -- D88-07: every exception is the C7 form`,
   as in 88-02. The suppression pin stays green.

## Threat register notes

Every `mitigate` row's named check ran green: T-88-35 to T-88-44 and T-88-46 to T-88-55 by name in the green run,
post1 and the verify set, and T-88-75 by the closure probe. T-88-43's `--retained` grep prints `0`. T-88-45 stays
`accept`; see the Phase 89 note. T-88-26-style qualification: the combined forbidden-name grep prints `3` (deviation
2).

## Known Stubs

None. Every skeleton body was replaced (grep `# 88-03 skeleton\|CONSOLE_SKELETON` prints `0`).

## Self-Check: PASSED

- Commits f4ba5e3faf, fcf93e64b4 and 8cc74975b2 exist on the branch. Each `git show --name-status` printed exactly its
  path list, and porcelain stayed `266` after each commit.
- `src/hayes_verify/demo6_console.py` and `tests/test_demo6_console_core.py` exist. The evidence files are in
  `C:/temp/v80-p88/88-03-*`.
