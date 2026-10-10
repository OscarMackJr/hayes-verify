---
phase: 37-fixture-end-to-end-package
plan: 09
subsystem: demo3-fixture-run-hygiene
tags: [hygiene-sweep, pinned-file-list, credential-sweep, offline-confinement]
requires: [37-08]
provides: [tests/test_demo3_fixture_run_file_hygiene.py]
affects: [38]
key-files:
  created:
    - tests/test_demo3_fixture_run_file_hygiene.py
  modified:
    - tests/suite_shards.json
    - .planning/phases/37-fixture-end-to-end-package/37-RED-OBSERVATIONS.md
requirements: [EVAL-04]
completed: 2026-10-10
---

# Phase 37 Plan 09: File-Hygiene Sweep Summary

One committed sibling test module pins the 26 Phase 37 files, equal to discovery, and sweeps them
for discovery tokens, the bare banned word, Hayes EMS values, synthetic values and file shape; each
of the three checks, each of the four pattern classes and both directions of the pin check have an
observed failing run. The credential sweep, the offline confinement test, the profile-boundaries
tripwire and the whole Phase 37 set pass over the finished tree. No hit in any file, no repair,
no stop.

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 | 0f6c249522 | A tests/test_demo3_fixture_run_file_hygiene.py; M tests/suite_shards.json (+1 line); M 37-RED-OBSERVATIONS.md |
| 2 | cdfc5b91f5 | M 37-RED-OBSERVATIONS.md (ledger alone, 0 removed lines) |

## Registered population against discovered

Registered (after the orchestrator's correction): 2 src + 7 docs/demo3 + 2 manifests + 5 tests-side
helpers + 9 existing test modules = 25; 26 with the new module. Discovery under `REPO_ROOT` finds
exactly those: 2 / 7 / 2 / 5 / 10 by group, equal to the pin. All nine frozen-artifact sha256 values
equal the registered ones at the start and at the end.

## The checks (`file_problems`, chain order)

`FILE_LIST_DIFFERS` (`_list_matches`), `BANNED_TOKEN_OR_VALUE` (`_tokens_absent`, through
`hygiene.hygiene_problems` at call time), `FILE_SHAPE_BROKEN` (`_shape_holds`: no CR, one final
newline, and for `.py` no tab and no line over 100 columns). The two absent-file cases are reported
by the list check; the other two skip a listed file that is absent, so a removed file is one finding
and not a crash (a small addition to the plan's wording).

## Test runs (each from its own summary line)

| Run | Summary line |
|-----|--------------|
| new module alone, first run | `10 passed in 11.67s` |
| Task 1 verify (new module, corpus, layer hygiene, shard partition) | `40 passed in 16.79s` |
| line-length regression after the commit | `8 passed in 2.46s` |
| credential sweep | `29 passed in 56.33s` |
| offline confinement | `28 passed in 0.58s` |
| whole Phase 37 set with the sink and shard-partition modules | `174 passed in 1264.62s (0:21:04)` |
| profile boundaries tripwire | `23 passed in 4.55s` |

`PASSED` lines read for `test_no_real_credential_or_key_material_in_the_repository`,
`test_suite_wide_network_capable_imports_are_confined` and
`test_the_module_scope_figures_are_the_measured_set` (`len(outside) == 52`). Task 2 verify command
printed `26 []`, exit 0.

## RED/GREEN (actually observed; 37-RED-OBSERVATIONS.md `## 37-09 Task 1`)

On-disk disarms of the new module by a scratch runner (backup, run, restore; sha256 equal after every
run), and in-process rebinding of one detector source through a scratch plugin; no frozen artifact,
no existing sweep, no helper touched.

| Check | Run | Failing node(s) |
|-------|-----|-----------------|
| pin: pinned file missing from disk | M1a | `test_the_phase_37_file_list_is_complete` |
| pin: file on disk missing from the pin | M1b | `test_the_phase_37_file_list_is_complete` |
| `FILE_LIST_DIFFERS` | M1c | the same, plus `test_each_file_check_is_load_bearing[FILE_LIST_DIFFERS]` |
| `BANNED_TOKEN_OR_VALUE` | M2 | `test_no_phase_37_file_carries_a_banned_token_or_value`, `...[BANNED_TOKEN_OR_VALUE]` |
| `FILE_SHAPE_BROKEN` | M3 | `test_every_phase_37_file_is_lf_only_and_within_width`, `...[FILE_SHAPE_BROKEN]` |
| CR, no final newline, double final newline, tab, over-width | S1 to S5 | the width test (S1 also the leg) |
| discovery-token class | C1 | the banned test and its leg |
| bare-word class | C2 | the banned test |
| Hayes-value class | C3 | the banned test |
| synthetic class | C4 | the banned test |

GREEN: every leg prints `(reported, not reported, reported)` as `True False True`. The first run of
the plugin for C4 patched too early (its plant was built from the rebound prefix); it was corrected
and the four class runs repeated; the ledger records both.

## Deviations from Plan

1. **[Rule 1 - ledger slip]** The first Task 2 commit showed 1 removed ledger line (an edit extended
   the last line of Task 1's section instead of appending). I restored the original line by hand and
   amended my own unpushed commit (`git commit --amend`; not one of the banned verbs). Final
   `git diff --numstat` for the commit: 29 added, 0 removed; the phase's ledger total over both
   commits: 99 added, 0 removed.
2. The shape and token checks skip a listed file that is not on disk (see above).
3. Added RED coverage beyond the plan's named legs: the five shape sub-conditions and the four
   pattern classes individually.

## Known Stubs

None.

## Threat Flags

None. Every plant is a copy under `tmp_path`; no network, credential or evidence-tree access. Rows
T-37-84 to T-37-90 are enforced by the named tests above; T-37-91 is accepted as the plan states.

## For the orchestrator

- The three-shard full-suite run (`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`) and the final
  `tests/test_demo0_*.py` pass have NOT been run by this plan; they are yours to run next. No result
  is claimed for either.
- No src module was repaired or created; no P4 repair was needed. The new module needs no row beyond
  the one inserted in `tests/suite_shards.json` `shards[0].files`.
- The new test file's shard row is in shard 1; `collected` was not edited (P15).
- The evidence snapshot digest this plan printed (`EVIDENCE_RECORDED 28 c9bf0b72...277d`) differs
  from earlier plans' (`a87635ac...78ba`) because the scratch snapshot script is written afresh per
  plan; both read 28 lines and this plan's compare read unchanged. E0 1, G0 3.
- Scratch directory: `C:/Users/OMack/AppData/Local/Temp/hayes-verify-37-09` (outside the repository).

## Self-Check: PASSED

- Created file exists: tests/test_demo3_fixture_run_file_hygiene.py; ledger sections
  `## 37-09 Task 1` and `## 37-09 Task 2`.
- Commits 0f6c249522 and cdfc5b91f5 on the branch.
- Porcelain 266 after the last commit; 267 with this SUMMARY; no interpreter left running;
  `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` EXIT=0; no conftest or
  tests/__init__.py; STATE.md, ROADMAP.md, REQUIREMENTS.md untouched.
