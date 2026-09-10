---
phase: 15-authority-resolution-discovery
plan: 10
subsystem: git-reader
tags: [git, subprocess, security-hardening, capability-allowlist, pathspec-injection]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "demo0_git_reader.py as shipped by plan 15-01 (D15-03 copy-and-scope reader)"
provides:
  - "A read-only invocation guarantee: --no-optional-locks + GIT_OPTIONAL_LOCKS=0 close git status's index-refresh write (CR-01)"
  - "A fence test that actually reaches read_blob_bytes_at's two cat-file argvs (WR-13)"
  - "GIT_LITERAL_PATHSPECS=1 confines ls-files/status glob and :(magic) pathspec interpretation (WR-07), with a targeted --no-literal-pathspecs override for check-ignore, which refuses pathspec magic outright"
  - "path_git_state refuses a non-repository-relative path and confirms the repository root before any git call, and refuses a directory path rather than reporting it as a single tracked/modified/ignored unit (WR-07/WR-08)"
  - "resolve_dirty_paths / resolve_repository_identity emit None, never 0/False, for any unmeasured count or drift value, and collect every sub-resolver's provider_error rather than only the first (WR-05)"
  - "resolve_dirty_paths pins --untracked-files=normal and --ignore-submodules=none, independent of repository/user config, and names its counted unit (WR-06)"
  - "is_scratch_porcelain_entry() matches only a leading .pytest* path segment (IN-03)"
  - "_run_git catches TimeoutExpired/OSError into a named provider_error rather than letting them escape (IN-05)"
  - "LC_ALL=C forced in the child git environment (WR-14 locale half)"
affects: [15-11, 15-12, 15-13, 15-14, 15-15, 15-16, 15-17]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Deterministic scratch-repository fixture forces core.autocrlf=true at the repository level, so a racy-index-refresh regression test reproduces regardless of ambient --system gitconfig (which the reader's own GIT_CONFIG_NOSYSTEM=1 legitimately excludes)"
    - "A capability control forced globally (GIT_LITERAL_PATHSPECS=1) can still break one specific verb (check-ignore); the fix is a targeted per-invocation override for that verb only, not a rollback of the global control"

key-files:
  created:
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md
  modified:
    - src/hayes_verify/demo0_git_reader.py
    - tests/test_demo0_git_reader.py

key-decisions:
  - "CR-01's regression test requires an explicit repository-level core.autocrlf=true in the scratch fixture -- measured on the execution machine, without it the test passes vacuously because GIT_CONFIG_NOSYSTEM=1 (a pre-existing, unrelated, correct hardening control) happens to close off the --system gitconfig entry that otherwise triggers the racy-index-refresh symptom"
  - "check-ignore receives a targeted --no-literal-pathspecs override; the global GIT_LITERAL_PATHSPECS=1 stays in force for every other verb"

requirements-completed: [AUTH-01, AUTH-02]

# Metrics
duration: 22min
completed: 2026-09-10
---

# Phase 15 Plan 10: Reader Read-Only Invocation + Confinement Hardening Summary

**Closed CR-01 (git status's optional index-refresh write), WR-13 (a fence test that never reached
read_blob_bytes_at's cat-file calls), and the reader-side warnings/info items WR-05, WR-06, WR-07,
WR-08, WR-14 (locale half), IN-03, IN-05 -- discovering and fixing a genuine check-ignore
regression from the WR-07 fix along the way.**

## Performance

- **Duration:** ~22 min core execution (plus investigation time deriving a reliable CR-01
  reproduction; see Deviations)
- **Started:** 2026-09-10T16:24:43Z
- **Completed:** 2026-09-10T16:46:02Z
- **Tasks:** 2 completed
- **Files modified:** 2 (`src/hayes_verify/demo0_git_reader.py`,
  `tests/test_demo0_git_reader.py`); 1 created
  (`.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md`)

## Accomplishments

- Made read-only a property of every invocation `_run_git` makes: `--no-optional-locks` precedes
  the verb in every argv, and `_git_env` forces `GIT_OPTIONAL_LOCKS=0`, `GIT_LITERAL_PATHSPECS=1`,
  and `LC_ALL=C` over any ambient value.
- Strengthened the argument-fence test to prove it reaches both of `read_blob_bytes_at`'s
  `cat-file` argvs (`-e` and `blob`), not just `path_git_state`'s.
- `path_git_state` now refuses a non-repository-relative path with zero git calls, confirms the
  repository root before any other call, and refuses a directory path rather than reporting a
  single (and potentially wrong) tracked/modified/ignored state for it.
- `resolve_dirty_paths` and `resolve_repository_identity` now emit `None` for any value that was
  never actually measured (a failed count or an uncomputable drift flag), and collect every
  sub-resolver's `provider_error`, not only the first.
- `resolve_dirty_paths` pins `--untracked-files=normal` and `--ignore-submodules=none` explicitly,
  so repository or user configuration can no longer change what the dirty count counts.
- Replaced the bare-substring scratch-path filter with `is_scratch_porcelain_entry`, which matches
  only a leading `.pytest*` path segment.
- `_run_git` catches `TimeoutExpired`/`OSError` into a named `(128, b"", ...)` result instead of
  letting them escape.
- Discovered and fixed a genuine regression introduced by the WR-07 fix itself: `check-ignore`
  fatally rejects `GIT_LITERAL_PATHSPECS=1` ("pathspec magic not supported by this command:
  'literal'"), which was silently turning every ignored-state read against `../ems` into
  `PATH_STATE_READ_FAILED` (4 tests in `tests/test_demo0_source_classifier.py` were skipping
  before this was found and fixed).

## Task Commits

Each task followed RED (`test(...)`) then GREEN (`feat(...)`):

1. **Task 1: CR-01 / WR-13 / WR-07 (pathspec) / WR-14 (locale) / IN-05**
   - `f78fe8ff85` — `test(15-10): add failing regression tests for CR-01/WR-13/WR-07/WR-14/IN-05`
   - `9d8f399905` — `feat(15-10): make read-only a property of the invocation (CR-01/WR-13/WR-07/WR-14/IN-05)`
2. **Task 2: WR-05 / WR-06 / WR-07 (directories) / WR-08 / IN-03**
   - `622575acb5` — `test(15-10): add failing regression tests for WR-05/WR-06/WR-07/WR-08/IN-03`
   - `db235c70cf` — `feat(15-10): no measured-looking defaults, confined path reads (WR-05/06/07/08/IN-03)`
     (includes the mid-task `check-ignore` / `GIT_LITERAL_PATHSPECS` fix)

**Plan metadata:** committed below, this file plus `STATE.md`/`ROADMAP.md`/`REQUIREMENTS.md` are
orchestrator-owned per repository override 1 and are NOT touched or committed by this executor.

## Files Created/Modified

- `src/hayes_verify/demo0_git_reader.py` — `--no-optional-locks`/`GIT_OPTIONAL_LOCKS=0`,
  `GIT_LITERAL_PATHSPECS=1` (with the targeted `check-ignore` override),
  `LC_ALL=C`, `TimeoutExpired`/`OSError` capture, `PATH_NOT_REPOSITORY_RELATIVE`/`PATH_IS_DIRECTORY`
  refusals in `path_git_state`, `None`-not-measured-default semantics and joined
  `provider_error`s in `resolve_dirty_paths`/`resolve_repository_identity`,
  `--untracked-files=normal`/`--ignore-submodules=none` pinning, `is_scratch_porcelain_entry`.
- `tests/test_demo0_git_reader.py` — thirteen new/strengthened tests (six in Task 1, seven in
  Task 2, including the Step E update to `test_both_dirty_path_counts_are_emitted_and_the_
  authoritative_one_is_named`), plus `_scratch_repository(tmp_path)` and a `toplevel`-aware
  `_argv_recorder`.
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` — created;
  verbatim RED captures for both tasks, plus the CR-01 reproduction-derivation disclosure.

## New/Strengthened Tests, Mapped to Finding IDs

| Test (`tests/test_demo0_git_reader.py::`) | Finding |
|---|---|
| `test_no_reader_call_writes_the_index_of_the_repository_it_reads` | CR-01 |
| `test_every_invocation_disables_optional_locks_before_the_verb` | CR-01 |
| `test_every_path_argument_is_fenced_behind_a_bare_double_dash` (strengthened) | WR-13 |
| `test_a_glob_or_magic_pathspec_never_reads_as_tracked` | WR-07 |
| `test_git_runs_under_the_c_locale_regardless_of_ambient_locale` | WR-14 (locale half) |
| `test_a_timeout_or_missing_git_becomes_a_named_provider_error` | IN-05 |
| `test_a_failed_resolution_emits_none_not_a_measured_default` | WR-05 |
| `test_every_sub_resolver_error_is_recorded` | WR-05 |
| `test_the_dirty_count_ignores_repository_untracked_file_configuration` | WR-06 |
| `test_a_directory_path_is_refused_before_any_git_call` | WR-07 (directories) |
| `test_path_git_state_refuses_an_unconfirmed_root_or_a_non_relative_path` | WR-08 |
| `test_the_scratch_filter_matches_only_a_leading_pytest_segment` | IN-03 |
| `test_both_dirty_path_counts_are_emitted_and_the_authoritative_one_is_named` (updated) | IN-03 (filter switch) |

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `check-ignore` fatally rejects `GIT_LITERAL_PATHSPECS=1`**
- **Found during:** Task 2's Step E verification run of
  `tests/test_demo0_source_classifier.py` (the WR-07 fix's own consumer check) — 4 of 15 tests
  started skipping with `PATH_STATE_READ_FAILED` against real `../ems` paths that had previously
  read cleanly.
- **Issue:** Task 1's fix forces `GIT_LITERAL_PATHSPECS=1` globally in `_git_env`. Measured
  directly: `git --no-optional-locks -C ../ems check-ignore -- registry/adjudication_rules.json`
  under that env exits 128 with `fatal: ...: pathspec magic not supported by this command:
  'literal'`. `check-ignore` refuses pathspec magic outright and does not distinguish "disable
  magic" from "enable magic" -- both are refused.
- **Fix:** `_run_git` now passes `--no-literal-pathspecs` (a per-invocation global option) only
  when `verb == "check-ignore"`, overriding the forced env var for that call alone. This does not
  reopen WR-07: `check-ignore` never accepted glob/magic pathspec interpretation to begin with,
  and WR-07's measured defect was specifically against `ls-files`/`status`.
- **Files modified:** `src/hayes_verify/demo0_git_reader.py`
- **Commit:** `db235c70cf`

### Measurement-driven test-construction correction (repository override 10)

**CR-01's RED did not reproduce on the first attempt, and the derivation is disclosed in full.**
The first version of `test_no_reader_call_writes_the_index_of_the_repository_it_reads` (a scratch
repository under `tmp_path`, no explicit `core.autocrlf`, tracked file's mtime moved forward, then
`resolve_dirty_paths`/`path_git_state` called) **passed unexpectedly** against the genuinely
unfixed reader on this machine -- a fail-fast signal under the plan-level TDD gate, investigated
rather than silently accepted. Bisection (isolating environment variables and config sources one
at a time against a raw, un-reader-wrapped `git status --porcelain` call) found the cause: this
machine's `--system` gitconfig sets `core.autocrlf=true`, which is what actually triggers git's
racy-index-refresh write in this reproduction shape. The reader's own `GIT_CONFIG_NOSYSTEM=1` (an
existing, correct, unrelated hardening control that closes off the `--system` gitconfig
altogether) incidentally suppressed the very symptom CR-01 exists to catch -- making the original
test vacuous specifically on this machine, and specifically because of a control unrelated to the
one under test. The scratch fixture (`_scratch_repository`) now sets `core.autocrlf=true` at the
*repository* level (a config source `GIT_CONFIG_NOSYSTEM` never suppresses), which reproduces the
racy-index-refresh condition deterministically (confirmed across multiple trials) regardless of
the host machine's system gitconfig. Both the failed first attempt and the corrected, working
version are disclosed in `15-GAP-RED-OBSERVATIONS.md`. This is a test-construction correction
only; CR-01's fix (`--no-optional-locks` / `GIT_OPTIONAL_LOCKS=0`) is git's own documented,
unconditional mechanism and did not change as a result of this investigation.

**Task 2's tests were briefly written against already-partially-fixed source, corrected before
capturing RED.** By the time Task 2's tests were drafted, Task 1's fix had already been committed,
and this task's own source fix had already been drafted in the working tree -- discovered before
any RED was claimed. Corrected: the working-tree source was temporarily replaced with the exact
Task-1-HEAD committed version (via `git show HEAD:<path>`, confirmed byte-identical to the
committed state via `git diff --stat` showing no change) for the duration of the RED run only,
then restored. The RED capture in `15-GAP-RED-OBSERVATIONS.md` § Plan 15-10 § Task 2 is therefore
observed against the genuinely unfixed (Task-1-only) code, and this correction is disclosed there
verbatim.

### Not a deviation

`../ems` was read live only through `path_git_state`/`resolve_dirty_paths`/`resolve_repository_
identity` calls in `tests/test_demo0_source_classifier.py` and
`tests/test_demo0_population_gate.py` (both pre-existing, run for consumer-regression
verification per the plan's own Step E). `../ems/.git/index` mtime was re-measured immediately
before writing this SUMMARY and is unchanged from the orchestrator's baseline
(`2026-08-17 11:25:14.260298200 -0400`, `94516` bytes). No scratch-repository test in this plan
ever references `../ems`.

## Threat Flags

None. Every new/changed surface in this plan is a *tightening* of an existing control (refusal
paths, `None`-default semantics, a per-invocation env override) rather than new network, auth, or
file-access surface. No new trust boundary was introduced.

## Known Stubs

None.
