---
phase: 05-fixture-test-suite-static-verification
plan: 04
subsystem: testing
tags: [ruff, lint, pytest, static-analysis, tomllib]

requires:
  - phase: 05-fixture-test-suite-static-verification (05-01, 05-02, 05-03)
    provides: aa4_suite_netblock.py (offline gate), aa4_suite_coverage_analyser.py + test_aa4_suite_coverage.py (coverage gate), the import-confinement and reason-code gates all still-green invariants this plan had to keep intact
provides:
  - tests/test_aa4_suite_lint.py — the derived four-pattern AA4 lint-surface coverage gate, the pytest-configuration-unmodified gate, the single-suppression-set gate (split into pre-existing/added), and the D5-04 extended-pin subset gate
  - src/hayes_verify/aa4_real_evidence.py's one documented byte-level exception — a scoped `# noqa: SIM103` with inline rationale on `_is_calendar_valid_instant`'s `second` clause
  - criterion 4 (TEST-04, "the AA4 surface passes clean under ruff") closed, in a determinate, ruff-version-qualified form
affects: [phase-06-d8-gate-closure]

tech-stack:
  added: []
  patterns:
    - "Recursive `**`-aware glob matcher built on `fnmatch.fnmatchcase` per path segment, needed because neither `PurePath.match` (no recursive form until `full_match` in 3.13) nor plain `fnmatch.fnmatch` (collapses `**` into an atomic group requiring exactly one path separator) can express glob's real 'zero-or-more-directories' semantics on Python 3.12."
    - "Suppression sets split into `_PRE_EXISTING_*` and `_PHASE_5_ADDED_*` constants so a phase's own literal claim ('this phase adds exactly one suppression') stays true and checkable even when the file already carried suppressions from an earlier, unrelated convention."
    - "Extended git-diff pins re-derived and asserted as a subset via a dedicated test, rather than trusted as a one-time hand-written command, so a later file matching the same name markers cannot silently go unpinned."

key-files:
  created:
    - tests/test_aa4_suite_lint.py
  modified:
    - src/hayes_verify/aa4_real_evidence.py

key-decisions:
  - "Split the ruff-suppression pin into _PRE_EXISTING_RUFF_SUPPRESSIONS (7, D-05's pre-existing BLE001 convention) and _PHASE_5_ADDED_RUFF_SUPPRESSIONS (1, this phase's SIM103) after discovering the plan's 'no suppression exists yet' premise did not hold empirically."
  - "Widened the D5-04 extended pin from the plan's literal 10-file <interfaces> list to 21 paths (pyproject.toml + contracts.py + 19 prior-phase test_aa4_*.py files) after the eleven-marker derivation the task itself specifies found 9 further marker-matching files the 10-file list omitted; both widened-pin forms measured exit 0."
  - "Documented, rather than forced, the literal 'grep -c noqa prints 1' acceptance shape: aa4_real_evidence.py already carried 4 pre-existing BLE001 noqa lines, so the true post-edit count is 5 (4 + this phase's 1 new SIM103 line), pinned by a dedicated test rather than asserted away."

requirements-completed: [TEST-04]

duration: 55min
completed: 2026-08-30
---

# Phase 05 Plan 04: Close the Ruff Lint Gate (TEST-04) Summary

**Derived four-pattern AA4 lint surface proved fully covered and clean under ruff 0.16.3 (43 files), with SIM103 closed by one scoped, documented `# noqa` and two genuine planning-assumption gaps (pre-existing suppressions, an under-scoped extended pin) discovered and corrected rather than papered over.**

## Performance

- **Duration:** 55 min
- **Started:** 2026-08-30T13:16:00Z (approx.)
- **Completed:** 2026-08-30T13:29:48Z
- **Tasks:** 3
- **Files modified:** 2 (1 created, 1 modified)

## Accomplishments

- Built `tests/test_aa4_suite_lint.py`: derived AA4 lint-surface coverage gate (with a custom
  recursive `**`-aware glob matcher), the pytest-configuration-unmodified gate, the single-
  suppression-set gate, and the D5-04 extended-pin subset gate — 5 tests, 417 lines.
- Ran the named four-pattern lint command against the real tree before any suppression existed and
  recorded it **failing** on the real `SIM103` at `aa4_real_evidence.py:289` (D5-14's non-vacuity
  proof for criterion 4).
- Closed `SIM103` with a single line-scoped `# noqa: SIM103` plus an inline rationale, on
  `_is_calendar_valid_instant`'s flagged `second` clause only — the phase's one documented byte-
  level exception to its additive-only `src/` surface.
- Discovered and corrected two genuine gaps in the plan's own measured assumptions (both documented
  below, not silently absorbed): 7 pre-existing `# noqa: BLE001` suppressions the plan's "no
  suppression exists yet" premise had not accounted for, and 9 prior-phase test files the plan's
  literal 10-file extended-pin list omitted.
- Closed criterion 4 in its determinate form: **clean under ruff 0.16.3 with `line-length = 100`,
  over 43 files** (the acknowledged documentary-pin limit stated alongside it, D5-06).

## Task Commits

1. **Task 1: Build the lint-surface gate and record the lint command failing on the real SIM103** -
   `fbc7106028` (test)
2. **Task 2: Close SIM103 with one scoped, documented suppression** - `bb3b148845` (fix)
3. **Task 3: Extend the pin, record determinacy, and close the plan green** - `6d1760c067` (test)

**Plan metadata:** committed with this SUMMARY (docs)

## Files Created/Modified

- `tests/test_aa4_suite_lint.py` - the four gates described above (417 lines, 5 tests, all passing)
- `src/hayes_verify/aa4_real_evidence.py` - one scoped `# noqa: SIM103` + 4-line inline rationale on
  `_is_calendar_valid_instant`'s `second` clause; no other line of the function changed

## Observed Failing (D5-14's non-vacuity proof, Task 1)

Run before any suppression existed, against the four-pattern command from `<interfaces>`:

```
$ ./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_*.py tests/aa4_*.py tests/test_aa4_*.py tests/fixtures/aa4_*/**/*.py
SIM103 Return the condition `0 <= second <= 59` directly
   --> src\hayes_verify\aa4_real_evidence.py:289:5
    |
287 |       if not 0 <= minute <= 59:
288 |           return False
289 | /     if not 0 <= second <= 59:
290 | |         return False
291 | |     return True
    | |_______________^
help: Replace with `return 0 <= second <= 59`

Found 1 error.
No fixes available (1 hidden fix can be enabled with the `--unsafe-fixes` option).
```

- **Exit status:** `1`
- **Observed `./.venv/Scripts/python.exe -m ruff --version`:** `ruff 0.16.3`
- **Observed `--show-files` count (before this plan's own file existed):** 42 files. Matches the
  independent tree-derivation in `tests/test_aa4_suite_lint.py::test_the_lint_command_reaches_every_derived_aa4_file`,
  measured the same session.

## Suppression Section (D5-05)

**What was suppressed:** `SIM103` ("Return the condition directly"), on the single line
`src/hayes_verify/aa4_real_evidence.py:293` (`if not 0 <= second <= 59:  # noqa: SIM103`), inside
`_is_calendar_valid_instant`.

**Where:** `src/hayes_verify/aa4_real_evidence.py`, the flagged clause of the six-clause calendar/
time validity guard ladder. No other line of the function was touched.

**Why:** The ladder is deliberately uniform — six independently readable, parallel clauses. Applying
ruff's own suggested rewrite (`return 0 <= second <= 59`) to only the last clause would leave five
that read one way and one that reads differently, over a security-relevant validity predicate that
landed in `900ecc7b10`, a code-review remediation commit — the class of work this project treats as
its highest-assurance. Zero behaviour change; no re-verification of Phase 3 needed.

**Alternatives rejected** (per D5-05, `05-CONTEXT.md`):
1. **Applying ruff's suggested rewrite** (`return 0 <= second <= 59`) — genuinely clean, no
   suppression, but edits a shipped, code-review-remediated module and would need an observed
   behaviour-identical demonstration across boundary values; also sacrifices the ladder's
   uniformity, which is what makes the predicate auditable.
2. **Restructuring the whole ladder into one `all(...)` expression** — preserves uniformity without
   suppression, but is the largest edit to verified code, replacing six independently-readable
   clauses with one denser one.
3. **Leaving it and recording criterion 4 open** — touches nothing, but ships the phase's own
   criterion 4 red on a one-line style rule; rejected as this plan's whole purpose is to close it.

**Stated honestly (D5-05):** "passes clean" is true partly because one rule was named and set aside
on one line. That fact is recorded here, in the module's own inline comment, and in
`tests/test_aa4_suite_lint.py`'s pinned suppression set — not buried.

**`git diff --stat` for `aa4_real_evidence.py` (verbatim):**

```
 src/hayes_verify/aa4_real_evidence.py | 6 +++++-
 1 file changed, 5 insertions(+), 1 deletion(-)
```

**`git diff` for `aa4_real_evidence.py` (verbatim):**

```diff
@@ -286,7 +286,11 @@ def _is_calendar_valid_instant(digits: str) -> bool:
         return False
     if not 0 <= minute <= 59:
         return False
-    if not 0 <= second <= 59:
+    # Deliberately uniform guard-ladder clause (D5-05): `_is_calendar_valid_instant` is a
+    # security-relevant validity predicate, and collapsing only this clause into ruff's suggested
+    # `return 0 <= second <= 59` would leave five parallel clauses that read one way and one that
+    # reads differently. Landed in 900ecc7b10, a code-review remediation commit.
+    if not 0 <= second <= 59:  # noqa: SIM103
         return False
     return True
```

Confined entirely to the flagged `second` clause and its adjacent rationale comment — no other line
of `_is_calendar_valid_instant` changed.

## D5-04 Extended Pin (Task 3)

Both forms of the widened extended pin (21 paths: `pyproject.toml`, `src/hayes_verify/contracts.py`,
and 19 prior-phase `tests/test_aa4_*.py` files) were run and recorded:

| Form | Command basis | Exit status |
|---|---|---|
| Working-tree | `git diff --quiet -- <21 paths>` | `0` |
| Committed-edit, against `PHASE_START` (`586dd3d65f`, HEAD at plan time — not separately recorded in `05-01-SUMMARY.md`) | `git diff --quiet 586dd3d65f -- <21 paths>` | `0` |

Both hold. `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` (D3-28's original pin)
also exits `0` throughout — confirmed after every task's edit, not assumed.

## Criterion 4, Determinate Form (D5-06)

**Clean under ruff 0.16.3 with `line-length = 100`, over 43 files** (the four-pattern lint command's
final `--show-files` count, after this plan's own `tests/test_aa4_suite_lint.py` joined the AA4
surface).

**D5-06's acknowledged limit, stated alongside the claim:** this pin is documentary, not enforced —
`pyproject.toml` was not edited to pin ruff (D-01 stays intact; a locked cross-phase decision, not
reversed as a side effect of this phase). An operator on a later ruff version can still observe a
different result, but they will see it against this recorded baseline rather than against nothing.

## Full-Suite and Blocked-Run Counts

| Command | Observed count | Failed/Errors |
|---|---|---|
| `./.venv/Scripts/python.exe -m pytest -q` (baseline, before this plan) | 605 passed | 0 |
| `./.venv/Scripts/python.exe -m pytest -q` (after this plan) | 610 passed | 0 |
| `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` (after this plan) | 610 passed | 0 |

610 = 605 baseline + 5 new tests in `tests/test_aa4_suite_lint.py`. The offline-blocked run reports
the identical count, confirming the socket block did not silently skip anything.

## Other Recorded Facts

- `ls evidence` → `ls: cannot access 'evidence': No such file or directory` — absent (D4-16).
- `git status --porcelain | wc -l` — **255** before this plan's first commit, **255** after the
  final commit (net zero; every file this plan touched is now committed, not left dirty or
  untracked).
- The two D5-16 prior-phase file-surface gates
  (`tests/test_aa4_live_runtime_purity.py::test_phase_two_file_surface_is_derived_from_the_tree`,
  `tests/test_aa4_run_orchestration_purity.py::test_phase_four_file_surface_is_derived_from_the_tree`)
  pass throughout.
- Interpreter-origin preflight (T-1-28) confirmed at start and again before the final commit:
  resolved `hayes_verify` package location is `C:\temp\standars\hayes-verify\src\hayes_verify`,
  exit `0`.

## Decisions Made

See Key Decisions in frontmatter. In short: split the suppression pin into pre-existing/added sets
rather than forcing a false "zero baseline" claim; widened the extended pin by derivation rather
than trusting the plan's own hand-written 10-file list; documented (rather than mechanically forced)
the `grep -c noqa` literal-count acceptance criterion once it was found to conflict with reality.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug in plan's own measured baseline] The suppression-set gate's "no suppression
exists yet" premise did not hold**
- **Found during:** Task 1 (writing `test_the_only_ruff_suppression_is_the_documented_one` with an
  empty expected set)
- **Issue:** The plan's `<measured_baseline>` table recorded ruff's own error output ("1 error:
  SIM103") as evidence that no suppression existed yet. That measurement only reflects ruff's
  *selected* rules (`pyproject.toml` selects none explicitly, so ruff's default set applies, which
  does not include `BLE001`). Scanning the derived `src/hayes_verify/aa4_*.py` surface for literal
  `# noqa` comments — as the task's own action text specifies — found 7 pre-existing
  `# noqa: BLE001` pairs (one per file: `aa4_fixture_evidence_provider.py`,
  `aa4_git_object_provider.py`, `aa4_github_app_launcher.py`, `aa4_live_runtime.py`,
  `aa4_real_evidence.py`, `aa4_run_orchestration.py`, `aa4_run_record_sink.py`), each already
  carrying its own inline rationale citing D-05 ("classify, never propagate").
- **Fix:** Split the pinned constant into `_PRE_EXISTING_RUFF_SUPPRESSIONS` (7, D-05's convention,
  predates this phase) and `_PHASE_5_ADDED_RUFF_SUPPRESSIONS` (Task 1: empty; Task 2: the one
  `SIM103` pair this phase adds). The gate pins the true, complete set found on disk
  (`_PRE_EXISTING_RUFF_SUPPRESSIONS | _PHASE_5_ADDED_RUFF_SUPPRESSIONS`), never a hand-picked
  subset — while D5-05's literal claim ("this phase's one documented exception") stays true and
  separately checkable.
- **Files modified:** `tests/test_aa4_suite_lint.py`
- **Verification:** `test_the_only_ruff_suppression_is_the_documented_one` passes at every commit;
  its non-vacuity control (a synthetic `# noqa: SIM999` source string) fires.
- **Committed in:** `fbc7106028` (Task 1, empty added-set baseline), `bb3b148845` (Task 2, the
  `SIM103` pair)

**2. [Rule 1 - Bug in plan's literal acceptance criterion] `grep -c 'noqa'` does not print `1`**
- **Found during:** Task 2 verification
- **Issue:** The plan's acceptance criteria state `grep -c 'noqa' src/hayes_verify/aa4_real_evidence.py`
  should print `1`. It prints `5` — the file already carried 4 pre-existing `# noqa: BLE001` lines
  (see deviation 1) before this task's edit added the 5th (`SIM103`). The literal count assumed a
  zero-`noqa` starting point for this specific file that does not hold.
- **Fix:** Did not force or hide the true count. Added
  `test_the_new_suppression_lands_only_on_the_flagged_second_clause`, which checks the narrower,
  still-fully-checkable claim this task's edit actually needs to satisfy: exactly one `SIM103`
  suppression exists, it sits on the flagged `second` clause (`"0 <= second <= 59" in` the matching
  line), and the file's total `noqa`-carrying line count is exactly 5 (4 pre-existing + 1 new) —
  named and pinned rather than asserted away.
- **Files modified:** `tests/test_aa4_suite_lint.py`
- **Verification:** The new test passes; `grep -c 'noqa' src/hayes_verify/aa4_real_evidence.py`
  verified to print `5` (recorded here, not silently reconciled).
- **Committed in:** `bb3b148845` (Task 2)

**3. [Rule 1 - Bug in plan's <interfaces> extended-pin list] 9 prior-phase test files omitted from
the D5-04 pin**
- **Found during:** Task 3 (building `test_the_extended_pin_names_every_prior_phase_test_file_this_phase_reads`)
- **Issue:** The plan's `<interfaces>` block names a 10-`tests/test_aa4_*.py`-file extended pin.
  Deriving the prior-phase test surface by the eleven D5-16 name markers — exactly as this task's
  own action text specifies ("every `tests/test_aa4_*.py` whose name carries one of the eleven
  prior-phase name markers") — found 17 marker-matching files, 9 of which the 10-file list omitted:
  `test_aa4_ctrl039_target_binding_schema.py`, `test_aa4_evidence_contract.py`,
  `test_aa4_fixture_evidence_provider.py`, `test_aa4_git_object_provider.py`,
  `test_aa4_governed_result_schema.py`, `test_aa4_one_run_authorization_artifact.py`,
  `test_aa4_real_evidence_checkpoint_record.py`, `test_aa4_run_record_sink.py`,
  `test_aa4_sealed_run_record_schema.py`. Every one of these already sits inside a prior phase's own
  derived file-surface gate and is exactly the class of file D5-04 exists to protect.
- **Fix:** Widened `_EXTENDED_PIN_PATHS` to 21 entries (`pyproject.toml`, `contracts.py`, plus all
  19 prior-phase `test_aa4_*.py` files currently in the tree — the union of the plan's original 10
  and the 17 marker-derived files). Nothing named in the plan's `<interfaces>` block was dropped
  (only added to), satisfying the task's own "do not weaken... do not drop a path" instruction. Both
  pin forms (working-tree and committed-edit against `PHASE_START`) were re-run against the widened
  list and measured to exit `0`.
- **Files modified:** `tests/test_aa4_suite_lint.py`
- **Verification:** `test_the_extended_pin_names_every_prior_phase_test_file_this_phase_reads`
  passes; its non-vacuity control (a synthetic marker-carrying, pin-absent path) fires; both pin
  forms verified exit `0` (see D5-04 Extended Pin section above).
- **Committed in:** `6d1760c067` (Task 3)

---

**Total deviations:** 3 auto-fixed (all Rule 1 — genuine gaps between the plan's measured/stated
assumptions and the real tree, discovered by doing exactly what each task's own action text
specified and following the evidence rather than the plan's literal numbers).
**Impact on plan:** All three widen or correct coverage; none narrow it. No suppression was hidden,
no pin path was dropped, and no acceptance-criteria number was forced to match a false premise —
each conflict is named, explained, and pinned by its own test instead.

## Issues Encountered

A cosmetic issue, not a deviation: an early draft of the module-level comment explaining the
pre-existing `BLE001` suppressions itself contained the literal text `# noqa: BLE001` inside a
prose comment, which ruff's own noqa-directive parser flagged as an invalid directive (a warning,
not a failure — exit status stayed `0`). Reworded to describe the rule by name without reproducing
the directive shape; `ruff check tests/test_aa4_suite_lint.py` now emits no warnings.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- Criterion 4 (TEST-04) is closed in a determinate, ruff-version-qualified form, ready for Phase 6's
  D8 gate review to cite directly.
- `tests/test_aa4_suite_lint.py` establishes the reusable `_glob_segment_match` pattern, the
  pre-existing/added suppression-split pattern, and the derived-subset-pin pattern for any future
  Phase 5 plan (05-05, 05-06) that touches the same surfaces.
- No blockers. The two remaining Phase 5 plans (05-05 credential sweep, 05-06 phase close) are not
  affected by this plan's scope.

## Self-Check: PASSED

- FOUND: `tests/test_aa4_suite_lint.py`
- FOUND: `src/hayes_verify/aa4_real_evidence.py`
- FOUND: `.planning/phases/05-fixture-test-suite-static-verification/05-04-SUMMARY.md`
- FOUND commit: `fbc7106028`
- FOUND commit: `bb3b148845`
- FOUND commit: `6d1760c067`

---
*Phase: 05-fixture-test-suite-static-verification*
*Completed: 2026-08-30*
