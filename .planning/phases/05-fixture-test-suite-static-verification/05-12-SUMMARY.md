---
phase: 05-fixture-test-suite-static-verification
plan: 12
subsystem: testing
tags: [pytest-plugin, network-block, import-confinement, offline-proof, ast-analysis, gap-closure]

requires:
  - phase: 05-fixture-test-suite-static-verification
    provides: "tests/aa4_suite_netblock.py and tests/test_aa4_suite_offline.py from 05-01/05-09, and 05-REVIEW-GAP.md's CR-G03/WR-G12/WR-G13/WR-G14 findings"
provides:
  - "a process-anchored (sys-level) installed-state flag shared across the two module identities -p tests.aa4_suite_netblock creates, closing CR-G03"
  - "a nested-install refusal proven across genuinely distinct module objects, not only the same-object shape"
  - "an _ABSENT-branch control (test_the_absent_sentinel_branch_is_exercised_on_a_synthetic_owner) that is non-vacuous under both the plain and the -p run mode"
  - "a netblock target-count claim derived from len(_PATCH_TARGETS) and asserted, closing WR-G12"
  - "an offline claim narrowed to what the block actually covers, with the retired overclaiming sentence asserted absent from both docstrings, closing WR-G13"
  - "a sanctioned-only fixpoint closure (_sanctioned_capability_of) replacing the one hand-written transitive-import edge, closing WR-G14, with the re-derived 20-entry sanctioned map"
affects:
  - "any later Phase 5 or Phase 6 plan that cites the -p tests.aa4_suite_netblock offline-proof command, the netblock's target count, the offline claim sentence, or the sanctioned-import mapping's entry count"

tech-stack:
  added: []
  patterns:
    - "process-anchored (sys-attribute) shared state in preference to a module-level global, for any invariant that must hold across two distinct module objects loaded from the same source file"
    - "sanctioned-only transitive closure to a fixpoint, in preference to both a single hand-written edge and a fully generic AA4-surface closure -- inherits capability only from an already-reviewed sibling, so an unsanctioned sibling contributes nothing by construction"
    - "guard direct-effect tests on the mechanism's own _is_installed() query so they hold correctly whether the test installs its own copy (plain run) or observes an already-active one (the plugin's -p-loaded session-wide install)"

key-files:
  created: []
  modified:
    - tests/aa4_suite_netblock.py
    - tests/test_aa4_suite_offline.py

key-decisions:
  - "Guarded the three pre-existing direct-install tests (test_network_block_raises_on_each_patched_channel, test_restore_network_block_puts_the_originals_back, test_nested_install_is_refused) on aa4_suite_netblock._is_installed() -- measured that the CR-G03 shared-flag fix, applied without this guard, breaks all three under -p tests.aa4_suite_netblock (9 failed) because the plugin identity has already installed the block for the whole session by the time these tests run, and their own install() call would itself be the nested call now correctly refused"
  - "Caught OSError rather than the imported NetworkAccessBlockedError in the already-installed branch of test_network_block_raises_on_each_patched_channel -- when the block is active via the plugin's own module identity (tests.aa4_suite_netblock), the raised exception is that identity's own NetworkAccessBlockedError class object, not the one this file imported from a different module identity (aa4_suite_netblock); the two are distinct classes despite identical definitions, which is exactly why the class subclasses OSError per its own docstring"
  - "Accepted the full 20-entry re-derived sanctioned map (from 13) rather than narrowing to the 3-4 edges the review's fix suggestion named -- measured that the sanctioned-only closure, correctly implemented, transitively reaches every file that imports test_aa4_launcher_purity.py or aa4_suite_coverage_analyser.py (both already-sanctioned siblings) for unrelated reasons (REPO_ROOT, import_closure); this is real capability by the same standard the retired mapping's own comment stated (the importing process genuinely loads the sanctioned module as a side effect of the import), and the plan's own instruction is to widen the map to match the derivation, never narrow the derivation to match the map"
  - "Used the numeral 7 rather than the word 'seven' in the netblock docstring's target-count line, matching the plan's own suggested reverse-control code (f\"blocks {len(_PATCH_TARGETS)} in-process socket entry points\"), which interpolates an integer"

requirements-completed: [TEST-01]

duration: "~50min"
completed: "2026-08-30"
---

# Phase 05 Plan 12: Netblock Two-Identity Guard, Derived Claims, and Sanctioned-Only Closure Summary

**Closed CR-G03, WR-G12, WR-G13, and WR-G14: the netblock's installed-state flag is anchored on the interpreter (not a module object) so a nested install is refused across the two module identities `-p tests.aa4_suite_netblock` creates, its docstring's target count is derived and asserted, its offline claim now says what the block actually covers with the retired overclaiming sentence asserted absent, and the one hand-written transitive-import edge is replaced by a sanctioned-only fixpoint closure re-derived to 20 entries.**

## Performance

- **Duration:** ~50 min
- **Completed:** 2026-08-30
- **Tasks:** 3
- **Files modified:** 2 (`tests/aa4_suite_netblock.py`, `tests/test_aa4_suite_offline.py`)

## Accomplishments

- `_INSTALLED` module-level global replaced with `_STATE_KEY`/`_is_installed()`/`_set_installed()` anchored on `sys`, so the two module identities `-p tests.aa4_suite_netblock` creates (`tests.aa4_suite_netblock` vs `aa4_suite_netblock`) share one installed flag (CR-G03).
- `_snapshot_attribute`/`_restore_attribute` extracted from `install_network_block`/`restore_network_block`, generalised from `owner is socket.socket` to `isinstance(owner, type)`, so the `_ABSENT` inherited-attribute branch is drivable against a synthetic class hierarchy.
- `test_nested_install_is_refused_across_both_module_identities` added: loads a genuinely second module object via `importlib.util.spec_from_file_location`, installs through one identity, asserts the second's install raises `RuntimeError` matching `already installed`, and additionally asserts the same refusal against the real `sys.modules["tests.aa4_suite_netblock"]` entry when present.
- `test_the_absent_sentinel_branch_is_exercised_on_a_synthetic_owner` added: drives the extracted helpers against a synthetic two-class hierarchy, non-vacuous independent of run mode.
- The three pre-existing direct-install tests were guarded on `_is_installed()` so the CR-G03 fix does not break them under `-p` (see Deviations) — measured, fixed, and re-verified.
- WR-G12: netblock docstring's first line corrected from "eight" to "7" (`len(_PATCH_TARGETS)`); `test_the_netblock_docstring_names_its_own_target_count` added, asserting the formatted-at-runtime probe is present and a wrong-count probe is absent.
- WR-G13: `_OFFLINE_REQUIRED_CLAIMS[0]` narrowed to "the socket block covers the seven named in-process entry points and not the subprocess channel, and not every in-process channel"; the corresponding sentence in this module's own docstring rewritten verbatim; `_RETIRED_OVERCLAIMING_SENTENCE` added and asserted absent from both docstrings.
- WR-G14: `_TRANSITIVE_NETWORK_CAPABLE_IMPORTS`'s one hand-written edge replaced by `_sanctioned_capability_of(head)` plus a fixpoint closure in `_import_targets_with_known_transitive_capability`; `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` re-derived and widened from 13 to 20 entries; `test_transitive_sibling_import_is_detected_as_a_network_capable_reach` extended to 9 parametrized edges (from 1); `test_sanctioned_capability_of_an_unsanctioned_sibling_is_empty` added.

## Task Commits

1. **Task 1: Anchor the installed flag on the interpreter and make the `_ABSENT` branch provable in every run mode** - `8094fa5a22` (fix)
2. **Task 2: Make the target count derived and the pinned offline claim true** - `772674b716` (fix)
3. **Task 3: Replace the one hand-written transitive edge with a sanctioned-only closure** - `09eb8f120f` (fix)

## Files Created/Modified

- `tests/aa4_suite_netblock.py` — `_STATE_KEY`/`_is_installed`/`_set_installed`, `_snapshot_attribute`/`_restore_attribute`, corrected Idempotence docstring paragraph, corrected target-count line (eight→7).
- `tests/test_aa4_suite_offline.py` — two-identity nested-install control, synthetic-owner `_ABSENT` control, guarded direct-install tests, derived-count test, narrowed offline claim plus retired-sentence absence assertions, `_sanctioned_capability_of`, fixpoint closure, re-derived 20-entry sanctioned map, extended transitive-edge parametrize, unsanctioned-sibling reverse-control.

## Decisions Made

See `key-decisions` in frontmatter. In summary: (1) guarded three pre-existing tests on `_is_installed()` after measuring the CR-G03 fix broke them under `-p`; (2) caught `OSError` instead of the imported exception class in that guard's already-installed branch, since the active stub's exception class belongs to a different module identity; (3) accepted the full 20-entry sanctioned-map derivation rather than narrowing it to the review's illustrative 3-4 edges; (4) used a numeral rather than a word for the derived target count.

## Verification Results

| Measurement | Command | Observed |
|---|---|---|
| Interpreter-origin preflight (T-1-28) | `find_spec('hayes_verify').submodule_search_locations[0]` | `C:\temp\standars\hayes-verify\src\hayes_verify` — matches this repo |
| Suite floor, measured at start | `./.venv/Scripts/python.exe -m pytest -q` and `-p tests.aa4_suite_netblock` | `672 passed` both, matching the plan's stated floor |
| Two-module-object reverse-control (CR-G03), verbatim | plan's own `-c` command | `REFUSED: install_network_block() called while already installed; the call may be arriving through a second module object -- ...`, exit `0` |
| Named CR-G03 controls | `pytest -q tests/test_aa4_suite_offline.py -k "across_both_module_identities or synthetic_owner"` | `2 passed, 0 failed` |
| `_ABSENT` branch, run-mode independent | `-k synthetic_owner` under plain and `-p` | `1 passed` each |
| No module-scoped `_INSTALLED` remains | `grep -v '^\s*#' tests/aa4_suite_netblock.py \| grep -c '_INSTALLED'` | `0` |
| Suite not left patched after offline file's own run | `socket.getaddrinfo is not N._blocked_getaddrinfo` | exit `0` |
| WR-G12 reverse-control | plan's own `-c` command | `n= 7`, exit `0` |
| Derived-count test | `-k docstring_names_its_own_target_count` | `1 passed, 0 failed` |
| WR-G13 reverse-control | plan's own `-c` command | `retired present: False`, exit `0` |
| Offline claim tests | `-k offline_claim` | `2 passed, 0 failed` |
| WR-G14 reverse-control (3 named files) | plan's own `-c` command | `aa4_suite_structural_map.py`: `['importlib','subprocess']`; `test_aa4_suite_structural_map.py`: `['importlib','subprocess']`; `test_aa4_suite_credential_sweep.py`: `['importlib','subprocess']` — all non-empty, exit `0` |
| Hand-written mapping gone | `grep -v '^\s*#' \| grep -c '_TRANSITIVE_NETWORK_CAPABLE_IMPORTS'` | `0` |
| Unsanctioned sibling contributes nothing | plan's own `-c` command | exit `0` |
| Confinement/transitive gate | `-k "confined or transitive"` | `10 passed, 0 failed` |
| `tests/test_aa4_suite_offline.py` alone | `pytest -q` | `28 passed` (was 16 before this plan) |
| Full suite, plain | `pytest -q` | `684 passed, 0 failed` |
| Full suite, `-p tests.aa4_suite_netblock` | `pytest -q -p tests.aa4_suite_netblock` | `684 passed, 0 failed` — identical count |
| Prior-phase purity gates | `pytest -q tests/test_aa4_live_runtime_purity.py tests/test_aa4_real_evidence_purity.py tests/test_aa4_run_orchestration_purity.py` | `32 passed, 0 failed` |
| Config pin | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exit `0` |
| `ls evidence` | — | absent (D4-16) |
| ruff version | `./.venv/Scripts/python.exe -m ruff --version` | `ruff 0.16.3` |
| ruff check, both files | `ruff check tests/aa4_suite_netblock.py tests/test_aa4_suite_offline.py` | `All checks passed!` |
| Suppression scan | `grep -c -E 'xfail\|skipif\|pytest\.skip'` on both files | `0` for both |
| `git status --porcelain \| wc -l` | before plan / after plan | `256` / `256` (net 0 — the two files this plan modified, both already tracked; no new untracked files) |

No `git clean`, `git reset`, `git stash`, or `git checkout --` was run at any point. No `ruff check --fix` and no repo-wide `ruff check src tests` was run — both lint invocations named the two specific files this plan touched. All scratch derivation scripts were written to and run from the session scratchpad directory outside the repository.

### Re-derived `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` (20 entries, 7 new, 2 widened)

| Entry | Capability | Change |
|---|---|---|
| `src/hayes_verify/aa4_git_object_provider.py` | `subprocess` | unchanged |
| `tests/aa4_suite_netblock.py` | `socket` | unchanged |
| `tests/test_aa4_suite_offline.py` | `socket`, `importlib` | unchanged (widened in Task 1, this plan) |
| `tests/test_aa4_git_object_provider.py` | `subprocess` | unchanged |
| `tests/test_aa4_suite_credential_sweep.py` | `subprocess`, `importlib` | **widened** — imports `test_aa4_launcher_purity` for `REPO_ROOT` (sanctioned for `importlib`); the second WR-G14-named edge |
| `tests/fixtures/aa4_purity/violator_toplevel_network.py` | `socket` | unchanged |
| `tests/fixtures/aa4_purity/violator_function_local_subprocess.py` | `subprocess` | unchanged |
| `tests/fixtures/aa4_purity/violator_aliased_from_import.py` | `http` | unchanged |
| `tests/fixtures/aa4_purity/violator_uninstalled_package.py` | `requests` | unchanged |
| `tests/aa4_suite_coverage_analyser.py` | `importlib` | unchanged |
| `tests/test_aa4_launcher_purity.py` | `importlib` | unchanged |
| `tests/fixtures/aa4_purity/violator_dynamic_import.py` | `importlib` | unchanged |
| `tests/aa4_suite_structural_map.py` | `subprocess`, `importlib` | **widened** — also imports `aa4_suite_coverage_analyser` (sanctioned for `importlib`); the first WR-G14-named edge |
| `tests/test_aa4_suite_structural_map.py` | `subprocess`, `importlib` | **new** — two-hop chain via `aa4_suite_structural_map` |
| `tests/test_aa4_suite_analyser.py` | `importlib` | **new** — `import aa4_suite_coverage_analyser` |
| `tests/test_aa4_suite_coverage.py` | `importlib` | **new** — `import aa4_suite_coverage_analyser` |
| `tests/test_aa4_suite_lint.py` | `importlib` | **new** — imports `test_aa4_launcher_purity` for `REPO_ROOT` |
| `tests/test_aa4_live_runtime_purity.py` | `importlib` | **new** — imports `test_aa4_launcher_purity` |
| `tests/test_aa4_real_evidence_purity.py` | `importlib` | **new** — imports `test_aa4_launcher_purity` |
| `tests/test_aa4_run_orchestration_purity.py` | `importlib` | **new** — imports `test_aa4_launcher_purity` |

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] CR-G03's shared-flag fix broke three pre-existing tests under `-p tests.aa4_suite_netblock`**
- **Found during:** Task 1, running `pytest -q -p tests.aa4_suite_netblock tests/test_aa4_suite_offline.py` after implementing the process-anchored flag.
- **Issue:** Under `-p`, the plugin identity (`tests.aa4_suite_netblock`) installs the block once at `pytest_configure` time, for the whole session. With the flag now shared across module identities, `test_network_block_raises_on_each_patched_channel`, `test_restore_network_block_puts_the_originals_back`, and `test_nested_install_is_refused` — all of which call `install_network_block()` directly, unconditionally — hit the now-correct refusal and errored. Measured: 9 failed, 7 passed (down from 16 passed, 0 failed under the old buggy independent-flag design).
- **Fix:** Guarded each of the three tests on `aa4_suite_netblock._is_installed()`: when already installed (the genuine `-p` configuration), each test observes/asserts against the already-active state instead of installing its own copy; when not installed (plain run), each installs and restores its own copy exactly as before. This preserves every test's original intent in the mode where it is meaningful, while making the whole suite green in both modes — matching the plan's own stated invariant that this fix's second-order effect is "vacuous," not "erroring," in the `-p` configuration.
- **Files modified:** `tests/test_aa4_suite_offline.py`.
- **Commit:** `8094fa5a22`.

**2. [Rule 1 - Bug] Guarded channel test raised the wrong module identity's exception class under `-p`**
- **Found during:** Task 1, re-running the guarded `test_network_block_raises_on_each_patched_channel` under `-p`.
- **Issue:** When the block is already active via the plugin's own module identity (`tests.aa4_suite_netblock`), the raised exception is that identity's `NetworkAccessBlockedError` class object — a different class than the one this test file imported from the `aa4_suite_netblock` identity, despite an identical definition. `pytest.raises(NetworkAccessBlockedError)` therefore did not catch it, and the test failed with the exception propagating.
- **Fix:** Catch `OSError` (the class's own documented base, chosen precisely so a caller need not know which identity is active) when the test does not own the install; catch the precise `NetworkAccessBlockedError` when it does.
- **Files modified:** `tests/test_aa4_suite_offline.py`.
- **Commit:** `8094fa5a22`.

**3. [Rule 1 - Bug] ruff B010 on the synthetic-owner test's `setattr` call**
- **Found during:** Task 1, running `ruff check` after adding `test_the_absent_sentinel_branch_is_exercised_on_a_synthetic_owner`.
- **Issue:** `setattr(Derived, "greet", _stub)` with a constant attribute name is flagged (B010: prefer direct assignment).
- **Fix:** Replaced with `Derived.greet = _stub  # type: ignore[method-assign]`.
- **Files modified:** `tests/test_aa4_suite_offline.py`.
- **Commit:** `8094fa5a22`.

**4. [Rule 1 - Bug] ruff ISC004 on the narrowed `_OFFLINE_REQUIRED_CLAIMS[0]` tuple element**
- **Found during:** Task 2, running `ruff check` after narrowing the claim sentence to two implicitly-concatenated string literals.
- **Issue:** Ruff's ISC004 flags unparenthesized implicit string concatenation inside a collection literal as likely a missing comma.
- **Fix:** Wrapped the two-part string in explicit parentheses; value unchanged.
- **Files modified:** `tests/test_aa4_suite_offline.py`.
- **Commit:** `772674b716`.

**5. [Rule 1 - Bug] `_TRANSITIVE_NETWORK_CAPABLE_IMPORTS`'s own trailing reference left stale after retirement**
- **Found during:** Task 3, reviewing the sanctioned-map comment block after removing the mapping.
- **Issue:** A comment still cited `_TRANSITIVE_NETWORK_CAPABLE_IMPORTS` by name as the current location of the `aa4_suite_structural_map.py` relationship, after the mapping itself was retired earlier in the same task.
- **Fix:** Rewrote the sentence to describe the retirement and point to `_sanctioned_capability_of` instead. Confirmed via `grep -v '^\s*#' \| grep -c '_TRANSITIVE_NETWORK_CAPABLE_IMPORTS'` = 0 (the remaining mention is itself inside a `#`-prefixed comment line documenting the retirement, correctly excluded by the acceptance-criteria grep).
- **Files modified:** `tests/test_aa4_suite_offline.py`.
- **Commit:** `09eb8f120f`.

---

**Total deviations:** 5 auto-fixed (all Rule 1 - Bug)
**Impact on plan:** Deviations 1-2 were required for the plan's own stated success criterion ("suite floor held under both commands") to hold at all — the plan's literal design, applied only to the tasks it named, breaks the pre-existing suite under `-p`. Deviations 3-5 are mechanical (lint, stale comment). None changed the plan's scope or intent; none required an architectural decision (Rule 4).

## Issues Encountered

**The WR-G14 closure's re-derived sanctioned map (20 entries) is larger than the review's fix suggestion anticipated (which named 3-4 edges).** Measured directly: because `_sanctioned_capability_of` correctly inherits from *any* already-sanctioned sibling — not only the ones the review's worked example walked through — and because `test_aa4_launcher_purity.py` (sanctioned for `importlib` since 05-09, for its own local `importlib.util` use) is imported by REPO_ROOT-consuming test files across the whole AA4 suite, the closure transitively reaches 7 files the review's fix suggestion did not name. This was verified NOT to be the same failure mode 05-09 measured and rejected for a *fully generic* closure (which matched against the entire, unbounded AA4-surface set and reached 20 files through pure co-residence): this closure only inherits from a sibling that is a *member of the reviewed, bounded sanctioned map* (13 entries at the start of this task), and re-running the closure against the widened 20-entry map reproduces exactly the same 20 offenders with no further cascade (confirmed converged). Per this task's own explicit instruction — "widen the sanctioned map to match the derivation, never narrow the derivation to match the map" — the full 20-entry set was accepted and documented, not trimmed to match the review's illustrative example.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- CR-G03, WR-G12, WR-G13, and WR-G14 are closed: the offline mechanism's docstrings and pinned claims are each backed by an executable check, and the nested-install guard holds across module identities.
- `-p tests.aa4_suite_netblock` and a plain run both pass identically at 684, holding TEST-04's opt-in-only guarantee and the plan's own measured 672-test floor.
- Remaining 05-REVIEW-GAP.md items out of this plan's scope: CR-G01, CR-G02, and WR-G01 through WR-G11 (excluding WR-G12/13/14 closed here) are unaddressed by this plan, per its own stated scope (this plan closes exactly CR-G03/WR-G12/WR-G13/WR-G14).

---
*Phase: 05-fixture-test-suite-static-verification*
*Completed: 2026-08-30*

## Self-Check: PASSED

- `tests/aa4_suite_netblock.py` — FOUND
- `tests/test_aa4_suite_offline.py` — FOUND
- `.planning/phases/05-fixture-test-suite-static-verification/05-12-SUMMARY.md` — FOUND
- Commit `8094fa5a22` — FOUND in `git log --oneline --all`
- Commit `772674b716` — FOUND in `git log --oneline --all`
- Commit `09eb8f120f` — FOUND in `git log --oneline --all`
