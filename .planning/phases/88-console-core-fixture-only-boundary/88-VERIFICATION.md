---
phase: 88-console-core-fixture-only-boundary
verified: 2026-12-16T19:54:02Z
status: human_needed
score: 4/4 roadmap success criteria verified (RCBND-01 subject to an unanswered disclosure); 43/43 plan truths verified, 1 with a warning (D88-01 alias hole, CR88-WR-01)
overrides_applied: 0
human_verification:
  - test: "Answer the RCBND-01 disclosure in 88-04-SUMMARY.md under '## RCBND-01: met with two narrowings (disclosure, not a ruling)'"
    expected: "The developer either accepts the two narrowings (closure denylist relaxed for aa4_run_record_sink and run_service_retained, which the run service brings in; adapter {http, urllib} tops pin carried to Phase 89) or asks for a gap plan. Until then RCBND-01 must not be ticked."
    why_human: "A ruling on a requirement narrowing. No agent may rule or record a ruling (CLAUDE.md, Human checkpoints)."
  - test: "Decide on CR88-WR-01: the workspace guard is lexical, so an 8.3 short name of the repository (C:\\temp\\standars\\HAYES-~1) passes it"
    expected: "Either a gap plan adds a resolved-path overlap check to _workspace_path_problem and _sandbox_problem, with a short-name case in test_workspace_path_refusals, before Phase 89 exposes the workspace path to the adapter, or the hole is carried to Phase 89 by name."
    why_human: "It does not defeat SC2 or RCBND-02 (see the report), but it defeats the D88-01 design guarantee 'the workspace always sits outside the repo', which protects the worktree (T-1-11) and the credential sweep. Whether that blocks Phase 89 is a scheduling decision."
  - test: "Note the D88-09 route for the v4.1 id (Disclosure 1, an agent pick under Q8)"
    expected: "The developer accepts that the v4.1 authorization, which carries no RSA id, is refused by the structural 'not console-minted' rule and not by a literal, or asks for a different route."
    why_human: "SC3 names a 'spent v4.1 id' that does not exist as a value. The route is an agent pick, not a ruling."
---

# Phase 88: Console Core & Fixture-Only Boundary Verification Report

**Phase Goal:** A pure console core, with no HTTP, can create a workspace, build a sandbox repository root, prepare a
request, record a console approval, start a fixture run and list runs, and no code path can reach the network, a
subprocess, a live acquisition or a spent authorization (Q5, OQ-1, OQ-4, OQ-9).
**Verified:** 2026-12-16T19:54:02Z
**Status:** human_needed
**Re-verification:** No. This is the initial verification; no earlier 88-VERIFICATION.md existed.

## Test run (verifier's own process)

Command, run in the background with the process count checked at 0 first. The output went to a file and pytest's own
exit code was captured (no pipe):

`./.venv/Scripts/python.exe -m pytest -p tests.aa4_suite_netblock -p no:cacheprovider -q -rA tests/test_demo6_console_records.py tests/test_demo6_console_workspace.py tests/test_demo6_console_core.py tests/test_demo6_console_boundary.py tests/test_demo1a_profile_boundaries.py tests/test_suite_shard_partition.py`

Result: `119 passed in 12.72s`, `PYTEST_EXIT=0`. By file:

| File | Passed |
| --- | --- |
| `test_demo6_console_records.py` | 33 |
| `test_demo6_console_workspace.py` | 16 |
| `test_demo6_console_core.py` | 15 |
| `test_demo6_console_boundary.py` | 14 |
| `test_demo1a_profile_boundaries.py` | 30 |
| `test_suite_shard_partition.py` | 11 |

The four demo6 files hold 78 tests, which matches the plan. The run printed 32 `RED <label> AssertionError` lines, and
every RED line is an AssertionError. The worktree porcelain count was 266 before and after the run.

## Goal Achievement

### Observable Truths (ROADMAP success criteria: the contract)

| # | Truth | Status | Evidence |
| --- | --- | --- | --- |
| SC1 | `test_console_core_closure_reaches_no_network` and `test_console_journey_opens_no_connection_and_starts_no_process` pass, and each in-memory load-bearing leg goes red when its rule is disarmed (RCBND-01) | VERIFIED, subject to an unanswered disclosure | Both tests passed. The legs printed RED lines: 6 for the closure (`closure_network_top`, `closure_dynamic_call`, `closure_pin_tops_added`, `closure_pin_first_party_missing`, `closure_pin_dynamic_added`, `closure_pin_unpinned`), 3 for the denylist (`deny_exact/prefix/suffix`) and 5 for the recorders (`recorder_*`). The journey runs a real SEALED fixture run with recorders on connect, create_connection, getaddrinfo, urlopen and Popen; all stay empty. `install_network_block` is never named in either module. The narrowings are listed under "RCBND-01 status" below. |
| SC2 | A named test proves the sandbox root is never the real repository, the real repository's v6.7 start refusal still fires, and no consumption record exists under the sandbox after a run (RCBND-02) | VERIFIED (with warning CR88-WR-01) | `test_console_sandbox_root_is_never_the_repository` passed. It asserts `_v67_start_refusal(REPO_ROOT) == SVC_AUTHORIZATION_EXPIRED`, that the `run` spy received `repository_root == ws.sandbox`, and that the sandbox has no consumption record, no close marker and an empty `.planning`. `test_console_sandbox_guard_is_load_bearing` printed `RED sandbox_guard_on_start`. For the alias analysis, see "CR88-WR-01 judged against SC2" below. |
| SC3 | A named test proves the spent v4.1 and v6.7 ids and any ledgered id are refused, and the journey spy shows no `retained_set_directory` and no `consumption=` (RCBND-03) | VERIFIED (the v4.1 route is a disclosed agent pick) | `test_console_refuses_the_spent_authorization_ids` passed. It refuses the v6.7 id, the v6.6 draft id, a non-console id and a ledgered id before `main` runs (`stub.calls == []`). `test_console_journey_passes_no_retained_set_and_no_consumption` passed. Its spy on `entry.run` is effective, because `main` calls `run(` by bare module-global name (run_service_entry.py ~2286), and the test asserts `len(run_calls) == 1`. `publish_v67_consumption_record` is called as `store.publish_...`, so the recorder is effective. `test_every_repository_authorization_id_is_refused_by_the_console` passed. Checked by me: `.planning/v4.1-DEMO1B-CONSUMPTION.json` and the other v4.1 records contain no RSA id (their ids are `AUTHZ`, `SCOPE` and `TARGET-riskmvp-live`), so v4.1 can only be refused structurally, by `CONSOLE_ID_PATTERN` = `RSA-CONSOLE-[0-9]{8}T[0-9]{6}-[0-9A-F]{8}`. |
| SC4 | The module-count pin names every new module and passes; every new test file is in one shard, and `tests/test_suite_shard_partition.py` passes (RCBND-04) | VERIFIED | `test_the_module_scope_figures_are_the_measured_set` passed, with `len(outside) == 69` and both `demo6_console_records.py` and `demo6_console.py` in `new_since_phase_23`. `test_the_demo6_module_set_is_the_expected_one` passed. `suite_shards.json:347-350` lists the four demo6 test files. All 11 partition tests passed, including `test_every_test_file_is_assigned_to_exactly_one_shard`. All new files are tracked (`git ls-files`). |

**Score:** 4/4 success criteria verified. RCBND-01 is met, subject to an unanswered disclosure.

### RCBND-01 status: met, subject to an unanswered disclosure

RCBND-01 is met with two narrowings, which 88-04-SUMMARY.md discloses under `## RCBND-01: met with two narrowings
(disclosure, not a ruling)`:

1. The full denylist (the `aa4_` prefix and `run_service_retained`) applies only to the core's direct imports. The
   closure admits `aa4_run_record_sink` and `run_service_retained`, both brought in by the run service.
   `test_console_core_closure_reaches_no_network` asserts that both are really in the closure, so the narrowing is
   visible.
2. The adapter's `{"http", "urllib"}` tops pin is not in Phase 88. It is carried to Phase 89.

The developer has not answered this disclosure. It is not accepted, approved or ruled, and RCBND-01 must not be
ticked until it is answered.

What I checked independently:
- `aa4_run_record_sink` imports only `__future__`, `hashlib`, `json`, `pathlib`, `typing` and `jsonschema`. Its
  dynamic site is the file-open builtin.
- `demo2_evidence_acquisition`, which is in the closure, is described as "pure, capability-free".
- A grep of all 19 closure modules finds no `os.system`, `os.popen`, `os.spawn*`, `os.exec*`, `os.startfile`,
  `ctypes`, `subprocess`, `socket`, `urllib`, `http.` or `importlib`.
- No module in the closure reads the environment.

### CR88-WR-01 judged against SC2 / RCBND-02 (reproduced, read-only)

I reproduced it with `./.venv/Scripts/python.exe -I -B` and a scratchpad script. Nothing was written in the
repository; the porcelain count was 266 before and after.

- `GetShortPathNameW(C:\temp\standars\hayes-verify)` returns `C:\temp\standars\HAYES-~1`.
- `_workspace_path_problem("C:\temp\standars\hayes-verify\ws-probe-never-created")` returns
  `CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY`.
- `_workspace_path_problem("C:\temp\standars\HAYES-~1\ws-probe-never-created")` returns `None`, so the path is
  admitted.
- `_sandbox_problem` on a hand-built Workspace under the alias does not return the overlap detail, so the start-time
  guard is lexical too.
- `entry.paths_overlap(short, real)` returns False, while `Path(short).resolve() == REAL_ROOT` is True.
- `entry._v67_start_refusal(Path("C:\temp\standars\HAYES-~1"))` returns `SVC_AUTHORIZATION_EXPIRED`, so the run
  service's own backstop sees through the alias.

**Judgement: CR88-WR-01 does not defeat SC2 or the RCBND-02 claim.** The reasons:

- Through `open_workspace`, the sandbox is always `<workspace>/sandbox`, created fresh with `mkdir()`, and a linked
  sandbox is refused on reopen. So the sandbox root is always a console-built directory, never the real repository
  root.
- Even a hand-built `Workspace` whose sandbox is an alias of the real root (the CR88-WR-04 route) reaches `main`. But
  `run` then refuses it through `_v67_start_refusal`, and I reproduced that this check fires on the alias.
- The v6.7 refusal fires, and the sandbox gets no consumption record.

**What it does defeat is the D88-01 design guarantee** in 88-CONTEXT.md: "any path inside the real repository" is
refused, and the workspace "always sits outside the repo". Under an 8.3 name, a junction on an ancestor or a `subst`
drive, a workspace can be created inside the protected worktree, with its nested `sandbox\.git`, six file copies and
a run store, and fixture runs can be sealed there. That breaks the T-1-11 porcelain baseline and feeds the credential
sweep.

The 88-02 plan truth lists literal path forms, and all of them hold. The ancestor-junction case is a disclosed Q8 pick
in the docstring. The 8.3 and `subst` cases are not disclosed anywhere. This is classified as a WARNING with a
developer decision requested; it is not a blocker against the SCs.

### Plan must-have truths (88-01..88-04 frontmatter)

| Plan | Truths | Status | Notes |
| --- | --- | --- | --- |
| 88-01 | 10 (D88-07/08/09/10/11/12/13, RCBND-04, RED) | VERIFIED | 33 tests passed. RED lines: `approval_closed_keys`, `spent_is_v67_id`, `spent_is_v66_draft_id`, `spent_is_not_console_minted`, `spent_is_ledgered`. The RED-discipline counts are historical Task-1 figures; I did not re-run them. |
| 88-02 | 9 (D88-01/02/03/05/07/14, RCBND-02 groundwork, RCBND-04, RED) | VERIFIED; D88-01 carries the CR88-WR-01 warning | 16 tests passed. `RED workspace_path_guard` and `sandbox_guard_on_open` printed. The real checkout's commit reads. |
| 88-03 | 15 (D88-03/04/06/07/08/09/10/11/12/13/15, RCBND-02, RCBND-04, RED, closure) | VERIFIED | 15 tests passed. `start_run` builds exactly 14 argv tokens with no `--retained-set` (demo6_console.py:357-372). The lock is non-blocking and released in `finally`. |
| 88-04 | 10 (RCBND-01 static/pin/runtime/legs/disclosure, RCBND-03 x3, RCBND-04, all green) | VERIFIED (RCBND-01: met, subject to an unanswered disclosure) | 14 tests passed. The disclosure section exists in 88-04-SUMMARY.md and records no ruling. |

### Required Artifacts

| Artifact | Expected | Status | Details |
| --- | --- | --- | --- |
| `src/hayes_verify/demo6_console.py` | impure core: workspace, sandbox, commit, review, approval, start, listing | VERIFIED | 445 lines. Tracked, imported by all four test files, and its closure is pinned. |
| `src/hayes_verify/demo6_console_records.py` | pure records, codes, spent-id predicate, C7 | VERIFIED | 326 lines. Imports no jsonschema. |
| `schemas/console_approval.schema.json` | closed approval schema | VERIFIED | The extra-key negative control passes. |
| `tests/test_demo6_console_{records,workspace,core,boundary}.py` | 33 + 16 + 15 + 14 tests | VERIFIED | All are in shard-6. |
| `tests/test_demo1a_profile_boundaries.py` | pin 67 -> 69 | VERIFIED | |
| `tests/suite_shards.json` | four files in one shard | VERIFIED | `seconds` is stale (CR88-IN-04). |

### Key Link Verification

| From | To | Via | Status | Details |
| --- | --- | --- | --- | --- |
| `start_run` | `run_service_entry.main` | `entry.main(argv)` under `redirect_stdout` | WIRED | A real SEALED run happens in 5 or more tests. |
| `main` | `run` | bare-name global call | WIRED | The spy is hit exactly once (`len(run_calls) == 1`). |
| `start_run` | spent-id predicate | `_spent_id_problem`, then `store.read_consumed_ids` on the workspace ledger | WIRED | `RED spent_id_guard` printed. A second start is refused with `LEDGERED_DETAIL`. |
| `start_run` | sandbox guard | `_sandbox_problem` before `main` | WIRED | `RED sandbox_guard_on_start` printed. |
| `list_runs` | `store.read_run` | per run directory | WIRED | `test_list_runs_reads_through_store_read_run` counts 3 calls. |

### Data-Flow Trace (Level 4)

The core renders no UI. The data that matters is the run envelope. `start_run` returns `main`'s parsed envelope, and
`list_runs` returns the manifests read from the store, with an `event_count`. The journey test checks that the listed
`run_id` equals the started run's envelope `run_id`, so the data is FLOWING.

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
| --- | --- | --- | --- |
| Phase test set green | the pytest command above | 119 passed, exit 0 | PASS |
| Lexical guard vs. 8.3 alias | scratchpad `wr01_probe.py` | the alias is admitted (`None`) | FAIL for D88-01 (warning), PASS for SC2 |
| v6.7 backstop on alias | `_v67_start_refusal(Path(short))` | `SVC_AUTHORIZATION_EXPIRED` | PASS |

### Probe Execution

No probe scripts are declared by the phase. Step 7c: SKIPPED.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
| --- | --- | --- | --- | --- |
| RCBND-01 | 88-04 | No console code path reaches the network, a subprocess or a live acquisition | SATISFIED, subject to an unanswered disclosure (two narrowings) | SC1 row |
| RCBND-02 | 88-02, 88-03 | Runs only in a console-built sandbox, never in the real repo; the v6.7 refusal still fires | SATISFIED (CR88-WR-01 warning on D88-01) | SC2 row |
| RCBND-03 | 88-01, 88-04 | No retained set, no consumption=, no publish, no spent or ledgered ids | SATISFIED (the v4.1 route is a disclosed agent pick) | SC3 row |
| RCBND-04 | 88-01..88-04 | Module pin and shard placement | SATISFIED | SC4 row |

REQUIREMENTS.md maps exactly RCBND-01..04 to Phase 88 (lines 118-121), so there are no orphaned requirements. All
four boxes are still unticked, which is correct: the verifier ticks nothing.

### Anti-Patterns Found

No `TBD`, `FIXME`, `XXX`, `TODO` or `HACK` markers were found in the phase files. I confirmed each review warning
against the code:

| File | Line | Pattern | Severity | Impact |
| --- | --- | --- | --- | --- |
| demo6_console.py | 87, 108-110 | CR88-WR-01: lexical-only in-repository guard, reproduced with an 8.3 name | Warning | Defeats D88-01's "outside the repo" guarantee under aliases. Not an SC failure (see above). |
| demo6_console.py | 384-389 | CR88-WR-02: after `main` has run, a malformed capture returns `CONSOLE_ENVELOPE_MALFORMED` with `value=None`, so the exit code and run id are lost | Warning | The T-88-45 accept wording ("refuses the start") is inaccurate. Matters for Phase 89. |
| demo6_console.py | 162-163, 301-302 | CR88-WR-03: touch-then-write creates write-once records in two steps, so a failed write leaves an empty file that locks the review or workspace | Warning | Robustness only. Not an SC failure. |
| demo6_console.py | 240-305, 106-118 | CR88-WR-04: marker and layout are checked only in `open_workspace`; `create_review` and `approve_review` accept any `Workspace` | Warning | A hand-built `Workspace` can write into a foreign store. The spent-id check still reads that store's ledger, and ids are freshly console-minted, so SC3 holds. |
| tests/test_demo6_console_boundary.py | 146-152 | CR88-IN-01: no recorder on environment reads; journey recorders do not cover `os.system` or `os.spawn*` | Info | Confirmed clean by grep today. Only the exact tops pin protects against regression, and it would not catch a new `os.system` because `os` is already in the tops. |
| tests/suite_shards.json | 373-377 | CR88-IN-04: shard-6 `seconds` predates the 78 added tests | Info | The ceiling check runs against a stale figure. |

### Human Verification Required

#### 1. RCBND-01 disclosure

**Test:** Read 88-04-SUMMARY.md § "RCBND-01: met with two narrowings (disclosure, not a ruling)" and answer it.
**Expected:** Accept the two narrowings, or ask for a gap plan. RCBND-01 is not ticked until this is answered.
**Why human:** It is a ruling on a requirement narrowing. Agents may not rule.

#### 2. CR88-WR-01 disposition

**Test:** Decide whether the 8.3, junction-ancestor and `subst` alias hole in the D88-01 workspace guard is fixed now
(gap plan) or carried to Phase 89 by name.
**Expected:** A recorded decision. A fix would add a resolved-path overlap check and a `GetShortPathNameW` test case.
**Why human:** It does not fail an SC, but Phase 89 exposes the workspace path to an adapter, and the hole lets
console writes land in the protected worktree.

#### 3. D88-09 v4.1 route

**Test:** Confirm that refusing the v4.1 authorization through the structural "not console-minted" rule satisfies the
SC3 phrase "the spent v4.1 ... id".
**Expected:** Accept it, or choose another route.
**Why human:** No v4.1 RSA id exists. The route is an agent pick (Disclosure 1).

### Gaps Summary

No SC fails. The pure console core creates a workspace, builds a sandbox, prepares the request and authorization,
records a write-once approval, starts a real fixture run through `main` and lists runs. The static closure and the
runtime journey both show no network or subprocess reach. Spent and ledgered ids are refused before `main` runs, and
no retained set, consumption keyword or consumption publish reaches the run.

Three things remain for the developer:
- the unanswered RCBND-01 disclosure;
- the CR88-WR-01 alias hole in the D88-01 guard, which I reproduced and which does not defeat SC2 or RCBND-02;
- the v4.1 structural-route pick.

CR88-WR-02, WR-03 and WR-04 are real, confirmed in the code, and do not fail an SC. They should be carried to Phase 89
by name, where the adapter makes WR-02 (shared stdout) and WR-04 (Workspace construction) reachable.

---

_Verified: 2026-12-16T19:54:02Z_
_Verifier: Claude (gsd-verifier)_
