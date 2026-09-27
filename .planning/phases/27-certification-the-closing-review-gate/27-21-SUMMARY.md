---
phase: 27-certification-the-closing-review-gate
plan: 21
subsystem: testing
tags: [certification, gap-closure, gc2-wr-03, t-27-148, demo1a, r27-06, autocrlf]

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate (27-18)
    provides: "the working-tree-bytes control (line 383, WR-08 design decision 1) and the
      fresh-index diff control (line 480, WR-08 design decision 7) this plan replaces exactly two
      lines of, under the developer's ruling R27-06 (B)"
provides:
  - "GC2-WR-03 fixed under R27-06 (B): the two DEMO-0 load-bearing controls no longer depend on
    generated/demo/demo_0_external_target_criteria.json being a CRLF working copy. On an LF
    checkout neither goes red; on any checkout each still fails when the core.autocrlf=true pin is
    removed"
  - "_crlf_pin_control_problems (design decision 1) synthesizes CRLF bytes from the pinned v3.0
    blob and proves the autocrlf pin load-bearing via four mutants of the module-global
    _hash_object_of_bytes; _working_tree_eols and _false_pinned_exit_must_be_nonzero (design
    decision 2) derive line 480's expectation from a real git ls-files --eol listing instead of an
    unconditional != 0"
  - "_scratch_tree_demo0_diff_exit (design decision 3, the reviewer's own recommended fix) proves
    the diff pin load-bearing in a scratch work tree outside REPO_ROOT on any checkout"
  - "Exactly two pre-existing lines replaced (old 383, old 480); Counter-multiset check prints
    2 True; numstat against 27-21 BASE shows 2 deleted in the governance file and nothing in the
    gate-record file"
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Checkout-independent controls derived from the pinned v3.0 blob or a scratch work tree,
      never from the working tree's own line endings (design decisions 1-3)."
    - "Module-global indirection for mutation testing (design decision 4):
      _crlf_pin_control_problems calls the module-global _hash_object_of_bytes unqualified, so
      monkeypatch.setitem(globals(), ...) can swap it for a mutant and monkeypatch.undo() restores
      it, proving the pin still matters without ever writing a git object."
    - "Honest limit, disclosed not widened (design decision 7): the derived rule counts only
      w/crlf; a w/mixed or w/none copy fails closed rather than being covered."

key-files:
  created: []
  modified:
    - tests/test_demo1a_phase27_governance.py
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "Only the two pre-registered lines are removed (design decision 5): old line 383's
    autocrlf=\"false\" != pinned_blob assertion and old line 480's autocrlf=\"false\" != 0
    assertion. Both docstrings and every other leg of both tests stay byte-identical (design
    decision 6), disclosed as stale wording below rather than edited, because editing either
    docstring would widen the removed set beyond R27-06 (B)'s authorisation."
  - "No agent judgement on whether the change weakens anything (R27-06 (B), design decision 5).
    This SUMMARY describes the change only as replacing two checkout-dependent controls with
    checkout-independent ones."
  - "One non-BASE naming fix, disclosed: a local variable this plan itself introduced in Task 1
    (test_the_working_tree_eol_parse_fires_on_planted_listings's first leg) was renamed from
    `eols` to `all_lf_eols` in Task 2, to make
    grep -c '_false_pinned_exit_must_be_nonzero(eols)' read the pre-registered `1` instead of `2`.
    27-21 BASE never contained this line, so G11's stop rule does not apply; nothing at BASE was
    touched."

requirements-completed: [CERTIFY-03]

# Metrics
duration: ~35min
completed: 2026-09-27
---

# Phase 27 Plan 21: GC2-WR-03 -- Checkout-Independent DEMO-0 Pin Controls (R27-06)

**Under the developer's ruling R27-06, GC2-WR-03 is fixed: the two DEMO-0 load-bearing controls in
`tests/test_demo1a_phase27_governance.py` that plans 27-13 and 27-18 introduced no longer depend on
`generated/demo/demo_0_external_target_criteria.json` being a CRLF working copy. Exactly the two
pre-registered pre-existing lines (old 383, old 480) were removed -- Counter-multiset check prints
`2 True`, numstat shows `2` deleted in the governance file and nothing in the gate-record file.**

## R27-06, verbatim (`27-CLOSE-RULINGS.md`, commit `fd727ac77b`)

> For  P23-5: send to me: omack@twgglobal.com   Then Design, code adm test a fix for: GC2-WR-03,

Scope note (B), orchestrator, not part of the ruling: GC2-WR-03 is authorised for a fix, which
alters controls plan 27-18 introduced in `tests/test_demo1a_phase27_governance.py`; the fix is
scoped to that finding. This plan implements (B). P23-5's recipient (`omack@twgglobal.com`) is
recorded only in R27-06 itself; no agent sent the EMS authority request register or anything else.

## Performance

- **Duration:** ~35 min (HEAD at dispatch `0a37c88de6`, Task 1 commit `bdefaaba53`, Task 2 commit
  `cdbba36ff7`, Task 2 follow-up `27d88117e4`)
- **Started / Completed:** 2026-09-27 (UTC)
- **Tasks:** 2
- **Files modified:** 2 (plus this SUMMARY)

## Accomplishments

### Task 1 -- RED: pre-register the removed set, reproduce both defects, add stubbed controls

**Removed-line set pre-registered before any removal** (design decision 5), verbatim, with leading
spaces intact:

```text
BEGIN EXPECTED-REMOVED 27-21
    assert _hash_object_of_bytes(data, path=path, autocrlf="false") != pinned_blob
        assert _pinned_demo0_diff_exit(index_file=index_file_false, autocrlf="false") != 0
END EXPECTED-REMOVED 27-21
```

`grep -n 'autocrlf="false"'` confirmed these were exactly lines 383 and 480 before any edit.

**Both defects reproduced out of tree** (`p2721_red.py`, session scratchpad), executor-measured,
matching the planner's `<measured_ground_truth>` exactly:

- **(a) Old leg-383 statement**, against the v3.0 LF bytes of the criteria file:
  `pinned_blob=9be5952caf36c3b7b1ec71a3c1d2cace75acd585`,
  `false_hash=9be5952caf36c3b7b1ec71a3c1d2cace75acd585` -- equal, so the old
  `assert ... != pinned_blob` raises `AssertionError`. The v3.0 LF bytes hash to the v3.0 blob
  under `false` too, which is the defect.
- **(b) Old leg-480 expectation**, against a planted all-`w/lf` listing: the derived expectation
  (design decision 2) on this listing is `== 0`; the old unconditional `!= 0` would be wrong on
  exactly this state.
- **(c) LF scratch work tree outside `REPO_ROOT`**, `false`-pinned fresh-index diff exit: `0`. The
  old unconditional `!= 0` fails when this is `0`.

**Appended, additions only**, after the file's then-current last line: the 27-21 banner;
`_DEMO0_CRLF_CONTROL_PATH`; `_scratch_tree_demo0_diff_exit` in full (design decision 3, the
reviewer's own recommended fix); three RED stubs (`_crlf_pin_control_problems` returns `[]`,
`_working_tree_eols` returns `{}`, `_false_pinned_exit_must_be_nonzero` returns `True`, per G8);
three new tests. No pre-existing line changed (`0` deleted, pre-commit numstat).

**RED, verbatim:**

    2 failed, 29 passed in 21.15s
    EXIT=1

-- **exactly the plan's pre-registered figure.** Governance file `13 passed, 2 failed`; the other
two files `8` and `8`. Both failures are `AssertionError`s, never `NameError`s (G8):

    FAILED tests/test_demo1a_phase27_governance.py::test_the_working_tree_eol_parse_fires_on_planted_listings
    E       AssertionError: assert {} == {'docs/demo/D...n': 'lf', ...}

    FAILED tests/test_demo1a_phase27_governance.py::test_the_synthesized_crlf_control_holds_and_fails_without_the_pin
    E       AssertionError: []

`test_the_false_pinned_demo0_diff_is_load_bearing_in_a_scratch_work_tree` passed at RED, because
its wrapper (`_scratch_tree_demo0_diff_exit`) was written in full, not stubbed.

### Task 2 -- GREEN: implement the three stubs, replace exactly lines 383 and 480

**The two removed lines and their replacements, quoted in full:**

Old line 383, removed:

    assert _hash_object_of_bytes(data, path=path, autocrlf="false") != pinned_blob

Replaced in place (line 382 and the docstring untouched, design decision 6):

    # 27-21, R27-06 (B), GC2-WR-03: the working-tree-bytes `false` leg above depended on the
    # checkout's own CRLF copy; this leg is checkout-independent, derived from the v3.0 blob.
    assert _crlf_pin_control_problems(path) == []

Old line 480, removed:

    assert _pinned_demo0_diff_exit(index_file=index_file_false, autocrlf="false") != 0

Replaced in place, inside the same `with` block, after the unchanged
`assert Path(index_file_false).exists()` (every other leg of that test, including its docstring,
untouched):

    # 27-21, R27-06 (B), GC2-WR-03: the unconditional `!= 0` above depended on the checkout's
    # own CRLF copy; the expectation below is derived from the working tree's measured state.
    eols = _working_tree_eols(
        _git_text(["ls-files", "--eol", "--", "generated/demo", "docs/demo"])
    )
    assert sorted(eols) == list(_demo0_v3_0_tracked_paths())
    exit_false = _pinned_demo0_diff_exit(index_file=index_file_false, autocrlf="false")
    if _false_pinned_exit_must_be_nonzero(eols):
        assert exit_false != 0
    else:
        assert exit_false == 0

**GREEN, verbatim (both runs identical after the variable-rename fix below):**

    31 passed in 23.40s
    EXIT=0

-- **exactly the plan's pre-registered figure** (`31 passed`, `EXIT=0`; per file `15`, `8`, `8`).

**Counter-multiset removed-line check:**

    2 True

Exit `0`. Exactly the two pre-registered lines (old 383, old 480) were removed, and nothing else.

**Numstat against `27-21 BASE`** (`0a37c88de6ac1fa524ebabf9062729cb01b12e1f`), taken after the
Task 2 commit:

    327	2	tests/test_demo1a_phase27_governance.py

`2` deleted. `tests/test_demo1a_certification_gate_record.py` prints no line, because it is
untouched.

**Confirm script (`p2721_confirm.py`, session scratchpad), executor-measured:**

    real: []
    (a) unpinned: ['autocrlf=true: the pinned hash of generated/demo/demo_0_external_target_criteria.json does not match the v3.0 blob']
    (b) always true: ['autocrlf=false: generated/demo/demo_0_external_target_criteria.json matches the v3.0 blob -- the pin is not load-bearing']
    (c) always false: ['autocrlf=true: the pinned hash of generated/demo/demo_0_external_target_criteria.json does not match the v3.0 blob']
    (d) returns blob: ['autocrlf=false: generated/demo/demo_0_external_target_criteria.json matches the v3.0 blob -- the pin is not load-bearing', 'one-byte change under autocrlf=true: generated/demo/demo_0_external_target_criteria.json still matches the v3.0 blob', 'one-byte change under autocrlf=false: generated/demo/demo_0_external_target_criteria.json still matches the v3.0 blob']
    real (after mutants restored): []
    real listing predicate: True
    planted all-w/lf predicate: False

The real helper gives `[]`; each of mutants (a)-(d) gives a non-empty list (matching design
decision 4's per-mutant requirement exactly); the real listing's predicate is `True` (the criteria
file is still `w/crlf`); the planted all-`w/lf` listing's predicate is `False`.

**Frozen-record check:**

    git diff --quiet 0a37c88de6ac1fa524ebabf9062729cb01b12e1f HEAD -- docs generated/demo tests/test_demo1a_certification_gate_record.py .planning/phases/27-certification-the-closing-review-gate/27-CLOSE-RULINGS.md .planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md .planning/phases/27-certification-the-closing-review-gate/27-SECURITY.md; echo "EXIT=$?"

-> `EXIT=0`. `git ls-files --eol -- generated/demo docs/demo` is byte-identical to Task 1's
listing; the criteria file is still `i/lf w/crlf`. `git config --local --get core.autocrlf` ->
`false`, unchanged throughout. Porcelain `265` at finish. `evidence/` absent throughout. No CR
byte in either edited file (`0` both times). No stray `.venv` python process at any check (G1
probe `0` every time).

**Net new tests: 3** -- exactly the planner's figure.

## Net Effect

GC2-WR-03 is fixed as R27-06 (B) authorises. This plan describes the change only as **replacing
two checkout-dependent controls with checkout-independent ones**; it records no agent judgement on
whether that weakens anything -- that judgement belongs to the developer. T-27-148
(`27-21-PLAN.md`'s own threat register) supersedes `27-SECURITY.md`'s W-3 as it bears on T-27-88
and T-27-117; `27-SECURITY.md` itself is not edited by this plan, and a later audit re-reads it.

## Task Commits

Each task was committed atomically:

1. **Task 1: RED checkout-independent DEMO-0 pin controls** - `bdefaaba53` (test)
2. **Task 2: GREEN checkout-independent DEMO-0 pin controls replace lines 383 and 480** -
   `cdbba36ff7` (test)
2a. **Task 2 follow-up: numstat confirms exactly 2 deleted** - `27d88117e4` (docs, ledger only)

**SUMMARY commit:** committed separately, alone -- this plan's objective withholds
STATE.md/ROADMAP.md/REQUIREMENTS.md/27-SECURITY.md/27-CHECKPOINT-DEMO1B-GATE.md/
27-REVIEW-PACKET.md/27-CLOSE-RULINGS.md/docs/src/schemas updates and every `gsd-sdk`
state/roadmap/requirements/phase helper call.

## Files Created/Modified

- `tests/test_demo1a_phase27_governance.py` -- `_DEMO0_CRLF_CONTROL_PATH`,
  `_scratch_tree_demo0_diff_exit`, `_crlf_pin_control_problems`, `_working_tree_eols`,
  `_false_pinned_exit_must_be_nonzero`; three new tests; exactly two pre-existing lines (old 383,
  old 480) replaced in place. `2` deleted against `27-21 BASE`.
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` -- two new
  sections (`## 27-21 Task 1`, `## 27-21 Task 2`) plus the Task 2 follow-up subsection,
  append-only.

## Decisions Made

See key-decisions above: exactly the two pre-registered lines removed (design decision 5); both
docstrings kept byte-identical, disclosed as stale rather than edited (design decision 6); no
agent judgement on whether the fix weakens anything (R27-06 (B)); the one non-BASE variable rename
disclosed below.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking issue] Renamed a Task-1-added local variable to satisfy a Task 2
acceptance criterion**
- **Found during:** Task 2, after the first GREEN run.
- **Issue:** The plan's Task 2 acceptance criteria require
  `grep -c '_false_pinned_exit_must_be_nonzero(eols)' tests/test_demo1a_phase27_governance.py` to
  print `1`. Task 1's own new test
  (`test_the_working_tree_eol_parse_fires_on_planted_listings`) used the local variable name
  `eols` for its first leg's planted-listing result and called
  `_false_pinned_exit_must_be_nonzero(eols) is False` there too, so the grep read `2` before this
  fix.
- **Fix:** Renamed that one local variable, in Task 1's own already-committed test, from `eols` to
  `all_lf_eols` (and its one use). This is not a line present at `27-21 BASE` -- the Counter-
  multiset check's `old` side (`git show <BASE>:<path>`) never contained this line, so G11's stop
  rule and design decision 5's pre-registration do not apply to it. The Counter-multiset check was
  re-run after the fix and still printed `2 True`; the full verify command was re-run and still
  gave `31 passed`, `EXIT=0`.
- **Files modified:** `tests/test_demo1a_phase27_governance.py`.
- **Commit:** `cdbba36ff7` (folded into Task 2's GREEN commit, since Task 1's commit was not
  amended).

## Issues Encountered

None beyond the variable-rename fix noted above.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

GC2-WR-03 is closed under R27-06: neither DEMO-0 control depends on the CRLF working copy any
more. On an LF checkout neither control goes red; on any checkout the hash control and the
scratch-tree diff control still fail when the `core.autocrlf=true` pin is removed (mutants (a)-(d)
and the scratch-tree LF/CRLF legs). `docs/`, `generated/demo`, the rulings, the gate record,
`27-SECURITY.md` and `core.autocrlf` are all unchanged.

## Carried

Disclosed and not implemented, per this plan's own `<output>` spec. None of these is re-ruled,
authored, or inferred here -- each is a verbatim carry-forward, except that GC2-WR-03 itself is now
**closed** by this plan and is removed from the carried list below (it is no longer carried):

- **Design decision 7's `w/mixed` limit (T-27-154, accept).** The orchestrator's derived rule
  counts only `w/crlf`. A `w/mixed` or `w/none` working copy of an LF blob under `false` would
  read non-zero while the derived expectation says `== 0`; the leg would go red, which fails
  closed on a DEMO-0 working copy that is itself anomalous. Disclosed, not widened.
- **The stale docstring sentences (T-27-155, accept).** Both edited tests' docstrings still
  describe the replaced working-tree controls: 27-13's docstring still says "the criteria file's
  raw bytes ... fed through `hash-object --stdin` under explicit `true` and explicit `false`, must
  disagree with each other", and 27-18's still says "the same scratch index under
  `autocrlf=false` does not" read `0`. Editing either would widen the removed set beyond design
  decision 5's pre-registration, so new comment lines at each replacement point to 27-21 instead.
- **The ambient `test_no_demo0_artifact_has_changed_since_v3_0` (WR-08), carried by design.**
  Still depends on the index stat cache and the ambient, untracked `core.autocrlf` value; the
  pinned-clean-filter tests exist beside it as the effective, stat-cache-independent check.
- **W-2 (T-27-51 rationale, `27-SECURITY.md`).** The accept rationale says each modified-test
  statement is "the agent's judgement, labelled as such"; no such label exists in either
  measurement record. Unchanged; not in this plan's scope.
- **GC2-IN-01, GC2-IN-02, GC2-IN-03.** Unchanged from 27-18-SUMMARY.md's and 27-19-SUMMARY.md's
  own carries.
- **`expected_passed_not_smaller`.** No ledger text binds it as a checkable token. Unchanged.
- **Everything 27-18-SUMMARY.md and 27-19-SUMMARY.md § Carried list**, unchanged: round-1
  IN-01..IN-05 and IN-07 (`27-REVIEW.md`); WR-09's clean-run half; GC-IN-01, GC-IN-04, GC-IN-05,
  GC-IN-06, GC-IN-08 from `27-REVIEW-GAPCLOSURE.md`; the 27-18 helpers' own weak
  (substring-test) legs, superseded in effect only by the 27-19 strict helpers; the quoted,
  unrecommended GC-IN-03/GC-IN-07 developer observations.
- **`_prediction_outcome_problems` and T-27-146 (accept), from 27-20-SUMMARY.md's own carry.**
  Still unbounded/unproven as 27-20 disclosed; out of this plan's scope.

It also records that P23-5's recipient (`omack@twgglobal.com`) is recorded only in R27-06 itself,
and that no agent sent the EMS authority request register or anything else.

## Threat Flags

None beyond this plan's own threat register (T-27-148 through T-27-156, all disposed in
27-21-PLAN.md's `<threat_model>`). Every new function is a pure helper
(`_working_tree_eols`, `_false_pinned_exit_must_be_nonzero`) or a read-only-git wrapper
(`_crlf_pin_control_problems`, `_scratch_tree_demo0_diff_exit`) applied to the pinned `v3.0` blob,
a caller-supplied listing, or a scratch work tree/index outside `REPO_ROOT`; no new network
endpoint, auth path, or schema change at a trust boundary is introduced.

## Self-Check: PASSED

- FOUND: `tests/test_demo1a_phase27_governance.py` (`def _crlf_pin_control_problems` present,
  real body, not the RED stub)
- FOUND: `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md`
  (`## 27-21 Task 2` present)
- FOUND commit `bdefaaba53` (Task 1, RED)
- FOUND commit `cdbba36ff7` (Task 2, GREEN)
- FOUND commit `27d88117e4` (Task 2 follow-up, numstat)

---
*Phase: 27-certification-the-closing-review-gate*
*Completed: 2026-09-27*

## 27-21 follow-up (orchestrator) -- GC4-WR-01 closed

The confirmation review 27-REVIEW-GAPCLOSURE-4.md (901bb6acab) closed GC2-WR-03 (0 Critical, no
new fail-open) and found GC4-WR-01: the pin-dependence proof ran on a copy of the diff helper, so
removing `-c core.autocrlf=<autocrlf>` from the real `_pinned_demo0_diff_exit` turned no test red
on an LF checkout. Because the developer asked for this fix to be designed, coded and tested
(R27-06), the orchestrator closed it rather than carrying it:
- RED 50f836e95e: `test_the_real_pinned_diff_helper_keeps_its_autocrlf_pin` with a stub
  `_pin_argv_problems` returning `[]` -- `1 failed` (`E       assert [] != []`).
- GREEN f-commit after it: `_pin_argv_problems` parses the file with `ast` and requires every
  `subprocess.run` argv literal in the named function to carry `"-c"` immediately followed by the
  f-string `core.autocrlf={autocrlf}`. First GREEN attempt read `1 failed, 31 passed`: the test's
  own mutants replaced the first occurrence of the pin text in the whole file (line 318, another
  helper), not the target; corrected to edit only the target function's text. Final:
  `32 passed` (governance 16, phase governance 8, line length 8), EXIT=0.
- Existing lines: vs 27-21 BASE 0a37c88de6 the file still shows exactly 2 deleted (the R27-06
  lines); the 7 lines changed after the RED commit were all lines that commit added.
Carried: GC4-IN-01 (stale docstrings, T-27-155), GC4-IN-02 (`w/mixed`/missing fail closed,
T-27-154), GC4-IN-03 (CR-free-blob assumption asserted elsewhere; one tautological assertion).
