---
phase: 27-certification-the-closing-review-gate
plan: 12
subsystem: testing
tags: [pytest, subprocess, monkeypatch, certification, T-1-28]

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate
    provides: "27-11's ruling-history/options/table/packet-bar controls (CR-04/CR-05, WR-05/WR-06, R27-03 (2))"
provides:
  - "main() in tests/test_demo1a_certification_replay.py refuses a shadowed hayes_verify (T-1-28), an empty scenario set, an unsealed scenario and a record-reported outside origin -- R27-01 (a) and (b), implemented and proven RED-first against the real defects"
  - "WR-01: a genuine unplanted/planted non-reproduction control, replacing the vacuous one the review found"
  - "WR-07: main()'s own test patches through main.__globals__ without raising=False, with its own RUN_OUTPUT_ROOT redirect"
  - "The re-certification window (27-10 § G5) opened: two named tests fail until 27-14 re-certifies"
affects: ["27-14", "27-15", "27-16", "27-17"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Real subprocess shadow reproduction: a genuine PYTHONPATH-shadowed copy of src/hayes_verify + schemas/, run via sys.executable -c, never a simulated origin check"
    - "main.__globals__ item-patching (monkeypatch.setitem) instead of raising=False attribute-patching, for a module executed as a script"

key-files:
  created: []
  modified:
    - tests/test_demo1a_certification_replay.py
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "main()'s origin check runs before calling run_certification_replay at all, so a shadowed interpreter never even attempts a replay (design decision 2)"
  - "run_certification_replay computes all_reproduce once, after the loop, as bool(scenarios) and all(...); main() separately checks per-scenario sealed and the record's own origin flag"
  - "The zero-scenario record in the pre-existing main() test is R27-01 clause (b)'s own defect shape, so rebuilding it as three reproducing/sealed scenarios is that clause's fix, not an unruled relaxation (design decision 3)"
  - "WR-07's raising=False removal has no failing-first control -- disclosed, not proven, because it removes a fail-open path no test can observe passing/failing"

requirements-completed: [CERTIFY-01, CERTIFY-03]

# Metrics
duration: 35min
completed: 2026-09-26
---

# Phase 27 Plan 12: R27-01's replay-driver fix (CR-03), WR-01, WR-07 Summary

**`main()` in `tests/test_demo1a_certification_replay.py` now refuses a shadowed `hayes_verify`, an empty scenario set, an unsealed scenario and a record-reported outside origin -- each proven RED-first against the actual defect, with the pre-registered 13-line removal set verified byte-for-byte.**

## Performance

- **Duration:** ~35 min
- **Started:** 2026-09-26T16:00:00Z
- **Completed:** 2026-09-26T16:55:00Z
- **Tasks:** 2 completed
- **Files modified:** 2 (`tests/test_demo1a_certification_replay.py`, the phase ledger)

## Accomplishments

- R27-01 (a): `main()` exits non-zero when `hayes_verify.__file__` does not resolve under this
  repository's `src/`, proven against a real subprocess shadow (a copy of `src/hayes_verify` and
  `schemas/` placed first via `PYTHONPATH`) -- never a simulation.
- R27-01 (b): `main()` exits non-zero when the scenario count is zero, proven against the real
  `run_certification_replay` run over zero scenarios.
- Two more of `main()`'s own refusal branches closed and proven: an unsealed scenario, and a
  record that itself reports an outside origin -- `all_reproduce` alone is no longer enough.
- WR-01: the non-reproduction negative control now proves what it claims to. A new unplanted
  control (the golden-only amendment stripped, no marker) reproduces every golden; the planted
  control (same strip, marker appended) reproduces none.
- WR-07: the pre-existing `main()` test's `raising=False` patch mechanism replaced with
  `monkeypatch.setitem(main.__globals__, ...)`, with its own `RUN_OUTPUT_ROOT` redirect.
- Every pre-existing `assert` line in the file is unchanged. The multiset of pre-existing
  non-assert lines removed equals exactly the 13-line block pre-registered in Task 1, checked by
  script (`13 True`).

## R27-01 RED lines

The two RED lines R27-01 requires this SUMMARY to quote (from Task 1's ledger section, verbatim
`E ` lines):

- **(a), the shadow import** -- `test_main_exits_non_zero_under_a_shadowed_hayes_verify`:

      E       assert 0 != 0

  (`completed.returncode` was `0`: today's `main()`, run under a real subprocess shadow of
  `src/hayes_verify` and `schemas/`, called the fake replay and returned `0` without ever
  checking the origin.)

- **(b), the empty scenario set** -- `test_main_exits_non_zero_on_an_empty_scenario_set`:

      E       assert 0 != 0

  (`main([])` returned `0` over `CERTIFICATION_REPLAY_SCENARIOS = ()`: `all_reproduce` started
  `True` and the loop never ran, so zero scenarios read as a pass.)

## Task Commits

Each task was committed atomically:

1. **Task 1: RED** - `5cf40b7347` (test) -- seven new tests plus the `_without_golden_known_
   limitations` G8 stub; `6 failed, 5 passed`; `0` deleted.
2. **Task 2: GREEN** - `da2086797c` (fix) -- `main()`/`run_certification_replay` fixed per R27-01;
   WR-01's stub replaced with the real strip; WR-07 applied to the pre-existing `main()` test;
   `11 passed` (replay file solo), `2 failed` elsewhere (both the pre-registered G5 window);
   removed-set check prints `13 True`.

_Plan metadata (this SUMMARY and its self-check): committed separately, alone._

## Files Created/Modified

- `tests/test_demo1a_certification_replay.py` -- seven new tests, the `_without_golden_known_
  limitations` helper, `main()`'s origin-first refusal and composite pass check,
  `run_certification_replay`'s single-pass `all_reproduce`, and the pre-existing `main()` test
  rebuilt per WR-07/design decision 3.
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` -- Task 1 and
  Task 2 ledger sections: baselines, the pre-registered removed-line block, RED/GREEN summary
  lines, the removed-set check's output, and the 13-line before/after table below.

## Removed lines, replacements, grouped by cause

Per `27-12-PLAN.md`'s `<output>` spec: the 13 pre-existing lines this plan removes, each with its
replacement, before and after. No "relaxation" judgement is made about any of them (G11) -- they
are reported as changes, not characterised. None is an `assert` line.

**R27-01 driver (`run_certification_replay` / `main`):**

| # | Before | After |
|---|--------|-------|
| 1 | `    all_reproduce = True` | removed; folded into the one new line below |
| 2 | `        if not reproduces:` | removed; folded into the one new line below |
| 3 | `            all_reproduce = False` | removed; folded into the one new line below |

Lines 1-3's one replacement (after the loop, in `run_certification_replay`):
`all_reproduce = bool(scenarios) and all(scenario["reproduces"] for scenario in scenarios)`.

| # | Before | After |
|---|--------|-------|
| 4 | `    return 0 if record["all_reproduce"] else 1` | `main`'s own origin-first refusal (returns `2` before any replay when `_hayes_verify_origin_in_repository()` is false) and, after the replay, `return 0 if ok else 1` where `ok` requires the record's own origin flag, a non-empty scenario set, every scenario's `reproduces` and `sealed`, and `all_reproduce` |

**The R27-01(b)-covered test record (design decision 3):**

| # | Before | After |
|---|--------|-------|
| 5 | `        "scenarios": [],` | `"scenarios": [{"golden_path": path, "reproduces": True, "sealed": True} for path, _recipe in CERTIFICATION_REPLAY_SCENARIOS]` -- three reproducing, sealed scenarios, not zero |

**WR-07 (the same test's signature and patch mechanism):**

| # | Before | After |
|---|--------|-------|
| 6 | `    monkeypatch: pytest.MonkeyPatch, capsysbinary: pytest.CaptureFixture[bytes]` | `    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsysbinary: pytest.CaptureFixture[bytes]` (adds the `tmp_path` parameter the `RUN_OUTPUT_ROOT` redirect needs) |
| 7 | `    this_module = sys.modules[__name__]` | removed; `main.__globals__` used directly |
| 8 | `    monkeypatch.setattr(` (first occurrence) | `monkeypatch.setitem(main.__globals__, "run_certification_replay", lambda **_kwargs: reproducing_record)` (one line) |
| 9 | `        this_module, "run_certification_replay", lambda **_kwargs: reproducing_record,` | folded into item 8's one-line call |
| 10 | `        raising=False,` (first occurrence) | removed (`setitem` takes no `raising` keyword) |
| 11 | `    monkeypatch.setattr(` (second occurrence) | `monkeypatch.setitem(main.__globals__, "run_certification_replay", lambda **_kwargs: failing_record)` (one line) |
| 12 | `        this_module, "run_certification_replay", lambda **_kwargs: failing_record,` | folded into item 11's one-line call |
| 13 | `        raising=False,` (second occurrence) | removed |

## Removed-set check output

Command (`27-12-PLAN.md` Task 2's second `<verify>`):

    ./.venv/Scripts/python.exe -c "import collections, pathlib, re, subprocess; ... (multiset diff over the pre-registered block)"

Printed: `13 True`. Exit status `0`. `git diff --numstat 9f513ac09bd96a79f64a62a6718747f2aced9b9b HEAD -- tests/test_demo1a_certification_replay.py` (the whole plan's cumulative diff) reads `275	13`: `13` deleted, matching the pre-registered count exactly.

## WR-07's own failing-first control

None exists. WR-07 removes a fail-open path (`raising=False` silently creating a new attribute
rather than patching the real `run_certification_replay`, which a caller running the real replay
against the un-redirected run root -- H11 -- would exploit only under an accidental
`--import-mode=importlib`-style double import). No test can observe that path failing today, so
the change is disclosed here, not proven RED-first, exactly as `27-12-PLAN.md`'s must_haves
state.

## Window opened (27-10 § G5)

From this plan's GREEN commit (`da2086797c`) until 27-14's re-certifying commit, exactly two
tests fail by construction, because the digested replay file has moved and the certification has
not yet followed:

- `tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head`
- `tests/test_demo1a_certification_gate_record.py::test_the_measurement_names_the_certifying_commit_and_an_unchanged_certification`

Confirmed by this plan's own Task 2 run: `2 failed, 107 passed`, both failures exactly these two
ids. No other file in the run set regressed.

## Net new test count

7 (planner figure, confirmed): `test_main_exits_non_zero_under_a_shadowed_hayes_verify`,
`test_main_exits_non_zero_on_an_empty_scenario_set`,
`test_main_exits_non_zero_when_hayes_verify_resolves_outside_src_in_process`,
`test_main_exits_non_zero_when_a_scenario_is_not_sealed`,
`test_main_exits_non_zero_when_the_record_reports_an_outside_origin`,
`test_an_unplanted_fake_replay_reproduces_every_golden`,
`test_a_planted_marker_alone_makes_the_stripped_fake_not_reproduce`. The replay file now reads
`11 passed` (4 pre-existing + 7 new).

## Decisions Made

- `main()`'s origin check is its own (`_hayes_verify_origin_in_repository()`), independent of
  whatever a returned record claims about `hayes_verify_origin_in_repository` -- so a caller that
  fakes the record's origin field cannot bypass the check (design decision 2; proven by
  `test_main_exits_non_zero_when_the_record_reports_an_outside_origin`).
- The zero-scenario record in the pre-existing `test_main_prints_canonical_json_and_returns_by_
  all_reproduce` is exactly R27-01 clause (b)'s defect shape; rebuilding it as three
  reproducing/sealed scenarios is an orchestrator decision covered by that clause, not an unruled
  relaxation (design decision 3, per `27-10-PLAN.md` § G11's one named exception for this plan).
- `_without_golden_known_limitations` lives in this file (never in
  `test_demo1a_golden_package_sweep_coverage.py`, a digested path never edited here).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] A Task 1 RED test's own formatting collided with the pre-registered removed-line block**

- **Found during:** Task 2's removed-set check (first run: `13 False`)
- **Issue:** `test_main_exits_non_zero_when_hayes_verify_resolves_outside_src_in_process` (Task 1)
  split `monkeypatch.setattr(hayes_verify, "__file__", ...)` across multiple lines; its opening
  line, `    monkeypatch.setattr(`, is byte-identical to one of the two pre-registered "removed"
  occurrences of that exact line (rows 8 and 11 of the 13-line block). Because the check computes
  `Counter(old) - Counter(new)`, this new occurrence masked one of the two removals
  (`monkeypatch.setattr(` undercounted by one).
- **Fix:** Rewrote the call as a single line: `shadow_init = tmp_path / "shadow" / "src" /
  "hayes_verify" / "__init__.py"` followed by `monkeypatch.setattr(hayes_verify, "__file__",
  str(shadow_init))`. This line does not reproduce any pre-registered line.
- **Files modified:** `tests/test_demo1a_certification_replay.py`
- **Verification:** Task 1's own solo run re-executed after the fix, same summary line
  (`6 failed, 5 passed`); the removed-set check then read `13 True`.
- **Committed in:** `da2086797c` (Task 2 commit -- the fix landed before Task 1's own commit was
  ever made with the flawed formatting; both mistakes were caught and corrected pre-commit, so
  neither reached history in its broken form).

**2. [Rule 1 - Bug] New prose in a pre-existing docstring's last line**

- **Found during:** The same removed-set check run (the debug diff also showed a spurious removed
  line, `    with."""`)
- **Issue:** My first draft of the WR-07 explanation extended `test_main_prints_canonical_json_
  and_returns_by_all_reproduce`'s docstring, replacing its original last line (`    with."""`)
  with new wording that closed the docstring differently. That is an edit to a pre-existing
  docstring line, which R27-01's "no relaxation" and this plan's stricter multiset check both
  forbid outside the 13 pre-registered removals.
- **Fix:** Restored the docstring to its original four lines, byte-for-byte, and moved the
  WR-07/design-decision-3 explanation into new `#` comment lines after the docstring, before the
  first statement -- the same technique design decision 2 uses above `main` itself.
- **Files modified:** `tests/test_demo1a_certification_replay.py`
- **Verification:** The removed-set check's `d` (the multiset diff) no longer contains
  `'    with."""'`; the check reads `13 True`.
- **Committed in:** `da2086797c` (same note as above: caught pre-commit).

---

**Total deviations:** 2 auto-fixed (both Rule 1, both caught and corrected before either commit;
neither reached history in a broken form). Both were self-inflicted formatting mistakes in this
plan's own new code, not defects the plan's design decisions specify differently. No scope creep;
R27-01's "no relaxation" holds exactly as pre-registered.

## Issues Encountered

None beyond the two auto-fixed formatting mistakes above.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- The digested replay file is fixed. 27-14 must repeat the certifying run at the resulting HEAD
  and have the certification package digest this fixed file (R27-01's own instruction).
- The G5 window is open: `test_every_digest_matches_the_committed_blob_at_head` and
  `test_the_measurement_names_the_certifying_commit_and_an_unchanged_certification` are expected
  to fail until 27-14 closes it. This is not a regression to chase in this plan or the next;
  27-10 § G5 pre-registered exactly this window.
- The 2026-09-26 run at `074858bff6` stays on the figures sheet as the pre-fix reference per
  R27-01, never as the certifying run.

## Self-Check: PASSED

- `tests/test_demo1a_certification_replay.py` -- FOUND
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` -- FOUND
- Commit `5cf40b7347` -- FOUND (`git log --oneline --all | grep 5cf40b7347`)
- Commit `da2086797c` -- FOUND (`git log --oneline --all | grep da2086797c`)
- Post-commit blob `4f88a9c416a244d5b96a8611999c2dc8faee238b` -- FOUND
  (`git rev-parse HEAD:tests/test_demo1a_certification_replay.py` matches)
- Removed-set check -- FOUND printing `13 True`, exit `0`
- `evidence/` -- confirmed absent
- `git status --porcelain | wc -l` -- `265`, matching the Task 1 baseline

---
*Phase: 27-certification-the-closing-review-gate*
*Completed: 2026-09-26*
