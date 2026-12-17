---
phase: 88-console-core-fixture-only-boundary
verified: 2026-12-17T01:51:37Z
status: passed
score: 4/4 roadmap success criteria verified; 58/58 plan truths verified (88-01..04: 43, 88-05: 7, 88-06: 8); every human item from the previous report has a recorded developer ruling (R88-C1..C8)
overrides_applied: 0
re_verification:
  previous_status: human_needed
  previous_verified: 2026-12-16T19:54:02Z
  previous_score: 4/4 roadmap success criteria verified (RCBND-01 subject to an unanswered disclosure); 43/43 plan truths verified, 1 with a warning (D88-01 alias hole, CR88-WR-01)
  gaps_closed:
    - "CR88-WR-01 (R88-C2, gap plan 88-05): the 8.3 short-name and ancestor-junction aliases of the repository are refused by _workspace_path_problem and _sandbox_problem"
    - "GC-01 (R88-C5, gap plan 88-06): the UNC administrative-share alias of the repository is refused by a file-identity check over the existing ancestors, both directions, fail closed"
    - "GW-01, GI-01, GI-02, GI-03 (R88-C6, gap plan 88-06)"
  human_items_resolved_by_ruling:
    - "RCBND-01 disclosure: R88-C1 'Accept both (Recommended)'"
    - "CR88-WR-01 disposition: R88-C2 'Gap plan now (Recommended)', executed as 88-05; then GC-01 R88-C5 'Gap plan 88-06 now (Recommended)', executed as 88-06"
    - "D88-09 v4.1 route: R88-C3 'Yes, adopt it (Recommended)'"
  gaps_remaining: []
  regressions: []
carried_to_phase_89:
  - "R88-C1: the adapter's {http, urllib} tops pin (RCBND-01 narrowing 2)"
  - "R88-C4: CR88-WR-02, CR88-WR-03, CR88-WR-04, CR88-IN-01, CR88-IN-02, CR88-IN-03, CR88-IN-04"
  - "R88-C7: G2W-01, G2W-02"
  - "R88-C8: G2I-01, G2I-02, G2I-03"
---

# Phase 88: Console Core & Fixture-Only Boundary Verification Report

**Phase Goal:** A pure console core, with no HTTP, can create a workspace, build a sandbox repository root, prepare a
request, record a console approval, start a fixture run and list runs, and no code path can reach the network, a
subprocess, a live acquisition or a spent authorization (Q5, OQ-1, OQ-4, OQ-9).
**Verified:** 2026-12-17T01:51:37Z (at HEAD `bb85a70dba`)
**Status:** passed
**Re-verification:** Yes, after gap plans 88-05 (CR88-WR-01, R88-C2) and 88-06 (GC-01, R88-C5; GW-01, GI-01..03,
R88-C6). The base is the previous report, `verified: 2026-12-16T19:54:02Z`, status `human_needed`.

## What changed since the previous report

The previous report verified all four SCs and 43/43 plan truths, and left three human items open: the RCBND-01
disclosure, the CR88-WR-01 disposition and the D88-09 v4.1 route. Since then:

- The developer answered all three, plus the carry of CR88-WR-02..04 and CR88-IN-01..04 (`88-CHECKPOINT-CLOSE.md`,
  R88-C1..C4).
- Gap plan 88-05 added a resolved-path overlap check (commits `caf25010c9` RED, `de3b68c1cd` green). Its code review
  (`88-REVIEW-GAPS.md`) found GC-01, a UNC administrative-share alias that still passed. The developer ruled R88-C5 and
  R88-C6 (`88-CHECKPOINT-GAPS.md`).
- Gap plan 88-06 added a file-identity check (commits `9813869e09` RED, `2eec1b26ed` green, `3fa56d3b5f` GI-02). Its
  code review (`88-REVIEW-GAPS2.md`) found 0 critical, 2 warnings and 3 info. The developer ruled R88-C7 and R88-C8
  (`88-CHECKPOINT-GAPS2.md`), both carrying to Phase 89.

No developer ruling is recorded in this report that is not quoted from a checkpoint file. Nothing written by an agent
is treated as a ruling.

## Test run (verifier's own process)

Both runs were in the background, with `COLUMNS=250` exported, output to a scratchpad file and pytest's own exit code
written to a separate file (no pipe). Interpreter `./.venv/Scripts/python.exe`. No `--basetemp`, not the full suite.

Run 1: `./.venv/Scripts/python.exe -m pytest -p tests.aa4_suite_netblock -p no:cacheprovider -q -rfEs
tests/test_demo6_console_records.py tests/test_demo6_console_workspace.py tests/test_demo6_console_core.py
tests/test_demo6_console_boundary.py tests/test_demo1a_profile_boundaries.py tests/test_suite_shard_partition.py`

Result: `137 passed in 12.20s`, exit `0`, no skips (the `-rfEs` summary lists none). By file (collected with `--co`):

| File | Previous | Now |
| --- | --- | --- |
| `test_demo6_console_records.py` | 33 | 33 |
| `test_demo6_console_workspace.py` | 16 | 34 (+11 from 88-05, +7 from 88-06) |
| `test_demo6_console_core.py` | 15 | 15 |
| `test_demo6_console_boundary.py` | 14 | 14 |
| `test_demo1a_profile_boundaries.py` | 30 | 30 |
| `test_suite_shard_partition.py` | 11 | 11 |
| Total | 119 | 137 |

The run printed 37 `RED <label> AssertionError` lines, and every one is an AssertionError (0 others). That is the
previous 32 plus `resolved_overlap_path_guard`, `resolved_overlap_sandbox_guard` (88-05) and
`identity_overlap_path_guard`, `identity_overlap_reverse_guard`, `identity_overlap_sandbox_guard` (88-06).

Run 2: `./.venv/Scripts/python.exe -m pytest -p tests.aa4_suite_netblock -p no:cacheprovider -q -rfEs
tests/test_planning_record_frontmatter.py`. Result: `15 passed in 15.20s`, exit `0`. That test judges the committed
tree at HEAD, so it has not judged this uncommitted report. See "Note for the orchestrator: R-VAL" below.

The worktree porcelain count was 266 before and after both runs and the probe, plus this one modified file once
written.

## Goal Achievement

### Observable Truths (ROADMAP success criteria: the contract)

| # | Truth | Status | Evidence |
| --- | --- | --- | --- |
| SC1 | `test_console_core_closure_reaches_no_network` and `test_console_journey_opens_no_connection_and_starts_no_process` pass, and each in-memory load-bearing leg goes red when its rule is disarmed (RCBND-01) | VERIFIED, with both narrowings accepted under R88-C1 | Both tests passed. The legs printed their RED lines: 6 for the closure (`closure_network_top`, `closure_dynamic_call`, `closure_pin_tops_added`, `closure_pin_first_party_missing`, `closure_pin_dynamic_added`, `closure_pin_unpinned`), 3 for the denylist (`deny_exact/prefix/suffix`) and 5 for the recorders (`recorder_*`). The journey runs a real SEALED fixture run with recorders on connect, create_connection, getaddrinfo, urlopen and Popen, and all stay empty. `install_network_block` is never named in either module. 88-05 and 88-06 added no import: the closure-pin test passed unchanged, and the identity check reads `Path.stat()`, not `os`. |
| SC2 | A named test proves the sandbox root is never the real repository, the real repository's v6.7 start refusal still fires, and no consumption record exists under the sandbox after a run (RCBND-02) | VERIFIED; the CR88-WR-01 warning is now closed (88-05, 88-06) | `test_console_sandbox_root_is_never_the_repository` passed (`_v67_start_refusal(REPO_ROOT) == SVC_AUTHORIZATION_EXPIRED`, the `run` spy got `repository_root == ws.sandbox`, no consumption record, no close marker, empty `.planning`). `RED sandbox_guard_on_start` printed. The D88-01 alias hole is now closed for the 8.3, junction and UNC families. See "CR88-WR-01 and GC-01: re-check" below. |
| SC3 | A named test proves the spent v4.1 and v6.7 ids and any ledgered id are refused, and the journey spy shows no `retained_set_directory` and no `consumption=` (RCBND-03) | VERIFIED; the v4.1 route is now the developer's ruling R88-C3 | `test_console_refuses_the_spent_authorization_ids`, `test_console_journey_passes_no_retained_set_and_no_consumption` and `test_every_repository_authorization_id_is_refused_by_the_console` passed. The run spy is effective because `main` calls `run(` by bare module-global name, and the test asserts `len(run_calls) == 1`. The v4.1 records hold no RSA id, so v4.1 is refused by the structural `CONSOLE_ID_PATTERN` rule (`RSA-CONSOLE-[0-9]{8}T[0-9]{6}-[0-9A-F]{8}`). R88-C3 adopted that route (quoted below). |
| SC4 | The module-count pin names every new module and passes; every new test file is in one shard, and `tests/test_suite_shard_partition.py` passes (RCBND-04) | VERIFIED | `test_the_module_scope_figures_are_the_measured_set` passed with the pin at 69 (88-05 and 88-06 add no src module). All 11 partition tests passed. `tests/suite_shards.json` at HEAD has shard-6 `collected: 1809` and `unsharded_collected: 10213`. Each moved in the commit that added its tests: 1791 to 1802 in `caf25010c9` (88-05, +11), and 1802 to 1809 in `9813869e09` (88-06, +7). |

**Score:** 4/4 success criteria verified.

### Developer rulings that resolve the previous human items (quoted verbatim)

From `88-CHECKPOINT-CLOSE.md` (answers received about 21:03Z on 2026-12-16):

- **R88-C1, RCBND-01 disclosure.** **Ruling: "Accept both (Recommended)".** The file records that RCBND-01 may be
  ticked as met with both narrowings on the record, and that the `{"http", "urllib"}` tops pin is a named Phase 89
  item.
- **R88-C2, CR88-WR-01.** **Ruling: "Gap plan now (Recommended)".** Executed as 88-05.
- **R88-C3, v4.1 route for D88-09.** **Ruling: "Yes, adopt it (Recommended)".** The file records that this replaces
  the earlier "agent pick (Q8)" status of Disclosure 1 and T-88-17.
- **R88-C4, CR88-WR-02, WR-03, WR-04 and IN-01..04.** **Ruling: "Carry to Phase 89 (Recommended)".**

From `88-CHECKPOINT-GAPS.md` (answers received about 21:49Z):

- **R88-C5, GC-01.** **Ruling: "Gap plan 88-06 now (Recommended)".** The option as presented: "Replace
  text-after-resolve with a file-identity check (st_dev/st_ino via samefile over the existing ancestors, both
  directions, fail closed), add a UNC alias test plus GW-01/GI-03. Identity comparison closes the alias class as a
  whole instead of listing forms one at a time. Phase 88 closes after it." Executed as 88-06.
- **R88-C6, GW-01, GI-01, GI-02, GI-03.** **Ruling: "Fold into GC-01's route (Recommended)".** Under R88-C5 that
  route is 88-06.

From `88-CHECKPOINT-GAPS2.md`:

- **R88-C7, G2W-01 and G2W-02.** **Ruling: "Carry to Phase 89 (Recommended)".** The option as presented: "No guard
  defect and no fail-open on a real path: disclose both in 88-VERIFICATION and name them in the Phase 89 context,
  then verify and close Phase 88. Avoids a third gap loop over test strength."
- **R88-C8, G2I-01, G2I-02 and G2I-03.** **Ruling: "Carry to Phase 89 (Recommended)".** The option as presented:
  "Named in the Phase 89 context with the R88-C4 items, and disclosed in 88-VERIFICATION."

What these rulings do **not** cover, as each checkpoint file records under "Not ruled":
- the content of 88-05 and 88-06 beyond the option wording;
- whether the 88-05 lexical and resolved checks stay alongside the identity check.

Those remain agent picks (listed below). Under the CLAUDE.md rule, an agent may not tick REQUIREMENTS, ROADMAP or
STATE, and this verifier ticks nothing.

### RCBND-01 status: met, with two narrowings accepted under R88-C1

The two narrowings disclosed in 88-04-SUMMARY.md under `## RCBND-01: met with two narrowings (disclosure, not a
ruling)` are unchanged, and both are now accepted by R88-C1:

1. The full denylist (the `aa4_` prefix and `run_service_retained`) applies only to the core's direct imports. The
   closure admits `aa4_run_record_sink` and `run_service_retained`, both brought in by the run service.
   `test_console_core_closure_reaches_no_network` asserts that both are really in the closure, so the narrowing stays
   visible.
2. The adapter's `{"http", "urllib"}` tops pin is not in Phase 88. **It is carried to Phase 89 by R88-C1. This is an
   open Phase 89 item, not something Phase 88 delivers.**

What I checked independently in the previous report, still true at HEAD (88-05 and 88-06 added no import, and the
closure pin passed):
- `aa4_run_record_sink` imports only `__future__`, `hashlib`, `json`, `pathlib`, `typing` and `jsonschema`. Its
  dynamic site is the file-open builtin.
- `demo2_evidence_acquisition`, which is in the closure, is described as "pure, capability-free".
- A grep of the closure modules finds no `os.system`, `os.popen`, `os.spawn*`, `os.exec*`, `os.startfile`, `ctypes`,
  `subprocess`, `socket`, `urllib`, `http.` or `importlib`.
- No module in the closure reads the environment. CR88-IN-01 notes that no test enforces this; it is carried under
  R88-C4.

### CR88-WR-01 and GC-01: re-check at HEAD (read-only)

The guard at HEAD (`src/hayes_verify/demo6_console.py:72-176`) works in three steps:

1. **Lexical.** `entry.paths_overlap(path, str(real_root))`, unchanged.
2. **Resolved text (88-05).** `_resolved_overlap` resolves both sides with `Path.resolve(strict=False)`.
3. **File identity (88-06).** If the resolved text does not overlap, `_identity_overlap(candidate, root)` compares
   `(st_dev, st_ino)` via `Path.stat()`:
   - forward over `(candidate, *candidate.parents)`;
   - reverse, comparing the existing candidate with `root.parents`.

`_identity` maps only `FileNotFoundError` and `NotADirectoryError` to None. Any other `OSError`, `ValueError` or
`RuntimeError` reaches `_resolved_overlap`'s `except`, which returns True, so the path is refused. Both
`_workspace_path_problem` (`:142`) and `_sandbox_problem` (`:179`, over root, sandbox and store) call
`_resolved_overlap`. The sandbox guard runs in `open_workspace` (`:213`, `:234`, `:246`) and in `start_run` (`:435`).

I ran my own probe in a separate process, with `./.venv/Scripts/python.exe -I -B` and a scratchpad script that calls
only `_workspace_path_problem` and never `open_workspace`. It returned:

| Path | `_workspace_path_problem` |
| --- | --- |
| `\\localhost\C$\temp\standars\hayes-verify` (the repository root itself) | OVERLAPS_REPOSITORY |
| `\\localhost\C$\...\hayes-verify\ws-probe-never` | OVERLAPS_REPOSITORY |
| `\\127.0.0.1\C$\...\hayes-verify\ws-probe-never` | OVERLAPS_REPOSITORY |
| `\\?\UNC\localhost\C$\...\hayes-verify\ws-probe-never` | OVERLAPS_REPOSITORY |
| `\\localhost\C$\temp\standars` (the repository's parent, reverse direction) | OVERLAPS_REPOSITORY |
| `C:\temp\standars\HAYES-~1\ws-probe-never` (8.3) | OVERLAPS_REPOSITORY |
| `C:\temp\standars\hayes-verify\ws-probe-never` | OVERLAPS_REPOSITORY |
| `%TEMP%\ws-probe-never` | None (admitted) |
| `C:\temp\a?b` (invalid name) | OVERLAPS_REPOSITORY (this is G2I-02) |

After the probe, `os.listdir(REPO_ROOT)` was unchanged, `ws-probe-never` did not exist, and the porcelain count was
266.

**Judgement.** The D88-01 guarantee ("the workspace always sits outside the repo") now holds for the 8.3, junction
and UNC administrative-share families, in both directions. I found no fail-open path. The previous report's SC2
reasoning still stands: the sandbox is always a fresh `<workspace>/sandbox`, and the run service's own
`_v67_start_refusal` backstop still fires on an alias.

Still accepted and untested, as the plans' threat registers record:
- `subst` (T-88-78) and a mapped drive (T-88-99). No test creates either, because they change the logon-wide drive
  map. They reach the same file, so the identity check is expected to refuse them, but this is not measured.
- an inaccessible ancestor (T-88-80, T-88-109);
- TOCTOU (T-88-89, T-88-108);
- skips on a host without 8.3 names or without the admin share (T-88-98). These skips now say "lost coverage", and
  none occurred on this host.

These are planner `accept` dispositions, not developer rulings.

### Plan must-have truths (88-01..88-06 frontmatter)

| Plan | Truths | Status | Notes |
| --- | --- | --- | --- |
| 88-01 | 10 (D88-07/08/09/10/11/12/13, RCBND-04, RED) | VERIFIED | 33 tests passed. RED lines: `approval_closed_keys`, `spent_is_v67_id`, `spent_is_v66_draft_id`, `spent_is_not_console_minted`, `spent_is_ledgered`. The RED-discipline counts are historical Task-1 figures and were not re-run. |
| 88-02 | 9 (D88-01/02/03/05/07/14, RCBND-02 groundwork, RCBND-04, RED) | VERIFIED; the D88-01 CR88-WR-01 warning is closed by 88-05 and 88-06 | `RED workspace_path_guard` and `sandbox_guard_on_open` printed. The real checkout's commit reads. All T-88-19 long-form cases are still green. |
| 88-03 | 15 (D88-03/04/06/07/08/09/10/11/12/13/15, RCBND-02, RCBND-04, RED, closure) | VERIFIED | 15 tests passed. `start_run` builds exactly 14 argv tokens with no `--retained-set`. The lock is non-blocking and released in `finally`. |
| 88-04 | 10 (RCBND-01 static/pin/runtime/legs/disclosure, RCBND-03 x3, RCBND-04, all green) | VERIFIED; the RCBND-01 disclosure is accepted by R88-C1 | 14 tests passed. |
| 88-05 | 7 | VERIFIED | (1) 8.3 and junction aliases are refused by `_workspace_path_problem`, and nothing is created (`test_an_alias_of_the_repository_is_refused[short_name_*, junction_at_ancestor]` assert `os.listdir(REPO_ROOT)` is unchanged). (2) `_sandbox_problem` refuses each of root, sandbox and store (6 non-UNC ids of `test_the_sandbox_guard_sees_an_alias_of_the_repository`). (3) The lexical check stays first (`:164`, `:189-191`). (4) Fail closed: `test_an_unresolvable_workspace_path_fails_closed`. (5) The short-name skip states a reason, and the alias is asserted lexically outside before the refusal is asserted. (6) RED discipline: the evidence file `C:/temp/v80-p88/88-05-red.txt` reads `11 failed, 16 passed`, exit 1, 0 non-assertion errors. (7) Shard 1791 to 1802 and 10195 to 10206 in `caf25010c9`; the pin stays 69. |
| 88-06 | 8 | VERIFIED | (1) The UNC alias is refused by file identity: `unc_admin_share_of_repository`, `unc_root/sandbox/store`, my probe, and the key link `_identity_overlap(candidate, root)` at `:139`. (2) Reverse direction: `unc_repository_parent`, and my probe on `\\localhost\C$\temp\standars`. (3) Load-bearing: three RED lines printed. (4) An identity read that raises fails closed: `test_an_unidentifiable_workspace_path_fails_closed` passes, with G2W-01 as a test-strength caveat (below). (5) The lexical and resolved-text checks stay. This is an agent pick; R88-C5 lists it as Not ruled. (6) GW-01: `os.path.samefile(alias, REPO_ROOT)` is asserted in `_alias_of_repository` (`:272`). GI-01: both skips begin "lost coverage (T-88-..)", and none skipped. GI-02: `raising=False` count is 0 across the four demo6 test files. (7) UNC cases never reach `open_workspace` (`:309` `if case not in UNC_ALIAS_IDS`). (8) RED: `C:/temp/v80-p88/88-06-red.txt` reads `7 failed, 27 passed`, exit 1, 7 AssertionError lines, 0 others. Shard 1802 to 1809 and 10206 to 10213 in `9813869e09`; the pin stays 69. |

**Plan truths:** 58/58 verified.

### Required Artifacts

| Artifact | Expected | Status | Details |
| --- | --- | --- | --- |
| `src/hayes_verify/demo6_console.py` | impure core: workspace, sandbox, commit, review, approval, start, listing; plus `_resolved`, `_resolved_overlap` (88-05) and `_identity`, `_identity_overlap` (88-06) | VERIFIED | 527 lines (445 before). It contains `def _resolved_overlap` and `def _identity_overlap`. It is tracked, imported by all four demo6 test files, and its closure pin is unchanged. |
| `src/hayes_verify/demo6_console_records.py` | pure records, codes, spent-id predicate, C7 | VERIFIED | It imports no jsonschema. |
| `schemas/console_approval.schema.json` | closed approval schema | VERIFIED | The extra-key negative control passes. |
| `tests/test_demo6_console_{records,workspace,core,boundary}.py` | 33 + 34 + 15 + 14 tests | VERIFIED | The workspace file contains `GetShortPathNameW` (88-05) and `test_the_identity_overlap_check_is_load_bearing` (88-06). All are in shard-6. |
| `tests/test_demo1a_profile_boundaries.py` | pin 67 to 69 | VERIFIED | Unchanged by 88-05 and 88-06. |
| `tests/suite_shards.json` | four files in one shard; collected figures follow the new tests | VERIFIED | shard-6 is 1809 and unsharded is 10213. `seconds` is stale (CR88-IN-04, carried under R88-C4). |

### Key Link Verification

| From | To | Via | Status | Details |
| --- | --- | --- | --- | --- |
| `start_run` | `run_service_entry.main` | `entry.main(argv)` under `redirect_stdout` | WIRED | A real SEALED run happens in 5 or more tests. |
| `main` | `run` | bare-name global call | WIRED | `len(run_calls) == 1` |
| `start_run` | spent-id predicate | `_spent_id_problem`, then `store.read_consumed_ids` | WIRED | `RED spent_id_guard` |
| `start_run` | sandbox guard | `_sandbox_problem` before `main` (`:435`) | WIRED | `RED sandbox_guard_on_start` |
| `list_runs` | `store.read_run` | per run directory | WIRED | 3 calls counted |
| `_workspace_path_problem` | `_resolved_overlap` | after the lexical check, before parent-missing (`:166`) | WIRED (88-05) | `RED resolved_overlap_path_guard` |
| `_sandbox_problem` | `_resolved_overlap` | over `workspace.root, workspace.sandbox, workspace.store` (`:192`) | WIRED (88-05) | `RED resolved_overlap_sandbox_guard` |
| `_resolved_overlap` | `_identity_overlap` | `_identity_overlap(candidate, root)` inside the fail-closed `try` (`:139`) | WIRED (88-06) | Three `RED identity_overlap_*` lines |
| `test_the_identity_overlap_check_is_load_bearing` | `_identity_overlap` | in-memory `setattr(console, "_identity_overlap", ...)` | WIRED (88-06) | Never on disk |

### Data-Flow Trace (Level 4)

The core renders no UI. `start_run` returns `main`'s parsed envelope. `list_runs` returns manifests read from the
store, with an `event_count`. The journey test checks that the listed `run_id` equals the started run's `run_id`.
Status: FLOWING, unchanged from the previous report.

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
| --- | --- | --- | --- |
| Phase test set green | run 1 above | 137 passed, exit 0, 37 RED all AssertionError | PASS |
| Planning-record frontmatter | run 2 above | 15 passed, exit 0 (HEAD tree) | PASS |
| Guard vs. 8.3, UNC (3 spellings), UNC root, UNC parent | scratchpad `rv88_probe.py`, pure guard only | all OVERLAPS_REPOSITORY | PASS |
| Ordinary outside path admitted | same probe, `%TEMP%\ws-probe-never` | None | PASS |
| v6.7 backstop on alias | from the previous report: `_v67_start_refusal(Path(short))` | `SVC_AUTHORIZATION_EXPIRED` | PASS (not re-run) |

### Probe Execution

No probe scripts are declared by the phase. Step 7c: SKIPPED.

### Requirements Coverage

REQUIREMENTS.md maps exactly RCBND-01..04 to Phase 88 (lines 118-121), so there are no orphaned requirements. Every id
in the plans' `requirements:` frontmatter is among them:
- 88-01: RCBND-03, RCBND-04;
- 88-02: RCBND-02, RCBND-04;
- 88-03: RCBND-02, RCBND-03, RCBND-04;
- 88-04: RCBND-01, RCBND-03, RCBND-04;
- 88-05 and 88-06: RCBND-02, RCBND-04.

All four boxes are unticked at HEAD, and the verifier ticks nothing.

| Requirement | Source Plan | Description | Status | Evidence |
| --- | --- | --- | --- | --- |
| RCBND-01 | 88-04 | No console code path reaches the network, a subprocess or a live acquisition | SATISFIED, with two narrowings accepted under R88-C1 (the http/urllib pin goes to Phase 89) | SC1 row |
| RCBND-02 | 88-02, 88-03, 88-05, 88-06 | Runs only in a console-built sandbox, never in the real repo; the v6.7 refusal still fires | SATISFIED (CR88-WR-01 closed by 88-05; GC-01 closed by 88-06) | SC2 row and the re-check above |
| RCBND-03 | 88-01, 88-03, 88-04 | No retained set, no consumption=, no publish, no spent or ledgered ids | SATISFIED (v4.1 route adopted by R88-C3) | SC3 row |
| RCBND-04 | 88-01..88-06 | Module pin and shard placement | SATISFIED | SC4 row |

### Anti-Patterns Found

No `TBD`, `FIXME`, `XXX`, `TODO` or `HACK` markers are in the phase-modified files. Every review finding is listed
below with its disposition. None is a blocker against an SC.

| ID | File / line | Finding | Severity | Disposition |
| --- | --- | --- | --- | --- |
| CR88-WR-01 | demo6_console.py (lexical guard) | 8.3, junction and `subst` aliases passed the lexical in-repository guard | Warning | **Closed** by 88-05 (R88-C2). `subst` stays accepted untested (T-88-78). |
| GC-01 | demo6_console.py `_resolved_overlap` (88-05) | the UNC admin-share alias passed the resolved-text check | Critical (88-05 review) | **Closed** by 88-06 (R88-C5). My probe confirms it. |
| GW-01 | test_demo6_console_workspace.py | only one alias family drove the load-bearing proof; aliases not proved true aliases | Warning | **Closed** by 88-06 (R88-C6). `samefile` is asserted in `_alias_of_repository`. |
| GI-01 | test_demo6_console_workspace.py | the short-name skip was silent | Info | **Closed** by 88-06 (R88-C6). The skip says "lost coverage (T-88-76)". |
| GI-02 | test_demo6_console_workspace.py | `raising=False` stayed on the disarms | Info | **Closed** by 88-06 (R88-C6). The count is 0. |
| GI-03 | test_demo6_console_workspace.py | reverse direction untested | Info | **Closed** by 88-06 (R88-C6). `unc_repository_parent` covers it. |
| CR88-WR-02 | demo6_console.py `start_run` capture | after `main` has run, a malformed capture returns `CONSOLE_ENVELOPE_MALFORMED` with `value=None`, so the exit code and run id are lost. The T-88-45 accept wording ("refuses the start") is inaccurate. | Warning | **Open, carried to Phase 89** by R88-C4. |
| CR88-WR-03 | demo6_console.py write-once records | touch-then-write leaves an empty file that locks the review or workspace after a failed write | Warning | **Open, carried to Phase 89** by R88-C4. |
| CR88-WR-04 | demo6_console.py `create_review`, `approve_review` | marker and layout are checked only in `open_workspace`, so a hand-built `Workspace` can write into a foreign store. SC3 still holds. | Warning | **Open, carried to Phase 89** by R88-C4. |
| CR88-IN-01 | test_demo6_console_boundary.py | no recorder on environment reads, `os.system` or `os.spawn*`. Clean by grep today. | Info | **Open, carried to Phase 89** by R88-C4. |
| CR88-IN-02 | demo6_console.py `read_commit` | fails on any non-ASCII packed ref, and on linked worktrees | Info | **Open, carried to Phase 89** by R88-C4. |
| CR88-IN-03 | demo6_console.py `open_workspace` | a half-built workspace is permanently FOREIGN, and no code says so | Info | **Open, carried to Phase 89** by R88-C4. |
| CR88-IN-04 | tests/suite_shards.json | shard-6 `seconds` predates the added tests. 88-05 and 88-06 added 18 more and did not re-measure. | Info | **Open, carried to Phase 89** by R88-C4. |
| G2W-01 | demo6_console.py:93-96; test_demo6_console_workspace.py:456-471 | `test_an_unidentifiable_workspace_path_fails_closed` replaces `_identity` outright, so `_identity`'s own narrow `except` is never exercised. T-88-95 over-states its mitigation. | Warning (test strength) | **Open, carried to Phase 89** by R88-C7. I confirmed by reading the test that it replaces `console._identity` with `_raise_os_error`. The claim that the mutant `except OSError: return None` survives (49 passed) rests on the reviewer's run only. Neither the orchestrator nor I reproduced it independently. |
| G2W-02 | demo6_console.py:112 forward loop; tests | no test passes the alias root itself, so dropping the "candidate itself" leg survives | Warning (test strength) | **Open, carried to Phase 89** by R88-C7. The orchestrator reproduced this with a pure-guard probe (`C:/temp/v80-p88/review88g2/orch_repro.py`): armed, `OVERLAPS_REPOSITORY`; mutant, `None`. I confirmed that the armed guard refuses `\\localhost\C$\...\hayes-verify` itself, and that no `ALIAS_REFUSAL_IDS` entry uses the bare alias. `open_workspace` would still refuse it as FOREIGN, which the reviewer reasoned and did not test against the repository. |
| G2I-01 | demo6_console.py:109-111 | the "unidentifiable root counts as overlapping" agent pick is untested | Info | **Open, carried to Phase 89** by R88-C8. |
| G2I-02 | demo6_console.py:94, 138-139 | an invalid or over-long name is refused with the wrong reason, `CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY` | Info | **Open, carried to Phase 89** by R88-C8. My probe reproduced it on `C:\temp\a?b`. It fails safe. |
| G2I-03 | demo6_console.py:97, 112-118 | a cloned volume with the same serial could be falsely refused | Info | **Open, carried to Phase 89** by R88-C8. Reasoned, not measured. It fails safe. |

### Ledger: each disclosure in the previous report and where it stands now

| # | Previous-report disclosure, warning or carried item | Now |
| --- | --- | --- |
| L1 | RCBND-01 narrowing 1: the full denylist applies only to the core's direct imports; the closure admits `aa4_run_record_sink` and `run_service_retained` | Resolved by ruling R88-C1 ("Accept both (Recommended)"). Still asserted visibly by `test_console_core_closure_reaches_no_network`. |
| L2 | RCBND-01 narrowing 2: the adapter's `{"http", "urllib"}` tops pin is not in Phase 88 | Accepted by R88-C1, which names the pin as a Phase 89 item. **Still open in Phase 89.** |
| L3 | "RCBND-01 must not be ticked until it is answered" | Answered by R88-C1. The ruling says RCBND-01 may be ticked as met with both narrowings recorded. The verifier ticks nothing. |
| L4 | CR88-WR-01 does not defeat SC2 or RCBND-02 (the sandbox is a fresh `<workspace>/sandbox`; `_v67_start_refusal` fires on an alias) | That judgement still holds, and RCBND-02 is now satisfied without the warning. |
| L5 | D88-01 design guarantee ("any path inside the real repository" refused; the workspace "always sits outside the repo") was defeated under aliases | Restored for the 8.3, junction and UNC families (88-05, 88-06). |
| L6 | D88-01 8.3 short-name case (`C:\temp\standars\HAYES-~1`), not disclosed before | Closed by 88-05 (R88-C2). `short_name_*` ids pass, and my probe confirms it. |
| L7 | D88-01 ancestor-junction case, a disclosed Q8 pick in the docstring | Closed by 88-05 (R88-C2): `junction_at_ancestor` and `junction_*`. The docstring pick (links checked only on the path and its created children) stays an agent pick. |
| L8 | D88-01 `subst` case, not disclosed before | Accepted untested in the 88-05 register (T-88-78) and again in the 88-06 register (T-88-99, with mapped drives). It is expected, but not measured, that the identity check refuses it. A planner `accept`, not a ruling. |
| L9 | D88-01 UNC administrative-share case (found later as GC-01 in the 88-05 review) | Closed by 88-06 (R88-C5). |
| L10 | T-1-11: an in-repo workspace would break the porcelain baseline and feed the credential sweep | Prevented for the families in L6, L7 and L9. The porcelain count stayed at 266 throughout this verification. |
| L11 | CR88-WR-02 (and the inaccurate T-88-45 accept wording), CR88-WR-03, CR88-WR-04 | Carried to Phase 89 by R88-C4. **Open.** |
| L12 | CR88-IN-01, CR88-IN-04 (named in the previous report); CR88-IN-02, CR88-IN-03 (in 88-REVIEW.md) | Carried to Phase 89 by R88-C4. **Open.** |
| L13 | Disclosure 1 (the D88-09 v4.1 structural route, an agent pick under Q8) | Adopted as the developer's ruling, R88-C3. |
| L14 | The 88-01 RED-discipline counts are historical Task-1 figures and were not re-run | Unchanged. The 88-05 and 88-06 RED figures were read from the executor evidence files, not from the SUMMARYs. |

### Disclosures and agent picks carried (not rulings)

From the previous report:
- **RCBND-01 narrowings 1 and 2.** Resolved by R88-C1. The http/urllib pin is an open Phase 89 item.
- **Disclosure 1 / T-88-17: the D88-09 v4.1 structural route.** It was an agent pick under Q8. It is now the
  developer's ruling, R88-C3.
- **Ancestor-junction case.** It was a disclosed Q8 pick in the docstring ("links are checked on the workspace path
  and its created children only"). It is still a pick. The resolved and identity checks are what see an ancestor
  junction, and `junction_at_ancestor` passes.
- **T-1-11 / credential-sweep exposure from an in-repo workspace.** This was the harm behind CR88-WR-01. It is closed
  for the 8.3, junction and UNC families. `subst` and mapped drives remain accepted untested (T-88-78, T-88-99).

Agent picks from 88-05 (88-05-SUMMARY.md; R88-C2 does not rule them):
- `Path.resolve(strict=False)` as the resolver;
- `_resolved_overlap` fails closed on `OSError`, `ValueError` or `RuntimeError`;
- the resolved check is placed after the lexical check and before parent-missing;
- `workspace.root` is added to the sandbox loop under the unchanged `_OVERLAP_DETAIL`;
- the 11 test names;
- `subst` is untested (T-88-78).

Agent picks from 88-06 (88-06-SUMMARY.md; R88-C5 and R88-C6 do not rule them):
- **the 88-05 lexical and resolved-text checks are kept alongside the identity check** (R88-C5 lists this as Not
  ruled);
- identity is read by `Path.stat()`, not `os.stat` or `os.path.samefile`;
- a missing part is skipped, any other error fails closed, and an unidentifiable real root counts as overlapping
  (see G2I-01);
- identity is compared on resolved paths;
- only the `\\localhost\<drive>$` form is tested. `\\127.0.0.1` and `\\?\UNC` are untested by the suite (T-88-99),
  though my probe and the reviewer's both refuse them;
- UNC cases are never passed to `open_workspace`;
- the `samefile` proof sits once in `_alias_of_repository`;
- the "lost coverage" skip wording;
- `raising=False` is dropped, not commented;
- one reverse-direction case;
- no new refusal code (see G2I-02).

88-06-SUMMARY.md also makes two disclosures of its own:
- **Deviation 3.** `test_an_unidentifiable_workspace_path_fails_closed` calls `open_workspace` on a system-temp path
  (not an alias) while `_identity` is replaced by a raiser, as the plan prescribed. The test asserts that the path
  is not created.
- **Deviation 4.** The R88-C5 option says "Replace text-after-resolve ... via samefile", while the plan keeps the
  resolved-text check and reads identity through `Path.stat()`. The SUMMARY records both as agent picks.

### Human Verification Required

None open. Every human item from the previous report now has a recorded developer ruling:
1. The RCBND-01 disclosure: R88-C1.
2. The CR88-WR-01 disposition: R88-C2 (88-05), followed by R88-C5 and R88-C6 (88-06).
3. The D88-09 v4.1 route: R88-C3.

The review findings raised since then are disposed:
- CR88-WR-02..04 and CR88-IN-01..04: R88-C4;
- G2W-01 and G2W-02: R88-C7;
- G2I-01..03: R88-C8.

The items carried to Phase 89 are open work for Phase 89. They are not unruled items for Phase 88.

### Note for the orchestrator: R-VAL

`tests/test_planning_record_frontmatter.py` rule R-VAL (`test_closed_new_phases_have_a_compliant_validation`) requires
any phase whose VERIFICATION is `status: passed` to have a VALIDATION with a non-draft status,
`nyquist_compliant: true` and `wave_0_complete: true`. `88-VALIDATION.md` currently has `status: draft`,
`nyquist_compliant: false` and `wave_0_complete: false`. If this report is committed with `status: passed` before
88-VALIDATION.md is brought into compliance, that test goes red at HEAD. I did not touch 88-VALIDATION.md, as
instructed.

Also, R-INST (c) requires this report's `verified:` instant to be no earlier than every commit it cites. The latest
cited commit is `bb85a70dba` (committed 2026-12-17T01:46:51Z), which is earlier than the `verified:` instant.

### Gaps Summary

No gap remains. The pure console core:
- creates a workspace;
- builds a sandbox;
- prepares the request and authorization;
- records a write-once approval;
- starts a real fixture run through `main`;
- lists runs.

The static closure and the runtime journey both show no network or subprocess reach. Spent and ledgered ids are
refused before `main`, and no retained set, consumption keyword or consumption publish reaches the run. The workspace
guard now refuses the 8.3, junction and UNC administrative-share aliases of the repository by file identity, in both
directions, and fails closed.

Carried to Phase 89 by ruling, and open there:
- the `{"http", "urllib"}` tops pin (R88-C1);
- CR88-WR-02..04 and CR88-IN-01..04 (R88-C4);
- G2W-01 and G2W-02 (R88-C7);
- G2I-01..03 (R88-C8).

---

_Verified: 2026-12-17T01:51:37Z_
_Verifier: Claude (gsd-verifier)_
