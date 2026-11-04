---
phase: 43-terminal-records-the-run-entry
plan: 14
subsystem: run-service entry tests (pin of the GC43C-WR-01 residual, R43-30)
tags: [gap-closure, GC43C-WR-01, R43-30, R43-31, T-43-95]
status: complete
requires: [43-13]
key-files:
  modified:
    - tests/test_run_service_replay.py (commit A)
completed: 2026-10-23
requirements-completed: [SVC-02, TERM-01, TERM-02, TERM-03, TERM-04]
---

# Phase 43 Plan 14: pin the GC43C-WR-01 residual (R43-30, T-43-95)

## Outcome

- **GC43C-WR-01 is dispositioned as R43-30 rules: accept, and pin the outcome with a test.**
  Commit A adds legs 5 and 6 to
  `tests/test_run_service_replay.py::test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run`.
  - Leg 5 covers five variants: criteria `{}`, criteria `not json`, design record `{}`, a
    transient `PermissionError`, and package schema `{"type": "array"}` inside `_document_valid`.
    Each one seals FAILED `SVC_FIXTURE_ASSEMBLY_REFUSED` with demo3's cause, exit 31,
    stopped_at `EVALUATING`, last event `0007-FAILED.json`, no package and `_checker == ()`. The
    tree reads pinned after the run. Replay gives `("REPLAY_STOP_DIFFERS",)` over the pinned tree,
    and also over the changed tree for the four file variants.
  - Leg 6 rebinds `_bound_files_unchanged` in memory. The criteria `{}` and transient variants
    then seal `SVC_BOUND_FILES_CHANGED_DURING_RUN` with a null cause and replay `()`.
- Test and record only. No file under `src/`, `schemas/` or `docs/` changed, and neither did
  `tests/suite_estimates.json` or `tests/suite_shards.json`. The commit has one path, at
  `77	0`.
- The terminal schema and both goldens are byte-identical.
- Gate (a) reads `526 passed`. Gate (b) reads `4 failed, 1115 passed`, and the checker prints
  `UNEXPECTED []` and `ERRORS []`.
- No developer stop was hit, there was no runtime denial, nothing was rerun and no backup was
  restored.

## N0 and commits

- N0: `268`, measured first, before any edit, with no venv python process running.
- Commit A: `008b105102` (`008b1051028ab260b3db6451d815bd492bba685a`), `test(43-14): pin the
  GC43C-WR-01 residual -- a restored or transient demo3 refusal seals ASSEMBLY_REFUSED and
  replays STOP_DIFFERS (R43-30, T-43-95)`.
- `git show --name-status --format= HEAD`, verbatim: `M	tests/test_run_service_replay.py`.
- `git diff --numstat HEAD~1 HEAD`, verbatim: `77	0	tests/test_run_service_replay.py`.
- `git diff --quiet HEAD~1 HEAD -- src schemas docs tests/suite_estimates.json; echo EXIT=$?`
  prints `EXIT=0`.
- `git ls-files --eol tests/test_run_service_replay.py` shows `i/lf    w/lf`.
- Porcelain counts:
  - `268` at the start;
  - `269` with the edit uncommitted;
  - `268` after commit A, before gate (a), before gate (b) and after gate (b);
  - `269` once this uncommitted SUMMARY exists.

## Task 1 step 1: the record (verbatim outputs)

- `git rev-list HEAD | grep -cx a7081bf134fbd6f96f54369f7257c5d1813db754` prints `1`.
- `git show --name-status --format= a7081bf134` prints
  `M	.planning/phases/43-terminal-records-the-run-entry/43-RULINGS-REVIEW.md`.
- `grep -c "^## R43-3[01]"` prints `2`.
- `grep -cF '"Accept + pin test (Recommended)"'` prints `1`.
- `grep -cF '"Defer all Info"'` prints `1`.
- `git diff --quiet -- <ruling file>; echo EXIT=$?` prints `EXIT=0`.
- The selections, quoted from the record:
  - R43-30, header "GC43C-WR-01": **Selection (verbatim):** "Accept + pin test (Recommended)".
  - R43-31, header "GC43C Info": **Selections (verbatim):** "Defer all Info".
- `sha256sum $SP/43-14-plan/43-14-apply.py` prints
  `01e6f873d9852fa2ef2af1e5dff4f20625a1a4ea30fdc18629f368667d5ea70a`.
- I checked the script's `STAGES['t1-leg']` against the plan's appendix with
  `$SP/43-14/appendix_cmp.py`, which parses `STAGES` as a literal and compares strings.
  It printed `OLD_EQUAL True` and `NEW_EQUAL True`.
- The backup `$SP/43-14/backup/test_run_service_replay.py` has sha256
  `b6bbf9684e6fb969b61e11c18e8df0cf3c58c7088837512e6c0be585389bce83`, the HEAD pre-image.

## Task 1 step 2: the independent re-measurement (substitute evidence iii)

- `$SP/43-14/measure/` did not exist beforehand (`ABSENT`). It was created and `measure.py` was
  copied into it. The copy's sha256 is
  `fb64c3a7d5dada5739eb9682dfceb5d00e45cfec89c0a450c19157de8345a484`.
- The copy was run through `run_in_background`, and the python exit code was 0.
- `cmp "$SP/43-14/measure_out.txt" "$SP/43-14-plan/measure_out.txt"; echo CMP=$?` prints `CMP=0`.
- `sha256sum` prints `32855fa43cfb66386f4459a26b8b48f47c1c9503cf666172c6f94f32b9f9686f`, and the
  file has 7 lines.
- The output includes both `CONTRAST` lines:
  - `CONTRAST criteria {} unchanged->False: FAILED SVC_BOUND_FILES_CHANGED_DURING_RUN cause=None ... replay_pinned=() replay_changed=('REPLAY_STOP_DIFFERS',)`
  - `CONTRAST transient unchanged->False: FAILED SVC_BOUND_FILES_CHANGED_DURING_RUN cause=None ... replay_pinned=() replay_changed=None`

## Task 1 step 3: the apply script (verbatim lines)

```
tests/test_run_service_replay.py 30757 b6bbf9684e6fb969b61e11c18e8df0cf3c58c7088837512e6c0be585389bce83
t1-leg tests/test_run_service_replay.py 35173 021c834c7b8e8af268b97d00fe2db7833cc47ec0ccfe46d13ae0d150765c9e77
t1-leg tests/test_run_service_replay.py already applied; nothing written
tests/test_run_service_replay.py 35173 021c834c7b8e8af268b97d00fe2db7833cc47ec0ccfe46d13ae0d150765c9e77
```

These are, in order: the pre-image `check`, the stage, the idempotent re-run, and the post `check`.

## Summary lines (verbatim)

| Run | File | Summary line |
|-----|------|--------------|
| node (Task 1 step 4) | `$SP/43-14/43-14-node.txt` | `1 passed in 6.16s` |
| replay single file (Task 2 step 2) | `$SP/43-14/43-14-replay.txt` | `11 passed in 16.38s` (estimate: `11 passed in 12.94s`, not edited; +3.44 s, consistent with the planner's ~3 s) |
| precommit (Task 2 step 3) | `$SP/43-14/43-14-precommit.txt` | `44 passed in 23.42s` (0 failed, 0 errors; both named nodes present in the `-rA` listing) |
| verify (Task 2 step 4) | `$SP/43-14/43-14-a.txt` | `106 passed in 58.19s` |
| gate (a) | `$SP/43-14/43-14-gate-a.txt` | `526 passed in 559.73s (0:09:19)` |
| gate (b) | `$SP/43-14/43-14-gate-b.txt` | `4 failed, 1115 passed in 6941.81s (1:55:41)` |

Gate (b) started at 2026-10-23T16:13:37Z and finished by 18:09:39Z. The pytest exit code was 1,
which the four expected failures produce. The run was judged from the summary line and the
checker, not from the exit code.

**Checker output** (`sweep_check.py <gate-b> scripts/suite_shard_tools.py`), verbatim:

```
SUMMARY 4 failed, 1115 passed in 6941.81s (1:55:41)
FAILED ['tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist']
UNEXPECTED []
ERRORS []
```

## Task 2 step 1: record checks (verbatim outputs)

- `git diff --numstat -- tests/test_run_service_replay.py` prints `77	0	tests/test_run_service_replay.py`.
- The removed-line count is `0`. The pipeline is `git diff -U0`, then `grep '^-'`, then
  `grep -v '^---'`, then `wc -l`.
- `awk 'length > 100'`, piped to `wc -l`, prints `0`.
- `grep -c "with .* as monkeypatch"` prints `0`.
- `grep -c "def test_"` prints `12`.
- The Leg 5 marker count is `1`.
- The `_bound_files_unchanged=lambda \*_arguments: False` count is `1`.
- `git diff --quiet -- src schemas docs tests/suite_estimates.json tests/suite_shards.json .gitignore pyproject.toml; echo EXIT=$?` prints `EXIT=0`.
- Lint:
  - `ruff check tests/test_run_service_replay.py` prints `All checks passed!`;
  - `ruff format --check` prints `1 file already formatted`.

## Goldens and schema (after commit A)

| File | Bytes | sha256 |
|------|-------|--------|
| `schemas/run_service_terminal_record.schema.json` | 85877 | `e1f08fb6bf692fee8b71b0894d549f6ab8ca2483f6af469a5a951a58a0dc7056` |
| `docs/demo3/FIXTURE_RUN_PACKAGE.json` | 33734 | `94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3` |
| `docs/run_service/TERMINAL_RECORD_GOLDEN.json` | 9862 | `f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874` |
| `tests/test_run_service_replay.py` | 35173 | `021c834c7b8e8af268b97d00fe2db7833cc47ec0ccfe46d13ae0d150765c9e77` |

- **`pyproject.toml`:** `git diff --quiet -- pyproject.toml; echo EXIT=$?` prints `EXIT=0`.
- After the gates, `git log -1 --format=%H` is commit A,
  `008b1051028ab260b3db6451d815bd492bba685a`.
- **Kernel-Power 506/507:** `Get-WinEvent` returned no events (`COUNT=0`). It searched the
  System log for Ids 506 and 507 from 2026-10-23T16:13Z onward. The run produced its final
  summary line, so it was not cut off.

## No RED was staged, and why

The legs pin behaviour that HEAD already has, and R43-30 forbids a source change. So there is
no pre-fix state in which leg 5 could fail. The node passed on its first run, and no RED of any
kind was staged, faked or reported. That includes import errors, attribute errors, on-disk
disarms and deliberately failing variants. The substitute evidence:

1. **(i) Leg 6, inside the test.** `_bound_files_unchanged` is rebound in memory, through
   `monkeypatch.setattr` and undone by `monkeypatch.undo()` in `residual_run`. Under that rebinding
   the criteria `{}` and transient runs seal `SVC_BOUND_FILES_CHANGED_DURING_RUN` with a null
   cause and replay `()`. Leg 5's assertions would go red on that behaviour.
2. **(ii) Leg 5 cannot pass vacuously.** A cause of `BOUND_INPUT_UNREADABLE` or
   `DOCUMENT_SCHEMA_INVALID` on a clean case arises only if the wrapper fired. The
   `_bound_files_pinned` assertion shows the restore happened.
3. **(iii) The independent re-measurement.** It is byte-identical to the planner's
   `measure_out.txt` (`CMP=0`, sha256 `32855fa4...686f`), and that includes both `CONTRAST`
   lines.

## Deviations

1. **[Run form]** The precommit run added `-rA`, so that the two named nodes can be confirmed from
   the output. This does not change what is collected or run.
2. **[Order]** This SUMMARY was written only after gate (b) finished, so no untracked file
   existed in the tree during the porcelain-sensitive DEMO-0 sweep.
3. **[Extra check]** I compared the apply script with the plan's appendix
   (`$SP/43-14/appendix_cmp.py`) because the plan makes any difference a developer stop. Both
   texts are equal.

Apart from these, the plan was executed exactly as written.

## Supersedes (no old file edited)

| Reference | Was | Now |
|-----------|-----|-----|
| `43-13-PLAN.md` T-43-87 (mitigate) | the mid-run-change-then-refusal class reads as closed | It is closed for a change that persists to the handler's recheck. A change restored before the recheck, or a transient read failure, is the accepted residual T-43-95 (R43-30), pinned by legs 5 and 6. |
| `43-REVIEW-GAPCLOSURE-3.md` GC43C-WR-01 Option A, "Add T-43-9x" | row id unassigned | T-43-95 |
| `43-REVIEW-GAPCLOSURE-3.md` GC43C-WR-01 Option A snippet | one variant | five variants with the full record shape and both trees, plus contrast leg 6 |

## Deferred and unruled

- GC43C-IN-01, GC43C-IN-02, GC43C-IN-03 (R43-31: deferred, unruled; no disposition).
- GC43B-IN-01, GC43B-IN-02 (no disposition).
- CR43-07, CR43-08, CR43-09, CR43-10, CR43-11 (no disposition).
- GC43-IN-05, GC43-IN-06, GC43-IN-07, GC43-IN-08 (no disposition).

## Self-Check: PASSED

- Commit `008b105102` exists on HEAD with exactly one path, at `77	0`.
- The file digest equals the ground truth, and the schema and goldens are byte-identical.
- All scratch evidence files named above exist under `$SP/43-14/`.
- This SUMMARY is left uncommitted, as the plan requires.
