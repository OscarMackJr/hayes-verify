---
phase: 43-terminal-records-the-run-entry
plan: 08
subsystem: run-service-terminal-and-entry
tags: [gap-closure, CR43-03, CR43-06, R43-16, R43-20, R43-05, R43-12]
gap_closure: true
requires: [43-07]
provides:
  - "TERMINAL_PACKAGE_PRESENCE_MISMATCH (13th seal finding) and _package_presence_ok; seal_problems(..., package_bytes) required keyword"
  - "_sealed_record_for: run builds the SEALED terminal record before store.publish_package"
  - "replay passes package_bytes to the cross-check; a presence-only finding with no package is REPLAY_PACKAGE_ABSENT"
  - "test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate, plant-dependent through two digests"
affects: [src/hayes_verify/run_service_terminal.py, src/hayes_verify/run_service_entry.py]
key-files:
  created: []
  modified:
    - src/hayes_verify/run_service_terminal.py
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_terminal.py
    - tests/test_run_service_entry.py
    - tests/test_run_service_replay.py
    - tests/test_run_service_entry_sources.py
    - tests/suite_estimates.json
decisions:
  - "Docstring sentences were added as new lines at the end of their paragraphs, so no existing docstring line was removed"
  - "The disarm leg of the terminal test covers all three mismatch cases (BLOCKED+package, FAILED+package, SEALED without package), not only two"
metrics:
  duration: "~25 min (08:56-09:21 local)"
  completed: 2026-10-22
  tasks: 3
  files: 7
---

# Phase 43 Plan 08: package presence is bound to terminal_state, and the missing-source test can go RED

The shared R43-05 cross-check `seal_problems` now takes the run's package bytes as a required
keyword. It reports `TERMINAL_PACKAGE_PRESENCE_MISMATCH` when a package lies beside a BLOCKED or
FAILED record, or when a SEALED record has no package. An unsealed run is not judged on its
package. `run` builds the SEALED terminal record before it publishes the package, so a builder
refusal inside SEALED now seals FAILED with no package beside the record. Replay shares the
check. The missing-source test is renamed to what it proves (masking), and it now depends on its
plant through the pre-registered package and corpus digests.

## Rulings as read (verbatim, from 43-RULINGS-REVIEW.md)

- R43-16, header "Warnings", selection "CR43-03 + CR43-06". Option text: "Bind package presence to
  terminal_state in seal_problems/replay, and make the missing-source test able to go RED. These
  are test and refusal-path tightening, with no ruled behaviour changed."
- R43-20, header "FAILED pkg", **Selection (verbatim):** "Strict iff SEALED (Recommended)". Option
  text: "As planned: a package beside any BLOCKED or FAILED record is
  TERMINAL_PACKAGE_PRESENCE_MISMATCH, including the two FAILED cases; the SC1 matrix row edit (43-08
  E4) stands."
- Gate before any edit:
  `grep -c 'Selection (verbatim):\*\* "Strict iff SEALED (Recommended)"' .planning/phases/43-terminal-records-the-run-entry/43-RULINGS-REVIEW.md`
  printed `1`.

## N0, commits, porcelain

- N0 (`git status --porcelain | wc -l`, first step): **268**
- Before commit A, with 6 files edited: 274 (= N0 + 6)
- **Commit A:** `855e48f03d` (`855e48f03db961699573cfdad44b513cf8ebc553`) `fix(43-08): bind
  package presence to terminal_state in the seal check and replay; build the SEALED record before
  publishing (R43-16 R43-20 CR43-03)`
  ```
  M	src/hayes_verify/run_service_entry.py
  M	src/hayes_verify/run_service_terminal.py
  M	tests/suite_estimates.json
  M	tests/test_run_service_entry.py
  M	tests/test_run_service_replay.py
  M	tests/test_run_service_terminal.py
  ```
  Porcelain after commit A: **268**.
- Before commit B, with 2 files edited: 270 (= N0 + 2)
- **Commit B:** `7472ad1fea` (`7472ad1feafa0c89ee55a36a57db60107a4061b0`) `test(43-08): the
  missing-source test depends on its plant through package and corpus digests (R43-16 CR43-06)`
  ```
  M	tests/suite_estimates.json
  M	tests/test_run_service_entry_sources.py
  ```
  Porcelain after commit B: **268**. It was also 268 after the post run and before this SUMMARY
  was written. This uncommitted SUMMARY adds one more line.
- Deletions in either commit (`--diff-filter=D`): none.

## Baseline checks (outputs)

After commit A:
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?` -> `EXIT=0`
- `ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"` -> `0`
- `git diff --quiet HEAD~1 HEAD -- docs; echo EXIT=$?` -> `EXIT=0`
- `grep -c "with .* as monkeypatch"`: entry 0, replay 0, terminal 0
- `grep -c "TERMINAL_PACKAGE_PRESENCE_MISMATCH" src/hayes_verify/run_service_terminal.py` -> `5`
  (at least 2 required); `grep -cE "^def seal_problems\(" ...` -> `1`
- `git ls-files --eol`: `i/lf w/lf` for all six files.

After commit B:
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?` -> `EXIT=0`
- `ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"` -> `0`
- `git diff --quiet HEAD~2 HEAD -- docs; echo DOCS_EXIT=$?` -> `DOCS_EXIT=0`
- `grep -c "def test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate"` -> `1`;
  `grep -c "named_condition_never_pass_or_fail"` -> `0`; `grep -c "af33f8263b81acc0"` -> `1`;
  `grep -c "with .* as monkeypatch"` -> `0` (all in `tests/test_run_service_entry_sources.py`)
- No reference to the old node name remains under `tests/`, `scripts/` or `src/`.

Goldens, measured after commit B: `docs/demo3/FIXTURE_RUN_PACKAGE.json` sha256
`94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3`;
`docs/run_service/TERMINAL_RECORD_GOLDEN.json` sha256
`f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874`, 9862 bytes. Both are
unchanged. `test_a_clean_run_is_sealed_with_21_evaluated_rows`,
`test_a_sealed_run_replays_byte_for_byte`, `test_the_terminal_golden_is_independently_consistent`
and `test_every_command_outcome_prints_one_json_envelope` all show PASSED in `$SP/43-08-a.txt`.

No venv python process was running at hand-off (`ps -W | grep -i venv | grep -ic "pytho[n]"` ->
`0`).

## Summary lines (verbatim; `$SP` = scratchpad\43-08)

| Run | File | Summary line |
|-----|------|--------------|
| GREEN 1 (new terminal test alone) | 43-08-green-1.txt | `1 passed in 0.54s` |
| Task 1 verify (terminal + terminal gates) | 43-08-verify-1.txt | `22 passed in 2.12s` (14 terminal + 8 gates) |
| RED 2 (new entry test, before the entry src) | 43-08-red-2.txt | `1 failed in 0.64s` |
| GREEN 2 | 43-08-green-2.txt | `1 passed in 1.63s` |
| Single file: entry | 43-08-single-entry.txt | `28 passed in 11.21s` |
| Single file: replay | 43-08-single-replay.txt | `6 passed in 4.22s` |
| Single file: terminal | 43-08-single-terminal.txt | `14 passed in 0.85s` |
| Task 2 verify (8 files) | 43-08-a.txt | `98 passed in 36.11s` |
| Pre-commit A (line-length, partition, six-tools) | 43-08-precommit-a.txt | `44 passed in 16.60s` |
| Post A (line-length + launcher origin node) | 43-08-post-a.txt | `9 passed in 2.95s` |
| Single file: sources | 43-08-single-sources.txt | `9 passed in 1.80s` |
| Pre-commit B | 43-08-precommit-b.txt | `44 passed in 16.31s` |
| Post B (6 targets) | 43-08-post.txt | `60 passed in 40.99s` |

Every run above has 0 failed and 0 errors, except RED 2, which is the intended RED. The test
counts equal the ground truth: terminal 13 -> 14, entry 27 -> 28 passed, replay 6, sources 9.

## RED evidence

- **Task 1** (in-memory disarm, by design no pre-implementation RED, rule 11): inside
  `test_seal_problems_binds_package_presence_to_terminal_state`,
  `monkeypatch.setattr(terminal, "_package_presence_ok", lambda *_arguments: True)` turns the
  BLOCKED+planted, FAILED+planted and SEALED-without-package results into `()`. After
  `monkeypatch.undo()` all three report `("TERMINAL_PACKAGE_PRESENCE_MISMATCH",)` again. GREEN 1
  passed, so every leg's assertion held.
- **Task 2** RED (`43-08-red-2.txt`): the failure is at `tests\test_run_service_entry.py:528`,
  `assert state["package"] is None`, with `E assert b'{\n  "bindings": {\n ... "record_kind":
  "DEMO3_FIXTURE_RUN_PACKAGE",\n  "schema_version": "1"\n}\n' is None`. The `failed_state()`
  assertions before it (FAILED, `SVC_RUN_RAISED_UNEXPECTEDLY`, exit 31, last event
  `0007-FAILED.json`) passed. So P6 is reproduced as pre-registered: today's `run` returns FAILED
  and leaves `package.json`. The failure is an assertion, not an import or attribute error. After
  the fix, the test's disarm leg (`entry._sealed_record_for` rebound to return None) brings back
  P6, which is now detected: the package equals the golden byte for byte, and `_checker` gives
  `("TERMINAL_PACKAGE_PRESENCE_MISMATCH",)`.
- **Task 3** RED driver (`$SP/red3_driver.py`, run with `./.venv/Scripts/python.exe -I`, with no
  test process running, output `$SP/43-08-red-3.txt`). It uses `mp = pytest.MonkeyPatch()` (an
  object, not a `with` statement) and rebinds `_missing_source_plant` to return `CLEAN_DIRECTORY`.
  The driver ran twice. The second run added the line attribution, and its output is the record
  (the first run printed the same RED/GREEN lines without line numbers). Verbatim:
  ```
  hayes_verify from C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py
  RED drop_every_repository_record AssertionError drop_every_repository_record at line 216: assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
  RED drop_every_platform_record AssertionError drop_every_platform_record at line 216: assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
  RED drop_the_first_record AssertionError drop_the_first_record at line 216: assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
  RED every_minimum_count_99 AssertionError every_minimum_count_99 at line 216: assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
  GREEN drop_every_repository_record
  GREEN drop_every_platform_record
  GREEN drop_the_first_record
  GREEN every_minimum_count_99
  ```
  The driver wrote only under `$SP/red3-work`.

## Plant digest pairs as observed (`$SP/43-08-red-3.txt`, OBSERVED lines)

The columns are: terminal state, envelope `package_sha256`, the sha256 of the stored package bytes,
and `bindings.fixture_corpus_sha256`. All five pairs equal the pre-registered ground truth.

| Plant | package_sha256 | fixture_corpus_sha256 |
|-------|----------------|-----------------------|
| drop_every_repository_record (SEALED) | af33f8263b81acc0e0dc729d05d97607b70587062f5012f4fe511b90fee8a2da | ce099e92f38dce9c11233dd6e8ce39184f09092951768f471161a77f592dcf15 |
| drop_every_platform_record (SEALED) | 0f2f19f494a2d61aebb13074d598cb5ff5b0e070c4dce5e123d9806af83b0e7e | 13105fed76cbfe944a9a4acdf44058a55ab832f97f0e83096b73e4f656eaff1d |
| drop_the_first_record (SEALED) | 95e5a54ee804226bf609deb630fa50596dd3dcfb3414f49fe1aed7552d9ab8fa | aa1b844eac2562793bd93d62a8da8d6ecd5d0a71350c7530ba31bf73661fc5be |
| every_minimum_count_99 (SEALED) | 483466ce8e03082f3db4ffde33fa1a6543fdf5bb2c79fa24ef55257e4ad8fe9b | 9821d6b224418802c710fa5631310ec503fdfcdbf9108d4a491403a378e95644 |
| clean (SEALED) | 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 | 37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31 |

The envelope digest equals the sha256 of the stored bytes on every row.

## E-list: every removed line

- E1 (`tests/test_run_service_terminal.py`), removed:
  `    def problems(manifest_bytes: bytes, log: object, terminal_bytes: bytes | None) -> tuple:`,
  `            manifest_bytes=manifest_bytes, events=log, terminal_bytes=terminal_bytes` and
  `    assert problems(MANIFEST_BYTES, _log(MANIFEST_BYTES, sealed_steps), sealed) == ()`. The
  helper is rewritten in multi-line form with `package_bytes: bytes | None = None` passed on as
  `package_bytes=package_bytes`. The last assertion now passes `PACKAGE_BYTES` as the fourth
  argument (96 columns).
- E2, removed: `    assert len(codes) == 6 + 6 + 12` (now `== 6 + 6 + 13`).
- E3 (`tests/test_run_service_entry.py`, `_checker`): no line removed; one added,
  `package_bytes=state["package"],`.
- E4, removed: `        assert _checker(state) == ()` (now
  `== SEAL_FINDINGS_OF_CASE.get(case, ())`). The new `SEAL_FINDINGS_OF_CASE` constant is inserted
  after the MATRIX size assertion.
- E5 (`tests/test_run_service_replay.py`), removed:
  `    # No package is read or compared: a planted package beside the record changes nothing.` and,
  logically, `        assert _replay(store_root, repository_root, run_id, **overrides) == ()`.
  git's diff pairs that line with the identical third new line, so numstat shows 1 removed. The
  replacement is the `("REPLAY_SEAL_INCONSISTENT",)` assertion (split over three lines for the
  100-column limit), then the `unlink()`, then the same call `== ()`.
- E6 (`tests/test_run_service_entry_sources.py`), removed:
  `def test_a_missing_source_through_the_run_is_a_named_condition_never_pass_or_fail(` (renamed).
- E7: no line removed; one docstring line added to the R43-02 (i) bullet.
- E8, removed:
  `from test_run_service_entry import HAYES_COMMIT, PINNED_RECORDS, _case, _run, _sealed_state`.
  It is now a parenthesised import with `PACKAGE_GOLDEN_PATH` (one line would be over 100
  columns). `import hashlib` was added.
- `src/hayes_verify/run_service_terminal.py`, 1 line removed:
  `    *, manifest_bytes: object, events: object, terminal_bytes: object` (the signature, which now
  ends `, package_bytes: object`).
- `src/hayes_verify/run_service_entry.py`, 8 lines removed. The six lines of the old
  `if (terminal.seal_problems(...) != ()):` header in `replay` were replaced by the
  `seal_found = ...` call with `package_bytes=package_bytes`, the REPLAY_PACKAGE_ABSENT mapping and
  `if seal_found != ():`. The two lines
  `        if package_bytes is None:` / `            return (REPLAY_PACKAGE_ABSENT,)` were the
  unreachable SEALED-branch check.
- `tests/suite_estimates.json`, 8 lines removed. These are the `seconds`/`summary_line` pairs
  10.75/"27 passed in 10.75s" (entry), 1.89/"9 passed in 1.89s" (sources), 5.44/"6 passed in
  5.44s" (replay) and 0.92/"13 passed in 0.92s" (terminal). They were replaced by 11.21/"28 passed
  in 11.21s", 1.8/"9 passed in 1.80s", 4.22/"6 passed in 4.22s" and 0.85/"14 passed in 0.85s".
  `tests/suite_shards.json` was not edited.

## Supersedes (W3)

`43-05-PLAN.md` and `43-VALIDATION.md` are not edited. Each row maps the old node
`tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_a_named_condition_never_pass_or_fail`
to the new node
`tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate`
(R43-16, CR43-06, commit `7472ad1fea`).

| Reference | What it names | Superseded by |
|-----------|---------------|---------------|
| `43-05-PLAN.md:35` (must_haves artifact `contains:`) | `def test_a_missing_source_through_the_run_is_a_named_condition_never_pass_or_fail` | `def test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate` |
| `43-05-PLAN.md:406` (T-43-13 row) | `::test_a_missing_source_through_the_run_is_a_named_condition_never_pass_or_fail` | `::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate` |
| `43-VALIDATION.md:65` (TERM-03 row) | `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_a_named_condition_never_pass_or_fail` | `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate` |
| `43-05-PLAN.md:174` (Task behaviour) | `test_a_missing_source_through_the_run_is_a_named_condition_never_pass_or_fail` | `test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate` |
| `43-05-PLAN.md:380` (ROADMAP criterion 3 mapping) | `test_a_missing_source_through_the_run_is_a_named_condition_never_pass_or_fail` | `test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate` |

Each line number was confirmed by grep at execution to contain the old name.

## Deviations from Plan

1. **[Formatting] E1 helper layout.** The four-parameter helper signature does not fit on one
   line within 100 columns, so the helper is written in multi-line form. The same parameters and
   the same call are used, and every existing expected tuple is unchanged.
2. **[Formatting] E4 constant and E5 assertion layout.** The plan spells
   `SEAL_FINDINGS_OF_CASE` on one line, which is over 100 columns, so it is written over three
   lines with the same value. E5's `== ("REPLAY_SEAL_INCONSISTENT",)` assertion is 101 columns on
   one line, so it is split over three lines.
3. **[Test scope] Task 1 disarm covers three cases.** The disarm/restore leg asserts all three
   mismatch cases (BLOCKED+planted, FAILED+planted, SEALED without package), not just two. This is
   a superset of the plan's behaviour.
4. **[Docstring placement] No reflow.** Each docstring sentence was added as new lines at the end
   of its paragraph: the terminal module's "Head anchor" paragraph, the `seal_problems` docstring,
   the entry module's write-order paragraph and `replay`'s docstring. So no existing docstring
   line was removed.
5. **[Record] RED driver ran twice.** The second run only added the failing line number to each
   RED line. Both runs printed RED for all four plants, then GREEN. This was not a rerun to
   explain away a divergence.

There were no runtime denials, no edits outside the named files and E-list, no red tests outside
the intended RED, no developer-stop triggers and no cut-off runs. Every measured figure equals the
plan's pre-registered ground truth: P6, the four plant pairs, the clean pair, both goldens and the
test counts.

## Threat-model checks named in the plan

- T-43-60: `test_seal_problems_binds_package_presence_to_terminal_state` passes, with its in-memory
  disarm. `test_every_stop_path_seals_exactly_once[failed_package_publish_refused]` passes with the
  E4 expectation. `test_a_blocked_or_failed_run_replays_its_terminal_record_only` (E5) and
  `test_replay_reports_each_planted_difference` both pass; the latter is unedited, and its
  removed-package leg still gives `("REPLAY_PACKAGE_ABSENT",)`.
- T-43-61: `test_a_sealed_builder_refusal_leaves_no_package_beside_a_failed_record` passes. Its
  in-memory disarm of `_sealed_record_for` reproduces P6, which is now detected.
- T-43-62: the renamed test passes, and `$SP/43-08-red-3.txt` shows RED then GREEN for each plant.
- T-43-59: the four golden tests pass, the docs diff is `EXIT=0`, and the golden sha256s are
  unchanged.
- T-43-33: `test_the_entry_catches_exception_once_and_never_base_exception` passes.
- T-43-28: the six-tools estimates test and the partition test pass (pre-commit A and B, and post).
- T-43-10: `test_first_party_origin_outside_repo_is_rejected` passes after commit A and after
  commit B.
- T-43-16: porcelain is 268 after each commit, and each name-status lists exactly the named paths.

## Known Stubs

None.

## Self-Check: PASSED

- Commits `855e48f03d` and `7472ad1fea` exist on `planning/aa4-d8-milestone` (`git log --oneline -3`).
- All seven modified files exist and are in the commits.
- No pytest or venv python process remains running.
- This SUMMARY is left uncommitted for the orchestrator.
