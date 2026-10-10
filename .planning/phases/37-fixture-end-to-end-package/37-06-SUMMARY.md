---
phase: 37-fixture-end-to-end-package
plan: 06
subsystem: testing
tags: [demo3, fixture-run, launcher, real-authority, r37-p1]
requires: ["37-05"]
provides: ["fixture_package_launcher.main", "resolve_real_applicability", "EMS_AUTHORITY_UNREADABLE"]
affects: ["37-07", "37-08"]
key-files:
  created:
    - src/hayes_verify/fixture_package_launcher.py
    - tests/test_demo3_fixture_run_launcher.py
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
    - .planning/phases/37-fixture-end-to-end-package/37-RED-OBSERVATIONS.md
requirements: [EVAL-04]
completed: 2026-10-09
---

# Phase 37 Plan 06: The launcher command Summary

`./.venv/Scripts/python.exe -m hayes_verify.fixture_package_launcher --fixture-dir <dir> --out-dir <dir>`
now exists. It accepts no applicability argument, resolves real EMS authority itself at the
confirmed pin, stamps it, and passes it to the entry; from the clean fixture it wrote a package of
33734 bytes with sha256 94826fc0...fe2a3, equal to the figure registered before dispatch.

## Commits

- f372319b5c Task 1: `A src/hayes_verify/fixture_package_launcher.py` (113 lines),
  `M tests/test_demo1a_profile_boundaries.py` (2 added, 1 removed),
  `A tests/test_demo3_fixture_run_launcher.py` (641 lines), `M tests/suite_shards.json` (+1, 0 removed),
  `M ...37-RED-OBSERVATIONS.md` (+209, 0 removed)
- dbfadb7a5d Task 2: `M ...37-RED-OBSERVATIONS.md` (+31, 0 removed)

`tests/test_demo1a_profile_boundaries.py`, the exact changed lines (R37-P1):
`-    assert len(outside) == 51` / `+    assert len(outside) == 52` and
`+            "fixture_package_launcher.py",` in `new_since_phase_23`. `== 35` and
`_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` untouched.

## Package written by the launcher (clean fixture, the real `-m` command, two directories under `$SP`)

| Run | Bytes | sha256 | Exit |
|---|---|---|---|
| 1 | 33734 | 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 | 0 |
| 2 | 33734 | 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 | 0 |

Registered before dispatch: 33734 bytes, 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3. Equal; no P14 stop.

## Test runs (each run's own final summary line)

- Launcher file before any disarm: `13 passed in 308.79s (0:05:08)`; after the last edit to it:
  `13 passed in 285.23s (0:04:45)`.
- Six-file run (launcher, profile boundaries, seam isolation, layer confinement, entry, shard
  partition): `106 passed in 492.14s (0:08:12)`; the figures test passed at 52, the exemptions
  test and the no-module-consumes test passed unedited.
- `tests/test_lint_line_length_regression.py` after the module commit: `8 passed in 3.65s`.
- Task 2 step 2 pin set (ten files incl. `tests/test_aa4_run_record_sink.py`): `173 passed in 105.87s (0:01:45)`.
- The five existing `tests/test_demo3_fixture_run_*.py` files: `82 passed in 518.36s (0:08:38)`.
- Hygiene one-liner over the two src modules and the launcher test file: `[]`.
- The full `tests/test_demo0_*.py` pass (Task 2 step 1, threat T-37-55) was NOT started, by the
  orchestrator's instruction. T-37-55 is open until the orchestrator records that reading.

## RED / GREEN, by node id (all verbatim in 37-RED-OBSERVATIONS.md)

Every row is a failing run of one node id against the launcher (or the entry) with a named line
disarmed on disk, restored by hand; after each group the launcher sha256 read bcb2bed5...d53a again
and the entry's 47765375...0827d77 with `git diff --quiet` exit 0. Each node passed in the GREEN runs.

| Check | Node id | Failing run observed |
|---|---|---|
| closure reaches no seam top | `test_the_launcher_closure_reaches_no_seam_top` | yes (RED 1) |
| no network-capable reach beyond the resolver | `test_the_launcher_adds_no_network_capable_reach_beyond_the_resolver` | yes (RED 2), plus hit sets script output |
| entry closure reaches neither launcher nor resolver | `test_the_entry_closure_does_not_reach_the_launcher_or_the_resolver` | yes (RED 3, disarm applied to the entry file and restored) |
| marker, outcome token, banned name, bare assert, file read | `test_the_launcher_spells_no_marker_outcome_token_or_profile_path` | yes, five separate disarms (RED 4a-e) |
| no applicability argument (option set, AST binding) | `test_the_launcher_accepts_no_applicability_argument` | yes, both halves (RED 5a, 5b) |
| stamp | `test_the_launcher_stamps_ems_authority_and_changes_nothing_else`, `test_the_stamp_is_load_bearing` | yes (RED 6, RED 10) |
| exit codes 0 and 2 | `test_the_launcher_refuses_and_writes_nothing` | yes (RED 7a); the literal pin was added to the test after the six-file run |
| unreadable EMS authority | `test_the_ems_authority_refusal_is_load_bearing` | yes (RED 7b) |
| entry and writer refusals reach a code line | `test_the_launcher_refuses_and_writes_nothing` | yes (RED 7c) |
| argument-surface refusal | `test_the_argument_surface_refusal_is_load_bearing` | yes (RED 8) |
| output pre-check resolves nothing | `test_a_refused_output_location_resolves_nothing` | yes (RED 9) |
| module importable, tail guard | `test_the_launcher_command_is_importable_as_a_module` | no: a static fact with no predicate to disarm |

Not separately disarmed on disk: the `FIXTURE_MANIFEST_UNUSABLE` and `OUTPUT_ROOT_IS_A_LINK`
readings, which come from the entry's own checks that 37-05 disarmed; and the AST helper's planted
control, which is exercised through RED 5b. The in-test monkeypatch legs exist in addition.

## Deviations from Plan

None to a file outside the plan. Notes, all inside scope:

- A literal exit-code pin `(launcher.EXIT_OK, launcher.EXIT_REFUSED) == (0, 2)` was added to
  `test_the_launcher_refuses_and_writes_nothing` after the six-file run, because every other reading
  of the codes is symbolic. The launcher test file was then re-run alone (13 passed); the six-file run
  predates that one added line.
- Under the repository's configured test temp root, `tmp_path` lies inside the working tree (an
  ignored directory). That is how every Phase 37 test already runs; no output directory under
  `evidence/` or `generated/` was ever passed.
- The launcher test file takes about five minutes because two tests resolve real authority for all
  21 controls (about 90 s of local git object reads each); the legs use a cached copy of those
  records. This adds to the shard-1 time and is not a re-sharding decision.

## Auth gates

None. No credential, network connection, or GitHub access was used. `hayes_verify.demo1b_run` was not
invoked. The sibling EMS checkout was read only by Python through the certified resolver.

## Known Stubs

None.

## Threat Flags

None beyond the plan's register. Rows T-37-48 to T-37-54 and T-37-83 are enforced by the tests named
in the plan (each with an observed failing run above). T-37-52 is enforced by
`test_the_module_scope_figures_are_the_measured_set`, passing at 52. T-37-55 is OPEN: the full
`tests/test_demo0_*.py` pass is owed by the orchestrator and has not been run or recorded by this
plan. T-37-56 and T-37-57 are accepted dispositions.

## State at return

HEAD dbfadb7a5d6f6996f5078c442f4b6ecbf8f992dd; porcelain 266 before this SUMMARY (267 with it);
`EVIDENCE_UNCHANGED 28 a87635ac...78ba`; E0 = 1; G0 = 3; no interpreter running; `$SP` =
C:/Users/OMack/AppData/Local/Temp/hayes-verify-37-06. STATE.md, ROADMAP.md and REQUIREMENTS.md were
not touched. No forbidden or denied command was attempted.

## Self-Check: PASSED

- `src/hayes_verify/fixture_package_launcher.py` FOUND; `tests/test_demo3_fixture_run_launcher.py` FOUND
- commits f372319b5c and dbfadb7a5d FOUND in `git log`
- the two ledger commits show 0 removed lines; the boundaries diff shows exactly one removed line
