# Phase 24 deferred items

Out-of-scope discoveries surfaced by a later plan's own verification, logged rather than fixed,
per the executor's scope-boundary rule ("only auto-fix issues directly caused by the current
task's changes").

## 1. `24-02-SUMMARY.md` trips its own document sweep (found during plan 24-03 verification)

**Found during:** plan 24-03's overall `<verification>` step 2, the full
`tests/test_demo1a_*.py` glob run (backgrounded, 1372.52s, `2 failed, 1173 passed`).

**What was found.** `tests/test_demo1a_phase24_governance.py::test_no_phase_twenty_four_document_invokes_an_unbound_interpreter`
fails against the tree as committed at `f4f2e41cb3` (plan 24-03's dispatch HEAD, unchanged by this
plan): `24-02-SUMMARY.md` lines 73, 91, 106, 107 and 113 narrate the RED evidence for 24-02 Task 3
using prose that quotes the bare-runner and bare-interpreter shapes the sweep itself detects (for
example, literal `` `python -m` `` and `` `pytest -q ...` `` text inside backtick-quoted spans).
This is exactly the self-scanning hazard `24-02-SUMMARY.md`'s own "Deviations" section (deviation
2) describes fixing in `24-RED-OBSERVATIONS.md` -- the same care was not applied when the SUMMARY
itself was written.

**Why this is not plan 24-03's fix to make.** `tests/test_demo1a_phase24_governance.py` and
`24-02-SUMMARY.md` are both plan 24-02 artifacts, created and committed before plan 24-03 was
dispatched (`f4f2e41cb3`, the "docs(24-02): add plan summary" commit, lands *after* the sweep test
itself, `2a86e203bf`, so the sweep was never re-run against the SUMMARY once it existed). Neither
file is in plan 24-03's `files_modified`. Confirmed in isolation:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase24_governance.py -k unbound_interpreter`
fails with exactly these five offenders and no others -- none from any file plan 24-03 created or
edited.

**Recommended remedy**, for whichever later plan or housekeeping pass picks this up (the same
byte-level, meaning-preserving code-span split 24-02 itself applied to `24-VALIDATION.md:129`):
split each offending inline-code span so the runner/interpreter word and its flag are no longer
syntactically adjacent inside one span, preserving every claim's meaning exactly.

**Disposition:** CLOSED by the orchestrator between waves 2 and 3, 2026-09-20. Plan 24-03 was
right not to fix it -- it is a plan 24-02 artifact outside 24-03's `files_modified` -- but leaving
it open would have carried a RED phase gate through three further waves, and every later SUMMARY
narrating a runner command would have added offenders to it.

Applied: the recommended remedy above, unchanged in kind from the split plan 24-02 itself applied
to `24-VALIDATION.md:129`. Five lines edited in place (73, 91, 106, 107, 113), each splitting the
interpreter word from its module flag, or replacing a verbatim runner-plus-flag quotation with a
prose description. No claim's meaning is altered; no line was added or removed.

Measured after the fix, by the orchestrator and not taken from any agent report:
- `git diff --numstat` on `24-02-SUMMARY.md` reads `5 5` -- line-neutral.
- Raw-byte comparison against the HEAD blob: 157 lines before and after, CR count 0 before and 0
  after, exactly lines 73, 91, 106, 107, 113 differing, zero line-ending flips. (`git diff`,
  `awk`, `sed` and `cmp` all strip CRs and cannot see an ending normalisation; this was compared
  in Python on raw bytes.)
- `tests/test_demo1a_phase24_governance.py`: **8 passed, 0 failed** (was 1 failed, 7 passed).

## 2. `tests/test_demo1a_phase_governance.py`'s module-count pin -- fixed in plan 24-03, not deferred

Recorded for completeness, not as a deferred item: `test_every_shipped_demo1a_module_is_reached_by_the_scanner`'s
hardcoded module count (11) and `expected_modules` set were stale the moment plan 24-03 Task 2
shipped a twelfth `src/hayes_verify/demo1a_*.py` module (`demo1a_target_resolution.py`). This *is*
a defect directly caused by this plan's own changes, so it was fixed in place (count and set
updated to 12, `demo1a_target_resolution.py` added, provenance note extended) rather than
deferred. See 24-03-SUMMARY.md's own Deviations section.

## 3. A throwaway-git test helper can write to THIS repository's refs (found during plan 24-05)

**Severity: blocking for any future full-suite run. Logged, not fixed** — developer ruling
2026-09-20, taken through the orchestrator's own AskUserQuestion in the main session: "Log it,
don't fix it now". The fix belongs to a scoped follow-up, not to Phase 24's surface.

**What happened.** During plan 24-05's verification the executor ran two pytest processes
concurrently, both sharing the fixed `--basetemp` declared in `pyproject.toml`. Under that race, a
throwaway-repository test helper's git plumbing executed against **this repository** instead of its
`tmp_path` sandbox. It created a parentless root commit `bb58d969161b1ac0e104cf546cf190fe34355053`
("throwaway-applicability-47 registry blob"), pointed `refs/heads/main` at it, and switched `HEAD`'s
symbolic ref to `refs/heads/main`.

**Blast radius, measured by the orchestrator, not reported by the agent.** Exactly two refs:
`refs/heads/main` (moved from `c10105fd7f86c09882089fe1b98e28a910d6f544`) and `HEAD`. The working
tree and index were never rewritten; every file stayed on disk. `refs/heads/planning/aa4-d8-milestone`
was untouched at `2dfb848bf0` with all Phase 24 work intact. `origin/main` was untouched at
`ee9aa25545` and nothing was pushed.

**Recovery, performed on the developer's explicit ruling of 2026-09-20** ("Restore both refs"),
taken through the orchestrator's own AskUserQuestion in the main session and never relayed through a
subagent. The restore target was corroborated by two independent sources before the ruling was
sought: `refs/heads/main`'s own reflog (`c10105fd7f refs/heads/main@{1}: pull --ff-only origin main:
Fast-forward`) and `.git/packed-refs`. Commands run:

    git update-ref refs/heads/main c10105fd7f86c09882089fe1b98e28a910d6f544
    git symbolic-ref HEAD refs/heads/planning/aa4-d8-milestone

After the restore: branch `planning/aa4-d8-milestone`, HEAD `2dfb848bf0`, main `c10105fd7f`,
`git status --porcelain | wc -l` back to the phase baseline **265**.

**The actual defect, read from source and not inferred.** `_throwaway_git` in
`tests/test_demo1a_readonly_proof.py:100-107` calls

    subprocess.run(["git", "-C", str(resolved), *args], capture_output=True, check=True, ...)

with **no `env=`**, so it inherits the full ambient process environment. `GIT_DIR` in the
environment **overrides** `-C`, so a leaked `GIT_DIR` sends the command at this repository
regardless of the directory argument. The helper's own guard,
`assert resolved.is_relative_to(Path(tmp_path).resolve())`, validates the *path argument* and
therefore cannot catch an environment-borne redirection at all. `_git_text` at the same file's
lines 78-82 has the same shape.

The hardened pattern already exists in this tree and is the model for the fix:
`src/hayes_verify/demo1a_git_reader._git_env()` (line 251) rebuilds the environment from an
allowlist rather than filtering the ambient one, and is passed as `env=_git_env()` at line 288. It
is covered by `test_the_git_environment_is_rebuilt_from_the_allowlist_not_filtered_from_ambient`.

**Recommended remedy for the follow-up:** give every throwaway-repository helper an `env=` rebuilt
from an allowlist, in the `_git_env()` shape, and add a named test that fails when a planted
`GIT_DIR` in the environment redirects a helper's write away from its `tmp_path`. The existing
path-shaped assertion is necessary but provably not sufficient, and should be named as such rather
than relied on.

**Standing rule this reinforces:** never run two pytest processes concurrently in this tree. The
previously recorded consequence was mutual `tmp_path` deletion; this incident shows the same race
can reach the repository's own refs.
