---
phase: 72-amended-package-second-run-refusal-full-suite
plan: 11
type: execute
wave: 9
depends_on: [72-08]
gap_closure: true
files_modified:
  - src/hayes_verify/run_service_store.py
  - src/hayes_verify/run_service_entry.py
  - tests/test_run_service_entry_gates.py
  - tests/test_v67_consumption_record.py
  - tests/test_v67_run_package.py
  - .planning/phases/72-amended-package-second-run-refusal-full-suite/72-11-SUMMARY.md
autonomous: true
requirements: [RREC-01]
must_haves:
  truths:
    - "R72-E3 as narrowed by R72-E15 and R72-E16 / CR72-CR-02: the run service binds a repository root the caller cannot choose (entry global `_OWN_REPOSITORY_ROOT = record_sink.REPOSITORY_ROOT`, read at call time); a new start under the v6.7 id is refused when the v6.7 record or a close marker exists under the argument root OR the own root (::test_a_record_or_marker_under_the_own_root_refuses_a_new_v67_start), and with SVC_REPOSITORY_ROOT_NOT_OWN (exit 35, nothing written) unless --repository-root folds by path_key to the own root (::test_a_v67_start_is_refused_unless_its_repository_root_is_the_own_root)"
    - "R72-E15: under any other authorization id the own root is never consulted (a record, a marker or a missing .planning under the own root refuses nothing), while the argument-root refusals committed by 72-02 stay for every id (::test_the_own_root_checks_apply_to_the_v67_id_only)"
    - "R72-E10 (run-service half) / CR72-IN-05, scoped by R72-E15: a v6.7-id start is refused with SVC_OWN_ROOT_NOT_A_REPOSITORY (exit 35, nothing written) when `<own root>/.planning` is not a directory (::test_a_v67_start_is_refused_when_the_own_root_has_no_planning_directory)"
    - "R72-E2, R72-E17, R72-E18 / CR72-CR-01: at the consumption point in _run_opened a run (new or resumed) is sealed BLOCKED, reason SVC_RESUME_AUTHORIZATION_REFUSED, cause SVC_AUTHORIZATION_EXPIRED, consuming nothing and writing no record, when a close marker exists under the argument root (every id) or, for the v6.7 id, under the own root; for the v6.7 id the own-root pin and own .planning check apply there too (causes SVC_REPOSITORY_ROOT_NOT_OWN / SVC_OWN_ROOT_NOT_A_REPOSITORY); a duplicate and post-consumption recovery keep working (::test_a_resumed_unconsumed_run_is_sealed_blocked_after_the_v67_close, ::test_a_resumed_v67_run_under_another_root_is_sealed_blocked, ::test_a_resumed_fixture_run_ignores_a_close_marker_under_the_own_root)"
    - "R72-E4, R72-E17 / CR72-WR-01: a v6.7-id run whose record publish meets another run's bytes is sealed BLOCKED (reason SVC_RESUME_AUTHORIZATION_REFUSED, cause SVC_CONSUMPTION_RECORD_EXISTS) instead of staying open with STORE_RECORD_EXISTS, on the resume path and on the concurrent-start path (::test_a_resumed_v67_run_meeting_a_foreign_record_is_sealed_blocked, ::test_the_loser_of_a_concurrent_v67_start_is_sealed_blocked)"
    - "R72-E14: both new BLOCKED outcomes reach the ALREADY-PINNED R44-06 seal call site (`_run_opened` ordinal 1, reason `terminal.SVC_RESUME_AUTHORIZATION_REFUSED`); the entry still has exactly 14 `globals()[\"_seal\"](` call sites and tests/test_run_service_crash_matrix.py is unedited and green"
    - "R72-E4 / CR72-WR-02: a v6.7 run interrupted after CONSUMED still seals on resume with its record present (::test_an_interrupted_consumed_v67_run_still_seals_after_its_record), and moving the start refusal ahead of the existing-run probe in memory turns it red (::test_the_refusal_after_the_probe_is_load_bearing)"
    - "SC2: every new clause is load-bearing in memory (armed green, disarmed AssertionError, restored green): ::test_the_own_root_clause_is_load_bearing, ::test_the_v67_root_pin_is_load_bearing, ::test_the_own_planning_check_is_load_bearing, ::test_the_consumption_point_close_check_is_load_bearing, ::test_the_foreign_record_seal_is_load_bearing, ::test_the_refusal_after_the_probe_is_load_bearing"
    - "R72-E6 / CR72-IN-01: path_key folds each character one-to-one (a character whose upper form is longer than one character is kept), so `C:/s/<sharp s>` and `C:/s/SS/retained` do not overlap while every earlier OVERLAP_TABLE row keeps its answer"
    - "R72-E8 / CR72-IN-03: the overlap reuse of REPLAY_RECORDS_UNREADABLE is documented at REPLAY_FINDING_CODES and in the replay docstring, and the package test's 'reads nothing past the guard' claim is corrected; REPLAY_FINDING_CODES and every pinned replay test are unchanged"
    - "No existing node is renamed or removed; every outcome change outside the plan-named in-plan fixes is a STOP"
  artifacts:
    - path: "src/hayes_verify/run_service_entry.py"
      provides: "_OWN_REPOSITORY_ROOT, SVC_OWN_ROOT_NOT_A_REPOSITORY, SVC_REPOSITORY_ROOT_NOT_OWN, _v67_roots(authorization_id, repository_root), _v67_root_is_own, _v67_expiry_refusal, _v67_pin_refusal, _v67_consumption_refusal, _v67_start_refusal(authorization_id, repository_root), the `cause` routing into the pinned R44-06 seal site (inside its StoreRefusedError handler) in _run_opened, the one-to-one fold in path_key"
      contains: "_OWN_REPOSITORY_ROOT"
    - path: "src/hayes_verify/run_service_store.py"
      provides: "v67_planning_directory_exists (appended after the last line)"
      contains: "def v67_planning_directory_exists("
    - path: "tests/test_v67_consumption_record.py"
      provides: "the CR-01, CR-02, WR-01, WR-02 and IN-05 named tests and legs; own-root injection for the existing v6.7-id runs"
      contains: "_OWN_REPOSITORY_ROOT"
  key_links:
    - from: "run_service_entry.run"
      to: "_v67_start_refusal"
      via: "directly after `if found is not None: return found`, called with the request's authorization id (or None for a non-dict request) and the argument root"
      pattern: "_v67_start_refusal\\("
    - from: "run_service_entry._run_opened"
      to: "_v67_consumption_refusal"
      via: "after the input checks' seal block, before the v6.7 record publish and the ledger record; its code becomes `cause`, sealed at the R44-06 site"
      pattern: "cause = _v67_consumption_refusal\\(request\\[\"run_authorization_id\"\\], repository_root\\)"
    - from: "run_service_entry._OWN_REPOSITORY_ROOT"
      to: "aa4_run_record_sink.REPOSITORY_ROOT"
      via: "the one new first-party import (R72-E16)"
      pattern: "record_sink\\.REPOSITORY_ROOT"
---

<objective>
Gap closure for the Phase 72 code review (72-REVIEW.md, 665129393b), run side only, per the developer's rulings in
72-PLAN-RULINGS.md: § R72-E2 .. R72-E13 (recorded at 8152f33b25) as refined by § R72-E14 .. R72-E18 (recorded at
d2a74c3882). Each ruling covers only what its question named.

- CR72-CR-01, R72-E2 "At consumption too (Recommended)", with R72-E17 "Reason/cause shape (Rec.)" and R72-E18
  "Include, v6.7 id only (Rec.)": the close marker is also checked at the consumption point in `_run_opened`, so a
  resumed run that has not consumed is sealed BLOCKED (reason SVC_RESUME_AUTHORIZATION_REFUSED, cause
  SVC_AUTHORIZATION_EXPIRED) after the close; the argument-root marker check there applies to every id; the own-root
  pin and the own-root marker/.planning checks apply there for the v6.7 id only; duplicate and post-consumption
  answers keep working (R72-03).
- CR72-CR-02, R72-E3 "Own root + v6.7 pin (Rec.)" as narrowed by R72-E15 "v6.7 id only (Recommended)" and sourced by
  R72-E16 "Use sink REPOSITORY_ROOT (Rec.)": the run service reads its own root from
  `aa4_run_record_sink.REPOSITORY_ROOT` at call time; for the v6.7 id `RSA-V67-RISKMVP-42AA362C` only, a new start is
  refused when a record or close marker exists under the own root, when the own root has no `.planning` directory,
  or unless `--repository-root` is the own root; the argument-root refusals stay for every id, as 72-02 committed.
  Tests inject the own root in memory. The one gate edit is `aa4_run_record_sink` added to `ENTRY_FIRST_PARTY`.
- CR72-WR-01 and CR72-WR-02, R72-E4 "Fix all 4 in gap plan (Rec.)" (WR-03 and WR-04 are plan 72-12's); WR-01's seal
  cause is SVC_CONSUMPTION_RECORD_EXISTS, as R72-E4's option text says, under R72-E17's reason.
- R72-E14 "Redesign via pinned site (Rec.)": both new BLOCKED outcomes (CR-01 at consumption, WR-01) are routed
  through the already-pinned R44-06 ledger-race seal call site in `_run_opened`; no `_seal` call site is added, moved
  in ordinal or given a new reason expression, so no crash-matrix pin changes. Re-measured (§ Measured reds).
- CR72-IN-01, R72-E6 "Fix (Recommended)": the one-to-one per-character fold.
- CR72-IN-03, R72-E8 "Document the reuse (Rec.)": documentation only; no `REPLAY_*` code, no pinned replay-test edit.
- CR72-IN-05, R72-E10 "Fix both sides (Recommended)", the run-service half only (the fetch half is plan 72-12's),
  scoped to the v6.7 id by R72-E15.
- No document edit: R72-E21 "Document in 72-12 (Rec.)" gives RUN_PACKAGE.md and WALKTHROUGH.md to plan 72-12.

**Dispatch precondition (hard).** Step 0 confirms by grep of 72-PLAN-RULINGS.md at HEAD that § R72-E14 .. § R72-E18
are recorded with the options selected verbatim as quoted above, and that d2a74c3882 is an ancestor of HEAD
(`git rev-list HEAD | grep -cx <full sha>` prints `1`). Any difference is a STOP.

Agent picks (not rulings): the names `_OWN_REPOSITORY_ROOT`, `_v67_roots`, `_v67_root_is_own`,
`_v67_expiry_refusal`, `_v67_pin_refusal`, `_v67_consumption_refusal`, the local `cause`
and the store function `v67_planning_directory_exists` (the two code names are kept from the first draft, per the
orchestrator's brief, and documented by 72-12 under R72-E21); both codes envelope-only, exit 35, and seal causes at
the consumption point; the root comparison by `path_key` equality (lexical, no `resolve`, which would add a location
site to the entry closure; a junction or 8.3 alias of the own root is refused, fail-closed); the v6.7 start-refusal
order own `.planning`, close markers (both roots), record (both roots), pin, so a planted record still answers
SVC_CONSUMPTION_RECORD_EXISTS; the consumption-point order own `.planning`, close markers, pin; routing a consumption-point refusal into the
R44-06 handler by `raise store.StoreRefusedError(cause, detail=run_id)` (an SVC code carried as a store refusal's
code, never escaping the handler) and the WR-01 cause preset around the v6.7 publish; the WR-01 seal for the
v6.7 publish only; the IN-01 fold applied to the drive too.

Output: C72-GAP-ROOT, C72-GAP-CONSUME and C72-GAP-INFO commits, `72-11-SUMMARY.md`.
</objective>

<execution_context>
@$HOME/.claude/get-shit-done/workflows/execute-plan.md
@$HOME/.claude/get-shit-done/templates/summary.md
</execution_context>

<context>
@CLAUDE.md
@.planning/v6.7-DISPATCH-RULE.md
@.planning/phases/72-amended-package-second-run-refusal-full-suite/72-CONTEXT.md
@.planning/phases/72-amended-package-second-run-refusal-full-suite/72-PLAN-RULINGS.md
@.planning/phases/72-amended-package-second-run-refusal-full-suite/72-REVIEW.md
@.planning/phases/72-amended-package-second-run-refusal-full-suite/72-02-SUMMARY.md
@.planning/phases/72-amended-package-second-run-refusal-full-suite/72-04-SUMMARY.md
</context>

## Pre-registered facts (planner-measured at d2a74c3882; function names are the anchors, line numbers informational)

- `src/hayes_verify/run_service_entry.py` 2294 lines; `src/hayes_verify/run_service_store.py` 980 lines, last
  function `publish_v67_consumption_record`.
- Entry: `grep -c "except Exception"` 6 (the gate counts five handlers); `grep -c "\.upper()"` 3; `grep -cE
  "REPLAY_[A-Z_]+: Final"` 14; `grep -cE "^import os|^from os"` 0; `grep -c "__file__\|\.resolve()"` 0;
  `grep -c 'globals()\["_seal"\]('` 14; `grep -c "request_contract.SVC_AUTHORIZATION_ALREADY_CONSUMED"` 2.
- `environment_reads(ENTRY)` is `[]`; `len(ENTRY_FIRST_PARTY)` 8; `aa4_run_record_sink.REPOSITORY_ROOT` (line 43,
  `Path(__file__).resolve().parents[2]`, already one of the 15 measured location sites) equals
  `riskmvp_fetch.REPOSITORY_ROOT` (`C:\temp\standars\hayes-verify`).
- `"\u00df".upper() == "SS"`, and `entry.paths_overlap("C:/s/\u00df", "C:/s/SS/retained")` is True at HEAD.
- `grep -cE "as monkeypatch|sys\.modules|globals\(|importlib|demo1b_run|CONSUMPTION\.json|AUDIT\.md|REPO_ROOT"
  tests/test_v67_consumption_record.py` prints 7; the file has 844 lines; `tests/test_v67_run_package.py` has one
  `len(OVERLAP_TABLE) == 24` and loops the table inside one node (no parametrize).
- Crash-matrix seal pins (read only, R72-E14): `EXPECTED_SEAL_CALL_SITES["_run_opened"]` pins eight sites by the
  unparsed `reason_code` only (ordinal 1 is `terminal.SVC_RESUME_AUTHORIZATION_REFUSED`, the R44-06 `race` source);
  `cause_code` is not pinned; `test_the_seal_is_referenced_only_at_its_definition_and_the_pinned_call_sites` asserts
  14 references.
- Regen byte-pin candidates (`candidate_paths` plus the 64/67/69 WOUT tables): none of the three test files this plan
  edits; `tests/test_run_service_crash_matrix.py` is one (never edited here).

### Measured reds (planner prototype at d2a74c3882, scratch copies; never the real tree)

Method (agent pick, not a ruling: the 72-01 scratch-copy method, as the first draft): `SCRATCH/72-11r-proto.py` copies
`src`, `tests`, `docs`, `schemas`, `contracts`, `examples`, `registry` and `pyproject.toml` (plus `pythonpath =
["src"]`, an empty `.planning/` and an own-src probe) to `72-11r-copy-base` and, with the Task 1 and Task 2 src design
applied and no test edited, to a proto copy; each ran the 39 `tests/test_run_service_*.py`,
`tests/test_v67_consumption_record.py`, `tests/test_v67_run_package.py` and the probe (1553 nodes), and
`72-11p-diff.py` diffed the junit outcomes. Base: `41 failed, 1511 passed, 1 error` (git-dependent nodes; a copy has
no `.git`; `test_no_test_writes_the_real_v67_record` among them).
- First redesign (`72-11r-copy-proto`, seal moved after the R44-06 handler, cause routed by a local): `51 failed,
  1501 passed, 1 error`, RED_SET 10, including 3 crash-matrix nodes,
  `test_each_seal_plant_leaves_every_sibling_source_unchanged[race]`,
  `test_each_sited_seal_plant_fires_at_its_own_call_site_only[race]` and
  `test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[race]`: the sited `race` plant keys on the
  handled exception type, so the seal must stay inside the `StoreRefusedError` handler. Not this plan's design.
- This plan's design (`72-11r-proto2.py` -> `72-11r-copy-proto2`, the seal kept inside the handler, Task 2's shape):
  `48 failed, 1504 passed, 1 error`; RED_SET 7 (passed -> failure), 0 in `tests/test_run_service_crash_matrix.py`,
  0 outside the plan-named files, and no in-seam red that no ruling names:
  - Ruled edit, R72-E16 (1): `tests/test_run_service_entry_gates.py::test_the_entry_first_party_imports_are_exactly_the_allowlist`
    (Task 1 step 3).
  - In-plan fix, `tests/test_v67_consumption_record.py` (6; v6.7-id runs on `_case` roots meet the v6.7 pin,
    SVC_REPOSITORY_ROOT_NOT_OWN; fixed by `_own_root` injection, Task 1 step 4):
    `test_the_record_is_written_once_at_the_consumption_point_whatever_the_outcome`,
    `test_the_record_is_written_for_the_v67_authorization_id`,
    `test_a_start_refused_before_the_consumption_point_writes_no_record`,
    `test_the_record_refuses_only_new_starts_and_a_duplicate_is_still_answered`, `test_the_record_holds_no_absolute_path`,
    `test_the_record_write_is_load_bearing`.
- R72-E15 effect: the first draft's hazard D (own-root checks for every id) is gone; no fixture-id node changed outcome.

<tasks>

<task type="auto" tdd="true">
  <name>Task 1: Own root, the v6.7-only own-root refusals, the v6.7 pin and the own `.planning` check (CR72-CR-02, CR72-IN-05; R72-E3, R72-E10, R72-E15, R72-E16; C72-GAP-ROOT)</name>
  <files>src/hayes_verify/run_service_store.py, src/hayes_verify/run_service_entry.py, tests/test_run_service_entry_gates.py, tests/test_v67_consumption_record.py</files>
  <read_first>
    - 72-REVIEW.md § CR72-CR-02 and § CR72-IN-05; 72-PLAN-RULINGS.md § R72-E3, § R72-E10, § R72-E15, § R72-E16
    - src/hayes_verify/run_service_entry.py imports, the `SVC_*` constants block, `path_key`, `run`, `_v67_start_refusal`, `exit_code_of`
    - src/hayes_verify/aa4_run_record_sink.py line 43 (`REPOSITORY_ROOT`)
    - src/hayes_verify/run_service_store.py the last 75 lines (the v6.7 block)
    - tests/test_run_service_entry_gates.py `ENTRY_FIRST_PARTY`, `MEASURED_CLOSURE`, `MEASURED_LOCATION_READS`, `MEASURED_LOCATION_SITES`, `test_the_new_modules_discover_nothing_from_file_cwd_or_environment`
    - tests/test_v67_consumption_record.py whole (helpers `_inputs_for`, `_v67_inputs`, `_sealed_v67_run`, `_plant_record`, `_plant_marker`, `MARKER_RELATIVE_PATHS`, `_leg`, `_assert_new_start_refused`, the sweep rules)
  </read_first>
  <behavior>
    - own root injected (in memory) as case A holding the record, or either close marker: a v6.7-id start on a different case B is refused (SVC_CONSUMPTION_RECORD_EXISTS / SVC_AUTHORIZATION_EXPIRED, exit 35, B's store unchanged, no record anywhere)
    - R72-E15: own root injected as case A holding the record, a close marker, or as a tmp directory with no `.planning`: a fixture-id start on case B is NOT refused for it (seals as at HEAD); and a fixture-id start on B is still refused when B holds the record or a marker (argument-root refusals for every id)
    - own root injected as case A: a v6.7-id start on case B is refused with SVC_REPOSITORY_ROOT_NOT_OWN, exit 35, nothing written in either case; with the own root given as a different spelling of A's path (upper-cased, trailing separator) the v6.7-id start on A seals and writes the record under A
    - own root injected as a tmp directory with no `.planning`: a v6.7-id start is refused with SVC_OWN_ROOT_NOT_A_REPOSITORY, exit 35, nothing written
    - `entry._OWN_REPOSITORY_ROOT == riskmvp_fetch.REPOSITORY_ROOT` (the two modules name one root); the comparison only, no file under it is touched
    - each new clause disarmed in memory (`entry._v67_roots` -> argument root only; `entry._v67_root_is_own` -> True; `store.v67_planning_directory_exists` -> True) turns its helper red with AssertionError; restored, green
  </behavior>
  <action>
Step 0 (whole plan): confirm the dispatch precondition (objective); confirm every Pre-registered fact into
`SCRATCH/72-11-start.txt`; save PLAN_BASE bytes of the five tracked files to `SCRATCH/72-11-<name>.before.bytes`;
record the PLAN_BASE `--collect-only -q` counts of `tests/test_v67_consumption_record.py`,
`tests/test_v67_run_package.py` and `tests/test_run_service_entry_gates.py`; PORC0 is the full `git status
--porcelain | wc -l`; `ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0 before every pytest of this plan.

RED first: add the Task 1 tests below to `tests/test_v67_consumption_record.py`, reaching new names through
`getattr(entry, "<name>", None)` / `getattr(store, "<name>", None)` and asserting presence first (AssertionError RED);
run backgrounded to `SCRATCH/72-11-red1.txt`.

GREEN, per R72-E3, R72-E10, R72-E15 and R72-E16:
(1) Store: append after the last line `v67_planning_directory_exists(*, repository_root: Path) -> bool` returning
`(Path(repository_root) / ".planning").is_dir()`, docstring citing R72-E10 and CR72-IN-05. Append only: an insertion
above the last line moves the line-pinned `STORE_NAMESPACE_SHAPES` and location sites (72-02 SUMMARY deviation 1).
No other store edit.
(2) Entry: one import line `from hayes_verify import aa4_run_record_sink as record_sink` in the first-party import
block (sorted as ruff requires); beside `V67_RUN_AUTHORIZATION_ID` the constants `SVC_OWN_ROOT_NOT_A_REPOSITORY`,
`SVC_REPOSITORY_ROOT_NOT_OWN` (string values equal to their names) and `_OWN_REPOSITORY_ROOT: Final[Path] =
record_sink.REPOSITORY_ROOT` with a comment citing R72-E3, R72-E16 and D72-01; both codes added to the exit-35 tuple
of `exit_code_of`. Replace `_v67_start_refusal(repository_root)` with these module functions, each reading
`_OWN_REPOSITORY_ROOT` as a bare global at call time (never `globals()`), each with a docstring citing its ruling:
`_v67_roots(authorization_id, repository_root) -> tuple` returns `(repository_root, _OWN_REPOSITORY_ROOT)` when
`authorization_id == V67_RUN_AUTHORIZATION_ID`, else `(repository_root,)` (R72-E15);
`_v67_root_is_own(repository_root) -> bool` returns `path_key(str(repository_root)) ==
path_key(str(_OWN_REPOSITORY_ROOT))`; `_v67_expiry_refusal(authorization_id, repository_root) -> str | None` returns
SVC_OWN_ROOT_NOT_A_REPOSITORY when the id is the v6.7 id and
`store.v67_planning_directory_exists(repository_root=_OWN_REPOSITORY_ROOT)` is False, else SVC_AUTHORIZATION_EXPIRED
when `store.v67_close_marker_exists` holds for any root of `_v67_roots(authorization_id, repository_root)`, else
None; `_v67_pin_refusal(authorization_id, repository_root) -> str | None` returns SVC_REPOSITORY_ROOT_NOT_OWN when the
id is the v6.7 id and not `_v67_root_is_own(repository_root)`, else None;
`_v67_consumption_refusal(authorization_id, repository_root)` is the expiry refusal, else the pin refusal (R72-E18,
used by Task 2); `_v67_start_refusal(authorization_id, repository_root)` is the expiry refusal, else
SVC_CONSUMPTION_RECORD_EXISTS when `store.v67_consumption_record_exists` holds for any root of `_v67_roots`, else the
pin refusal. In `run`, the existing two statements become `code = _v67_start_refusal(` with the arguments
`request.get("run_authorization_id") if type(request) is dict else None` and `repository_root`, then the unchanged
`if code is not None: return _envelope(reason_code=code)`. Extend the `run` docstring's D72-04 paragraph and the
module docstring by one sentence each (R72-E3 as narrowed by R72-E15, R72-E10). No `__file__`, no `resolve`, no
`os`, no new `except`, no `REPLAY_*`, no `EXIT_*`, no new `run_service_*` module, no `_seal` call.
(3) Entry gates (R72-E16's edit and nothing else): add `"hayes_verify.aa4_run_record_sink"` to `ENTRY_FIRST_PARTY`
with a comment citing R72-E3 and R72-E16. `MEASURED_CLOSURE`, `MEASURED_LOCATION_READS`, `MEASURED_LOCATION_SITES`,
the `len(closure) == 18` and `len(sites) == 15` assertions are not edited; any other entry-gate red is a STOP.
(4) In-plan fixes of the measured reds (§ Measured reds), and nothing else: add to
`tests/test_v67_consumption_record.py` a context-manager helper `_own_root(root)` built on
`pytest.MonkeyPatch.context()` (target name `patch`) that sets `entry._OWN_REPOSITORY_ROOT` to `root`, and wrap in it
exactly the v6.7-id runs that the measurement lists (inside `_sealed_v67_run` and at the listed call sites), each on
its own `_case` repository root, so every one of those nodes keeps its name, its parameters and its assertions.
Never pass or inject the real repository root.

Tests (names exact, on `_case(tmp_path)` roots, own root always injected through `_own_root`):
`test_a_record_or_marker_under_the_own_root_refuses_a_new_v67_start` (T-72-70),
`test_the_own_root_checks_apply_to_the_v67_id_only` (T-72-70, R72-E15),
`test_a_v67_start_is_refused_unless_its_repository_root_is_the_own_root` (T-72-71),
`test_a_v67_start_is_refused_when_the_own_root_has_no_planning_directory` (T-72-72),
`test_the_run_service_and_the_fetch_bind_the_same_own_root` (T-72-73),
`test_the_own_root_clause_is_load_bearing`, `test_the_v67_root_pin_is_load_bearing`,
`test_the_own_planning_check_is_load_bearing` (T-72-74; each prints `RED <leg> <type(caught).__name__>`; the entry
legs patch the `entry` attribute, the store leg the `store` attribute, inside `pytest.MonkeyPatch.context()`).

Run backgrounded, each to its own `SCRATCH/72-11-t1-<k>.txt`: k=1 the new file with `-s`; k=2
`tests/test_run_service_entry_gates.py`; k=3 `tests/test_run_service_store_gates.py`; k=4
`tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`. Lint the four files
(`./.venv/Scripts/python.exe -m ruff check <files>`, no `--fix`), then `tests/test_lint_line_length_regression.py`.
Pre-commit run-service run, as 72-02 Task 2: all 39 `tests/test_run_service_*.py` in one invocation, `-q -rA -p
tests.aa4_suite_netblock --deselect
tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob`, run_in_background,
redirected (never piped) to `SCRATCH/72-11-t1-rs.txt`; any `^(FAILED|ERROR) ` line is a STOP before the commit.
Commit the four files alone: `fix(72-11): run service binds its own repository root and pins the v6.7 run to it,
own-root checks for the v6.7 id only (CR72-CR-02, R72-E3, R72-E15, R72-E16, CR72-IN-05, R72-E10)`; record
C72-GAP-ROOT; audit `git show --name-status --format= HEAD` (four `M`). Hand-revert before a commit: the
`.before.bytes` files with `pathlib.Path.write_bytes`.
  </action>
  <verify>
    Background; judge from summary lines only.
    <automated>for k in 1 2 3 4; do tail -1 "$SCRATCH/72-11-t1-$k.txt"; done; tail -1 "$SCRATCH/72-11-t1-rs.txt"; grep -cE "^(FAILED|ERROR) " "$SCRATCH/72-11-t1-rs.txt"; grep -oE "RED test_the_[a-z_]+_is_load_bearing AssertionError" "$SCRATCH/72-11-t1-1.txt" | sort -u | wc -l; grep -cE "ImportError|NameError|AttributeError" "$SCRATCH/72-11-red1.txt"; grep -c "__file__\|\.resolve()" src/hayes_verify/run_service_entry.py; grep -c "record_sink.REPOSITORY_ROOT" src/hayes_verify/run_service_entry.py; grep -c 'globals()\["_seal"\](' src/hayes_verify/run_service_entry.py; git show --name-status --format= HEAD</automated>
  </verify>
  <acceptance_criteria>
    - k=1..4 summary lines have `passed` and no `failed`; three distinct `RED ... AssertionError` lines; the red1 ImportError/NameError/AttributeError grep prints `0`.
    - `SCRATCH/72-11-t1-rs.txt` ends `passed` with no `failed`/`error`; the `^(FAILED|ERROR) ` count prints `0`.
    - Entry: `__file__|.resolve()` count `0`; `record_sink.REPOSITORY_ROOT` count `1`; `_seal` call count `14`; `grep -c "except Exception" src/hayes_verify/run_service_entry.py` prints `6`; `grep -cE "^import os|^from os"` prints `0`; `grep -cE "REPLAY_[A-Z_]+: Final"` prints `14`.
    - `git diff PLAN_BASE C72-GAP-ROOT -- src/hayes_verify/run_service_store.py | grep -c "^-[^-]"` prints `0` (append only).
    - `git diff PLAN_BASE C72-GAP-ROOT -- tests/test_run_service_entry_gates.py` adds the one `ENTRY_FIRST_PARTY` name and its comment and nothing else.
    - `--collect-only -q tests/test_v67_consumption_record.py` equals the PLAN_BASE count plus 8, and every PLAN_BASE node id is still collected.
    - `grep -cE "as monkeypatch|sys\.modules|globals\(|importlib|demo1b_run|CONSUMPTION\.json|AUDIT\.md|REPO_ROOT" tests/test_v67_consumption_record.py` prints `7`.
  </acceptance_criteria>
  <done>C72-GAP-ROOT: a second v6.7 run cannot escape the record or the markers through another repository root, the v6.7 run can only write the own root's record, a misplaced install refuses the v6.7 run instead of passing silently, and no other authorization id consults the own root.</done>
</task>

<task type="auto" tdd="true">
  <name>Task 2: Consumption-point checks and the foreign-record seal through the pinned R44-06 site, the resume-side proof (CR72-CR-01, CR72-WR-01, CR72-WR-02; R72-E2, R72-E4, R72-E14, R72-E17, R72-E18; C72-GAP-CONSUME)</name>
  <files>src/hayes_verify/run_service_entry.py, tests/test_v67_consumption_record.py</files>
  <read_first>
    - 72-REVIEW.md § CR72-CR-01, § CR72-WR-01, § CR72-WR-02; 72-PLAN-RULINGS.md § R72-E2, § R72-E4, § R72-E14, § R72-E17, § R72-E18, R72-03
    - src/hayes_verify/run_service_entry.py `_existing_run` (RESUME into `_run_opened`; SEAL_FAILED_INTERRUPTED), `_run_opened` from the input checks to `store.append_event(... CONSUMED ...)` (the R44-06 ledger-race branch and its seal), `_seal`
    - tests/test_run_service_crash_matrix.py `_seal_call_sites`, `SEAL_PLANT_SITES`, `EXPECTED_SEAL_CALL_SITES`, `SEAL_CALL_SITE_SOURCES` (read only; never edited)
    - src/hayes_verify/run_service_terminal.py `STATE_OF_CODE`, `CAUSED_CODES`, `_cause_ok` (read only)
    - the reviewer's probes `C:/Users/OMack/AppData/Local/Temp/claude/s/108095367919/scratchpad/probe_resume_after_close.py` and `probe_resume_foreign_record.py` (the interruption shape: `_run_opened` replaced by a raiser for the first call)
  </read_first>
  <behavior>
    - a fixture-id run opened and interrupted before `_run_opened`, then a close marker planted under the argument root (each of the two `MARKER_RELATIVE_PATHS`): the resume returns `submission` RUN_OPENED, `terminal_state` BLOCKED, `reason_code` SVC_RESUME_AUTHORIZATION_REFUSED; the stored terminal record's `cause_code` is SVC_AUTHORIZATION_EXPIRED; `store.read_consumed_ids` of the store root is empty; the same request again is answered as a duplicate (RUN_EXISTS, BLOCKED)
    - the same for a v6.7-id run opened with the own root injected as its case A and interrupted before `_run_opened`, then the own root re-injected as a case B holding a close marker: the resume seals with cause SVC_AUTHORIZATION_EXPIRED (the markers are checked before the pin); no v6.7 record under either root
    - R72-E18 scoping: a fixture-id run interrupted before `_run_opened`, a marker planted only under an injected own root: the resume consumes and seals as at HEAD
    - a v6.7-id run opened with own root = its case and interrupted before `_run_opened`, then the own root re-injected as another `_case` root: the resume seals BLOCKED with cause SVC_REPOSITORY_ROOT_NOT_OWN, no record under either root
    - a v6.7-id run interrupted before `_run_opened`, then another run's bytes published as the record: the resume seals BLOCKED, reason SVC_RESUME_AUTHORIZATION_REFUSED, cause SVC_CONSUMPTION_RECORD_EXISTS, the record keeps the foreign bytes, the ledger stays empty, and a further invocation is a duplicate, never a second exit-33 envelope
    - concurrent-start loser: `store.v67_consumption_record_exists` replaced in memory by a function returning False (the race window), a foreign record present: a fresh v6.7-id start seals BLOCKED with cause SVC_CONSUMPTION_RECORD_EXISTS
    - a v6.7-id run whose `_acquire_document` raises a test-local `BaseException` subclass after CONSUMED: the record exists; the resume (same request) reaches a terminal state FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION; with `entry._existing_run` wrapped in memory so that `_v67_start_refusal` runs first, the resume is refused instead (AssertionError in the holds helper)
  </behavior>
  <action>
RED first: add the Task 2 tests to `tests/test_v67_consumption_record.py` (AssertionError RED through presence
asserts or behaviour); run backgrounded to `SCRATCH/72-11-red2.txt`.

GREEN in `_run_opened` (per R72-E2, R72-E4 WR-01, R72-E14, R72-E17, R72-E18 and R72-03). Immediately after the
input checks' `if code is not None:` seal block, replace the existing v6.7 publish statement and the ledger `try:` /
`except` / R44-06 seal with exactly this shape. R72-E14: the R44-06 seal stays the second `globals()["_seal"](` call in
`_run_opened`, keeps `reason_code=terminal.SVC_RESUME_AUTHORIZATION_REFUSED`, and STAYS INSIDE the `except
store.StoreRefusedError as exc:` handler, because the crash matrix's sited `race` plant keys on the handled exception
type (`install_sited_seal_phantom`: `type(sys.exc_info()[1]).__name__ == "StoreRefusedError"`); a seal after the
handler turned 3 crash-matrix `[race]` nodes red in the planner's first redesign (§ Measured reds). The shape:
`cause = None`; `try:` whose body is (i) `cause = _v67_consumption_refusal(request["run_authorization_id"],
repository_root)` and, when it is not None, `raise store.StoreRefusedError(cause, detail=run_id)` (the entry already
raises a store refusal itself, `_verified_rebuild`'s STORE_LEDGER_NOT_INTACT); (ii) when the id is
V67_RUN_AUTHORIZATION_ID, `cause = SVC_CONSUMPTION_RECORD_EXISTS`, the unchanged
`store.publish_v67_consumption_record(...)` call, then `cause = None`; (iii) the unchanged
`store.publish_consumption(...)` call. The handler: `if cause is None:` the unchanged R44-06 condition (`exc.code !=
store.STORE_RECORD_EXISTS or not globals()["_spent_by_another_run"](...)` -> `raise`) then `cause =
request_contract.SVC_AUTHORIZATION_ALREADY_CONSUMED`; `elif exc.code not in (cause, store.STORE_RECORD_EXISTS):
raise` (any other v6.7 publish refusal stays the tail's exit 33, as at HEAD); then the R44-06 seal with its keyword
set unchanged except `cause_code=cause`. Keep the R44-06 comment and add one line citing R72-E14, CR72-CR-01 and
CR72-WR-01. The `store.append_event(... CONSUMED ...)` follows unchanged. The seal sits in a `StoreRefusedError`
handler, never in a body that catches `Exception` (Design B,
`::test_no_coded_seal_sits_in_a_try_body_that_catches_exception`). Extend the `_run_opened` docstring by one sentence
citing R72-E2, R72-E4, R72-E14, R72-E17 and R72-E18. `run`, `_existing_run` and the duplicate/post-consumption paths
are not edited (R72-03). No other `_seal` call is added, removed or reordered: the count stays 14 and
`tests/test_run_service_crash_matrix.py` is never edited (any red there is a STOP).

Tests (names exact; own root injected through `_own_root` for every v6.7-id run; interruptions through
`pytest.MonkeyPatch.context()` only):
`test_a_resumed_unconsumed_run_is_sealed_blocked_after_the_v67_close` (T-72-75; parametrized over the two argument-root
marker paths with a fixture id plus one v6.7-id own-root-marker case, three nodes; asserts the cause through the stored
terminal record read with `store.read_run`),
`test_a_resumed_fixture_run_ignores_a_close_marker_under_the_own_root` (T-72-75, R72-E18),
`test_a_resumed_v67_run_under_another_root_is_sealed_blocked` (T-72-71, R72-E18),
`test_a_resumed_v67_run_meeting_a_foreign_record_is_sealed_blocked` (T-72-76),
`test_the_loser_of_a_concurrent_v67_start_is_sealed_blocked` (T-72-76),
`test_an_interrupted_consumed_v67_run_still_seals_after_its_record` (T-72-77),
`test_the_consumption_point_close_check_is_load_bearing` (T-72-75: `entry._v67_consumption_refusal` replaced by a
function returning None; the resumed run consumes, so the helper raises AssertionError),
`test_the_foreign_record_seal_is_load_bearing` (T-72-76: through the existing `_leg`, `store.publish_v67_consumption_record`
replaced by the existing `_no_write`; the resumed run consumes instead of sealing BLOCKED, AssertionError),
`test_the_refusal_after_the_probe_is_load_bearing` (T-72-77: `entry._existing_run` replaced by a wrapper that returns
`entry._envelope(reason_code=code)` when the real `_v67_start_refusal` gives a code and otherwise delegates; the
resume is refused, AssertionError).

Run backgrounded: `SCRATCH/72-11-t2-1.txt` the new file with `-s` (three `RED ` lines),
`SCRATCH/72-11-t2-2.txt` `tests/test_run_service_entry_gates.py`, `SCRATCH/72-11-t2-3.txt`
`tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`. Lint both files, then
the line-length regression test. Pre-commit run-service run exactly as Task 1 to `SCRATCH/72-11-t2-rs.txt` (it
includes the 1 crash-matrix file, nothing deselected but the HEAD-blob node); any `^(FAILED|ERROR) ` line is a STOP
before the commit. Commit the two files alone: `fix(72-11): consumption-point checks and a foreign v6.7 record seal
the run BLOCKED at the pinned R44-06 site, resume-side proof (CR72-CR-01, R72-E2, CR72-WR-01, CR72-WR-02, R72-E4,
R72-E14, R72-E17, R72-E18)`; record C72-GAP-CONSUME; audit (two `M`).
  </action>
  <verify>
    Background; summary lines only.
    <automated>for k in 1 2 3; do tail -1 "$SCRATCH/72-11-t2-$k.txt"; done; tail -1 "$SCRATCH/72-11-t2-rs.txt"; grep -cE "^(FAILED|ERROR) " "$SCRATCH/72-11-t2-rs.txt"; grep -oE "RED test_the_[a-z_]+_is_load_bearing AssertionError" "$SCRATCH/72-11-t2-1.txt" | sort -u | wc -l; grep -cE "ImportError|NameError|AttributeError" "$SCRATCH/72-11-red2.txt"; grep -c "cause = _v67_consumption_refusal(request\[\"run_authorization_id\"\], repository_root)" src/hayes_verify/run_service_entry.py; grep -c "cause_code=cause," src/hayes_verify/run_service_entry.py; grep -c 'globals()\["_seal"\](' src/hayes_verify/run_service_entry.py; grep -c "request_contract.SVC_AUTHORIZATION_ALREADY_CONSUMED" src/hayes_verify/run_service_entry.py; git diff --quiet PLAN_BASE HEAD -- tests/test_run_service_crash_matrix.py; echo "CM_DIFF $?"; git show --name-status --format= HEAD</automated>
  </verify>
  <acceptance_criteria>
    - The three summary lines and `72-11-t2-rs.txt` have `passed` and no `failed`/`error`; the `^(FAILED|ERROR) ` count prints `0`; three distinct RED lines; the red2 grep prints `0`.
    - The consumption-call grep prints `1`; `cause_code=cause,` prints `1`; the `_seal` call count prints `14`; the ALREADY_CONSUMED grep prints `2`; `CM_DIFF 0`; `grep -c "except Exception" src/hayes_verify/run_service_entry.py` prints `6`.
    - `--collect-only -q tests/test_v67_consumption_record.py` equals the Task 1 count plus 11 (the marker test has three parameters), and every earlier node id is still collected.
    - C72-GAP-CONSUME name-status: two `M` lines (entry, consumption test file).
  </acceptance_criteria>
  <done>C72-GAP-CONSUME: no unconsumed run consumes after the v6.7 close, a resumed v6.7 run cannot consume under a root that is not its own, a foreign record seals instead of looping on exit 33, all three through the one pinned seal site, and the R72-03 resume side is proven with a leg.</done>
</task>

<task type="auto">
  <name>Task 3: One-to-one path fold and the replay-code documentation (CR72-IN-01, CR72-IN-03; C72-GAP-INFO); post-commit verify set; SUMMARY</name>
  <files>src/hayes_verify/run_service_entry.py, tests/test_v67_run_package.py, .planning/phases/72-amended-package-second-run-refusal-full-suite/72-11-SUMMARY.md</files>
  <read_first>
    - 72-REVIEW.md § CR72-IN-01, § CR72-IN-03; 72-PLAN-RULINGS.md § R72-E6, § R72-E8
    - src/hayes_verify/run_service_entry.py `path_key`, the `REPLAY_FINDING_CODES` tuple, the `replay` docstring's D72-09 paragraph
    - tests/test_v67_run_package.py `OVERLAP_TABLE`, `test_the_overlap_normaliser_treats_win32_equivalent_spellings_as_one_directory`, `_assert_replay_overlap_refused`
  </read_first>
  <action>
IN-01 (R72-E6): in `path_key` replace the final `return (drive.upper(), *(name.upper() for name in kept))` with a
fold through a nested or module-private one-to-one helper: each character `c` becomes `c.upper()` when
`len(c.upper()) == 1`, else stays `c`; applied to the drive and to each kept name. The two `UNC` comparisons above it
are not edited. Reword the docstring's first sentence: upper-cased one character at a time, a character whose upper
form is longer than one character kept as is (an approximation of NTFS's one-to-one upcase table; CR72-IN-01,
R72-E6). In `tests/test_v67_run_package.py` append the row `("C:/s/\u00df", "C:/s/SS/retained", False)` (escape
spelling, ASCII file) after the two R72-07 rows, change `len(OVERLAP_TABLE) == 24` to `25`, and reword the normaliser
test's docstring so it no longer claims to fold "as NTFS does": the R72-07 rows fold through a one-to-one upper case,
and the R72-E6 row shows a one-to-many upper form is not applied.
IN-03 (R72-E8, documentation only): a comment directly above `REPLAY_FINDING_CODES` and one sentence in the replay
docstring's D72-09 paragraph saying the overlap answer reuses REPLAY_RECORDS_UNREADABLE by design (R72-E8), so a
caller cannot tell an overlap from unreadable records by the code alone; the tuple, its order and every `REPLAY_*`
value are unchanged. In `_assert_replay_overlap_refused`'s docstring replace "and reads nothing past the guard" with
a sentence saying no read spy checks what is read, and that disarmed the replay answers REPLAY_CORPUS_MISMATCH
(CR72-IN-03, R72-E8). `tests/test_run_service_replay.py` is not edited.

Run backgrounded: `SCRATCH/72-11-t3-1.txt` `tests/test_v67_run_package.py` with `-s` (the R71-E1 node is not in this
file; 0 failed); lint both files; line-length test. Commit the two files alone: `fix(72-11): one-to-one path fold
and the replay overlap code documented (CR72-IN-01, R72-E6, CR72-IN-03, R72-E8)`; record C72-GAP-INFO (two `M`).

Post-commit verify set, one pytest at a time, run_in_background, `-q -rA -p tests.aa4_suite_netblock`, each to
`SCRATCH/72-11-v<k>.txt`: v1 every `tests/test_run_service_*.py` (39 files, nothing deselected); v2
`tests/test_ems_v2_output_regen.py`; v3 `tests/test_v6_closing_packet.py tests/test_v62_closing_packet.py
tests/test_v67_run_package.py tests/test_v67_consumption_record.py tests/test_riskmvp_fetch.py`; v4
`tests/test_demo1b_consumption_record.py tests/test_ems_v2_decision_reader_purity.py
tests/test_aa4_suite_credential_sweep.py tests/test_lint_line_length_regression.py tests/test_suite_shard_partition.py
tests/test_suite_shard_completeness.py`. Every run 0 failed, except that v3 may show exactly the R71-E1 node
`tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`. Any other
failure is a STOP, reported per node and never repaired here. Then `find .planning -name "v6.7-RISKMVP-*"` prints
nothing; the dispatch check prints `PROBLEMS 0` and `--self-test` `SELF-TEST 70/70`; porcelain equals PORC0.

Write `72-11-SUMMARY.md` (Write tool, LF): the three commits, every summary line verbatim, the RED lines, the
`--collect-only -q` counts before and after for `tests/test_v67_consumption_record.py`,
`tests/test_v67_run_package.py` and `tests/test_run_service_entry_gates.py` (plan 72-09 sums them), the new entry and
store names, the one gate-pin edit with R72-E16, R72-E2/E3/E4/E6/E8/E10 and R72-E14..E18 option selected verbatim,
each in-plan red fix matched to its measured node, the agent picks marked "agent pick (not a ruling)", and the open
items for plan 72-12 (§ Dispatch, Hand-off).
  </action>
  <verify>
    <automated>tail -1 "$SCRATCH/72-11-t3-1.txt"; for k in 1 2 3 4; do tail -1 "$SCRATCH/72-11-v$k.txt"; done; grep -E "^FAILED" "$SCRATCH/72-11-v3.txt"; grep -c "^PASSED tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob$" "$SCRATCH/72-11-v1.txt"; grep -c "\.upper()" src/hayes_verify/run_service_entry.py; ./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt | tail -1; git status --porcelain | wc -l</automated>
  </verify>
  <acceptance_criteria>
    - t3-1, v1, v2 and v4 have no `failed` or `error`; v3's only `FAILED` line, if any, is the R71-E1 node; the HEAD-blob `PASSED` grep prints `1`.
    - `grep -cE "REPLAY_[A-Z_]+: Final" src/hayes_verify/run_service_entry.py` prints `14`; `git diff C72-GAP-CONSUME C72-GAP-INFO -- src/hayes_verify/run_service_entry.py` touches only `path_key`, the comment above `REPLAY_FINDING_CODES` and the replay docstring.
    - `--collect-only -q tests/test_v67_run_package.py` equals its PLAN_BASE count (the row is inside one node).
    - `PROBLEMS 0`; `SELF-TEST 70/70`; porcelain equals PORC0 before the SUMMARY and PORC0 + 1 after it.
  </acceptance_criteria>
  <done>C72-GAP-INFO committed; the whole run-service surface (crash matrix included, unedited), the regen harness and both consumption sweeps are green after the three commits; the SUMMARY records the evidence.</done>
</task>

</tasks>

## Permitted paths (v6.7 dispatch rule)

- src/: `src/hayes_verify/run_service_store.py`, `src/hayes_verify/run_service_entry.py`
- schemas/: none
- tests/: `tests/test_run_service_entry_gates.py`, `tests/test_v67_consumption_record.py`, `tests/test_v67_run_package.py`
- docs/: none
- scripts/: none
- .planning/ (only these): `.planning/phases/72-amended-package-second-run-refusal-full-suite/72-11-SUMMARY.md`

## Dispatch

Executor plan, gap closure, no checkpoint, wave 9 after 72-08, before 72-12 (which edits
`tests/test_v67_consumption_record.py` and `tests/test_v67_run_package.py` after this plan) and before 72-09/72-10.
The dispatch prompt cites `.planning/v6.7-DISPATCH-RULE.md` and states: this PLAN file's sha256, PLANS_COMMIT,
PLAN_BASE, PORC0, SCRATCH, the prefix `72-11-`, 72-REVIEW.md's commit 665129393b, R72-E2, R72-E3, R72-E4, R72-E6,
R72-E8, R72-E10 and R72-E14 .. R72-E18 verbatim (question and option selected), R72-03 and R72-E1 verbatim, and the
agent picks of the objective each marked "agent pick (not a ruling)".
- Never edited: CLAUDE.md, `.gitignore`, `pyproject.toml`, `docs/**` (RUN_PACKAGE.md and WALKTHROUGH.md are plan
  72-12's, R72-E21), `tests/test_v66_run_package.py`, the five R70-03 modules, `scripts/`,
  `src/hayes_verify/run_service_terminal.py` (R72-E17), `src/hayes_verify/aa4_run_record_sink.py`,
  `src/hayes_verify/riskmvp_fetch.py`, `tests/test_riskmvp_fetch.py`, `tests/test_run_service_store_gates.py`,
  `tests/test_run_service_crash_matrix.py` (R72-E14), `tests/suite_shards.json`, every other
  `tests/test_run_service_*.py`, every regen byte-pin candidate; no new `src/hayes_verify/run_service_*.py`; no
  existing test node renamed or removed.
- Never created in the real tree: the v6.7 record and the two v6.7 markers. No test passes or injects the real
  repository root; the own root is injected only as a `tmp_path` directory.
- Test-file constructs: as 72-02 § Dispatch (context-manager targets are `patch`; no `as monkeypatch`, `sys.modules`,
  `globals`, `vars`, `importlib`, `__import__`, `exec`, `eval`; never `demo1b_run`; never `CONSUMPTION` + `.json` or
  `AUDIT` + `.md` as one constant; no new `REPO_ROOT` name; no Phase 15 discovery token; lines at most 100 columns,
  ASCII).
- Hard acceptance: each load-bearing leg is armed green, disarmed AssertionError, restored green, in memory; RED is
  printed from the caught exception's type name and is never ImportError, NameError or AttributeError.
- Forbidden: as 72-02 § Dispatch (bare `python`; `git clean/reset/stash/checkout --/restore/push/merge*/rebase`,
  `commit --amend`, `add -A`, `add .`; `ruff --fix`, repo-wide ruff; the full suite; concurrent pytest; foreground
  pytest over a minute; `--basetemp`; fetch, run, network, token; gsd-sdk tracking helpers; STATE/ROADMAP/REQUIREMENTS
  edits; piped exit codes; heredoc scripts).
- Hand-revert: `SCRATCH/72-11-<name>.before.bytes` with `pathlib.Path.write_bytes` before a commit; a committed step
  is never undone by a git verb (STOP).
- STOP rules: the precondition fails; a pre-registered fact differs; any red outside § Measured reds' in-plan fixes
  and the plan's own new nodes; any entry-gate red other than
  `test_the_entry_first_party_imports_are_exactly_the_allowlist` before its R72-E16 edit; any crash-matrix red; any
  red in a pre-commit run-service run; any v1-v4 outcome change other than R71-E1; any need to touch a file outside
  § Permitted paths.
- Hand-off to 72-12 (recorded in the SUMMARY, not acted on here; R72-E21): `RUN_PACKAGE.md` and `WALKTHROUGH.md` do
  not yet name SVC_OWN_ROOT_NOT_A_REPOSITORY, SVC_REPOSITORY_ROOT_NOT_OWN, the consumption-point BLOCKED seal (reason
  SVC_RESUME_AUTHORIZATION_REFUSED, causes SVC_AUTHORIZATION_EXPIRED / SVC_CONSUMPTION_RECORD_EXISTS /
  SVC_REPOSITORY_ROOT_NOT_OWN / SVC_OWN_ROOT_NOT_A_REPOSITORY) or the v6.7-only own-root binding.
- PORC0 (agent pick, not a ruling): the full porcelain count at Step 0.

<verification>
- The three commits exist; the new nodes pass with six RED lines in total; the `_seal` call count is 14 and the crash
  matrix is unedited and green; the v1-v4 verify set is green (R71-E1 excepted); `PROBLEMS 0`.
</verification>

<success_criteria>
- CR72-CR-01, CR72-CR-02, CR72-WR-01, CR72-WR-02, CR72-IN-01, CR72-IN-03 and the run-service half of CR72-IN-05 are
  closed as ruled (R72-E2..E4, E6, E8, E10, E14..E18), each with its named test (IN-03 by documentation), and no
  existing node changes outcome except the measured in-plan fixes.
</success_criteria>

<output>
Create `.planning/phases/72-amended-package-second-run-refusal-full-suite/72-11-SUMMARY.md` when done.
</output>

<threat_model>
## Trust Boundaries

| Boundary | Description |
|----------|-------------|
| developer `!` run -> run service | `--repository-root` is caller-supplied; the record and markers must not follow it alone |
| run service -> repository `.planning/` | the one write outside the store root (v6.7 id only, own root only) |

## STRIDE Threat Register

| Threat ID | Category | Component | Disposition | Mitigation Plan |
|-----------|----------|-----------|-------------|-----------------|
| T-72-70 | Spoofing | `run`: a second v6.7 run under a copied repository root and a fresh store root (CR72-CR-02); own-root checks leaking to other ids (R72-E15) | mitigate | `tests/test_v67_consumption_record.py::test_a_record_or_marker_under_the_own_root_refuses_a_new_v67_start`, `::test_the_own_root_checks_apply_to_the_v67_id_only` and the leg `::test_the_own_root_clause_is_load_bearing` (Task 1) |
| T-72-71 | Tampering | the v6.7 run writes its record outside the own root, at start or on resume | mitigate | `tests/test_v67_consumption_record.py::test_a_v67_start_is_refused_unless_its_repository_root_is_the_own_root` and `::test_the_v67_root_pin_is_load_bearing` (Task 1); `::test_a_resumed_v67_run_under_another_root_is_sealed_blocked` (Task 2) |
| T-72-72 | Denial of service | a non-editable install derives a root with no `.planning`, so every v6.7 check passes silently (CR72-IN-05) | mitigate | `tests/test_v67_consumption_record.py::test_a_v67_start_is_refused_when_the_own_root_has_no_planning_directory` and `::test_the_own_planning_check_is_load_bearing` (Task 1) |
| T-72-73 | Tampering | the run service and the fetch bind different roots | mitigate | `tests/test_v67_consumption_record.py::test_the_run_service_and_the_fetch_bind_the_same_own_root` (Task 1) |
| T-72-74 | Tampering | a new clause disarmed silently | mitigate | the six legs `::test_the_own_root_clause_is_load_bearing`, `::test_the_v67_root_pin_is_load_bearing`, `::test_the_own_planning_check_is_load_bearing` (Task 1), `::test_the_consumption_point_close_check_is_load_bearing`, `::test_the_foreign_record_seal_is_load_bearing`, `::test_the_refusal_after_the_probe_is_load_bearing` (Task 2), all in `tests/test_v67_consumption_record.py` |
| T-72-75 | Elevation of privilege | an unconsumed run consumes after the v6.7 close (CR72-CR-01) | mitigate | `tests/test_v67_consumption_record.py::test_a_resumed_unconsumed_run_is_sealed_blocked_after_the_v67_close`, `::test_a_resumed_fixture_run_ignores_a_close_marker_under_the_own_root` and `::test_the_consumption_point_close_check_is_load_bearing` (Task 2) |
| T-72-76 | Denial of service | a v6.7 run meeting a foreign record stays open forever on exit 33 (CR72-WR-01) | mitigate | `tests/test_v67_consumption_record.py::test_a_resumed_v67_run_meeting_a_foreign_record_is_sealed_blocked`, `::test_the_loser_of_a_concurrent_v67_start_is_sealed_blocked` and `::test_the_foreign_record_seal_is_load_bearing` (Task 2) |
| T-72-77 | Denial of service | the consumed run can never be sealed because its own record refuses its resume (CR72-WR-02) | mitigate | `tests/test_v67_consumption_record.py::test_an_interrupted_consumed_v67_run_still_seals_after_its_record` and `::test_the_refusal_after_the_probe_is_load_bearing` (Task 2) |
| T-72-78 | Repudiation | the expiry seal's cause equals the authorization-window cause, so the terminal record cannot tell the v6.7 close from a lapsed window | accept | R72-E17 "Reason/cause shape (Rec.)" selects this shape and keeps `run_service_terminal.py` unchanged; the stored terminal record is still pinned by `tests/test_v67_consumption_record.py::test_a_resumed_unconsumed_run_is_sealed_blocked_after_the_v67_close` (Task 2) |
| T-72-79 | Tampering | a test writes the real record or injects the real root as the own root | mitigate | `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record` and `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` (Tasks 1-3, v3, v4), and the Task 3 command `find .planning -name "v6.7-RISKMVP-*"` printing nothing |
| T-72-80 | Tampering | the entry gains a module-location read, an unpinned import or an unpinned seal site | mitigate | `tests/test_run_service_entry_gates.py::test_the_new_modules_discover_nothing_from_file_cwd_or_environment`, `::test_the_entry_closure_reads_no_environment_variable` (unedited pins), `::test_the_entry_first_party_imports_are_exactly_the_allowlist` (one R72-E16 name), and the unedited `tests/test_run_service_crash_matrix.py::test_every_seal_call_site_is_pinned_and_named` and `::test_the_seal_is_referenced_only_at_its_definition_and_the_pinned_call_sites` (R72-E14), in the Tasks 1-2 pre-commit runs and verify run v1 |
| T-72-81 | Denial of service | the one-to-one fold changes an existing overlap answer or a replay code | mitigate | `tests/test_v67_run_package.py::test_the_overlap_normaliser_treats_win32_equivalent_spellings_as_one_directory` (25 rows, Task 3) and the unedited `tests/test_run_service_replay.py` in verify run v1 |
| T-72-21 | Denial of service | an existing run-service test changes outcome | mitigate | the pre-commit runs `SCRATCH/72-11-t1-rs.txt` and `SCRATCH/72-11-t2-rs.txt` and verify run v1 `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock` over the 39 `tests/test_run_service_*.py` (0 failed; `test_every_swept_src_file_matches_its_head_blob` PASSED) and v2 over `tests/test_ems_v2_output_regen.py` |
</threat_model>
