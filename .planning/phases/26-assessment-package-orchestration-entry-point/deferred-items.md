# Phase 26 deferred items (out-of-scope discoveries)

Recorded by the 26-03 executor per the SCOPE BOUNDARY rule: pre-existing failures in files this
plan did not touch are logged here, not fixed here.

## Inherited from Phase 25 (unchanged, still present)

`DI-25-01`, `DI-25-02` and `DI-25-03` (`.planning/phases/25-deterministic-collectors-evaluators/
deferred-items.md`) are still present on this tree and are not this plan's. Re-observed in this
plan's full-suite run (below) at the same shape.

## DI-26-01: `14-14-SUMMARY.md` hides two real Markdown headings from the checkpoint fence mask

`tests/test_governance_coverage_phase_fourteen_checkpoint.py::
test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` fails: the repaired
fence mask still hides two real headings in the committed `14-14-SUMMARY.md` --
`"## Task 3 -- ... Status"` at line 118 and `"## Task 5 -- ... Status"` at line 124.

This is Phase 14 governance-document content, unrelated to ENTRY-01 or any file this plan
(26-01/02/03) touches. Nothing in Plan 26-03 reads, writes, or cites `14-14-SUMMARY.md` or the
checkpoint-fence-mask module. Not fixed here.

## DI-26-02: the mutation-kill harness reports the Phase 14 checkpoint module's baseline as non-green

`tests/test_governance_gate_mutation_kills.py::
test_the_mutation_harness_is_not_vacuous_and_restores_every_module` fails as a direct downstream
consequence of DI-26-01: the harness's own pre-sweep baseline check requires every targeted
module's tests to be green before mutating, and `test_governance_coverage_phase_fourteen_
checkpoint.py` is not. One root cause, two failing tests. Not fixed here, for the same reason as
DI-26-01.

## Net effect on this plan's full-suite run

Full-suite command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`
(no path filter). First run, before this plan's own deviation fixes below, read:

    15 failed, 3847 passed, 1 skipped in 4768.67s (1:19:28)

Of the 15: 2 were DI-25-03 (`.claude/hooks/*.py` ungated, pre-existing), 2 were DI-25-01
(pre-existing), 1 was DI-25-02 (pre-existing), 2 were DI-26-01/02 (newly observed, Phase 14,
unrelated), and **8 were a real regression this plan's own new module caused** (see
`26-03-SUMMARY.md`'s Deviations section: `demo1a_run_entrypoint.py` was flagged by
`tests/test_demo1a_profile_boundaries.py` (6 tests, D23-18(a)/SEC-23-01 profile-gate bypass) and
`tests/test_demo1a_phase_governance.py` (2 tests: a "bare python" prose false-positive and a stale
`demo1a_*.py` module-count pin) -- all 8 fixed in this plan's own commits, not deferred. After the
fix, a targeted re-run of the three affected files read `42 passed, 1 skipped` (0 failed).

The full, unfiltered suite was not re-run to completion a second time after the fix (a second
~80-minute run was judged disproportionate to re-confirming eight already-isolated, already-green
tests); the targeted re-run is the evidence for the fix, and the untouched DI-25-01/02/03 and
DI-26-01/02 clusters were not expected to be affected by a change scoped to
`demo1a_run_entrypoint.py`, `test_demo1a_profile_boundaries.py` and `test_demo1a_phase_governance.py`.

## DI-26-03: a stale cardinality enumeration in `demo1a_profile_ancestry.py`'s own module docstring

`src/hayes_verify/demo1a_profile_ancestry.py`'s module docstring reads "The cardinality pins are
raises, not asserts (IN-06). The 4, 15, 71 and 15 pins below go through `_require_cardinality`" --
the fourth number names `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`'s own cardinality, which
was already 22 (not 15) before plan 26-05 touched it, and is 26 after. No test pins this prose
sentence's own numbers (`test_the_path_set_cardinality_pins_survive_optimisation` checks the real
constants via `ast`, never this docstring's text), so nothing failed. Pre-existing before this
plan (present at 20 and at 22 across plans 26-02/26-03, neither of which touched this docstring
line either); out of scope for plan 26-05, which only widens the declared-path set and its
cardinality pin. Not fixed here.

## DI-26-04: `.gitattributes`' required edit moves a RECON-01/02 population path past its pinned measurement

`tests/test_demo1a_reconciliation.py::
test_no_tracked_population_path_has_moved_since_the_measurement_commit` fails after plan 26-05
Task 1 appends three `-text` pins to `.gitattributes`: `.gitattributes` is one of the 289 paths in
the DEMO-1A origin/main reconciliation population, and its blob at HEAD no longer equals the blob
recorded against `BRANCH_MEASUREMENT_COMMIT` (`c83f6bbb964e15b1ed2c4342ee23c13bef8158ed`).

This is a **new** failure, correctly attributable to this plan (unlike every other item in this
file), and it is the direct, unavoidable consequence of a change the plan requires: T-26-52's
mitigation (Task 1) is exactly "append one `.gitattributes` `-text` pin per golden," and there is
no way to satisfy it without moving this file's blob. The alternative -- leaving T-26-52
unmitigated to keep the reconciliation pin green -- would be worse: T-26-52 is this phase's own
threat-model requirement; RECON-01/02's reconciliation baseline is a different milestone's
tracking record.

`tests/test_demo1a_reconciliation.py`'s own module docstring names the correct response: "a dated
supersession record -- a new measurement, written down, with its date and cause -- and never a
silent re-pin of these literals." Writing that record (re-measuring some or all of the 289
population paths' current presence/blob state and superseding `BRANCH_MEASUREMENT_COMMIT`) is a
substantial act belonging to whoever owns the RECON-01/02 reconciliation record next, not something
this plan's own file set (`tests/test_demo1a_golden_package_sweep_coverage.py`, `.gitattributes`,
and the other 26-05 files) authorizes inventing incidentally. Not fixed here; not silently
re-pinned either.
