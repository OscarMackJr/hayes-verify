---
phase: 88-console-core-fixture-only-boundary
plan: 06
subsystem: demo6-console
tags: [RCBND-02, RCBND-04, GC-01, gap-closure]
requires:
  - "88-05: demo6_console.py _resolved and _resolved_overlap (lexical + resolved-text overlap), tests/test_demo6_console_workspace.py (27 tests)"
  - "88-CHECKPOINT-GAPS.md R88-C5 (Gap plan 88-06 now) and R88-C6 (GW-01, GI-01..03 fold into GC-01's route)"
  - "88-CHECKPOINT-CLOSE.md R88-C4 (WR-02..04, IN-01..04 to Phase 89)"
provides:
  - "src/hayes_verify/demo6_console.py: _identity and _identity_overlap; _resolved_overlap compares file identity (st_dev, st_ino) over the existing ancestors in both directions after the resolved text, fail closed"
  - "tests/test_demo6_console_workspace.py: 7 new tests (34 collected), three new in-memory RED lines, samefile proof of every alias, lost-coverage skip markers, no raising=False"
  - "tests/suite_shards.json: shard-6 1809, unsharded_collected 10213"
affects: [89]
tech-stack:
  added: []
  patterns:
    - "lexical and resolved-text overlap checks kept; file-identity comparison added after them inside the same fail-closed try"
    - "every alias proved a true alias with os.path.samefile before a test uses it"
    - "a skip that would lose alias coverage names its threat: lost coverage (T-88-..)"
key-files:
  created:
    - .planning/phases/88-console-core-fixture-only-boundary/88-06-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console.py
    - tests/test_demo6_console_workspace.py
    - tests/suite_shards.json
key-decisions:
  - "the 88-05 lexical and resolved-text checks are kept alongside the identity check, the resolved text first and identity after it (agent pick (R88-C5/R88-C6 not ruled), not a ruling)"
  - "identity is read by Path.stat() (links followed), not os.stat or os.path.samefile, so no import is added and the closure pin does not move (agent pick (R88-C5/R88-C6 not ruled), not a ruling)"
  - "a missing part (FileNotFoundError, NotADirectoryError) is skipped; any other error fails closed through _resolved_overlap, and an unidentifiable real root counts as overlapping (agent pick (R88-C5/R88-C6 not ruled), not a ruling)"
  - "identity is compared on the resolved candidate and root (agent pick (R88-C5/R88-C6 not ruled), not a ruling)"
  - "only the \\\\localhost\\<drive>$ form is tested; \\\\127.0.0.1 and \\\\?\\UNC spellings stay untested (T-88-99) (agent pick (R88-C5/R88-C6 not ruled), not a ruling)"
  - "UNC cases are never passed to open_workspace; they check only the pure guards (agent pick (R88-C5/R88-C6 not ruled), not a ruling)"
  - "the samefile proof sits once in _alias_of_repository, covering every alias of all four alias tests (GW-01) (agent pick (R88-C5/R88-C6 not ruled), not a ruling)"
  - "GI-01: coverage-losing skips begin 'lost coverage (T-88-76): ' and 'lost coverage (T-88-92, T-88-93, T-88-94): ' (agent pick (R88-C5/R88-C6 not ruled), not a ruling)"
  - "GI-02: the keyword is dropped from all four in-memory disarms rather than commented (agent pick (R88-C5/R88-C6 not ruled), not a ruling)"
  - "GI-03: one reverse-direction case, unc_repository_parent (agent pick (R88-C5/R88-C6 not ruled), not a ruling)"
  - "the 7 tests: test_an_alias_of_the_repository_is_refused[unc_admin_share_of_repository, unc_repository_parent], test_the_sandbox_guard_sees_an_alias_of_the_repository[unc_root, unc_sandbox, unc_store], test_the_identity_overlap_check_is_load_bearing, test_an_unidentifiable_workspace_path_fails_closed (agent pick (R88-C5/R88-C6 not ruled), not a ruling)"
  - "no new refusal code or detail text: UNC aliases report CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY and _OVERLAP_DETAIL (agent pick (R88-C5/R88-C6 not ruled), not a ruling)"
requirements-completed: []
requirements-contributed: [RCBND-02, RCBND-04]
duration: 25min
completed: 2026-12-16
---

# Phase 88 Plan 06: File-identity workspace guard (GC-01 gap closure) Summary

The console's workspace path guard and sandbox guard now also compare file identity (`st_dev`, `st_ino` from
`Path.stat()`) over the existing ancestors, in both directions, and fail closed. The UNC administrative-share alias
`\\localhost\C$\temp\standars\hayes-verify\...` of the real repository, and `\\localhost\C$\temp\standars` (an alias
of its parent), are refused with `CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY` by `_workspace_path_problem`. `_sandbox_problem`
refuses with `_OVERLAP_DETAIL` when the root, sandbox or store is so aliased. An identity read that raises is refused.
The 88-05 lexical and resolved-text checks are kept. Seven tests were committed RED by assertion with the shard row.
The fix took the file to 34 passed. GW-01, GI-01, GI-02 and GI-03 are folded in. Nothing was created in the real
repository, and no UNC alias reached `open_workspace`.

## Commits

| Task | Commit | Message |
|------|--------|---------|
| 1 (RED) | 9813869e09 | test(88-06): RED file-identity alias tests (UNC admin share, both directions) and samefile proof; shard-6 1809 (GC-01, GW-01, GI-01, GI-03; R88-C5, R88-C6; D88-01; RCBND-02, RCBND-04) |
| 2 (fix) | 2eec1b26ed | fix(88-06): workspace and sandbox guards compare file identity over existing ancestors, both directions, fail closed (GC-01, R88-C5; D88-01; RCBND-02) |
| 3 (GI-02) | 3fa56d3b5f | test(88-06): drop raising=False from the in-memory disarms now that green has landed (GI-02, R88-C6) |
| SUMMARY | this commit | docs(88-06): summary |

BASE (HEAD at dispatch) = 3172b07f950c23727c103980a2bc8e1368633240 (`C:/temp/v80-p88/88-06-base.txt`). Plan file
committed at 3172b07f95, sha256 `b8cab0cb82b4810b2b16347779b1a07e7a0eac343332b2397f0657955ef5d04c`, both confirmed
before Task 1.

## Rulings and decisions applied (verbatim)

From 88-CHECKPOINT-GAPS.md:

> ## R88-C5 — GC-01 (the UNC admin-share alias passes the resolved-path guard)
> **Ruling: "Gap plan 88-06 now (Recommended)".** The option as presented:
> > Replace text-after-resolve with a file-identity check (st_dev/st_ino via samefile over the existing ancestors,
> > both directions, fail closed), add a UNC alias test plus GW-01/GI-03. Identity comparison closes the alias class as
> > a whole instead of listing forms one at a time. Phase 88 closes after it.
>
> ## R88-C6 — GW-01, GI-01, GI-02, GI-03
> **Ruling: "Fold into GC-01's route (Recommended)".** The option as presented:
> > Whatever route GC-01 takes, these go with it: into 88-06 if there is one, otherwise carried to Phase 89.
>
> Under R88-C5 that route is 88-06, so GW-01 and GI-01..03 go into 88-06.
>
> ## Not ruled
> - The content of 88-06 beyond the wording of the R88-C5 option. The planner's choices remain agent picks.
> - Whether the lexical and resolved checks from 88-05 stay alongside the identity check.
> - The phase is not closed. ROADMAP, REQUIREMENTS and STATE stay unticked until 88-06 has been executed and verified.
> - R88-C1..C4 (`88-CHECKPOINT-CLOSE.md`) are unchanged.

From 88-CHECKPOINT-CLOSE.md:

> ## R88-C4 — CR88-WR-02, WR-03, WR-04 and IN-01..04
> **Ruling: "Carry to Phase 89 (Recommended)".** These are to be named in the Phase 89 context as must-consider items.

From 88-CONTEXT.md:

> - **D88-01:** The developer passes the workspace as an **absolute path at launch**. The core refuses each of these
>   with a coded refusal:
>   - a relative or empty path;
>   - a link;
>   - any path inside the real repository.

CR88-WR-02, WR-03, WR-04 and IN-01..04 were not touched (R88-C4). The phase is not closed by this plan. ROADMAP,
REQUIREMENTS, STATE and 88-VALIDATION.md were not edited, and no gsd-sdk/gsd-tools tracking verb was run.

## Pre-registered figures, checked

| Figure | Pre-registered | Observed |
|---|---|---|
| shard-6 / unsharded before / after | 1802 / 10206 -> 1809 / 10213 | `shard-6 1802 10206` at BASE; `shard-6 1809 10213` after Task 1 |
| workspace file collected before / after | 27 / 34 | `27 tests collected` (`88-06-collect0.txt`); `34 tests collected` (`88-06-collect.txt`) |
| four demo6 files collected before / after | 89 / 96 | `89 tests collected` (`88-06-collect4-0.txt`); `96 tests collected` (`88-06-collect4.txt`) |
| `raising=False` count HEAD / after Task 1 / after Task 3 | 2 / 4 / 0 | 2 / 4 / 0 |
| UNC alias of the root | `\\localhost\C$\temp\standars\hayes-verify`, is_dir True, samefile True | same, True, True |
| UNC alias's parent samefile with `REPO_ROOT.parent` | True | True |
| current guard on `<unc>\ws-never` / `<unc parent>` | None / None | None / None (RED E lines) |
| current sandbox guard, UNC root / sandbox / store | `the store or the reviews directory is missing` | same, all three (RED E lines) |
| Task 1 RED | exit 1, `7 failed, 27 passed`, 0 skipped | exit 1, `7 failed, 27 passed`, 0 skipped |
| Task 2 / Task 3 green | 34 passed | `34 passed` / `34 passed` |
| verify set | 160 passed | `160 passed` |
| import lines | 13 / 13 | 13 / 13 |
| noqa | 5 / 5 | `noqa 5 5` |
| module-count pin (69) | unchanged | unchanged (no new src module; `tests/test_demo1a_profile_boundaries.py` green in the set) |
| porcelain N0 | 266 (dispatch value) | 266 at dispatch and after every commit |
| interpreter | `...\hayes-verify\src\hayes_verify\__init__.py` | `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` |

The prototype probes (identity check on four UNC forms and five ordinary temp paths) were not re-run separately. Their
outcomes are covered by the green run: the UNC cases refuse, and the ordinary-path tests (`test_workspace_path_refusals`,
`test_workspace_create_reopen_and_foreign_directory`, `test_console_sandbox_holds_exactly_the_files_main_reads`) admit.
The 8.3 short form was not re-probed; the short-name cases ran and did not skip. No UNC case and no short-name case
skipped on this host.

## RED evidence (`C:/temp/v80-p88/88-06-red.txt`, exit `1`; `88-06-red-evidence.txt`)

Run with `export COLUMNS=250;` and `-rfEs`. Summary `7 failed, 27 passed in 0.71s`. `^FAILED ` count 7, non-assertion
FAILED count 0, forbidden-failure / skip / lost-coverage grep 0, and each per-id FAILED count 1. Every failure was an
`AssertionError` at the first guard assertion:

- `test_an_alias_of_the_repository_is_refused[unc_admin_share_of_repository]`, `[unc_repository_parent]` (:305):
  `assert None == 'CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY'`.
- `test_the_sandbox_guard_sees_an_alias_of_the_repository[unc_root|unc_sandbox|unc_store]` (:333): `assert 'the store
  or...ry is missing' == 'the sandbox ...he repository'`.
- `test_the_identity_overlap_check_is_load_bearing` (:411, the first armed assertion, before any disarm) and
  `test_an_unidentifiable_workspace_path_fails_closed` (:460, before `open_workspace`): `assert None ==
  'CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY'`.

Task 1 AST one-liner: `open_in_pure 0`, `open_in_alias 1 1`, `samefile_helper 1`, `alias_users 4`, `rmdir_finally 3`,
`lost_coverage 2`, `raising_false 4`, `tmp_path 0`. `alias-dir-exists 1`, `git ls-files -d` 0. Porcelain was 268
(N0 + 2) before the commit and 266 after it. `tests/suite_shards.json` numstat against BASE was `2 2`, with no `src`
path. post1 (`tests/test_suite_shard_partition.py`): exit 0, `11 passed in 1.76s`.

## GREEN and verify sets

- Green (`88-06-green.txt`, after the fix): exit 0, `34 passed in 0.68s`. Each RED line printed once:
  `resolved_overlap_path_guard`, `resolved_overlap_sandbox_guard`, `workspace_path_guard`, `sandbox_guard_on_open`,
  `identity_overlap_path_guard`, `identity_overlap_reverse_guard`, `identity_overlap_sandbox_guard`. Skip grep 0.
- Task 2 greps, each 1: `def _identity(`, `def _identity_overlap(`, `_identity_overlap(candidate, root)`, the
  resolved-text `entry.paths_overlap(str(candidate), str(root))`, the lexical `entry.paths_overlap(path,
  str(real_root))`, and `except (FileNotFoundError, NotADirectoryError):`. Import lines 13 (I0 13). Forbidden-word
  grep 0. `noqa 5 5`. The added lines contain no `getattr(`, `setattr(`, `globals(`, `print(`, `open(` and no
  machine path (grep 0). The module is LF only (0 CR).
- Green2 (`88-06-green2.txt`, after GI-02): exit 0, `34 passed in 1.31s`. The seven RED lines printed once each,
  skip grep 0. The raw `raising=False` count in the test file is 0, and the GI-02 commit's numstat is `4 4`.
- Verify set (`88-06-set.txt`, the plan's ten nodes, `COLUMNS=250`): exit 0, `160 passed in 19.00s`, no failed/error.
- collect4 `96 tests collected`. Walk (`scripts/suite_dangling_walk.py`): `DANGLING 0`.
- ruff on `src/hayes_verify/demo6_console.py` and `tests/test_demo6_console_workspace.py`: `All checks passed!`.
- Interpreter: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Porcelain after each commit: 266 (N0 266). No commit deleted a file.

## Deviations from Plan

1. **Line-length wrap in two test statements (100 columns).** The sandbox test's UNC non-vacuity check is written as
   `resolved_member = str(getattr(workspace, member).resolve())` followed by `assert not
   entry.paths_overlap(resolved_member, str(REPO_ROOT))`, both under `if kind == "unc":`. The plan gives a one-line
   form that would exceed 100 columns at that indentation. The `kind = ...` conditional expression in the alias test
   is wrapped in parentheses over four lines. No behaviour change.
2. **`_unc_alias_of` was given a one-line docstring.** The plan did not ask for one. Text only.
3. **Disclosure: `open_workspace` while a helper is replaced.** `test_an_unidentifiable_workspace_path_fails_closed`
   calls `open_workspace` while `_identity` is replaced by a function that raises, exactly as the plan's Task 1 text
   prescribes. This mirrors 88-05's `test_an_unresolvable_workspace_path_fails_closed`. The replacement makes the guard
   refuse, not admit. The path is under system temp and is not an alias. The plan's Forbidden list bars `open_workspace`
   "with any alias while a guard is disarmed", which this does not do. The dispatch prompt's shorter wording, "never
   `open_workspace` while a guard is disarmed", reads more broadly, so I am disclosing it here. The test asserts
   `not path.exists()` after the call. In the RED run it failed at its first assertion, before the call.
4. **Disclosure: wording of R88-C5's option against the plan's picks.** The option says "Replace text-after-resolve
   with a file-identity check ... via samefile". The plan keeps the resolved-text check, which is listed under Not
   ruled ("Whether the lexical and resolved checks from 88-05 stay alongside the identity check"), and adds identity
   after it. Identity is read through `Path.stat()` (`st_dev`, `st_ino`), the fields `os.path.samefile` compares, so
   no import is needed. Both are agent picks recorded above, not rulings.

No other deviation. Nothing was skipped, no fix-attempt limit was reached, and there was no STOP.

## Threat register notes

- T-88-92, T-88-93, T-88-94: the five UNC ids and the three identity RED lines, each RED by assertion in Task 1 and
  green in Task 2 and Task 3. The Task 2 grep `_identity_overlap(candidate, root)` printed 1.
- T-88-95: `test_an_unidentifiable_workspace_path_fails_closed` is green. Both guards refuse, and `open_workspace`
  refuses and creates nothing. `test_an_unresolvable_workspace_path_fails_closed` stays green.
- T-88-96: `samefile_helper 1` and `alias_users 4`. The resolved-text non-vacuity asserts are in the UNC cases, and the
  5 UNC ids were RED on the unpatched guard.
- T-88-97: `lost_coverage 2`. The RED, green and green2 skip / lost-coverage greps were all 0.
- T-88-100, T-88-102: the 88-05 short-name, junction and long-form cases and the ordinary-path tests passed in green
  (34) and in the set (160).
- T-88-101: `open_in_pure 0`, `open_in_alias 1 1`, and the `os.listdir(REPO_ROOT)` assertion green. `alias-dir-exists`
  was 1 in every task, and porcelain was 266 after every commit.
- T-88-103: 7 failed, all by assertion, with the evidence file written. T-88-104: raw count 0, numstat `4 4`.
- T-88-105, T-88-106: import lines 13. The closure-pin, forbidden-reach, dynamic-name, discovery and line-length tests
  are green in the set. `noqa 5 5`.
- T-88-107: post1 and the set are green, with `shard-6 1809 10213`. T-88-110: interpreter line checked. T-88-111:
  porcelain is N0, the name-status lists are exact, and ruff ran on the edited files only without `--fix`.
- T-88-98, T-88-99, T-88-108 and T-88-109 stay accepted and untested, as planned. No drive mapping was created, and
  nothing was written through `\\localhost\...`.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: src/hayes_verify/demo6_console.py (`def _identity_overlap` 1), tests/test_demo6_console_workspace.py
  (`test_the_identity_overlap_check_is_load_bearing`), tests/suite_shards.json (`shard-6 1809 10213`).
- FOUND: 9813869e09, 2eec1b26ed, 3fa56d3b5f.
