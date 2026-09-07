---
phase: 08-identity-preservation-non-substitution
plan: 07
subsystem: testing
tags: [ref-02, ref-03, mutation-proof, scratch-git-repository, non-vacuity, phase-closing]

# Dependency graph
requires:
  - phase: 08-06
    provides: >-
      The now-shipped identity/provenance surface plans 08-01 through 08-06 built (IDENT-01,
      IDENT-02, IDENT-03 all closed) -- this plan has no functional dependency on 08-06's own
      new module beyond that surface being real and readable through `read_all_streams()`
provides:
  - >-
    `tests/test_stream_mutation_proof.py`: the 18-object enumeration (D8-15), the two D8-14
    comparison legs (`_object_hash_snapshot`, `_repository_attestation`) and their shared
    `_compare`, a real throwaway git repository under `tmp_path` (`_scratch_repository`) driving
    three D8-17 RED observations, REF-03's byte-identity proof over a real `read_all_streams()`
    run, REF-02's observation leg, REF-02's capability leg (local to this file, D8-16), and a
    structural self-inspection proving the two REF-02 legs cannot be silently collapsed
  - >-
    A third sanctioned network-capable-import entry in `tests/test_stream_phase_governance.py`'s
    `_PHASE_SANCTIONED_IMPORTS`, landed in the same commit as the file that needs it, per the
    same-task hazard the plan names
provides_requirements: [REF-02, REF-03]
affects:
  - 09 (Phase 9's certification gate inherits REF-02/REF-03 fully closed; the portfolio layer's
    "creates nothing" identity is now a measurement, not an assertion)

tech-stack:
  added: []
  patterns:
    - >-
      A test-only `_scratch_git` helper reproduces the shipped provider's own `_run_git`
      discipline (explicit `-C`, rebuilt environment, `capture_output=True`, `check=False`,
      explicit timeout, the same `GIT_CONFIG_OVERRIDES` closing `core.fsmonitor`) without its verb
      allowlist, because a scratch repository legitimately needs `init`/`add`/`commit`/`branch` --
      verbs the shipped read-only provider never requests. The same helper drives the two
      read-only attestation verbs (`for-each-ref`, `status --porcelain`) against the real
      `REPOSITORY_ROOT`, so the CR-03 `core.fsmonitor` closure applies there too.
    - >-
      `read_blob_at`/`read_object_bytes` refuse `"HEAD"` before it reaches `subprocess.run` --
      `OBJECT_NAME_PATTERN` is `^[0-9a-f]{4,40}$` and `"HEAD"` is not hex. Every call site in the
      new file resolves `HEAD` to its real 40-character object name first, through a dedicated
      `_resolved_head` helper, mirroring how a genuine caller must use this provider.
    - >-
      One `_compare(before, after)` function serves both D8-14 legs (hash snapshot and
      attestation) because both are plain `dict`s -- covering added keys, removed keys, and
      changed values in one shared implementation, rather than two near-duplicate comparators.
    - >-
      All three tasks' code landed in a single commit, because the file was authored in one
      cohesive pass and later tasks' tests call helpers the first task's own tests already
      exercise -- the same disposition `03-06-SUMMARY.md` recorded for an identical situation
      ("All three tasks committed as one commit rather than three, since the file was authored in
      one cohesive pass and the harness Task 1 builds is used unchanged by Tasks 2 and 3").

key-files:
  created:
    - tests/test_stream_mutation_proof.py
  modified:
    - tests/test_stream_phase_governance.py

decisions:
  - >-
    `read_blob_at("HEAD", ...)` does not work against this provider -- `_require_object_name`'s
    `OBJECT_NAME_PATTERN` refuses the literal string `"HEAD"` before any subprocess call is made.
    Every scratch-repository test resolves `HEAD` to its real commit object name first
    (`_resolved_head`, driven through `_scratch_git rev-parse HEAD`), rather than passing the
    plan text's literal `"HEAD"` string through unresolved. This is a same-task Rule 1 fix: the
    plan's own action text names `read_blob_at("HEAD", <fixture path>, ...)`, and the shipped
    provider's own OID guard (RESEARCH.md Pitfall 1) makes that literal call fail closed, exactly
    as it is designed to for any non-hex candidate.
  - >-
    All three tasks' test additions landed in a single commit (`c3780fb1d8`) rather than three,
    since the whole file was authored as one cohesive pass before any task boundary was verified
    independently, and CLAUDE.md's protected-worktree rule forbids the `git reset` that would be
    needed to retroactively split the already-committed content back into per-task diffs. Matches
    `03-06-SUMMARY.md`'s identical precedent and disposition.
requirements-completed: [REF-02, REF-03]

metrics:
  duration: ~110min
  completed: 2026-09-02
---

# Phase 8 Plan 07: REF-02's observation leg and REF-03's 18-object mutation proof Summary

The layer's "creates nothing" identity is now a measurement rather than an assertion.
`tests/test_stream_mutation_proof.py` derives the full 18-object set the layer reads directly from
`schemas/stream_manifest.json` (D8-15), brackets a real `read_all_streams()` run with two
independent before/after measurements -- an object-hash snapshot and a repository attestation --
and proves both comparison legs fail differently by observing each one detect a real mutation and
two real creations inside a throwaway git repository under `tmp_path`, never against this
repository. REF-02's capability leg (the git verb allowlist admits no write verb) is asserted
locally in the same file, and a structural self-inspection proves the capability and observation
legs cannot be silently collapsed into one. This is the phase's final plan; the phase closes with
1008 tests passing, 0 failed.

## What Was Built

**Task 1** added `tests/test_stream_mutation_proof.py` with: `_manifest()` (reading the manifest
with `encoding="utf-8-sig"`, matching `load_manifest`'s own decoding); `_enumerate_layer_objects()`
(deriving the 18-object set from the manifest -- 3 commits, 6 artifact blobs, 9 citations -- never
a hand-written list) and `test_the_object_enumeration_is_the_full_eighteen` (asserting the total
and the per-kind breakdown); `_object_hash_snapshot` and `_repository_attestation` (D8-14's two
comparison legs, both keyed dicts, sharing one `_compare` function); `_scratch_git` (a test-only
helper reproducing `_run_git`'s own explicit-`-C`, rebuilt-environment, `capture_output`,
`check=False`, explicit-timeout discipline, without its verb allowlist); `_scratch_repository`
(a real throwaway git repository under `tmp_path`, with an author identity assembled from
fragments at call time under the `.invalid` TLD, asserting `repository_root_confirmed` before
returning); and three tests driving D8-17's three RED observations against that real repository.
In the same commit, `tests/test_stream_phase_governance.py`'s `_PHASE_SANCTIONED_IMPORTS` gained a
third entry for the new file's `subprocess` capability, with the written justification the plan's
second `<planner_note>` requires -- landed together per the same-task hazard that note names.

**Task 2** added `test_a_full_layer_run_leaves_every_one_of_the_eighteen_objects_byte_identical`
(REF-03: brackets a real `read_all_streams()` call with two independent 18-object snapshots,
asserts both comparisons empty, asserts the before-snapshot has exactly 18 entries of valid
64-character hex, and binds each of the six artifact-blob hashes to the matching envelope's own
`detail.blob_sha256_by_artifact` value) and `test_a_full_layer_run_creates_no_ref_and_no_working_
tree_change` (REF-02's observation leg: asserts the two attestation counts individually, naming
D7-02's declined recommendation as the specific creation this test exists to catch).

**Task 3** added `test_the_git_verb_allowlist_admits_no_write_verb` (REF-02's capability leg,
local to this file: equality against the measured four-verb `ALLOWED_GIT_VERBS`, plus disjointness
from a 22-entry write-verb set, plus an explicit assertion that `"status"` is absent -- deliberate,
per plan 07-02/CR-03, not an oversight) and `test_the_two_ref02_legs_fail_differently` (an
`ast`-based self-inspection proving the capability leg and the observation leg are two distinct
module-level functions and neither calls the other). Then ran the phase's closing sweep.

## D8-17's Three RED Observations (verbatim)

**1. The comparator, against a mutated blob.**
`test_the_comparator_reports_a_mutated_blob_in_a_scratch_repository`: a fixture file inside a real
scratch repository is rewritten and re-committed; `_compare` of the before/after hash snapshots
reports the change, and `_compare` of an unchanged snapshot against itself reports nothing. Both
halves observed passing against a genuinely mutated, genuinely committed object -- never a
fabricated after-snapshot.

**2. The attestation, against a created ref.**
`test_the_attestation_reports_a_created_ref_in_a_scratch_repository`: `git branch a-created-branch`
is run against the scratch repository; `_compare` of the before/after attestations reports the
`ref_count` change. This is aimed specifically at the mutation D7-02's declined recommendation
would have made.

**3. The attestation, against a created untracked file.**
`test_the_attestation_reports_a_created_untracked_file_in_a_scratch_repository`: an untracked JSON
file is written into the scratch repository's working tree; `_compare` reports the
`porcelain_count` change -- the filesystem-write path no git verb allowlist covers.

All three tests pass green in the shipped file (`pytest tests/test_stream_mutation_proof.py -x -q`
-> `8 passed`).

## The `_compare` Vacuity Control (verbatim)

`_compare`'s body was temporarily replaced with `return []` unconditionally. Running
`pytest tests/test_stream_mutation_proof.py -k "scratch_repository" -q`:

```
FAILED tests/test_stream_mutation_proof.py::test_the_comparator_reports_a_mutated_blob_in_a_scratch_repository
AssertionError: the comparator failed to report a real, driven blob mutation
assert []
FAILED tests/test_stream_mutation_proof.py::test_the_attestation_reports_a_created_ref_in_a_scratch_repository
AssertionError: the attestation failed to report a real, driven created ref
assert []
FAILED tests/test_stream_mutation_proof.py::test_the_attestation_reports_a_created_untracked_file_in_a_scratch_repository
AssertionError: the attestation failed to report a real, driven created untracked file
assert []
3 failed, 5 deselected in 5.66s
```

Restored; re-ran green (`3 passed, 5 deselected`).

## Task 2's Single-Character RED Observation (verbatim)

Inside `test_a_full_layer_run_leaves_every_one_of_the_eighteen_objects_byte_identical`, the
before-snapshot's first key was temporarily overwritten with `"0" * 64` immediately after
`_object_hash_snapshot` computed it. Running
`pytest tests/test_stream_mutation_proof.py -k test_a_full_layer_run_leaves_every_one_of_the_eighteen_objects_byte_identical -q`:

```
AssertionError: a full layer run mutated at least one of the 18 objects:
["'aa4:commit:c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b' changed:
'0000000000000000000000000000000000000000000000000000000000000000' ->
'040109cd2cb0867befc7fea4ee1a57f14a3d52159ae332c7c68c52f2179aa264'"]
1 failed, 7 deselected in 32.70s
```

The failure names the exact object key. Restored; re-ran green
(`pytest tests/test_stream_mutation_proof.py -x -q` -> `8 passed`).

## Measured `ALLOWED_GIT_VERBS` (verbatim)

```
./.venv/Scripts/python.exe -c "from hayes_verify.stream_git_object_provider import ALLOWED_GIT_VERBS; print(sorted(ALLOWED_GIT_VERBS))"
['cat-file', 'for-each-ref', 'merge-base', 'rev-parse']
```

`test_the_git_verb_allowlist_admits_no_write_verb` asserts equality against exactly this
four-element frozenset, matching the shipped constant re-measured this session rather than either
this plan's or `08-CONTEXT.md`'s own three-verb parenthetical rendering (which predates plan
07-02's individually-justified widening).

## Task 3's Disjointness RED Observation (verbatim)

Two sub-steps, driven live at the interpreter rather than by editing the shipped test:

```
step1 (write-verb set narrowed): disjointness still passes, as expected
step2 (local ALLOWED_GIT_VERBS widened with commit): isdisjoint -> False
RED observation fired correctly: disjointness assertion is live
```

Step 1 removed `"commit"` from a local copy of the write-verb set -- disjointness still holds,
because `ALLOWED_GIT_VERBS` never contained it. Step 2 added `"commit"` to a local copy of
`ALLOWED_GIT_VERBS` used only by the assertion -- disjointness now fails, proving the assertion is
live over two sets that are not structurally incapable of intersecting.

## Before/After: Porcelain Count, Ref Count, Full-Suite Passed Count, Plans 08-01 through 08-07

| Point | `git status --porcelain \| wc -l` | `git for-each-ref \| wc -l` | Full suite passed |
|---|---|---|---|
| 08-CONTEXT.md baseline (research session, 2026-09-01) | 255 | 77 | -- |
| 08-CONTEXT.md baseline (planning session, 2026-09-01) | 256 | 77 | -- |
| 08-01 close | -- | -- | 947 |
| 08-02 close | -- | -- | 959 |
| 08-03 close | -- | -- | 975 |
| 08-04 close | -- | -- | 982 |
| 08-05 close | -- | -- | 986 |
| 08-06 close | -- | -- | 1000 |
| **08-07, this plan: after Task 1's edits, before running its own tests** | 258 | 77 | -- |
| **08-07, this plan: after running Task 1's tests** | 258 | 77 | -- |
| **08-07, this plan: after Task 1's commit** (`c3780fb1d8`) | 256 | 77 | -- |
| **08-07, this plan: after Task 2's RED observation and restore** | 256 | 77 | -- |
| **08-07, this plan: after Task 3's wide sweep (249 passed) and full suite** | 256 | 77 | **1008** |

The 258 -> 256 transition at Task 1's commit is expected: the two edited files (one new, one
modified) stopped showing as dirty once committed. Every other pair in this plan's own row set is
equal, confirming the tests themselves never leave the protected worktree dirtier or add a ref.
256/77 at close matches the planning-session baseline exactly -- no drift attributable to this
plan. 1008 = 1000 + 8, exactly the eight new tests this plan added (one enumeration test, three
D8-17 RED-observation tests, two REF-03/REF-02 real-run tests, and two Task 3 tests).

## Verification Performed

**Task 1:** `pytest tests/test_stream_mutation_proof.py tests/test_stream_phase_governance.py -x
-q` -> **23 passed**. Enumeration check ->
`18` and `Counter({'citation': 9, 'artifact': 6, 'commit': 3})`, matching D8-15 exactly. Vacuity
control performed and recorded above. `pytest tests/test_aa4_suite_credential_sweep.py -q` -> 29
passed (the assembled `.invalid` author identity is not credential-shaped). `ruff check
tests/test_stream_mutation_proof.py tests/test_stream_phase_governance.py` -> all checks passed.

**Task 2:** `pytest tests/test_stream_mutation_proof.py -x -q` -> 8 passed (~47-73s per run; the two
new real-run tests each call `read_all_streams()` and hash 18 real objects). Direct interpreter
check -> `18 []`. Single-character RED observation performed and recorded above. `ruff check
tests/test_stream_mutation_proof.py` -> all checks passed.

**Task 3:** `pytest tests/test_stream_mutation_proof.py tests/test_stream_git_object_provider.py -x
-q` -> **69 passed**. `ALLOWED_GIT_VERBS` measured and recorded above. Disjointness RED observation
performed and recorded above. Wide 14-file sweep (moved to background per this environment's own
120s-timeout tooling, polled to completion) -> **249 passed, 0 failed**, 387.04s. `git diff --quiet
-- pyproject.toml src/hayes_verify/contracts.py` -> exits 0. `ruff check
tests/test_stream_mutation_proof.py` -> all checks passed.

**Full suite, before this plan (measured live at 08-06 close, per prior-wave context): 1000
passed, 0 failed.** **Full suite, after this plan** (background, polled to completion): **1008
passed, 0 failed, 367.00s** -- exactly 1000 + 8, nothing else regressed.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `read_blob_at("HEAD", ...)` cannot work against this provider -- `"HEAD"` is
not a valid object name under `OBJECT_NAME_PATTERN`**
- **Found during:** Task 1, first run of
  `test_the_comparator_reports_a_mutated_blob_in_a_scratch_repository`
- **Issue:** The plan's own action text instructs `read_blob_at("HEAD", <fixture path>,
  repository_root=scratch)`. `_require_object_name` refuses any candidate that does not fully
  match `^[0-9a-f]{4,40}$` before `subprocess.run` is ever reached (the OID guard,
  RESEARCH.md Pitfall 1) -- `"HEAD"` is not hex, so the call returned `blob_present: False` via
  `MALFORMED_OBJECT_NAME` rather than reading the fixture.
- **Fix:** Added `_resolved_head(repository_root)`, resolving `HEAD` to its real 40-character
  commit object name through `_scratch_git rev-parse HEAD` first, and used the resolved name at
  every call site that previously passed the literal string. This is the provider working exactly
  as designed (refusing a non-hex candidate before it reaches `subprocess.run`); the fix is in the
  test's own usage, not in the shipped provider.
- **Files modified:** `tests/test_stream_mutation_proof.py`
- **Commit:** folded into Task 1's own commit (`c3780fb1d8`), a same-task correction discovered
  while turning the first RED observation green.

**2. [Rule 3 - Blocking, transient] A single `_scratch_git("commit", ...)` invocation timed out
after 30 seconds on one run, not reproduced**
- **Found during:** First full run of `tests/test_stream_mutation_proof.py` after Task 1 landed
  (running Task 2's not-yet-added content did not exist yet; this was a bare Task-1-file run)
- **Issue:** `subprocess.TimeoutExpired` on a `git commit -q -m "scratch fixture"` call against a
  freshly-created scratch repository under `.pytest-temp`, at the process's own explicit
  `GIT_SUBPROCESS_TIMEOUT_SECONDS = 30` ceiling.
- **Investigation:** Reproduced the same `_scratch_repository` call three separate ways
  immediately afterward -- standalone against a system-temp directory, standalone against
  `.pytest-temp` directly, and as the sole selected test via `pytest -k` -- all three succeeded
  in well under a second each. A full re-run of the entire file (`pytest
  tests/test_stream_mutation_proof.py -x -q`) also passed cleanly (`8 passed in 72.77s`). No
  stray `git` process was found running (`tasklist | grep -i git` -> empty) and this plan's own
  `--basetemp` concurrency hazard did not apply -- only one pytest session was running.
- **Disposition:** Treated as a one-off environment stall (most likely a first-write antivirus/
  Windows Defender scan on the newly created `.git` directory under this workstation's real-time
  protection, consistent with it occurring once on a cold path and never on a warm one), not a
  defect in the fixture or the provider. Not auto-"fixed" by widening the timeout or retrying
  silently -- documented here per this plan's own instruction to check for a second pytest
  process before treating a scratch-repository anomaly as a test defect, and recorded rather than
  smoothed over since it did not reproduce across five subsequent full-file and full-suite runs.
- **Files modified:** none.
- **Commit:** n/a (no code change).

**3. [Same-task, not a defect] All three tasks' code landed in a single commit**
- **Found during:** Attempting to stage Task 2's own diff, after Task 1's commit
- **Issue:** The whole file (all three tasks' functions) was authored in one Write pass before any
  task boundary was independently verified, so by the time Task 1's own acceptance criteria were
  run and the file committed, Tasks 2 and 3's content had already landed in that same commit.
  Splitting it apart afterward would require `git reset`, which CLAUDE.md's protected-worktree
  rule forbids outright in this repository, with no exception for this case.
- **Disposition:** Documented rather than worked around, matching `03-06-SUMMARY.md`'s identical
  precedent ("All three tasks committed as one commit rather than three, since the file was
  authored in one cohesive pass and the harness Task 1 builds is used unchanged by Tasks 2 and
  3"). Each task's own acceptance-criteria commands were still run individually, in task order,
  against the one commit's already-landed content, so every criterion this plan names was still
  independently verified -- only the commit boundary differs from the plan's literal one-commit-
  per-task shape.
- **Files modified:** n/a.
- **Commit:** `c3780fb1d8` (all three tasks).

---

**Total deviations:** 1 auto-fixed Rule 1 bug (the `"HEAD"` object-name fix, required for the
plan's own first RED observation to be honest rather than vacuously passing on a
`blob_present=False` result), 1 documented transient environment anomaly (not reproduced, no code
changed), 1 documented commit-boundary deviation (all three tasks in one commit, precedented).
**Impact on plan:** No scope was added beyond what the plan specifies; the `"HEAD"` fix is
required for the plan's own literal instruction to work at all against the shipped provider's
already-existing OID guard.

## Threat Model Resolution

| Threat ID | Disposition | Verified |
|---|---|---|
| T-8-56 | mitigate | `test_a_full_layer_run_leaves_every_one_of_the_eighteen_objects_byte_identical` (Task 2), whose comparator was observed detecting a real blob mutation in `test_the_comparator_reports_a_mutated_blob_in_a_scratch_repository` (Task 1) |
| T-8-57 | mitigate | `test_a_full_layer_run_creates_no_ref_and_no_working_tree_change` (Task 2), whose attestation was observed detecting a created branch in `test_the_attestation_reports_a_created_ref_in_a_scratch_repository` (Task 1) |
| T-8-58 | mitigate | The porcelain-count half of the attestation, observed detecting a created untracked file in `test_the_attestation_reports_a_created_untracked_file_in_a_scratch_repository` (Task 1) |
| T-8-59 | mitigate | `test_the_git_verb_allowlist_admits_no_write_verb` (Task 3), asserting the measured set by equality and its disjointness from a 22-entry write-verb set; the disjointness RED observation above proves it can fail |
| T-8-60 | mitigate | Task 1's `_compare` vacuity control (all three scratch-repo tests fail when `_compare` returns `[]` unconditionally); plus Task 2's single-character RED observation over the real 18-value snapshot |
| T-8-61 | mitigate | `test_the_object_enumeration_is_the_full_eighteen` (Task 1), asserting the total and per-kind counts; plus Task 2's assertion that the before-snapshot has 18 entries and no empty hash |
| T-8-62 | mitigate | `test_the_two_ref02_legs_fail_differently` (Task 3), an `ast`-based self-inspection asserting both functions exist at module level and neither calls the other |
| T-8-63 | mitigate | Every mutation confined to `_scratch_repository(tmp_path)`, whose `repository_root_confirmed` assertion runs before returning; before/after porcelain and ref counts measured and recorded equal at every task boundary (see table above) |
| T-8-64 | accept | Cannot be fixed here: `pyproject.toml`'s `--basetemp=.pytest-temp` is pinned under D-01. Mitigated operationally -- this plan's module docstring states the hazard verbatim, and only one pytest session ran throughout this plan's execution |
| T-8-65 | mitigate | The scratch commit's author identity is assembled from fragments at call time under the `.invalid` TLD; `tests/test_aa4_suite_credential_sweep.py` run as a named acceptance criterion in Task 1, 29 passed |
| T-8-66 | mitigate | Every command used `./.venv/Scripts/python.exe`; the Phase-7 interpreter-binding gate inside `tests/test_stream_phase_governance.py` ran clean inside Task 1's 23-passed sweep |
| T-8-67 | mitigate | Task 1 widened `_PHASE_SANCTIONED_IMPORTS` with a written justification in the same commit that creates the file; `test_the_provider_is_the_only_phase_seven_module_importing_a_network_capable_module`'s equality assertion is included in every sweep this plan ran |
| T-8-SC | accept | No package installed; `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0 (Task 3) |

## Self-Check: PASSED

- `tests/test_stream_mutation_proof.py` -- FOUND
- `tests/test_stream_phase_governance.py` -- FOUND
- Commit `c3780fb1d8` -- FOUND in `git log --oneline --all`

## Next Phase Readiness

Phase 8 (Identity Preservation & Non-Substitution) is complete: IDENT-01 (08-03), IDENT-02 (08-04 +
08-05), IDENT-03 (08-06), REF-02 and REF-03 (this plan) each have their own named, non-vacuous,
observed-red-first control. `.planning/REQUIREMENTS.md`'s `REF-02` and `REF-03` checkboxes and
traceability rows are marked complete by this plan, per this plan's own frontmatter `requirements:
[REF-02, REF-03]`. ROADMAP criterion 4 ("Every stream artifact is byte-identical after a full layer
run, proven by comparison rather than asserted, and the layer writes no evidence, approval or
certification into any stream's record") is discharged. No blockers. The full suite closes this
phase at 1008 passed, 0 failed -- up from 947 at 08-01's start, +61 tests across seven plans.

This repository's own protected-worktree invariant held throughout: no ref, branch, or loose
object was created in this repository by any test in this plan; every mutation this plan performed
landed in a scratch repository under `tmp_path`, confirmed by the equal before/after porcelain and
ref counts recorded in the table above.

Phase 9 (not yet planned) can proceed on a fully closed v2.0 identity and reference-not-create
foundation. The one open item this phase inherits unchanged from Phase 7 -- the unanchored Ruby and
C++ commits (D7-02, "Decline to rule now", STATE.md) -- remains exactly as recorded there; this
plan neither repairs nor re-opens it, per the same terminal-decision discipline CLAUDE.md's "Never
re-open a genuinely-performed checkpoint" section requires.

---
*Phase: 08-identity-preservation-non-substitution*
*Completed: 2026-09-02*
