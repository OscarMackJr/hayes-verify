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

---

*Phase: 14-v1-0-debt-triage*
*Logged by: plan 14-12, Task 4*
*Date: 2026-09-09*
