# Phase 14 — Deferred Items

Out-of-scope discoveries logged rather than fixed, per the executor's scope-boundary discipline
("only auto-fix issues directly caused by the current task's changes").

## D1 — `.pytest-temp-verify4/` untracked leftover breaks the credential sweep's exact-skip pin

**Found during:** plan `14-12` Task 4, the one authorised full-suite run
(`./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp`), 2026-09-09.

**Symptom:** `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`
failed:

```
AssertionError: the observed unreadable-path set no longer matches _PINNED_UNREADABLE_PATHS -- a
new skip requires a deliberate, reasoned edit to that constant, never a silent pass: newly
unreadable: ['.pytest-temp-verify4/test_every_sealed_record_passecurrent']; no longer unreadable: []
```

**Cause, measured, not assumed.** `.pytest-temp-verify4/` is an **untracked** directory
(`git status --porcelain` shows `?? .pytest-temp-verify4/`) left in the working tree by a prior
`/gsd:verify-work` session that ran pytest with a non-default `--basetemp=.pytest-temp-verify4`
(this repository's own `pyproject.toml` pins `--basetemp=.pytest-temp`, without the `-verify4`
suffix, for every plan-owned run). Its modification time (2026-09-08 20:06) predates every commit
this plan made. It contains a Windows symlink,
`test_every_sealed_record_passecurrent -> .pytest-temp-verify4/test_every_sealed_record_passe0`,
which the credential sweep's `_scan_surface_collecting_skips` cannot read and therefore records as
a newly-unreadable path outside `_PINNED_UNREADABLE_PATHS`'s frozen set.

**Why this is out of scope for plan `14-12`.** None of this plan's three edited files
(`tests/test_governance_coverage_phase_fourteen_checkpoint.py`,
`tests/test_governance_coverage_phase_fourteen_debt_closure.py`,
`tests/test_aa4_evidence_contract.py`) touch `tests/test_aa4_suite_credential_sweep.py`,
`_PINNED_UNREADABLE_PATHS`, or anything under the repository root that would create or remove
`.pytest-temp-verify4/`. The artifact was already present, untracked, before this plan's first
commit. Editing `_PINNED_UNREADABLE_PATHS` to add this path would be an edit to a file outside this
plan's declared scope, and deleting the directory would require a worktree-wide cleanup operation
this plan's governing `CLAUDE.md` constraints (never `git clean`, act only on files the current
task edits) do not authorise.

**Disposition:** not fixed, not silently absorbed. This is why plan `14-12`'s one authorised
full-suite run reports `1339 passed, 1 failed` rather than `1340 passed, 0 failed` — the derived
*collected* total (`1340`) is confirmed correct (`1339 + 1 = 1340`), but the pass count is not,
and this is the reason, recorded rather than papered over. Per this plan's own action text, the
suite is not re-run to see if the failure clears; a second run is a new budget decision, not this
plan's to make. Whoever next authorises a full-suite run for this repository should either remove
`.pytest-temp-verify4/` first (it is not the project's own pinned basetemp and holds no state any
current session depends on) or treat this row of `_PINNED_UNREADABLE_PATHS` as needing its own
deliberate, reasoned edit if the artifact is judged worth tracking permanently.

## D2 — the corpus mask gate false-positives on any SUMMARY containing a fenced heading-shaped line

**Status: ACCEPTED RESIDUAL.** Ruled by the developer on 2026-09-09, in response to the orchestrator
presenting three options (repair in a wave 15, accept as a documented residual, or investigate
further). The developer selected **"accept it as a documented residual"**. This row is that record.
No agent authored that ruling and none may re-open it.

**Found during:** the wave-14 continuation, after `14-14-SUMMARY.md` was written and committed. The
plan's own five-file verification had passed at `71 passed` before the SUMMARY existed; writing the
SUMMARY turned it red. The gate scans phase `*-SUMMARY.md` files, but a plan's SUMMARY is authored
*after* its last verification step runs, so no plan-level check could have caught this.

**The two tests now failing, named exactly:**

- `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
- `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`
  (fails only because its unmutated-baseline assertion requires the test above to be green; it has no
  independent defect)

**What is actually wrong — measured, and it is NOT the fence mask.** The mask is correct in both
directions. In `14-14-SUMMARY.md` the four-backtick fence opens at :115 and closes at :133; masking
stops cleanly at :134; the heading-shaped lines it reports as "hidden" (:118, :124) are illustrative
content *inside* that fence, part of the RED capture documenting GE-01's defect. Verified: no real
document heading is masked anywhere in the file, and no masked heading-shaped line survives past the
fence's close.

The defect is in the check's heuristic. It treats *any* masked heading-shaped line as a wrongly-hidden
real heading. That premise held only while no phase SUMMARY legitimately contained a fenced
heading-shaped line — and a SUMMARY documenting fence defects must contain one, because reproducing
the defect is the evidence. The control cannot distinguish "masked because inside a correctly-closed
fence" from "masked because a fence wrongly stayed open", which are the two cases it exists to tell
apart.

**Why it is accepted rather than fixed, and what is accepted with it.**

The underlying behaviour this gate protects is independently proven correct by checks that do not
share the heuristic: `_fenced_line_mask` returns `[True, True, True, True]` for an over-indented
closer (GE-01 closed), the corpus test dies under a blinded real `_fenced_line_mask` (GE-02 closed),
and mutants M-09..M-12 are killed by named controls. The residual is a reporting defect in one check
over one file, not a gap in the enforcement it reports on.

**The cost, stated plainly rather than minimised:** the suite carries **two permanently red tests**
until this is repaired. That is worse than a prose-only residual, because a standing red trains
readers to discount red. It was NOT silently suppressed — no `xfail`, no `skip`, no narrowing of the
scanned corpus — because tailoring the measurement to the result is the exact defect class this phase
spent five waves eliminating, and doing it here would be the sixth instance. The redness is the
honest cost of the acceptance.

**What would close it, for whoever picks this up.** Compare against a reference: derive the set of
headings visible under a known-good parse and assert the mask hides none of *those*, instead of
asserting no masked line is heading-shaped. That distinguishes the two cases directly. Any such
repair needs its own mutant in `_MUTANTS` — a gate repaired without one has no better claim than the
four repairs that preceded it in this phase.

**Explicitly not done here:** `14-14-SUMMARY.md` was not edited to make the gate pass. Its fenced RED
captures are the evidence wave 14 was required to produce.

---

*Phase: 14-v1-0-debt-triage*
*D1 logged by: plan 14-12, Task 4*
*D2 logged by: the wave-14 orchestrator, on the developer's 2026-09-09 acceptance ruling*
*Date: 2026-09-09*
