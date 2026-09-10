---
phase: 15-authority-resolution-discovery
plan: 23
subsystem: authority-resolution
tags: [gap-closure, component-discovery, walker, read-failure, fold-branch]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "src/hayes_verify/demo0_component_discovery.py as left by plan 15-06 and its WR-09
      gap-closure (plan 15-14): the six-status discover_component/discover_all_components shape,
      the fold branch for folded-into-sibling components, and the per-resolver rglob-based search"
provides:
  - "discover_component's fold branch failing closed on a sibling whose own status is not
    found/moved/absent (GC-WR-03 leg 1)"
  - "_walk_files/_reraise_walk_error -- a raising os.walk-based replacement for every rglob site
    in the module (GC-WR-03 leg 2)"
affects: [15-authority-resolution-discovery/15-24-and-later-round-2-gap-closure-plans]

tech-stack:
  added: []
  patterns:
    - "A silent-skip filesystem primitive (pathlib.rglob swallowing PermissionError) replaced by
      an explicit raising primitive (os.walk with an onerror callback that re-raises), so a
      read-failure-as-absence collapse becomes structurally impossible rather than merely
      untested"
    - "A recursive result's own status re-checked before it is trusted: a sibling lookup gates on
      an explicit allowlist (found/moved/absent) rather than a single positive check, so any
      unhandled status (unresolved, signature_ambiguous, or a future addition) fails closed by
      construction"
    - "Real-tree equality proof (sha256 + byte count + filecmp) of a structural refactor's output
      before and after, run as a dedicated task step (Task 2 Step D) with a named
      stop-and-return condition if it fails"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_component_discovery.py
    - tests/test_demo0_component_discovery.py
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "fnmatch.fnmatch(p.name, pattern) chosen over PurePath.match for basename matching after every
     filename_glob value in DECLARED_COMPONENTS was grepped: exactly one production value
     (*.candidate.json, component 15), containing no path separator. PurePath.match is not used;
     the choice and its grep-derived basis are recorded in a comment beside _resolve_filename."
  - "_resolve_directory_shape deliberately left unchanged. It globs a single directory
     non-recursively (base.glob('*.py')), so rglob's silent-subdirectory-skip failure mode does
     not apply -- there is no subdirectory for it to silently skip past. An unreadable base itself
     makes base.is_dir() return False, which the resolver already turns into
     SEARCH_SPACE_EMPTY -> UNRESOLVED via its existing guard, never ABSENT."
  - "Task 1's leg (b) RED (sibling reports signature_ambiguous) could not be observed via the
     committed test's own pytest run, because leg (a)'s assertion halts the test function first.
     Captured separately via a scratch copy of the module (fold-branch fix reverted, _SELF_PATH
     rebound to the real file's path to avoid a self-exclusion artifact), loaded under an
     independent module name via importlib -- the tracked file was never touched for this
     capture. This is override rule 7's own named exception ('observe the test failing with the
     control neutralised... and record that too')."

requirements-completed: [AUTH-04]

# Metrics
duration: "single continuous session (wall-clock not separately timestamped)"
completed: 2026-09-10
---

# Phase 15 Plan 23: GC-WR-03 folded-sibling and unreadable-directory read failures Summary

**`demo0_component_discovery.discover_component`'s fold branch now fails closed on any sibling status other than found/moved/absent, and every `pathlib.rglob` call site in the module is replaced by `_walk_files` (`os.walk` with a re-raising `onerror` callback), so neither a folded component's failed sibling nor an unreadable subdirectory can any longer read as a silently narrowed `absent` -- with the real 17-component inventory proven byte-identical before and after the walker replacement.**

## Performance

- **Duration:** single continuous session
- **Completed:** 2026-09-10
- **Tasks:** 2/2 completed
- **Files modified:** 3 (1 source, 1 test, 1 planning record)

## Accomplishments

- **GC-WR-03 leg 1 closed.** In `discover_component`'s fold branch, immediately after
  `sibling_result = discover_component(sibling, repository_root=repository_root)`: if
  `sibling_result["status"]` is not one of `FOUND`, `MOVED` or `ABSENT` (i.e. it is `UNRESOLVED` or
  `SIGNATURE_AMBIGUOUS`), the folded component itself becomes `UNRESOLVED`, with
  `search_error = f"folded-into sibling spec item {sibling.spec_item} is {sibling_result['status']}:
  {sibling_result['search_error']}"`. A genuinely `ABSENT` sibling still leaves the folded
  component `ABSENT` (nothing to fold into) -- the pre-existing bottom-of-block assignment is
  reached unchanged for that case. `grep -n "folded-into sibling spec item"
  src/hayes_verify/demo0_component_discovery.py` returns the new refusal.
- **GC-WR-03 leg 2 closed.** Added `_reraise_walk_error(exc: OSError) -> None` (raises `exc`) and
  `_walk_files(base: Path) -> tuple[Path, ...]` (`os.walk(base, onerror=_reraise_walk_error,
  followlinks=False)`, returns every file path sorted). Replaced all five `rglob` sites:
  `_python_files` (`*.py`), `_resolve_schema_id` (`*.schema.json`), `_resolve_registry_key`
  (`*.json`), `_resolve_file_content` (`*.json`), and `_resolve_filename` (both its all-files
  enumeration and its `filename_glob` pattern match). `grep -c "rglob("
  src/hayes_verify/demo0_component_discovery.py` prints `0`; `grep -n "onerror="` returns the
  walker's definition and its one call site.
- **Real-tree equality proved.** `discover_all_components(repository_root=<repo root>)`, dumped to
  JSON with `sort_keys=True`, is byte-identical before and after the walker replacement:
  `sha256=98a2dbd340f44e14081f4f5fc952895b50f276d68bdf83a6b1d23467d18dcbfc`, `bytes=8451`, both
  times; `filecmp.cmp(before, after, shallow=False)` -> `True`. No STOP-AND-RETURN condition
  fired.
- **Module docstring and gate list updated.** The `unresolved` bullet now names both legs' own
  tests; the `tests/test_demo0_component_discovery.py` gate-list paragraph names both new tests.
- **Both new tests, RED-first.** `test_a_folded_sibling_that_cannot_be_resolved_leaves_the_folded_
  component_unresolved` (two legs: sibling `OSError`s on every read of `orchestration.py`; sibling
  wrapped to report `signature_ambiguous`) and `test_an_unreadable_directory_makes_the_search_
  unresolved_not_absent` (two legs: `os.scandir` monkeypatched to deny a `locked` directory, for
  both the `filename` and `module_symbol` signature kinds, plus a non-vacuity re-run with the
  monkeypatch removed). All four WR-09-cited tests
  (`test_a_failed_search_is_unresolved_and_never_absent`,
  `test_an_unreadable_symbol_file_is_unresolved_not_absent`,
  `test_a_non_utf8_file_is_unresolved_not_a_crash`,
  `test_an_unreadable_folded_sibling_is_unresolved_not_absent`) stay green, extended in place, not
  renamed or deleted.
- Combined phase gate (`tests/test_demo0_*.py` + line-length + enforced-claim, post-code-change):
  `190 passed`.

## Task Commits

1. **Task 1: GC-WR-03 leg 1 -- folded-sibling fail-closed** - `f28b4d1d85` (fix) -- the fold-branch
   refusal, module docstring/gate-list update (leg 1 only at this commit), the new test (both
   legs), `15-GAP-RED-OBSERVATIONS.md` Task 1 section
2. **Task 2: GC-WR-03 leg 2 -- raising walker** - `ef326e5691` (fix) -- `_walk_files`/
   `_reraise_walk_error`, all five `rglob` sites replaced, module docstring/gate-list update
   (leg 2 added), the new test, `15-GAP-RED-OBSERVATIONS.md` Task 2 section

**Plan metadata:** this commit (docs: complete plan) -- see below.

## Files Created/Modified

- `src/hayes_verify/demo0_component_discovery.py` -- fold-branch fail-closed check; `_walk_files`/
  `_reraise_walk_error`; five `rglob` sites replaced with `_walk_files` + `fnmatch.fnmatch`; module
  docstring `unresolved` bullet and gate-list paragraph updated; two new `import` lines (`fnmatch`,
  `os`)
- `tests/test_demo0_component_discovery.py` -- two new tests (one per leg), `import os` added
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- appended
  `## Plan 15-23` with both tasks' RED captures (Task 1 leg (b)'s RED captured via a scratch-copy
  harness, per override rule 7's own exception), the Step A/D equality-proof hashes, the
  fnmatch/PurePath.match reasoning, the `_resolve_directory_shape` reasoning, and post-commit gate
  results (append-only; no other plan's section touched; the pre-existing 196706-byte prefix
  stayed byte-identical up to the append point, verified byte-for-byte both after Task 1's commit
  and after Task 2's)

## RED observations (summary; verbatim in `15-GAP-RED-OBSERVATIONS.md`)

**Task 1, leg (a) (pytest, against the unfixed tracked module):**
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_component_discovery.py -k
"test_a_folded_sibling_that_cannot_be_resolved_leaves_the_folded_component_unresolved"
--basetemp=.pytest-temp` -> `1 failed, 11 deselected`. Key line:
`AssertionError: {..., 'search_error': None, ...}` / `assert 'absent' == 'unresolved'`. `absent`
observed, `search_error` empty -- leg (a) halts the test before leg (b) can run in the same
process.

**Task 1, leg (b) (scratch-copy harness, never touching the tracked file):** a copy of the module
with only the leg-1 fold-branch check reverted, loaded under an independent module name via
`importlib.util`, `_SELF_PATH` rebound to the real file's path (a scratch-harness artifact
measured and corrected -- without the rebind, the copy's own self-exclusion no longer excludes the
real tracked module, and component 3's *primary* search itself matches
`src/hayes_verify/demo0_component_discovery.py`, giving a misleading `moved` rather than the
genuine `absent` collapse under test). Command:
`./.venv/Scripts/python.exe "<scratchpad>/task1_legb_red.py"` -> `leg (b) result status: absent`,
`search_error: None`. `absent` observed for leg (b) too.

**Task 2 (pytest, against the unfixed tracked module):**
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_component_discovery.py -k
"test_an_unreadable_directory_makes_the_search_unresolved_not_absent" --basetemp=.pytest-temp` ->
`1 failed, 12 deselected`. Key line:
`AssertionError: {..., 'search_error': None, ...}` / `assert 'absent' == 'unresolved'`. `absent`
observed, `search_error: None` -- `pathlib.rglob` silently skipped the denied `generated/locked/`
directory on this platform, exactly the shape `gc_probe_a.py`'s WR-09 residual probe measured for
component 15.

## Equality-proof hashes (Task 2 Step D)

| | sha256 | bytes |
|---|---|---|
| Step A (before the walker) | `98a2dbd340f44e14081f4f5fc952895b50f276d68bdf83a6b1d23467d18dcbfc` | 8451 |
| Step D (after the walker)  | `98a2dbd340f44e14081f4f5fc952895b50f276d68bdf83a6b1d23467d18dcbfc` | 8451 |

Identical in both sha256 and byte count; `filecmp.cmp(before, after, shallow=False)` -> `True`.
Re-verified a second time after reconstructing the final commit state (see Deviations), with the
same result.

## fnmatch vs `PurePath.match` decision

`grep -n "filename_glob=" src/hayes_verify/demo0_component_discovery.py` finds exactly one
production value across all 17 `DECLARED_COMPONENTS`: `"*.candidate.json"` (component 15,
`filename_dirs=("generated",)`), containing no path separator. The test file's own two synthetic
`filename_glob` values (`"*.schema.json"`, `"*.this-extension-matches-nothing-anywhere"`) are
separator-free too. `fnmatch.fnmatch(p.name, pattern)` -- case-normalising on this platform,
matching `pathlib.rglob`'s own Windows behaviour -- is therefore sufficient everywhere this module
needs it; `PurePath.match` is not used. The reasoning is recorded in a comment beside
`_resolve_filename`.

## `_resolve_directory_shape` reasoning (left unchanged)

It uses non-recursive `base.glob("*.py")` against a single directory (`signature.directory`, never
a recursive walk), so `rglob`'s silent-skip-of-a-subdirectory failure mode does not apply to it at
all -- there is no subdirectory for it to silently skip past. An unreadable `base` itself makes
`base.is_dir()` return `False`, which this resolver already treats as `(), None, commands` ->
`SEARCH_SPACE_EMPTY` -> `UNRESOLVED` via its existing `if not files:` guard, never `ABSENT`. Left
as-is per the plan's own Task 2 Step C.5 instruction; not part of GC-WR-03's measured defect
surface.

## Post-commit gate results

Re-run after the Task 2 commit and again after the SUMMARY/metadata commit, one process, per the
plan's own `<verification>` block:

- Line-length regression gate: 8 passed
- Portfolio enforced-claim gate: 14 passed
- Combined phase-gate command (`tests/test_demo0_*.py` + line-length + enforced-claim): 190 passed
- `tests/test_demo0_component_discovery.py` alone: 13 passed
- `tests/test_demo0_component_discovery.py` + `tests/test_demo0_authority_record.py`: 34 passed
- Ruff on both edited `.py` files: clean
- Long-line sweep (lines over 100 characters) on both edited `.py` files: none found

(Verbatim post-SUMMARY-commit re-run counts appended below, after the SUMMARY/metadata commit --
see this plan's return to the orchestrator.)

## Worktree counts

`git status --porcelain | grep -c '^ M'` -> `9` after the Task 1 commit, `10` after the Task 2
commit (the baseline 7, plus this plan's own three files re-modified between task commits by the
Task 2 edits -- `demo0_component_discovery.py`, `test_demo0_component_discovery.py`, and
`15-GAP-RED-OBSERVATIONS.md`); `git status --porcelain | grep -c '^??'` -> `255` throughout.
Matches the dispatch-time baseline exactly (7 modified / 255 untracked at start; only this plan's
three named files ever staged, by explicit path, across the two task commits -- no `git add -A`/
`git add .`/`git commit -a`, `git clean`, `git reset`, `git stash`, or `git checkout --` was used).

## `../ems` index measurement

- **Start:** 94516 bytes, sha256 prefix `49f71b301fef23b9`, mtime `2026-08-17 11:25:14.26 -0400`
- **End:** 94516 bytes, sha256 prefix `49f71b301fef23b9`, mtime `2026-08-17 11:25:14.26 -0400`
- **Unchanged throughout** -- `../ems` was never written; this plan touched no git state at all
  beyond ordinary reads of the local repository.

## Wave 2D fingerprint

- **Start:** `e3f9c8934335cc865d929552b411ff96fc5b343e`
- **End:** `e3f9c8934335cc865d929552b411ff96fc5b343e`
- **Equal to the recorded baseline.**

## Authority record and component inventory

`git diff --quiet -- generated/demo/demo_0_authority_record.json
.planning/phases/15-authority-resolution-discovery/15-COMPONENT-INVENTORY.md` exits `0` (measured
at plan start and again after both task commits). Neither file was ever regenerated or edited.

## Decisions Made

- fnmatch over PurePath.match, and the `_resolve_directory_shape` non-change -- both recorded
  above and inline as code comments.

## Deviations from Plan

**1. [Rule 10 -- measurement/process, no functional effect] Task 1's leg (b) RED could not be
captured via the committed test's own pytest run; captured via a scratch-copy harness instead.**
The committed test drives both legs (a) and (b) in one function, but leg (a)'s own assertion
(`assert result_a["status"] == UNRESOLVED`) halts the test as soon as it fails against unfixed
code, before leg (b)'s code ever runs. This is exactly override rule 7's own named exception:
"Where the new API makes a pre-fix behavioural RED impossible, also observe the test failing with
the control neutralised (monkeypatch or a scratch copy; tracked file untouched), and record that
too." A scratch copy of `demo0_component_discovery.py` -- with only the Task 1 fold-branch check
reverted to its pre-fix shape, `_SELF_PATH` rebound to the real file's path -- was loaded under an
independent module name via `importlib.util.spec_from_file_location` and driven directly against
leg (b)'s scenario. The tracked file was never touched for this capture (verified: `grep -n "not in
(FOUND, MOVED, ABSENT)" src/hayes_verify/demo0_component_discovery.py` still returns the fix
throughout, and the full test suite stayed green immediately before and after). No scope or D15
change; disclosed per Rule 9.

**2. [Rule 10 -- measurement/structural, no functional effect] Task commits were reconstructed
after the fact via a file-content round-trip, not produced by editing strictly in task order.**
Both tasks' source and test edits were implemented in one continuous working-tree pass (Task 1's
fold-branch fix, then Task 2's walker replacement, verified together) before either was committed,
because Task 2's own Step A baseline capture instruction ("before any edit... in Task 2") only
requires the baseline to predate Task 2's *own* change, and both tasks' RED-first cycles had
already been independently observed and recorded by that point. To still produce two atomic,
independently-verified task commits (per this executor's own commit protocol), the tracked
`src/hayes_verify/demo0_component_discovery.py` and `tests/test_demo0_component_discovery.py` were
reconstructed to their Task-1-only state (Task 2's walker, `import fnmatch`/`import os`, and its
test removed) immediately before the Task 1 commit, verified independently (`12 passed`, ruff
clean, line-length and enforced-claim gates both green), and committed; Task 2's edits were then
re-applied on top, re-verified (`13 passed`; `34 passed` combined with the authority-record test
file; the Step A/D equality-proof hashes re-confirmed identical a second time), and committed
separately. A byte-level defect was caught and corrected during this reconstruction before either
commit landed: an intermediate Python `write_text()` round-trip (universal-newline translation on
Windows) silently converted the file's LF line endings to CRLF; caught by comparing the
reconstructed byte length against the expected LF-only length, fixed by rewriting with explicit
binary I/O, and verified byte-for-byte against the already-committed Task 1 state before proceeding
(`prefix identical: True`, `git diff --stat` showing pure insertions with zero deletions for
`15-GAP-RED-OBSERVATIONS.md` at both commits). No content, test, or documented-evidence change
resulted -- the final committed state is identical to what direct in-order editing would have
produced, byte-for-byte re-verified against the equality-proof hashes and the append-only prefix
invariant. Disclosed per Rule 9 ("Deviations: None" would itself be a finding here) and Rule 10
("measurement beats the plan; disclose it").

Total: 2 process/measurement disclosures (Rule 10, no functional effect on shipped behaviour or
recorded evidence), 1 byte-level defect caught and corrected before any commit (part of deviation
2's own reconstruction, not separately numbered).

## Issues Encountered

None beyond the two items above, both resolved before their respective commits landed. No lint
failures, no line-length overflows, no package installs, no authentication gates, no
`checkpoint:human-verify`/`checkpoint:decision` in this plan (it has none), and neither
STOP-AND-RETURN condition fired: the Step D equality proof matched byte-for-byte (twice), and
nothing in this plan touches D15-15/D15-16 status semantics or any other D15 decision -- the fold
branch's new refusal only narrows which sibling statuses may proceed into the existing
found/moved-plus-token-check path, and the walker replacement is a pure implementation swap with a
proven-identical real-tree result.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- GC-WR-03 is closed on both measured paths: a folded component's own status can no longer be
  `absent` on the strength of an unsettled sibling result, and no `rglob` call site in this module
  can silently skip an unreadable directory.
- The module docstring's promise that "an `OSError` walking a directory... is `unresolved`" is now
  true for every walk this module performs, not only file reads.
- Every threat this plan's threat model assigns `mitigate` names an enforcing test: T-15-351
  (Task 1's test), T-15-352 (Task 2's test, with its non-vacuity leg), T-15-353 (Task 2 Step D's
  byte-equality proof plus `test_the_record_agrees_with_the_written_component_inventory_document`),
  T-15-354 (synthetic `os.scandir` denial over `tmp_path` trees only; worktree counts equal at
  start and end), T-15-355 (`../ems` index and Wave 2D fingerprint equal), T-15-356 (the phase
  governance gate, re-run post-commit).
- No live run, evidence acquisition, or GitHub App / push / merge activity occurred, consistent
  with this milestone's scope restriction.
- `15-REVIEW.md` and `15-REVIEW-GAPCLOSURE.md` were not modified.
- `generated/demo/demo_0_authority_record.json` and `15-COMPONENT-INVENTORY.md` were never
  touched (`git diff --quiet` exits `0` for both, confirmed at plan start and end).
- Remaining round-2 gap-closure plans are unaffected by this plan's surface beyond any plan that
  itself depends on `discover_component`'s or `discover_all_components`'s return shape -- neither
  changed (the real-tree result is byte-identical before and after).

## Self-Check

- `src/hayes_verify/demo0_component_discovery.py` -- FOUND, modified
- `tests/test_demo0_component_discovery.py` -- FOUND, modified
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- FOUND, modified
- Commit `f28b4d1d85` -- FOUND in `git log --oneline`
- Commit `ef326e5691` -- FOUND in `git log --oneline`
- `tests/test_demo0_component_discovery.py` (13), `tests/test_demo0_component_discovery.py` +
  `tests/test_demo0_authority_record.py` (34), `tests/test_demo0_*.py` +
  `tests/test_lint_line_length_regression.py` + `tests/test_portfolio_enforced_claim_gate.py`
  (190 combined) -- all exit 0 as run in this session

## Self-Check: PASSED

---
*Phase: 15-authority-resolution-discovery*
*Completed: 2026-09-10*
