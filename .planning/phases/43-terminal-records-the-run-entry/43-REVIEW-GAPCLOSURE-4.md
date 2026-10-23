---
phase: 43-terminal-records-the-run-entry
reviewed: 2026-10-23T00:00:00Z
depth: deep
files_reviewed: 1
files_reviewed_list:
  - tests/test_run_service_replay.py
findings:
  critical: 0
  warning: 0
  info: 4
  total: 4
status: issues_found
---

# Phase 43: Code Review Report (round 5, gap closure 4, prefix GC43D-)

**Reviewed:** 2026-10-23
**Depth:** deep
**Files Reviewed:** 1
**Status:** issues_found (Info only)

**Scope.** Exactly the diff of commit `008b105102` against base `fb76972deb`:
`tests/test_run_service_replay.py`, numstat `77 0`. Legs 5 and 6 are appended to
`test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run` (:607-683). The git-log
fallback was not used. Read for cross-reference only, not reviewed as scope: `43-REVIEW-GAPCLOSURE-3.md`
§ GC43C-WR-01, `43-RULINGS-REVIEW.md` § R43-30/R43-31, `43-14-PLAN.md` threat register (:608-635),
`src/hayes_verify/run_service_entry.py` (:343-380, :720-775, :828-960),
`src/hayes_verify/demo3_fixture_run.py` (:160-187, :250-262, :324-339, :509-558) and
`tests/test_run_service_entry.py` (`_UNIQUE`, `_case`, `_run`).

## Summary

GC43C-WR-01 is **CLOSED as ruled (R43-30)**. The accept row T-43-95 sits in the last
`<threat_model>` block of `43-14-PLAN.md` (:622, block :608-635). Its Disposition is `accept`, and
it carries the ruled rationale: "a transient or restored change leaves no trace any check can see,
and the record is honest about demo3's refusal". It also names both pinning legs. Leg 5 pins the
measured outcome for all four variants the round-4 review reproduced (criteria `{}`, criteria
`not json`, design record `{}`, package schema `{"type": "array"}` while `_document_valid` reads it),
plus the transient read failure. The outcome pinned is FAILED `SVC_FIXTURE_ASSEMBLY_REFUSED`, demo3's
cause, exit 31, `0007-FAILED.json`, no package, `_checker == ()`, a pinned tree after the run, and
`REPLAY_STOP_DIFFERS` over both the pinned and the changed tree.

Reproduced: the node passes (`1 passed in 11.15s`, by node id, venv interpreter).

The diff removes 0 lines and edits no existing assertion. `ruff check` and `ruff format --check`
pass on the file alone. No line is over 100 characters. There is no `with ... as monkeypatch:`, and
nothing is written on disk outside `tmp_path`.

No Critical and no Warning findings. Four Info items concern how precisely the leg-6 contrast and
the descriptions match what they claim.

GC43C-IN-01..IN-03 remain deferred and unruled (R43-31). This diff does not touch them, and this
review does not re-probe them.

## Closure table

| ID | Verdict | Evidence | Attack tried and result |
|----|---------|----------|-------------------------|
| GC43C-WR-01 | **CLOSED as ruled (R43-30, "Accept + pin test (Recommended)")** | T-43-95 `43-14-PLAN.md:622`: `accept`, ruled rationale, "Test and record only; no src change" honoured (diff touches only the test file). Leg 5 `test_run_service_replay.py:607-669`: 5 residuals (:647-653), i.e. the review's 4/4 table plus the transient `PermissionError`. Each is asserted FAILED / `SVC_FIXTURE_ASSEMBLY_REFUSED` / exit 31 / cause / `EVALUATING` / `0007-FAILED.json` / no package / `_checker == ()` / `_bound_files_pinned` True / replay `STOP_DIFFERS` pinned. For the 4 file variants, replay is also `STOP_DIFFERS` over the changed tree (:664-668). Leg 6 (:670-683) is the in-memory contrast. | **Vacuity of leg 5:** if the wrapper never fires, a clean run seals `SEALED` (probe: `clean run: SEALED None`), which leg 5 would reject at :656-657. The only source of `BOUND_INPUT_UNREADABLE` / `DOCUMENT_SCHEMA_INVALID` on a clean tree is the wrapper. Both seams are reached through module globals (`_bound_inputs_readable` calls `_read_bound_inputs` by global name, and `_refuse_unless` looks predicates up in `namespace`), so `setattr` on the module takes effect. **Restore not happening:** a persisting change makes the R43-26 recheck at `run_service_entry.py:741` seal `SVC_BOUND_FILES_CHANGED_DURING_RUN` (leg 1 proves this), so :657 and :662 would go RED. **Wrong envelope:** the envelope asserts come from the run just returned by `residual_run`, and the `state` comes from `_sealed_state` on the same `run_id`. Each `_case` gets a fresh `case{N}` from the shared `itertools.count` `_UNIQUE`, so no two runs share a store. **Changed-tree replay:** `STOP_DIFFERS` is reached through the bound-file chain at `run_service_entry.py:922-925`. All five changed files are in `PINNED_BOUND_FILE_SHA256S`, so this holds for the schema variant too. |
| GC43C-IN-01, IN-02, IN-03 | **Deferred, unruled (R43-31). Unchanged** | Not in the diff. | Not re-probed. |

## Adversarial checks (task 2)

- **Monkeypatch discipline.** `residual_run` (:627-641) calls `monkeypatch.setattr` on the fixture
  parameter and calls `monkeypatch.undo()` straight after `_run`. Leg 6's disarm is
  `_bound_files_unchanged=lambda *_arguments: False`, applied in memory through the same path. It
  is never on disk and never `with ... as monkeypatch:` (grep count 0).
- **Leaks.** Every earlier leg in the function ends with `undo()`. So at :611-612,
  `original_read` and `original_valid` capture the real functions: leg 1-4 patched only
  `build_document` and `_bound_files_unchanged`. Replay calls run after `undo()`. If `_run` raised,
  the undo at :640 would be skipped, but the pytest fixture teardown undoes it at test end. Nothing
  is module-level, so no other test can see a patch.
- **Disk isolation.** Every write targets `repository_root / "docs" / "demo3" / name` under a fresh
  `tmp_path/case{N}`. The `restoring` wrapper restores in `finally`. The changed-tree replay leg
  restores at :668. If an assertion fails before the restore, only that test's `tmp_path` keeps the
  change.
- **No weakening.** Numstat `77 0`. Legs 1-4 and every other test are byte-identical.

## Info

### GC43D-IN-01 (Info): leg 6's contrast holds even when demo3 never refuses, so it does not show which path it went through

**File:** `tests/test_run_service_replay.py:670-683`
**Issue.** The comment says the contrast shows that "the same runs seal the bound-file stop". But
`_bound_files_unchanged` forced to `False` produces `SVC_BOUND_FILES_CHANGED_DURING_RUN` with a null
cause, and replay `()`, on **both** handler paths:

- the refusal recheck (`run_service_entry.py:741`);
- the success-path recheck (`:756-765`).

Reproduced in memory
(`C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\d8ab641d-c3cd-4009-90f6-6d8560686b17\scratchpad\43-review-r5\probe_leg6.py`):
an identity wrapper, which never makes demo3 refuse, gives `SVC_BOUND_FILES_CHANGED_DURING_RUN None`
and replay `()`. Leg 6's two assertions do exactly the same with no wrapper at all.

So leg 6 on its own does not prove that its runs went through the refusal path. This hides no
regression today, because leg 5 uses the same wrappers and fails if they stop firing. It is a gap
in the contrast's self-evidence, not a coverage gap.

**Fix (additive, needs no ruling to be safe).** Assert that demo3 refused inside the leg-6 runs. For
example, wrap `build_document` with `_Counting` around the `_run` and assert
`counting.refusals == ["BOUND_INPUT_UNREADABLE"]`. This needs `residual_run` to accept the counter,
or the leg to inline the setup.

### GC43D-IN-02 (Info): leg 6 contrasts only 2 of the 5 residuals; the `_document_valid` seam has no contrast

**File:** `tests/test_run_service_replay.py:673`
**Issue.** `(residuals[0], residuals[3])` covers one `_read_bound_inputs` plant and the transient
failure. It does not cover the schema variant through `_document_valid`, which reaches the refusal
from a different `_refuse_unless` call (`demo3_fixture_run.py:553-558`). Leg 5 still pins that
variant's outcome. Only the "leg 5 tells the residual apart" contrast is unproven for it.
**Fix.** Iterate leg 6 over all of `residuals`.

### GC43D-IN-03 (Info): leg 5 asserts `_bound_files_pinned`, not the predicate the handler consults

**File:** `tests/test_run_service_replay.py:662`
**Issue.** The comment says "the handler's recheck saw no change". The handler's recheck is
`_bound_files_unchanged`, which is `_first_refusal(_RUN_BOUND_FILE_CHECKS, …)`. Today
`_RUN_BOUND_FILE_CHECKS` holds only `_bound_files_pinned` (`run_service_entry.py:231-233`), so the
two agree. If the chain gains a check, the assertion would keep passing while it no longer
describes the handler.
**Fix.** Assert `entry._bound_files_unchanged(repository_root)`, or assert both.

### GC43D-IN-04 (Info): the test's name and docstring still describe only the R43-26 behaviour

**File:** `tests/test_run_service_replay.py:523-531`
**Issue.** The test is named `..._seals_changed_during_run`, and its docstring describes legs 1-4.
Legs 5-6 now pin the opposite sealed reason (`SVC_FIXTURE_ASSEMBLY_REFUSED`) for the
restored/transient residual. The leg-5 comment (:607-610) carries the explanation, so a reader can
find it. The 0-removed-lines discipline explains why the docstring was left alone.
**Fix.** When the docstring is next edited under a ruling, add one sentence naming T-43-95 and legs
5-6.

---

_Reviewed: 2026-10-23_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
