---
phase: 28-w1-diagnosis-blocking-ruling
fixed_at: 2026-09-28T01:42:38Z
review_path: .planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW-2.md
iteration: 2
findings_in_scope: 6
fixed: 6
skipped: 0
held_for_developer: 0
status: all_fixed
---

# Phase 28: Code Review Fix Report (Round 2)

**Fixed at:** 2026-09-28T01:42:38Z
**Source review:** .planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW-2.md
**Iteration:** 2

**Summary:**
- Findings in scope: 6 (R2-CR-01, R2-CR-02, R2-WR-01..R2-WR-04)
- Fixed: 6
- Skipped: 0
- Held for developer: 0

**Out of scope:**
- R2-WR-05 and R2-IN-04 were already fixed by the orchestrator in a0229edc72. The supersession
  JSON was not touched.
- The other Info findings (R2-IN-01, -02, -03, -05) are outside `critical_warning` scope.

**Approach.** Round 1 added syntax shapes to a denylist, and round 2 found 22 more bypasses. This
round closes whole classes instead:
- a runtime refusal inside the shared throwaway-git path, keyed on where the target is rather than
  on the caller's `tmp_path`;
- an import allowlist with pinned attributes, replacing "every import not named is allowed";
- commit-range membership, replacing subject matching.

Every change is additive:
- no existing assertion, expected value or pinned constant was removed, loosened or rewritten;
- the original `FORBIDDEN_*`, `SUBPROCESS_RUN_NAMES`, `PURE_TEST_HELPER_IMPORTS`,
  `WRITE_CAPABLE_TEST_HELPERS`, `TEST_MODULE_ATTRIBUTE_READS`, `REFUSAL_PROBE_FUNCTIONS` and
  declaration tables are byte-identical;
- `test_no_phase_twenty_eight_commit_touches_the_ems_request_register` keeps its subject-scoped
  assertion and adds a range-scoped one.

`git diff a0229edc72 HEAD -- tests` removes lines only in four kinds of place:
- function bodies replaced by stricter ones (`_root_derived_names`, `_same_module_closure`, the
  probe exemption, the history filter);
- two signatures that gained a keyword parameter with a behaviour-preserving default;
- docstrings;
- the one import line in `test_demo1a_profile_consumption_gate.py`.

**Off-limits files.** None was touched: `28-CHECKPOINT-W1-GATE.md`, the prediction JSON/MD, the
supersession JSON, `src/`, `schemas/`, `tests/fixtures/`, `evidence/`, `docs/demo1a/`, and
STATE/ROADMAP/REQUIREMENTS. `28-REVIEW.md`, `28-REVIEW-2.md` and `28-REVIEW-FIX.md` were not
edited.

**Isolation note.** As in round 1, the fixes were made in the main working tree, not in a separate
git worktree:
- the developer constraints are framed against this tree (porcelain baseline 265);
- `.venv` and the guard hook live here;
- the runtime refusal depends on this tree's `.pytest-temp` basetemp.

No recovery sentinel was written and no temp branch exists. The porcelain count was 265 after
every commit. With this uncommitted report it is 266.

**Items the developer should read.** None of these changes an existing assertion, so none is held.
Each one does admit something new, under its own enforcing check:
1. **Edited write helpers in the WR-01 history check (R2-CR-01).** The runtime refusal has to live
   inside `_throwaway_git` and `_init_throwaway`. Both are write-capable by design, so under round
   1's rule a Phase 28 edit to either could only be reported as "changed but never scanned".
   - `unscanned_python_changes` gains an optional `edited_write_helpers` parameter. It defaults to
     empty, so every existing caller and control behaves as before.
   - A new table, `PHASE_TWENTY_EIGHT_EDITED_WRITE_HELPERS`, admits exactly those two functions.
   - Each is admitted only if `edited_write_helper_problems` returns `[]`: its write shapes equal
     the pinned tuple, it has no write reference, and the pinned refusal call is a top-level
     statement that precedes every write site and git call.
2. **`R2_PURE_TEST_HELPER_IMPORTS` admits `_protected_root_refusal`.** It is a new table;
   `PURE_TEST_HELPER_IMPORTS` itself is unchanged. `test_no_write_every_r2_pure_test_helper_is_write_free`
   proves the function is write-free. It is needed because `test_demo1a_profile_consumption_gate.py`
   now imports it, and R2-WR-03 holds changed imports to the allowlists.
3. **`FOREIGN_TMP_PATH_PROBE_FUNCTIONS` names one new runtime probe.** That probe is exempt from
   the `tmp_path` and root-argument rules only under `_probe_precondition` plus
   `pytest.raises(AssertionError)`.
4. **Later-phase exclusion (R2-WR-03).** A conventionally scoped subject `<type>(NN...)` with
   NN > 28 is excluded from Phase 28 membership. Nothing else about a subject is used. The review
   proposes bounding the window by a pinned close commit once Phase 28 closes.
5. **In-repo basetemp.** `pyproject.toml` sets `--basetemp=.pytest-temp`, so `tmp_path` lives
   inside this repository. "Refuse anything inside this repository's root" therefore cannot be
   applied literally. The refusal allows one subtree, `REPO_ROOT/.pytest-temp`. It also refuses a
   non-`init` command at a target with no `.git`, because git discovery from a plain directory
   under the basetemp walks up into this repository's own `.git`. That was an unreported write path
   into this repository, closed as part of R2-CR-01.

## Fixed Issues

### R2-CR-01: A `tmp_path` routed through a nested def, `partial`, `map` or a method defeats both the static rule and `_throwaway_git`'s runtime guard

**Status:** fixed: requires human verification (policy items 1, 3 and 5 above)
**Files modified:** `tests/test_demo1a_readonly_proof.py`,
`tests/test_demo1a_profile_consumption_gate.py`, `tests/test_demo1a_phase28_governance.py`,
`docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`
**Commit:** 0b764ef375
**Applied fix:**
- **Runtime refusal (structural).** New pure function `_protected_root_refusal(repo, git_args=None)`
  in `test_demo1a_readonly_proof.py`, with pinned `_PROTECTED_EMS_ROOT` and `_PYTEST_BASETEMP`.
  - It refuses a target that is, lies inside or contains the EMS root.
  - It refuses a target inside this repository, other than under its pytest basetemp.
  - It refuses a target that contains this repository's root.
  - With `git_args`, it refuses a non-`init` command at a target that is not a repository root.
  - `_throwaway_git` calls it after its three existing assertions, so every existing refusal
    message still fires first and the pinned `len(guards) == 3` is unchanged.
  - `_init_throwaway` calls it before `mkdir`.
  - `_commit_files_in_throwaway` is unchanged, because every git call it makes goes through
    `_throwaway_git`.
- **Static routing rule.** New `tmp_path_routing_problems`, added to every scan. It reports:
  - a `tmp_path` parameter on a nested def, a method or a lambda;
  - a top-level def taking `tmp_path` that is named other than as the callee of a direct call;
  - a def named `tmp_path`;
  - a decorator string naming `tmp_path` (`parametrize("tmp_path", ...)`,
    `fixture(name="tmp_path")`).
- **History.** Covered by the edited-write-helper admission (item 1 above) and the new
  `PHASE_TWENTY_EIGHT_R2_SCANNED_FUNCTIONS` declaration of `_protected_root_refusal`.
- **New tests:**
  - `test_no_write_scan_fires_on_each_tmp_path_routing_shape`: 9 controls, the review's five
    probe-2 sources plus a lambda, a `parametrize` override and two fixture overrides.
  - `test_no_write_the_helpers_refuse_a_protected_root_under_a_foreign_tmp_path`: runtime,
    `subprocess.run` monkeypatched to fail. It hands each helper exactly the values the review's
    nested `inner(EMS_ROOT.parent)` produces (`tmp_path=EMS_ROOT.parent`,
    `repo=EMS_ROOT.parent / "ems"`), plus `REPO_ROOT / "src"` and a target containing both roots.
    Each raises before any git verb or `mkdir`.
  - `test_no_write_a_throwaway_target_that_is_not_a_repository_is_refused`
  - `test_no_write_each_edited_write_helper_refuses_before_any_write`
  - `test_no_write_the_edited_write_helper_check_fires_on_a_late_missing_or_extra_write`
  - `test_no_write_every_r2_pure_test_helper_is_write_free`
- **Record.** The no-write paragraph of `DEMO_1B_W1_DIAGNOSIS.md` now states:
  - what the static `tmp_path` rule covers;
  - that the runtime refusal is independent of `tmp_path`;
  - that the runtime refusal covers only the sanctioned helpers.

**Why the runtime control makes direct calls, not a literal nested def:** a nested def taking
`tmp_path` is exactly what the new static rule forbids in a scanned file, so the governance file
cannot contain one. At run time, the helper receives the same `(repo, tmp_path)` values either
way. The nested shape itself is covered as a static control.

**RED evidence** (`scratchpad/red_cr01.py`):
- the round 1 `scan_source` returned `[]` for all 9 routing controls;
- the round 1 `_throwaway_git`, with `subprocess.run` stubbed, reached `subprocess.run` with
  `['git', '-C', '<EMS root>', 'hash-object']` for `tmp_path=EMS_ROOT.parent`.

### R2-CR-02: `subprocess` is still reachable without tripping any sweep, including through an allowlist entry the fix added

**Status:** fixed
**Files modified:** `tests/test_demo1a_phase28_governance.py`, `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`
**Commit:** 9f3e94f8a2
**Applied fix:** New `escape_route_problems`, added to every scan.
- **Import allowlist.** With `check_imports`, every non-governed import must be one of two kinds:
  - an `ALLOWED_STDLIB_ATTRIBUTES` module under its own name (`ast`, `copy`, `functools`,
    `hashlib`, `inspect`, `json`, `pytest`, `re`, `textwrap`);
  - an unaliased `ALLOWED_FROM_IMPORTS` pair (`__future__.annotations`, `pathlib.Path`,
    `typing.Final`).
- **Pinned attributes.** An allowlisted module is used only as `<module>.<pinned attribute>`. The
  pins were measured from the scanned files and the admitted pure-helper closures, and
  `test_no_write_the_scanned_files_import_only_allowlisted_modules` asserts that every pinned
  attribute is actually used. This closes `inspect.getmodule`, `pytest.importorskip`,
  `functools.partial`, `ast.sys` and passing a module object around.
- **Also reported:**
  - dunder attributes other than `__name__`;
  - dunder names other than `__file__`/`__name__`;
  - attributes named after a forbidden import root or a frame namespace (`f_globals`,
    `gi_frame`, ...);
  - `globals`, `locals`, `vars`, `importorskip` and `breakpoint` calls;
  - `getoutput`, `getstatusoutput` and `startfile` calls.
- **`readonly_proof.subprocess`** is now admitted only as `args[0]` of `monkeypatch.setattr`.

**New tests:**
- `test_no_write_scan_fires_on_each_escape_route`: 18 controls, including the review's four
  probe-1 sources.
- `test_no_write_the_scanned_files_import_only_allowlisted_modules`

**RED evidence** (`scratchpad/red_r2.py`): the pre-fix `scan_source` returned `[]` for 17 of the
18 controls. The 18th, `__builtins__["open"](...)`, was already caught as a dynamic callee.

### R2-WR-01: Plain Python file writes still escape the denylist; "spells a write-capable call" overclaims

**Status:** fixed
**Files modified:** `tests/test_demo1a_phase28_governance.py`, `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`
**Commit:** 8d11bf2650
**Applied fix:** New `reference_write_sites`, added to every scan and to
`edited_write_helper_problems`. It reports:
- a forbidden attribute (or `replace`) or a bare forbidden name referenced other than as a callee:
  `w = p.write_text`, `map(Path.write_text, ...)`, `opener = open`;
- `replace` with fewer than two positional arguments, a splat or a keyword. `str.replace` is used
  with 2 or 3 plain arguments in the scanned files, so the review's "exactly two" would have broken
  existing code;
- any attribute of `type(...)`;
- any attribute of a `PATH_CLASS_NAMES` class.

Imports of `zipfile`, `sqlite3` and `logging`, and aliased `pathlib` imports, are closed by
R2-CR-02's allowlist and are included here as controls. The record now says the sweeps catch what
their pinned shapes name, bound references included, and that a shape no sweep names is not
caught.

**New tests:**
- `test_no_write_scan_fires_on_each_plain_python_write_route`: 10 controls.
- `test_no_write_scan_passes_each_plain_string_replace`: 4 positive controls.

**RED evidence:** the round 1 (a0229edc72) `scan_source` returned `[]` for all 10 controls.

### R2-WR-02: The static root-derivation rule misses module-level aliases and fresh derivations; the probe exemption is presence-only

**Status:** fixed
**Files modified:** `tests/test_demo1a_phase28_governance.py`
**Commit:** c1f19f526f
**Applied fix:**
- `_root_derived_names` takes the module-level derivations as a seed.
- New `_root_like` treats the following as root-derived, both for derivation and for a helper's
  repository argument:
  - `__file__`;
  - `parent`/`parents`/`cwd`/`home`;
  - absolute path strings, and strings with a `..` or `ems` segment.
- `REFUSAL_PROBE_FUNCTIONS` probes are now exempt only if `_probe_precondition` also holds. It
  requires exactly one `monkeypatch.setattr(readonly_proof.subprocess, "run", ...)`, as a direct
  top-level statement before the statement holding the call. It also requires that `monkeypatch`
  is never named other than as `.setattr`, so there is no `undo`, alias or `context`.

**New tests:** `test_no_write_scan_fires_on_each_root_derivation_or_lapsed_probe`, 10 controls:
- module-level alias, `Path(__file__)`, `"ems"`, `".."` and `.parent`;
- a probe undone, patched after the call, patched under `if`, restored, or with `monkeypatch`
  aliased.

**RED evidence:** `[]` for all 10 controls, under both the round 1 sweep and the sweep as of
8d11bf2650.

### R2-WR-03: The WR-01 and WR-11 history checks define "Phase 28" by commit subject, so they are fail-open by commit message

**Status:** fixed: requires human verification (policy item 4 above)
**Files modified:** `tests/test_demo1a_phase28_governance.py`, `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`
**Commit:** 1a218fdca9
**Applied fix:**
- **Membership.** `is_phase_twenty_eight_commit` treats every commit after
  `PHASE_TWENTY_EIGHT_BASE_COMMIT` as Phase 28's, with two exceptions: a SHA in the pinned, empty
  `PHASE_TWENTY_EIGHT_EXCLUDED_COMMITS`, and a subject conventionally scoped to a later phase. It
  is fail-closed on anything else.
  - The WR-01 history test uses it.
  - The WR-11 register test adds a range-scoped assertion through the new
    `phase_twenty_eight_commits_touching`.
- **Changed module-level statements.** `changed_statement_problems` runs a changed statement in an
  older file through `reference_write_sites`, `imported_surface_problems` and
  `escape_route_problems`, using the whole module's bindings. A changed import is held to the
  scanned-file allowlists.
- **Closure.** `_same_module_closure` follows module-level assignments that the closure loads.

**New tests:**
- `test_phase_twenty_eight_membership_is_by_range_and_fail_closed`
- `test_a_phase_twenty_eight_register_edit_under_any_subject_is_reported`: throwaway history with
  `chore: tidy`, `Fix(28)`, `fix(28-review)` and `docs(29)`. The subject filter reports none of the
  first three; the range filter reports all three and not `docs(29)`.
- `test_no_write_a_changed_module_level_import_or_rebinding_is_reported`
- `test_no_write_the_closure_follows_module_level_assignments`

**RED evidence** (`scratchpad/red_wr03_r2.py`) against HEAD c1f19f526f:
- `unscanned_python_changes` returned `[]` for all four changed-statement controls;
- `_same_module_closure` returned only the declared function, and the scan found nothing;
- the subject regex rejected `chore: tidy`, `Fix(28): x`, `fix(28-review): x`, `""` and
  `fix(27): x`.

The new check also found one real problem in this round's own code: an `ast.stmt` annotation that
was not on the pin. It was fixed before the commit.

### R2-WR-04: WR-07 partial: `Other` with an empty quoted note passes

**Status:** fixed
**Files modified:** `tests/test_demo1a_w1_gate_record.py`
**Commit:** 62df713cc5
**Applied fix:** `_asked_item_problems` keeps its existing `is None` check. A new `elif` reports
`Other` whose notes parse to an empty or whitespace-only string.

**New test:** `test_checkpoint_asked_item_check_fires_on_other_with_empty_quoted_notes` covers
`""`, `" "` and `"   "`, each reported for both items.

**RED evidence:** HEAD's `_asked_item_problems` returned `[]` for `""` and for `" "`.

## Skipped Issues

None in scope.

## Residuals (not fixed, recorded so they are not mistaken for closed)

- **The runtime refusal covers only the three sanctioned helpers.** The duplicate
  `_init_throwaway` in `tests/test_demo1a_applicability_resolution.py` (not importable by a
  scanned file) still runs `mkdir` before any refusal. Its git calls do go through the hardened
  `_throwaway_git`.
- **The sweeps are still static.** A write shape that no sweep names, and anything inside
  `hayes_verify`, is not traced. The record says so.
- **WR-09's `_drive_fixture_run` question stays with the developer.** It was not admitted.

## Verification (final runs, one file at a time, each final line verbatim)

Lint: `./.venv/Scripts/python.exe -m ruff check` over the four edited `.py` files printed
`All checks passed!`. No edited file contains a CR byte.

- `tests/test_lint_line_length_regression.py`: `8 passed in 1.98s`
- `tests/test_demo1a_w1_gate_record.py`: `20 passed in 0.21s`
- `tests/test_demo1a_phase_governance.py`: `8 passed in 0.41s`
- `tests/test_demo1a_profile_consumption_gate.py`: `27 passed in 8.34s`
- `tests/test_demo1a_readonly_proof.py`: `3 failed, 30 passed in 24.01s`. The three failures are
  the known environmental DI-28-SUITE-01 tests:
  - `test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`
  - `test_the_layers_hold_together_and_cover_what_they_claim`
  - `test_no_reflog_identity_enters_the_record`
- `tests/test_demo1a_phase28_governance.py`: `221 passed in 160.49s (0:02:40)`
- `tests/test_demo1a_w1_diagnosis.py`: `13 passed in 150.76s (0:02:30)`
- `tests/test_demo1a_profile_ancestry.py`: `25 passed in 287.16s (0:04:47)`
- `tests/test_demo1a_checkpoint_ancestry.py`: `24 passed in 185.88s (0:03:05)`
- `tests/test_demo1a_target_resolution.py`: `21 passed in 19.68s`
- `tests/test_demo1a_profile_approval_gate.py`: `51 passed in 62.78s (0:01:02)`
- `tests/test_demo1a_applicability_resolution.py`: `295 passed in 232.59s (0:03:52)`
- `tests/test_demo1a_applicability_working_tree.py`: `2 passed in 4.87s`
- `tests/test_demo1a_certification_gate_record.py`: `64 passed in 17.85s`
- `tests/test_demo1a_profile_checkpoint_record.py`: `16 passed in 0.88s`
- `tests/test_demo1a_evidence_acquisition.py`: `45 passed in 133.26s (0:02:13)`
- `tests/test_demo1a_control_collectors.py`: `18 passed in 13.40s`
- `tests/test_demo1a_control_evaluators.py`: `36 passed in 1.51s`
- `tests/test_demo1a_repository_evidence_provider.py`: `23 passed in 11.00s`
- `tests/test_demo1a_control_results_end_to_end.py`: `4 passed in 15.54s`
- `tests/test_demo1a_phase26_governance.py`: `18 passed in 2.68s`
- `tests/test_demo1a_run_entrypoint.py`: `60 passed, 1 skipped in 243.91s (0:04:03)`. The skip is
  the file's own designed skip leg at `:206-216`, unrelated to this round.
- `tests/test_demo1a_golden_package_sweep_coverage.py`: `13 passed in 21.76s`
- `tests/test_demo1a_certification_replay.py`: `11 passed in 17.76s`
- `tests/test_demo1a_certification.py`: `17 passed in 4.83s`
- `tests/test_demo1a_reconciliation_mutation_kills.py`: `20 passed in 288.75s (0:04:48)`
- `tests/test_governance_gate_mutation_kills.py`: `1 failed, 3 passed in 1.72s`. The failure is
  `test_the_mutation_harness_is_not_vacuous_and_restores_every_module`, the accepted DI-26-02.

**How the file set was chosen.** The set is every test module that transitively imports an edited
helper module. It was computed by AST over `tests/*.py`, 22 modules, and all of them are listed
above. `tests/test_demo1a_phase_governance.py` and the two mutation-kill files named in the
constraints were added to it. No `src/` module was touched, so no other `*mutation_kills*` file
references a touched module.

`tests/test_demo1a_reconciliation.py` was not run and was not touched. Its known failure is
DI-28-SUITE-01.

---

_Fixed: 2026-09-28T01:42:38Z_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 2_
