# Phase 65: Governance, Baseline & Carried Debt - Research

**Researched:** 2026-11-26
**Domain:** Python run-service hardening (one module, its tests) plus planning-governance scripts and a governed full-suite baseline. No library, no network, no live run.
**Confidence:** HIGH for code citations (read at HEAD `02126909ad`, source byte-identical to the v6.6 base). MEDIUM for the three predictions marked `[ASSUMED]` or "to be confirmed by the RED run".

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
- **D65-01:** A miscited applicability set at FINISH_SEAL is refused with the existing `terminal.SVC_APPLICABILITY_NOT_BOUND` envelope (exit 34 through `main`'s mapping at `run_service_entry.py:~1854`). Nothing is written, and the consumed run is left unfinished, so a later invocation with the bound set can finish it. No new refusal code is added. FINISH_SEAL does not re-seal, because its terminal record is already durable. That is the difference from VERIFY (seals FAILED) and RESUME (seals BLOCKED). [Selected: "Refuse, exit 34 NOT_BOUND (Recommended)"]
- **D65-02:** The stop covers both FINISH_SEAL arms: `_finishable` and `_finishable_beside_stray_package` (R44-106/R44-110). It is checked once, before either arm is evaluated (`run_service_entry.py:1433` branch). The named test exercises each arm, and an in-memory load-bearing leg shows the clause matters. Per DDEBT-01, no existing refusal code or outcome changes beyond what the test names. [Selected: "Both arms (Recommended)"]
- **D65-03:** Close the bypass with the exact-type predicate, the fix given in 64.1-REVIEW.md: `type(...) is dict` / `type(...) is list`, and the citation read through `dict.get(record, ...)` in `_applicability_bound` (`run_service_entry.py:569`, the review's `:579-592`), matching `_pinned_records_bound`. run() gets no canonicalising transform. Because the same predicate also gates the fresh path (`_INPUT_CHECKS`, `_pre_run_applicability_refusal`) and replay, the plan must name every changed outcome for a subclass input on those paths. The agreement test against the launcher's `_citations_bound` (`tests/test_run_service_entry_sources.py:390-407`) must still pass, or any change to it is named and put to the developer. A named test drives a dict subclass with an overridden `.get` through `run()` and asserts the binding check refuses it. [Selected: "Exact-type predicate (Recommended)"]
- **D65-04:** CR641-I1..I4 are not folded in. They stay carried debt (R641-E2). Phase 65 does only what DDEBT-02 and DDEBT-03 name. [Selected: "None (Recommended)"]
- CR641-W2 (fixed by the requirement and the review; nothing was asked): in `tests/test_run_service_applicability_pin.py:399-408`, the disarmed leg swaps in a counting stand-in that returns True. It asserts that the stand-in was called exactly once with `(records, manifest, fixture_directory)`, that `rebuilt == [1]`, and that `state["package"] == PACKAGE_GOLDEN_PATH.read_bytes()`. The disarm must reach only the `_verified_rebuild` clause, not every `_applicability_bound` call site module-wide. Disarming is in-memory (`pytest.MonkeyPatch()` undone in `finally`), never on disk.
- **D65-05:** The check is one milestone-level script, `.planning/v6.6-DISPATCH-CHECK.py`, and it carries its own self-test with negative controls that show it refuses an out-of-seam path. The plan-checker and executor run it over every v6.6 plan. It is not under `tests/`, so it is not a source edit, it can commit before the baseline, and it does not touch `tests/suite_shards.json`. Each v6.6 plan carries a permitted-paths section, which the check parses. [Selected: "One .planning script (Recommended)"]
- **D65-06:** "Existing file" is judged against a pinned v6.6 base commit, never HEAD: `fdd84a4be9`, the analogue of v6.5's `f46c390cc9`. The check reads only plan text and `git ls-tree` at that base, so later commits cannot turn it red. The planner confirms the base by `git diff --name-only fdd84a4be9 HEAD -- . ':!.planning'` printing nothing, and states the derivation. If that fails, the planner asks the developer; it does not choose another base. [Selected: "Against a pinned v6.6 base (Recommended)"]
- **D65-07:** Seams are appended per phase by ruling. Phase 65 writes the seam for what is known now: Phase 65's own files, and the fixed never-edited set (`demo1a_*`/`demo1b_*`, the DEMO-1A/1B chain, `.gitignore`, the v4.1 consumption record and audit marker, and the first 8091 bytes of CLAUDE.md). Phases 66-69 each append their own seam section to `.planning/v6.6-DISPATCH-RULE.md`, ruled verbatim by the developer, before their first plan. The rule file is append-only. No broad class pre-allowance is granted. [Selected: "Append per phase by ruling (Recommended)"]
- **D65-08:** The order is rule -> pre-register -> baseline -> debt, and `git log` must show it: (1) commit the dispatch rule and the check; (2) commit the expected red set alone, before shard 1: F641's 15 reds, node-level (shard 2 x2, shard 3 x7, shard 5 x3, shard 6 x3, per `64.1-WREG-RESULT.md`); (3) run the full six-shard suite in the background, through `run_in_background` and never in the foreground or inside an executor; read Kernel-Power 506/507 for each shard; commit the node-level record, which follows the format of `64.1-WREG-BASELINE-F.txt`, and its classification; (4) only then commit the DDEBT-01..03 RED tests and fixes. The RED tests are source edits and come after the baseline. [Selected: "Rule -> pre-register -> baseline -> debt (Recommended)"]
- **D65-09:** Divergence is recorded, ruled per test, and its fixes are deferred. Every difference between the baseline and the pre-registered set (a new red, or one of the 15 now passing) is classified, with a Kernel-Power or live `../ems` HEAD cause named where one applies. It goes to the developer at a blocking checkpoint, one test at a time, only to decide whether it joins Phase 66's diagnosis list. Phase 65 fixes no red. [Selected: "Record, rule per test, defer fixes (Recommended)"]

### Claude's Discretion
- How the plans are split, as long as the D65-08 order holds and the baseline plan is run by the orchestrator.
- Whether the FINISH_SEAL test is driven through `run()` in process. Via `main`, `_PINNED_CHECKS` refuses a miscited pinned file first with exit 34, so the in-process route is the reachable one. Record that note.
- Reusing `64.1-WREG-CLASSIFY.py.txt` as the classifier, or adapting it, provided the classifier is committed before shard 1.

### Deferred Ideas (OUT OF SCOPE)
- CR641-I1..I4 (more STOPTEST plants, the `_verified_rebuild` and `_existing_run` docstrings, the I4 note) stay carried debt (D65-04).
- Fixing any baseline red, or any divergence, is Phase 66 (DRED-01), by per-test ruling (D65-09).
- The seams for Phases 66-69 are appended by ruling at each phase (D65-07).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| DGOV-01 | `.planning/v6.6-DISPATCH-RULE.md` records the seam; a committed check asserts every v6.6 plan carries a permitted-paths section and every existing-file path it lists is inside the seam; never-edited set | Section 4 (rule + check design, resolved never-edited paths, self-test controls), OQ2-OQ5 |
| DDEBT-01 | FINISH_SEAL refuses an applicability set that does not bind; named test + in-memory load-bearing leg; no other outcome changes | Section 1 (insertion point, data available, tests that change), OQ1 (35 crash-matrix nodes change) |
| DDEBT-02 | CR641-W1 closed: dict subclass with overridden `.get` cannot pass through `run()` | Section 2 (rewrite, every call site, per-path outcome change, agreement test) |
| DDEBT-03 | CR641-W2 closed: clause-specific disarm, call count, missing assertions | Section 3 (namespace-copy disarm, exact assertions) |
| DREG-01 (baseline half) | Full governed six-shard baseline committed before the first source edit | Section 5 (15 reds verbatim, shard commands, Kernel-Power read, classifier reuse) |
</phase_requirements>

## Summary

Phase 65 touches exactly one source file (`src/hayes_verify/run_service_entry.py`) and one test file for the new and rewritten tests (`tests/test_run_service_applicability_pin.py`), plus planning records and two scripts that live under `.planning/`. Everything else is process: a dispatch rule and check committed first, a pre-registered red set, an orchestrator-run background baseline, then the debt fixes in RED-then-GREEN order.

The most important finding is that D65-02 as locked is **not** outcome-neutral for existing tests. An in-memory rehearsal (a scratchpad plugin that loads a patched copy of `run_service_entry.py` from the scratchpad directory under the real module name; nothing written to the repository) over every `tests/test_run_service_*.py` file shows 35 existing nodes flip from pass to fail, all in `tests/test_run_service_crash_matrix.py`: rows 46, 47 (path `input`) and 101, 102 (path `finish_blocked`) across the matrix's parametrised functions, plus 17 meta-tests that enumerate those paths. Those rows deliberately supply the TEST_ONLY_SEAM applicability records (empty citations, which never bind) on the invocation that finishes a BLOCKED `SVC_APPLICABILITY_NOT_BOUND` record. With the stop in place that invocation is refused with exit 34 instead of finishing BLOCKED with exit 30. DDEBT-01 and Roadmap SC5 both require that any such change is named and put to the developer per test. This must reach the developer before the dispatch rule fixes the Phase 65 seam, because the seam would need to list `tests/test_run_service_crash_matrix.py`.

The rest is mechanical. The exact-type rewrite (D65-03) changes no existing test outcome (all test inputs are plain `dict`/`list` from `copy.deepcopy`/`json.loads`; the launcher agreement test still passes). The CR641-W2 clause-specific disarm has an established in-repo pattern (`_entry_function_without`, an exec'd copy of an entry function in a copied namespace) that fits the requirement better than a module-wide patch. The baseline artefacts from 64.1 are reusable with three pinned constants changed.

**Primary recommendation:** Plan five sequential plans in the D65-08 order (rule+check, pre-register+classifier, baseline run and record, DDEBT RED tests, DDEBT fixes), raise OQ1 (crash-matrix rows) to the developer as a blocking question before the rule is committed, insert the FINISH_SEAL stop as the first statement inside `if action == recovery.FINISH_SEAL:` (`run_service_entry.py:1433`), and do the W2 disarm by exec-ing a copy of `_verified_rebuild` into a namespace snapshot taken at call time with only `_applicability_bound` rebound.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| FINISH_SEAL binding refusal | Library module `run_service_entry._existing_run` (recovery orchestration) | `main` exit mapping (`exit_code_of`) | The module owns recovery actions; `exit_code_of` already maps the code to 34, nothing to add |
| Exact-type citation predicate | Library module `run_service_entry._applicability_bound` | `run_service_request` constants (the wanted triple) | One predicate gates fresh, resume, verify, replay and (new) finish |
| Clause-specific load-bearing leg | Test layer (`tests/test_run_service_applicability_pin.py`) | in-memory exec copy of an entry function | Disarm must be in memory, never on disk |
| Dispatch rule and check | Planning layer (`.planning/`) | git object store at the pinned base | Reads plan text and `git ls-tree` at `fdd84a4be9` only |
| DREG baseline run | Orchestrator session (background process, Windows event log for Kernel-Power) | Planning layer (committed node-level record) | Never in an executor (D40-16) |

## Standard Stack

No new library is installed in this phase. `pip`, `npm`, `cargo` are not used.

### Core
| Component | Version | Purpose | Why Standard |
|-----------|---------|---------|--------------|
| Python (project venv) | 3.12.10 [VERIFIED: `./.venv/Scripts/python.exe --version`] | All commands | CLAUDE.md interpreter binding (T-1-28) |
| pytest (project venv) | pinned in venv | Named tests, shard runs | The repo's only test runner |
| git | 2.56.1.windows.1 [VERIFIED: `git --version`] | `ls-tree`, `rev-list`, `diff` for the check | Check reads git objects only |
| PowerShell `pwsh` | present [VERIFIED: `command -v pwsh`] | Kernel-Power read script | The 64-14 strict script is PowerShell |

### Supporting
| Component | Purpose | When to Use |
|-----------|---------|-------------|
| `scripts/suite_shard_tools.py` | `collect-check`, `union-check` | Pre-run collection check |
| `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` | Run procedure | Baseline plan |
| `64.1-WREG-CLASSIFY.py.txt` (copy) | Node-level classification | Baseline plan |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| `.planning/v6.6-DISPATCH-CHECK.py` (D65-05) | `.py.txt` as in v6.5 | v6.5 used `.py.txt` "to keep it out of pytest collection and out of the lint gate" (62-RESEARCH.md:330). A tracked `.py` under `.planning/` joins the lint gate's ungated surface (OQ2). D65-05 is locked to `.py`, so keep it, but make it lint-clean. |

**Installation:** none.

## Package Legitimacy Audit

No external package is recommended or installed by this phase. Audit table: not applicable.

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Architecture Patterns

### System Architecture Diagram

```
Phase 65 order (D65-08), each arrow is a commit boundary visible in `git log`

 [65-01] rule + check  ->  [65-02] expected red set (alone)  ->  classifier copy (pins expected sha)
        |                           |                                   |
        v                           v                                   v
 .planning/v6.6-DISPATCH-RULE.md   65-WREG-EXPECTED.txt          65-WREG-CLASSIFY.py.txt
 .planning/v6.6-DISPATCH-CHECK.py        (15 PRIOR + 8 NAMED)     (BASELINE = 64.1-WREG-BASELINE-F.txt)
        |
        v   frozen commit F65 = HEAD after the above (no edit/commit until shard 6 + re-runs end)
 [65-03] ORCHESTRATOR: collect-check -> shard n (run_in_background) -> Kernel-Power read -> (D64-13 re-run once)
        |                                          x6, one at a time, `ps` check before each
        v
 classifier(shards, kp, expected, baseline-F) -> 65-RUN-RECORD.md, 65-WREG-RESULT.md, 65-WREG-BASELINE.txt (node level)
        |
        +-- FINDINGS > 0 --> blocking checkpoint, one test per question (D65-09), nothing fixed
        v
 [65-04] RED tests (source edit: tests/test_run_service_applicability_pin.py) --> FAIL on HEAD for the right reason
        v
 [65-05] GREEN: run_service_entry.py  (exact-type predicate; FINISH_SEAL stop) --> named tests pass; 35 crash-matrix nodes
                                                                                    named and put to the developer (OQ1)

run() / _existing_run decision flow at the new stop:
 request -> on-disk state -> recovery.decide -> FINISH_SEAL
        -> [NEW] _applicability_bound(applicability_records, manifest, fixture_directory) is not True
              -> return _envelope(reason_code=SVC_APPLICABILITY_NOT_BOUND)   (exit 34, nothing written, run left open)
        -> build final event -> _finishable OR _finishable_beside_stray_package -> append final event | not_intact (33)
```

### Recommended Project Structure
```
.planning/
├── v6.6-DISPATCH-RULE.md                 # new, append-only after Phase 65 (D65-07)
├── v6.6-DISPATCH-CHECK.py                # new, stdlib only, --self-test
└── phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/
    ├── 65-WREG-EXPECTED.txt              # committed alone before shard 1
    ├── 65-WREG-CLASSIFY.py.txt           # copy of the 64.1 classifier, three pins changed
    ├── 65-WREG-BASELINE.txt              # node-level record, 64.1-WREG-BASELINE-F.txt format
    ├── 65-RUN-RECORD.md, 65-WREG-RESULT.md
    └── 65-WREG-RULINGS.md                # only if FINDINGS > 0
src/hayes_verify/run_service_entry.py     # the only src edit (no new run_service_* module)
tests/test_run_service_applicability_pin.py   # all new and rewritten tests
```

### Section 1: The FINISH_SEAL stop (DDEBT-01)

**Where.** `src/hayes_verify/run_service_entry.py`, `_existing_run`:
- `1433` `if action == recovery.FINISH_SEAL:` opens the branch. `1436-1456` read the terminal record, build the final event and the event name (a `(TypeError, KeyError, ValueError)` there returns `not_intact`). `1459-1463` is `if not (_finishable(...) or _finishable_beside_stray_package(...)): return not_intact`. `1464` `store.append_event` is the only write.
- Put the stop as the **first statement inside the branch** (before `1436`). That is before both arms and before any write, and it matches "checked once, before either arm is evaluated" (D65-02). Placing it between `1456` and `1459` is also before both arms but would let a malformed terminal record answer `not_intact` (33) first; the first-statement placement makes the refusal independent of the record's shape.

**Data available.** At `1433` the function already holds `applicability_records`, `fixture_directory` (parameters, `1260-1261`) and `manifest = chain.manifest_document(manifest_bytes)` (`1348`; `None` returns `not_intact` at `1349-1350`). `_applicability_bound(applicability_records, manifest, fixture_directory)` needs exactly these three. `manifest` is a plain dict decoded from stored bytes.

**How VERIFY and RESUME already do it (the precedent, and the difference).**
- VERIFY: `_verify_inputs_refusal` (`1146-1183`) deliberately does **not** inspect applicability records (docstring `1164-1165`, R48-01). The check is the last clause of the post-build `if not (...)` in `_verified_rebuild` (`1241-1243`); a failure returns None and `_existing_run` seals FAILED interrupted (`1510`). No refusal.
- RESUME: goes to `_run_opened` (`1423`), whose `_first_refusal(_INPUT_CHECKS, ...)` (`1565`) seals BLOCKED with the check's code (`1567-1577`).
- FINISH_SEAL (new): refuse and write nothing, as `_existing_run` already does for `_verify_inputs_refusal` at `1490-1491` (`return _envelope(reason_code=refusal)`).

**Shape to write** (same `globals()[...]` lookup convention, so a test can swap the predicate in memory):
```python
if action == recovery.FINISH_SEAL:
    # D65-01, D65-02: refuse before either arm; nothing is written; the run stays open.
    if globals()["_applicability_bound"](
        applicability_records, manifest, fixture_directory
    ) is not True:
        return _envelope(reason_code=terminal.SVC_APPLICABILITY_NOT_BOUND)
    ...
```
`_envelope` with only `reason_code` has `terminal_state=None` and `submission=None`, so `exit_code_of` (`1839-1863`) reaches `reason == terminal.SVC_APPLICABILITY_NOT_BOUND` at `1853-1858` and returns `EXIT_APPLICABILITY_FILE_REFUSED` (34). `SVC_APPLICABILITY_NOT_BOUND` is already in the unmapped-stop-code sweep's mapped set (no `exit_code_of` edit). The `globals()["..."](...)` form is a string-keyed subscript, so it does not add an entry to the crash matrix's `ENTRY_DYNAMIC_NAME_ACCESS` pin (that pin lists only a bare `globals()` that is not directly subscripted by a string literal; `tests/test_run_service_crash_matrix.py:5833-5900`). [VERIFIED: read]

**Reachability note (record as ruled in Discretion).** Via `main`, `_PINNED_CHECKS` (`225-229`) refuses a miscited pinned file with exit 34 before `run`, and `main` passes `json.loads` output. The stop is defence for in-process `run()` callers; the named test must drive `run()`.

**Residues for the named test (existing helpers, no new helper needed).**
- `_finishable` arm: `tests/test_run_service_resume.py:696-725` shape: `_residue(store_root, repository_root, events=THROUGH["EVALUATING"], ledger="this", package=True, terminal_state="SEALED")`, then `_next(store_root, repository_root, applicability_records=<miscited>)`.
- `_finishable_beside_stray_package` arm: `tests/test_run_service_crash_matrix.py:9445-9456` "finished" legs: `_residue(events=THROUGH["EVALUATING"], ledger="this", package=True, terminal_state="FAILED", reason_code="SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", stopped_at="EVALUATING")`.
- Miscited set: `_miscited_records()` at `tests/test_run_service_applicability_pin.py:352-359` (A1's plant).
- Each leg asserts: `envelope["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND"`, `envelope["terminal_state"] is None`, `entry.exit_code_of(envelope) == 34`, `_target_snapshot(store_root)` unchanged, last event name unchanged (no final event), then the **same residue** with the bound set (`_records()` default of `_run`) finishes (exit 0 for the SEALED arm, 31 for the FAILED arm) to prove "a later invocation with the bound set can finish it".
- In-memory load-bearing leg: `pytest.MonkeyPatch()` undone in `finally`; `disarm.setattr(entry, "_applicability_bound", <counting stand-in returning True>)` makes the miscited set finish (SEALED exit 0 / FAILED exit 31), restored it refuses again. Here the module-wide patch is right: FINISH_SEAL is the only call site on that path. Also assert the stand-in count is 1 (it proves the stop was consulted).
- Add a structural assertion (AST) that the stop's `globals()["_applicability_bound"]` call precedes both `globals()["_finishable"]` and `globals()["_finishable_beside_stray_package"]` in `_existing_run` by source position. This is the named check that enforces "before both arms" (CLAUDE.md threat rule).

### Section 1b: Existing tests that reach FINISH_SEAL and change outcome (measured)

Method [VERIFIED by in-memory rehearsal; repository untouched]: a scratchpad pytest plugin (`-p rehearse65b`, `R65_FINISH=1 R65_EXACT=1`) writes a patched copy of `run_service_entry.py` into the scratchpad directory, loads it as `hayes_verify.run_service_entry` with `__file__` pointing at the copy (so line-number and AST tests agree with the patched text), and the run covers all 38 `tests/test_run_service_*.py` files (1,460 nodes, about 7 minutes in the background). Controls: (a) the same loader with no patch fails 21 nodes (src-sweep and pin tests that read tracked files or HEAD blobs and cannot run against a scratch copy; listed below); (b) an earlier in-place variant that re-`exec`s only `_existing_run` showed rows 46/47/101 failing with the stop and passing without it (13 of 13 each way). Result of the patched run minus the control: **35 newly red nodes, 0 newly green, 0 outside `tests/test_run_service_crash_matrix.py`**:

| Group | Nodes | Why |
|-------|-------|-----|
| Rows 46, 47 (path `input`) x 4 parametrised functions | 8 | `_INPUT_CHECKS` BLOCKED NOT_BOUND seal crashed after `terminal.json` / before `0004-BLOCKED.json`; the next invocation (seam records: TEST_ONLY_SEAM, empty citations) is FINISH_SEAL and is now refused, exit 34, instead of BLOCKED exit 30 |
| Rows 101, 102 (path `finish_blocked`) x 5 parametrised functions | 10 | `_extra_seal_set_up` (`tests/test_run_service_crash_matrix.py:4455-4468`) gives every later invocation the seam records, and for this path the row's own **sealing** invocation is the FINISH_SEAL one, so it is refused before it can reach the crash point |
| `test_every_extra_seal_write_boundary_has_two_rows` and `..._with_the_tree_checked` | 2 | enumerate the `finish_blocked` boundaries |
| `test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[verify_failed, resume, finish_blocked, finish_failed]` | 4 | iterate the extra-seal paths |
| `test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged[input, resume_auth, spent, race, finish, assembly_changed, assembly_refused, bound_changed, package_refused, raised]` | 10 | iterate seal sources including `finish_blocked` |
| `test_the_finish_plant_fires_on_every_finish_seal_state_and_the_sited_ones_do_not` | 1 | plants `_finishable` on the `finish_blocked` residue |

Row node ids (all `tests/test_run_service_crash_matrix.py::`): `test_seal_matrix_rows[46-input-terminal.json-after]` and `[47-input-0004-BLOCKED.json-before]`, and the same two ids for `test_seal_matrix_rows_with_the_next_invocation_tree_checked`, `test_seal_matrix_rows_with_code_classes_and_read_path_checked`, `test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked`; `test_extra_seal_matrix_rows[101-finish_blocked-0004-BLOCKED.json-before]` and `[102-finish_blocked-0004-BLOCKED.json-after]`, and the same two ids for `test_extra_seal_matrix_rows_with_the_tree_checked`, `..._with_the_state_and_both_invocation_trees_checked`, `..._with_code_classes_and_read_path_checked`, `..._with_enumeration_and_the_case_tree_checked`. The other 17 are the meta-tests in the table. Reproduce the row subset with `-k "46-input or 47-input or 101-finish_blocked or 102-finish_blocked"`. The plan should generate the full 35-id list by script from a real RED run, not by hand.

Masked by the loader (the 21 control failures; this rehearsal cannot judge them, so the executor must check them on the real, committed edit): in `test_run_service_command.py` `test_the_command_is_the_one_m_command_of_the_service`; in the crash matrix `test_no_other_src_module_has_unlisted_dynamic_name_access`, `test_no_other_src_module_refers_to_the_seal`, `test_no_other_tracked_src_module_introspects_frames`, `test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals`, `test_no_other_tracked_src_module_reaches_the_entry_first_refusal`, `test_no_other_tracked_src_module_rebinds_an_entry_global`, `test_no_swept_src_file_holds_a_cr_after_crlf_stripping`, `test_no_tracked_src_module_has_dynamic_resolution_reach`, `test_no_tracked_src_module_has_unlisted_dynamic_name_access`, `test_no_tracked_src_module_reaches_the_builtins_unlisted`, `test_the_run_service_import_closure_holds_only_tracked_src`, `test_the_tracked_run_service_files_are_pinned`; in `test_run_service_retained_gates.py` eight src-sweep tests (`test_a_dot_git_target_is_refused_by_all_three_schema_patterns`, `test_every_schema_required_list_is_sorted`, `test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport`, `test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path`, `test_the_request_schema_is_closed_and_has_no_mode`, `test_the_retained_path_gate_is_load_bearing`, `test_the_transport_importer_gate_is_load_bearing`, `test_the_transport_is_byte_unchanged`). By reading, the `globals()["_applicability_bound"]` string-subscript form adds nothing to the `ENTRY_DYNAMIC_NAME_ACCESS` pin (Section 1), but that is a reading until the committed run proves it. Hazard: `test_every_swept_src_file_matches_its_head_blob` fails while a tracked src file differs from HEAD (docstring at `tests/test_run_service_crash_matrix.py:8780-8788`): **commit the src edit before running the crash matrix or any src sweep**.

Why this conflicts with the locked text: D65-02, DDEBT-01 and SC3 say "no existing refusal code or outcome changes beyond what that test names". The stop, placed as D65-02 says, changes the outcome of these 35 nodes. See OQ1 for the options.

### Section 2: `_applicability_bound` exact-type rewrite (DDEBT-02)

**Current predicate** `run_service_entry.py:569-601`: `isinstance(applicability_records, dict)` (`579`), `isinstance(manifest, dict)` (`581`), per record `isinstance(record, dict)` (`589`), `record.get(...)` (`591`), `isinstance(citations, list)`, `len == 1`, `citations[0] != wanted` (`592`), then `sorted(applicability_records)` vs `manifest.get("control_ids")`, then `fixture_run.document_kind_of(...) == PACKAGE_KIND`.

**Rewrite (the review's fix, D65-03):**
```python
if type(applicability_records) is not dict or not applicability_records:
    return False
if not isinstance(manifest, dict):          # unchanged: manifest is decoded from stored bytes or built by chain.manifest_for
    return False
...
for record in applicability_records.values():
    if type(record) is not dict:
        return False
    citations = dict.get(record, "applicability_rule_citations")
    if (type(citations) is not list or len(citations) != 1
            or type(citations[0]) is not dict or citations[0] != wanted):
        return False
```
Order matters: the exact-type loop runs **before** `fixture_run.document_kind_of(applicability_records)` (`601`), because that function (`demo3_fixture_run.py:264-279`) reads `.get("applicability_source")` on each record through `isinstance`. After the loop every record is an exact dict, so its stamp read cannot lie. Do not reorder.

**Every call site and the outcome change for a dict/list SUBCLASS input** (plain dict/list inputs: no change anywhere; `main` passes `json.loads` output, always plain):

| # | Call site (file:line) | Reached by | Subclass outcome before | Subclass outcome after |
|---|----------------------|------------|-------------------------|-------------------------|
| 1 | `_pre_run_applicability_refusal` `:704` (`globals()`), called at `:1795` | fresh `run()` before `submit_request` | proceeds if the subclass otherwise binds | `SVC_APPLICABILITY_NOT_BOUND`, exit 34, nothing written |
| 2 | `_INPUT_CHECKS[0]` `:300`, consumed at `_run_opened` `:1565` | fresh tail and **RESUME** (`:1423`) | proceeds | seals BLOCKED `SVC_APPLICABILITY_NOT_BOUND`, exit 30 (RESUME has no pre-run check, so this seal is the outcome; irreversible) |
| 3 | `_verified_rebuild` `:1241` | VERIFY_PACKAGE_THEN_SEAL | SEALED if it otherwise matches (the CR641-W1 bypass when `.get` lies) | `_verified_rebuild` returns None, seals FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION`, exit 31 |
| 4 | `replay` `:1952` (bare name, SEALED run) | `replay()` | no finding | `REPLAY_APPLICABILITY_NOT_BOUND` |
| 5 | `replay` `:1977` via `_INPUT_CHECKS` (BLOCKED/FAILED run) | `replay()` | derives no stop | `derived = SVC_APPLICABILITY_NOT_BOUND`: a FAILED run replays as `REPLAY_STOP_DIFFERS`; a BLOCKED run with another reason is `REPLAY_STOP_DIFFERS`, with NOT_BOUND it matches |
| 6 | NEW FINISH_SEAL `:1433` | `_existing_run` | n/a | refused, exit 34 |

No existing test passes a subclass to any of these: `grep` for `OrderedDict|defaultdict|(dict)|(list)` over `tests/test_run_service_*.py` finds only `_RecordingEnviron(dict)` (environment, unrelated). [VERIFIED: grep]

**Residual (not in D65-03, flag only).** The loop compares `citations[0] != wanted` with `dict.__eq__`; if a citation *value* is a `str` subclass with a lying `__eq__`, Python tries the subclass's reflected comparison first. `_pinned_records_bound` (`:866-874`) has the same property but only ever sees `json.loads` output. See OQ6; do not fold it in without a ruling.

**Agreement test** `tests/test_run_service_entry_sources.py:373-407`: every record set comes from `_record_set(name)` (`:169-190`), a `copy.deepcopy(PINNED_RECORDS)` or `seam_applicability_records(...)`, so all inputs are plain `dict`/`list`. For plain inputs the exact-type and `isinstance` shapes agree, so `(bound, original) == (entry_value, launcher_value)` still holds for all 5 AGREEING and 3 DIFFERING sets. The test passes unchanged. [VERIFIED by in-memory rehearsal below; to be re-run in the plan] The test's docstring header (`:12-13`) says the copy "agrees with the launcher's original"; after D65-03 it differs on subclass inputs by design. Name that as an intended divergence in the SUMMARY; no edit to the test is needed.

**Named test for SC4** (`tests/test_run_service_applicability_pin.py`): define a record subclass whose `.get` returns the 2.0.3 triple for `"applicability_rule_citations"` while its stored content is miscited; build `records = _pinned_records()` with that class on the last record. Drive `run()` on both paths:
- fresh: `_run(store_root, repository_root, applicability_records=records)` returns `reason_code == "SVC_APPLICABILITY_NOT_BOUND"`, `exit_code_of == 34`, `_files_under(store_root) == []`;
- VERIFY: `_verify_residue` + `_next(..., applicability_records=records)` returns FAILED interrupted via `_assert_interrupted(envelope, state, "EVALUATING")`, `state["names"][-1] == "0007-FAILED.json"`, and the package unchanged.
Load-bearing leg: replace `entry._applicability_bound` in memory by an exec'd copy of its own source with the four `type(...) is` clauses put back to `isinstance` (same `_entry_function_without` mechanism, text replace); the lying subclass then reaches SEALED on VERIFY (the A1/CR641-W1 defect). Restored, it is FAILED interrupted again. Also add one structural test: `_applicability_bound`'s source has no `isinstance` call on `applicability_records`, `record` or `citations` (AST), so the exact-type shape cannot be loosened silently.

### Section 3: CR641-W2 clause-specific disarm (DDEBT-03)

**Current leg** `tests/test_run_service_applicability_pin.py:390-410` (`test_the_verify_applicability_binding_check_is_load_bearing`): `disarm.setattr(entry, "_applicability_bound", lambda *_a, **_k: True)` replaces the name module-wide (`:399-401`). The rebuilt counter and golden-bytes assertion that STOPTEST (`:374-387`) makes are dropped (`_rebuilt` is discarded at `:402`).

**Mechanism: exec a copy of `_verified_rebuild` into a namespace snapshot taken at call time, rebinding only `_applicability_bound`.** `_verified_rebuild` resolves every helper through `globals()[...]` (`:1219-1243`), and a function's `globals()` is the dict it was exec'd into. So:
```python
def _verified_rebuild_with_clause_stood_in(calls: list, stand_in):
    text = Path(entry.__file__).read_text(encoding="utf-8")
    [node] = [n for n in ast.parse(text).body
              if isinstance(n, ast.FunctionDef) and n.name == "_verified_rebuild"]
    source = ast.get_source_segment(text, node)
    code = compile(source, "<65 copy of _verified_rebuild>", "exec")

    def delegate(**keywords):
        namespace = dict(vars(entry))            # snapshot at CALL time, so _count's patches are seen
        namespace["_applicability_bound"] = stand_in
        exec(code, namespace)                    # noqa: S102 -- R44-113 copy pattern
        return namespace["_verified_rebuild"](**keywords)
    return delegate
```
Installed with `disarm.setattr(entry, "_verified_rebuild", delegate)` on a separate `pytest.MonkeyPatch()` undone in `finally`, exactly like the current leg. Every other `_applicability_bound` call site (`:704`, `:1565` via `_INPUT_CHECKS`, `:1952`, the new FINISH_SEAL one) still sees the real predicate, because the real module global is untouched. This is the same R44-113 copy pattern as `tests/test_run_service_retained_gaps.py:587-604` (`_entry_function_without`) and `:725-731`. Pitfall: the namespace **must** be copied inside `delegate` at call time. A snapshot taken when the leg is set up would capture the original `_rebuild_document` and miss `_verify_over_miscited`'s `_count(monkeypatch, "_rebuild_document")` wrapper, so `rebuilt == [1]` would read `[0]`.

**Stand-in:** `def counting(*args, **kwargs): calls.append((args, kwargs)); return True`.

**Assertions the review found missing (64.1-REVIEW.md CR641-W2), in the disarmed leg:**
1. `len(calls) == 1` and `calls[0][1] == {}` (called positionally, as `:1241-1243` does).
2. `calls[0][0][0] is records_object` (identity of the miscited records passed to `_next`), `calls[0][0][1] == chain.manifest_document(state["manifest_bytes"])`, `calls[0][0][2] == CLEAN_DIRECTORY` (the `_run` default fixture directory, `tests/test_run_service_entry.py:305`). This needs `_verify_over_miscited` to accept an optional `records` argument (an additive edit to a helper in the same file) so the test holds the object.
3. `rebuilt == [1]` (the second element returned by `_verify_over_miscited`, currently discarded at `:402`).
4. `state["package"] == PACKAGE_GOLDEN_PATH.read_bytes()` (golden import is already inside STOPTEST at `:380`).
5. Envelope SEALED, `reason_code is None`, `exit_code_of == 0`, `state["names"][-1] == "0007-SEALED.json"` (kept).
6. Clause-specific control: in the same leg, with the real predicate in place for `_pre_run`-style use, assert the stand-in was **not** called from any other site (`len(calls) == 1` already shows it on the VERIFY path; add one extra control that a RESUME over the miscited set, `test_resume_over_miscited_applicability_records_is_blocked_not_bound`, still blocks while the `_verified_rebuild` copy is installed, which proves the disarm did not leak).
7. Optional AST assertion from the review: exactly one `globals()["_applicability_bound"]` call sits inside the `if not (...)` of `_verified_rebuild`, after the `globals()["_rebuild_document"]` call, and none in `_verify_inputs_refusal`. This is the named check for "the clause location".

### Section 4: Dispatch rule and check (DGOV-01)

**Compare the three precedents.**

| | `.planning/v6.5-DISPATCH-RULE.md` (24,018 B) | `64-DISPATCH-CHECK-R2.py.txt` (152,961 B) | `64.1-DISPATCH-CHECK.py.txt` (154,741 B) |
|---|---|---|---|
| Role | rule text: verbatim rulings Q2/Q7/R62-01..03/R63-03/R64-*, the seam list, new-path globs, "Plan section format", stop sentence | check of record for 64: legs D1..D11, strict self-test with a mutant per sub-rule | = R2 with `PLAN_RE` widened to `64.1-NN-PLAN.md`, one mutant, one control |
| "Existing file" | at the **base** `f46c390cc9`, but `base_exists` is fed by per-path `git cat-file -e` (`show_opt` `:350-359`) | same | same |
| HEAD sensitivity | D5/D9 (`git diff` since base over the whole tree) and D1 (rulings pinned by sha) fail at HEAD once later phases edit outside the seam; that is why the 62/63 checks "fail at HEAD" | same | same |
| Parse | `check_plan` `:1328-1427`: exactly one heading line `## Permitted paths (v6.5 dispatch rule)`, then exactly six lines `- src/: `, `- schemas/: `, `- tests/: `, `- docs/: `, `- scripts/: ` (always `none`), `- .planning/ (only these): `; each `none` or backticked paths joined by `, ` (`PATH_LIST_RE` `:289`) | same | same |
| Args | `[--end <rev>] [--self-test]`, validated by `parse_args` `:3010` | same | same |

**Do not copy the 150 KB script.** D65-05 wants a milestone-level check for v6.6. Write a new compact script (target 300-450 lines) that keeps only the D4 per-plan leg, the plan census, the existence-at-base lookup and the self-test; drop D1 (ruling sha pins), D5/D9 (whole-tree-since-base diffs), D7-D11. The rule file carries the rulings; the check enforces the seam. This also makes it HEAD-independent by construction (D65-06).

**Parsing a permitted-paths section** (keep the v6.5 shape, change the heading to `## Permitted paths (v6.6 dispatch rule)`):
1. Census: tracked plans only, `^\.planning/phases/(65|66|67|68|69)(\.[0-9]+)?-[^/]+/[0-9]{2}(\.[0-9]+)?-[0-9]{2}-PLAN\.md$`, from the working tree (or `git show <rev>:path` with `--end`). Phases are `65..69` plus inserted decimals.
2. Per plan: exactly one heading line; the six prefixed lines in order; `scripts/` must be `none`; path form normalised (`PATH_SEGMENT_RE`, no `..`, no leading `/`, no backslash); each path under its line's directory; the union of listed paths equals the frontmatter `files_modified`; the plan cites `.planning/v6.6-DISPATCH-RULE.md`.
3. Existence: one call, `git ls-tree -r --name-only fdd84a4be9` (3,632 paths [VERIFIED]) into a `set`. A listed path **in** the set is an existing file and must be inside the seam of the plan's phase (see below). A listed path **not** in the set is a new path: allowed only under `.planning/` or if the phase's seam section names it; never under the never-edited set; never `src/hayes_verify/run_service_*.py` (crash-matrix name lists, R45-04).
4. Never any `git` call at `HEAD`. Self-test control: run `base_exists` with `git` wrapped by a recorder and assert the only revision argument is the pinned base.

**Seam content for Phase 65 (D65-07 "what is known now").** Existing files Phase 65 may edit, each only when a plan lists it:
- `src/hayes_verify/run_service_entry.py` (DDEBT-01, DDEBT-02)
- `tests/test_run_service_applicability_pin.py` (DDEBT-01..03)
- **conditional on OQ1:** `tests/test_run_service_crash_matrix.py` (rows 46, 47, 101)
- `.planning/` records the plans list. Tracking files (`STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md`) are written by hand by the orchestrator, not by a plan (v6.5 precedent, 64.1-04-PLAN).
New paths for Phase 65: `.planning/v6.6-DISPATCH-RULE.md`, `.planning/v6.6-DISPATCH-CHECK.py`, and the 65 records above. No new `tests/` or `src/` file, so `tests/suite_shards.json` stays untouched (D65-05).

**Never-edited set resolved to real paths at base `fdd84a4be9`** [VERIFIED: `git ls-tree -r --name-only fdd84a4be9`]:
- `src/hayes_verify/demo1a_*.py` (19 files: adoption_manifest, applicability_resolution, assessment_package_writer, checkpoint_ancestry, contracts, control_collectors, control_evaluators, evidence_acquisition, git_reader, platform_evidence_provider, profile_ancestry, profile_approval_gate, profile_conditions, profile_consumption_gate, readonly_proof, reconciliation, repository_evidence_provider, run_entrypoint, target_resolution)
- `src/hayes_verify/demo1b_*.py` (9 files: contracts, evidence_acquisition, github_transport, live_platform_evidence_provider, live_repository_evidence_provider, live_target_resolution, retained_response_replay_provider, retained_response_writer, run)
- "the DEMO-1A/1B chain" is not defined in any ruling text [VERIFIED: grep over rulings, REQUIREMENTS, ROADMAP]. The v6.5 rule resolved the analogous phrase as "the 45 files byte-pinned by `tests/test_run_service_pins.py`, any `demo1a_*`/`demo1b_*` module, the approved profile". Recommended reading (`[ASSUMED]`, see OQ3): the union of
  - the 45 pinned files: `src/hayes_verify/{aa4,demo1a,demo1b,demo2,demo3}_*.py` (43 at base: 8 + 19 + 9 + 2 + 5), `src/hayes_verify/fixture_package_launcher.py`, `schemas/aa4_sealed_run_record.schema.json`;
  - `docs/demo1a/**` (24 files, includes `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`) and `docs/demo1b/**` (12 files);
  - `schemas/demo1a_*.schema.json` (6) and `schemas/demo1b_*.schema.json` (2);
  - `tests/demo1b_acceptance_builder.py`, `tests/demo1b_recorded_github.py`, `tests/demo1b_sealed_package.py`, `tests/fixtures/demo1a/**`, and `tests/test_demo1a_*`/`tests/test_demo1b_*` (69 files). The tests are outside every seam anyway (default deny), so they need no explicit entry; listing them only makes the refusal message sharper.
- `.gitignore`
- `.planning/v4.1-DEMO1B-CONSUMPTION.json` and `.planning/v4.1-MILESTONE-AUDIT.md` (both exist at base). `.planning/milestones/v4.1-MILESTONE-AUDIT.md` is absent at base but is the archived-marker path `tests/test_demo1b_consumption_record.py:341-347` also names; list it as never-created.
- `CLAUDE.md`. See OQ5: the "first 8091 bytes" is a byte property the check cannot see from plan text. Refuse any plan that lists `CLAUDE.md`; the append of the one-run amendment "only when a later milestone opens for the run" (START-RULINGS:137-143) then needs a new seam ruling.
- `evidence/` does not exist at base [VERIFIED], so `evidence/demo1a_runs/` is not an existing-path concern.

**Self-test with negative controls** (in memory, `--self-test`, every case a function of synthetic plan text and a synthetic `base_exists` set; an exception is a FAIL):
1. Positive control: a synthetic Phase 65 plan listing only `src/hayes_verify/run_service_entry.py` and `tests/test_run_service_applicability_pin.py` yields `PROBLEMS 0`.
2. Negative, one per class: a plan listing `src/hayes_verify/demo1a_run_entrypoint.py`; `src/hayes_verify/demo3_fixture_run.py` (pinned set); `docs/demo1a/DEMO_1A_CERTIFICATION.json`; `.gitignore`; `.planning/v4.1-DEMO1B-CONSUMPTION.json`; `.planning/v4.1-MILESTONE-AUDIT.md`; `CLAUDE.md` is each refused by name.
3. Negative: an existing file not in the phase seam (`src/hayes_verify/run_service_store.py`); a new `src/hayes_verify/run_service_new.py`; a new file under `src/` not named by the seam.
4. Shape negatives: no heading; two headings; five lines; a line out of order; `scripts/` not `none`; a path not under its line's directory; a `..` path; listed set != `files_modified`; plan does not cite the rule.
5. Non-vacuity: each never-edited glob matches at least one path in the real base listing (assert the 28/43/24/12/6/2 counts), so a glob that stops matching fails the self-test (the analogue of `test_the_pinned_set_is_enumerated_by_glob_and_is_not_vacuous`).
6. Base-relativity control: recorder around `git` shows only `fdd84a4be9` is used as a revision.
7. Disarm-per-sub-rule strictness as in the v6.5 checks (each sub-rule has a mutant that goes red when only that sub-rule is disarmed in memory): keep it, but at the scale of ~12 sub-rules, not 100.

**Lint hazard for the script (OQ2).** `tests/test_lint_line_length_regression.py:196-231` derives the "ungated" tracked-python surface with `git ls-files -- :(exclude)src/*.py :(exclude)tests/*.py *.py`, and pins `_PINNED_UNGATED_FILE_FLOOR = 137`, `_PINNED_UNGATED_E501_LINE_COUNT = 345`, `_PINNED_UNGATED_E501_FILE_COUNT = 94`. A tracked `.planning/v6.6-DISPATCH-CHECK.py` joins that surface (the floor is a minimum, fine) and must add **zero** E501 lines (limit 100, `pyproject.toml:30`) or the exact pins break. Make it ruff-clean and 100-column-clean before it is committed: `./.venv/Scripts/python.exe -m ruff check .planning/v6.6-DISPATCH-CHECK.py` (single file, never repo-wide) and a `length > 100` scan; after the commit run `tests/test_lint_line_length_regression.py` (shard 3). `tests/test_aa4_suite_lint.py` and `tests/test_aa4_suite_offline.py` walk only `src/hayes_verify` and `tests` [VERIFIED: `_LINT_SEARCH_DIRS`, `_AA4_SUITE_SEARCH_DIRS`], so `.planning/` is outside their walk. `tests/test_aa4_suite_credential_sweep.py` lists `.planning/` as a protected prefix: keep the script free of any token-shaped literal.

**Chicken-and-egg (OQ7).** The Phase 65 plans are written before the check exists. They cannot be checked by it at plan time; plan 65-01 creates it, and its own run over the Phase 65 plans (`PLANS n`, `PROBLEMS 0`) is the first real use. The plan-checker verifies the Phase 65 permitted-paths sections by hand against the rule text, and the SUMMARY of 65-01 records the check's run over all Phase 65 plans.

### Section 5: Baseline (DREG-01 baseline half)

**The 15 F641 reds, verbatim, with shard** (from `64.1-WREG-BASELINE-F.txt`, parsed by shard header; `64.1-WREG-RESULT.md` reports the identical counts 2/7/3/3 and `FINDINGS 0` for F641, so the F641 red set equals this F set) [VERIFIED: awk over the committed file]:

shard-2 (2):
- `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`
- `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`

shard-3 (7):
- `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`
- `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record`
- `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim`
- `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`
- `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`
- `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`
- `tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep`

shard-5 (3):
- `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`
- `tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set`
- `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`

shard-6 (3):
- `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`
- `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`
- `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify`

Environmental causes already recorded: the two `test_demo0_summary` nodes read live `../ems` HEAD (R62-B1; memory "demo0-provenance-reads-live-ems-head"); expect them red again.

**Shard command lines** (identical to the 64.1 run; the file lists are the `# command:` lines of `64.1-WREG-BASELINE-F.txt` at lines 5, 64, 1600, 3224, 4724, 6031, and equal `tests/suite_shards.json`). Print one shard's list: `./.venv/Scripts/python.exe -c "import json; m=json.load(open('tests/suite_shards.json')); print(' '.join(m['shards'][0]['files']))"` (change the index 0..5). The run, from `SUITE-SHARD-PROCEDURE.md` § The six shards:
```
./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml="$SCRATCH/65-shard-<n>.xml" -p tests.aa4_suite_netblock <shard n files> > "$SCRATCH/65-shard-<n>.txt" 2>&1
```
Launched with `run_in_background`, timeout 7200000 ms, one at a time; no selection flag and no `--basetemp` (forbidden by the procedure; `.pytest-temp` is the pinned config location and exists in the tree now, so walk it for a dangling link first). Pre-shard checks before each launch: `ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0 (it printed 0 at research time); `git status --porcelain | wc -l` equals the recorded N0 (268 at research time, equal to F641's 268); `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` exits 0; `ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"` prints 0 (it printed 0). Collection check first: `--collect-only` whole and per shard then `./.venv/Scripts/python.exe scripts/suite_shard_tools.py collect-check --whole ... --shard ...` must print `PROBLEMS 0`, and the six figures must equal the pre-registered `# COLLECTED 57,1534,1627,1498,1305,3374` (the F641 figures; source and tests are byte-identical between F641 `bd3d77e483` and `fdd84a4be9` [VERIFIED: `git diff --name-only bd3d77e483 fdd84a4be9 -- . ':!.planning'` printed nothing]). Frozen commit F65 = the HEAD after the classifier commit; no edit and no commit until the last re-run ends.

**Kernel-Power 506/507 read command** (per shard window, after each shard):
```
pwsh -NoProfile -File "$SCRATCH/65-F/64-14-kp-strict.ps1" "<startLocal MM/dd/yyyy HH:mm:ss>" "<endLocal>" "$SCRATCH/65-kp-<n>.txt"
```
The script is session scratch and is gone: recreate it byte for byte from the fenced text in `.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-14-SUMMARY.md` (heading "`$SCRATCH/64-14-kp-strict.ps1`", lines ~237-285) and verify `sha256 == 44a099662d56057dd93bf41516a71645fc7efef5c7575f815db4905c2e9af0f5` before use (STOP if not). It writes `read ok events <n>`, `read ok events 0`, or `read failed ...`; the classifier accepts a text only if it has exactly one `read ok events <n>` line with n equal to its `Id : 506|507` count (`CLASS.kp_unread`). D64-13: a shard whose KP read has an event, whose output holds `TimeoutExpired`, or that lacks pytest's summary line is re-run alone once; no third run. On a Windows laptop expect Modern Standby (Kernel-Power 506/507, then 109): a process-scoped keep-awake request (SetThreadExecutionState) was held from the 64.1 resumption on; Git Bash may fail to start (exit 5, `add_item`): confirm the output file exists, relaunch from PowerShell via `cmd /c` with raw byte redirection (memory "git-bash-startup-crash-use-powershell").

**Classifier: reuse, with three pins changed.** `64.1-WREG-CLASSIFY.py.txt` (43,547 B) is already parameterised by `EXPECTED_SHA256`, `CARRIED_SHA256` (the empty-carried constant `_sha([])`, unchanged), `BASELINE_SHA256`, and by two real-input paths in `self_test`. Copy to `65-WREG-CLASSIFY.py.txt`; change:
- `BASELINE_SHA256`: keep `b3ebd646de6d40109344cb4ef6eadd5b14d3b4f19a54c9ce895e01361a34e691` (the committed `64.1-WREG-BASELINE-F.txt`, CR-stripped; recomputed and matches [VERIFIED]). It is the reference "before" state for D65-09 divergence (a new red, or one of the 15 now passing).
- `EXPECTED_SHA256`: the sha of the new `65-WREG-EXPECTED.txt` (committed first).
- the self-test's two real-input paths and the usage text.
Expected file format (`parse_expected`): `# ` comment lines, then `<KIND> <node> ## <note>`. KINDS are `CARRIED KEEPOLD ACCEPTED NAMED PRIOR ASK_IF_RED`. Use `PRIOR` for the 15 reds (must stay red; `CLASS.prior_green` is a finding if one passes, which is exactly D65-09's "one of the 15 now passing") and `NAMED` for the eight 64.1 nodes (must pass; carry them from `64.1-WREG-EXPECTED.txt`). Header lines: `# COLLECTED 57,1534,1627,1498,1305,3374`, `# BASELINE: ...`, `# BY CONSTRUCTION: no existing test changes outcome in Phase 65 before the first DDEBT commit`. Any other node red with no baseline is `NO_BASELINE_RED` (a finding, asked per test, B2). Invocation (unpiped, output to scratch): as in `64.1-WREG-RESULT.md` § Classification with `--baseline`, `--expected`, `--shards`, `--shard-kp n=...`, `--collected`, and `--rerun n=...`/`--rerun-kp n=...` where needed. Exit 0 only for `FINDINGS 0`.

**Baseline record.** Node-level, "written by code from pytest's own output via `parse_output`" (header of `64.1-WREG-BASELINE-F.txt`): `# record:`, `# source:` (shard outputs and sha256), then per shard `# run: shard-n`, `# command: ...`, then one `PASSED|FAILED|SKIPPED <node>` line per node, sorted. Write it with a small script that imports `parse_output` from the classifier copy. This file becomes the baseline Phase 69 compares against.

**D65-09 divergence checkpoint.** If `FINDINGS > 0`, write `65-WREG-RULINGS.md` append-only, ask per test through the orchestrator's own `AskUserQuestion` (64.1-04-PLAN question form: one node: `Accept the new outcome / Carry red, named / Stop`, but here the only decision is "joins Phase 66's diagnosis list or not"), record verbatim, fix nothing. The checkpoint is `checkpoint:human-verify`, never auto-approvable (CLAUDE.md).

### Section 6: Hazards from project memory that apply

| Hazard | Applies how | Mitigation to carry into plans |
|--------|-------------|--------------------------------|
| Crash-matrix pins `run_service_*` module names (R45-04) | Phase 65 adds none | The dispatch check refuses a new `src/hayes_verify/run_service_*.py` (self-test control 3); no `_envelope`/code added either |
| In-memory disarm only (memory "classifier-denies-on-disk-disarm-legs") | all load-bearing legs | `pytest.MonkeyPatch()` undone in `finally`; copy-and-exec, never write |
| No in-repo `--basetemp`; background-only full suite; one pytest at a time | baseline | `run_in_background`; the PreToolUse guard denies a second pytest (observed this session: it refused even a `--version` while a run was live) |
| `.gitignore` is a pinned population path | never edited | in the never-edited set; the dispatch check refuses it |
| CRLF / line endings in planning docs | rule file, ROADMAP/REQUIREMENTS ticks | The v6.5 rule is LF (check D6 `b"\r"` refusal). Write new `.planning` files with the Write tool, LF only; never Edit mixed-ending files for tracking (orchestrator does by hand, measuring raw bytes after) |
| Interpreter | all commands | `./.venv/Scripts/python.exe` only. The workflow's own `test_command` in `.planning/config.json` is already venv-bound |
| No `git clean/reset/stash/checkout --`; no repo-wide ruff | executors | Hand-revert path named in every dispatch prompt; lint only the edited files, then `tests/test_lint_line_length_regression.py` |
| Executor watchdog kills foreground pytest >~600 s | crash matrix is 9,884 lines, 696 nodes | Targeted subsets under ~60 s foreground; the whole crash-matrix file and the full run-service set via `run_in_background` |
| Plan tasks hardcode RESEARCH.md line numbers | this file's `file:line` cites | These citations are at HEAD `02126909ad`; any plan-time edit to RESEARCH.md must be line-neutral. Prefer function names in task text, lines as hints |
| Executors substitute ImportError for RED | RED tests | Make "fails for the named reason" a hard acceptance condition: assert the RED run's failure text names `SVC_APPLICABILITY_NOT_BOUND`/the missing refusal, not an `ImportError` |
| Verifier probes values not missing fields | DDEBT acceptance | The named tests assert refusal paths (envelope, exit, store snapshot), and the plan-checker must audit every threat row (memory "plan-checker-samples-threat-rows") |
| `.pytest-temp` leftovers break whole-repo walkers | baseline preconditions | Walk `.pytest-temp` for dangling links before shard 1; do not delete leftovers while a gate runs |

### Anti-Patterns to Avoid
- **Patching `_applicability_bound` module-wide in a "clause-specific" leg.** That is CR641-W2 itself.
- **Taking the namespace snapshot for the exec copy before `_count(...)` runs.** The copy then holds the unwrapped `_rebuild_document`.
- **Checking `existing file` against HEAD in the dispatch check.** Later commits turn it red (the 62/63 failure mode).
- **Adding the stop after the arm check.** Contradicts D65-02 and changes which code a not-finishable run answers.
- **Folding I1..I4 or the str-subclass residual into the same commit.** D65-04.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Disarming one clause in memory | a monkeypatch of the shared name | the `_entry_function_without` exec-copy pattern (`tests/test_run_service_retained_gaps.py:587-604`) with a call-time namespace snapshot | Established R44-113 pattern, no disk write, scoped by `globals()` |
| FINISH_SEAL residues | new residue builders | `test_run_service_resume._residue`, `_next`, `_verify_residue`, `THROUGH`; crash-matrix `finished` legs | Already used by the arms' existing tests |
| Node-level classification | a new classifier | copy of `64.1-WREG-CLASSIFY.py.txt` (three pins) | 20 sub-rules, its own self-test, FINDINGS 0 at F641 |
| Kernel-Power read | ad hoc Get-WinEvent | `64-14-kp-strict.ps1` (sha pinned) | Strict READ form the classifier requires |
| Shard assignment/union | manual file lists | `tests/suite_shards.json` + `scripts/suite_shard_tools.py collect-check/union-check` | Same-suite proof (D40-13) |
| Git existence at the base | per-path `cat-file -e` probes | one `git ls-tree -r --name-only fdd84a4be9` into a set | Smaller, HEAD-independent, no per-path process |

**Key insight:** every mechanism this phase needs already exists in-repo; the work is wiring them in the D65-08 order and refusing to let a new one drift (a second classifier, a second residue builder, a module-wide disarm).

## Runtime State Inventory

Not a rename or migration phase. Omitted.

## Common Pitfalls

### Pitfall 1: The stop changes 35 existing crash-matrix nodes
**What goes wrong:** rows 46, 47, 101 and 102 (and the meta-tests that enumerate them) finish a BLOCKED `SVC_APPLICABILITY_NOT_BOUND` record while supplying the non-binding seam records; with the stop they get exit 34 instead of BLOCKED exit 30.
**Why:** the stop is checked before the stored record is read, and the seam set is the very unbound set that produced that BLOCKED record; for `finish_blocked` the row's own sealing invocation is the FINISH_SEAL one.
**How to avoid:** measure first (the `-k` run above, RED-time), name the 35 nodes in the plan, and put them to the developer before the rule is committed (OQ1).
**Warning signs:** `terminal_state: expected 'BLOCKED', observed '-'` in `seal_row_problems`.

### Pitfall 2: Snapshot-time namespace copy hides the `_rebuild_document` counter
**What goes wrong:** `rebuilt == [0]` in the disarmed leg.
**How to avoid:** copy `vars(entry)` inside the delegate at call time (Section 3).

### Pitfall 3: Reordering the exact-type loop after `document_kind_of`
**What goes wrong:** `document_kind_of` reads `.get("applicability_source")` through `isinstance`, so a lying subclass could still pass the stamp read.
**How to avoid:** keep the loop first; add the AST-order test.

### Pitfall 4: A `.py` under `.planning/` breaks the lint regression pins
**What goes wrong:** one line over 100 columns changes `_PINNED_UNGATED_E501_LINE_COUNT`.
**How to avoid:** ruff on the single file plus a length scan before commit; run `tests/test_lint_line_length_regression.py` after (OQ2).

### Pitfall 5: The pinned CLAUDE.md prefix does not match the committed file
**What goes wrong:** a prefix check against HEAD fails now.
**Why:** `tests/demo3_run_request_draft.py:227` pins `CLAUDE_PREFIX_LENGTH = 8091` and sha `0555b210...`, which is the developer's **uncommitted** 8,091-byte CLAUDE.md (29 lines deleted from the committed 9,477-byte file; "Pending CLAUDE.md checkpoint-entry removal" memory). The first 8,091 bytes of the committed blob hash to `2752cada...`. [VERIFIED: sha256 of both]
**How to avoid:** the dispatch check reads plan text only and refuses any plan listing `CLAUDE.md` (OQ5). Do not build a byte-prefix assertion against HEAD.

### Pitfall 6: Counts drift after new tests
**What goes wrong:** Phase 65's new tests raise the AST floor of shard 6's files; `tests/suite_shards.json` records `collected` 3371 for shard-6 while the F641 collection is 3374 (`# COLLECTED`). `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` is already one of the 15 reds, so this stays hidden until Phase 66.
**How to avoid:** note in the 65 SUMMARY that the manifest is untouched (D65-05) and the collected figures change after the DDEBT commits; Phase 69 re-measures.

## Code Examples

### The disarmed leg (CR641-W2)
```python
# Source: derived from tests/test_run_service_retained_gaps.py:587-604 (R44-113 copy pattern)
calls: list = []
def counting(*args, **kwargs):
    calls.append((args, kwargs))
    return True
disarm = pytest.MonkeyPatch()
try:
    disarm.setattr(entry, "_verified_rebuild", _verified_rebuild_with_clause_stood_in(calls, counting))
    envelope, state, rebuilt = _verify_over_miscited(monkeypatch, tmp_path, records=records)
finally:
    disarm.undo()
assert len(calls) == 1 and calls[0][1] == {}
assert calls[0][0][0] is records
assert calls[0][0][1] == chain.manifest_document(state["manifest_bytes"])
assert calls[0][0][2] == CLEAN_DIRECTORY
assert rebuilt == [1]
assert state["package"] == PACKAGE_GOLDEN_PATH.read_bytes()
assert envelope["terminal_state"] == "SEALED" and envelope["reason_code"] is None
assert entry.exit_code_of(envelope) == 0 and state["names"][-1] == "0007-SEALED.json"
```

### Parsing one plan's section (check)
```python
# Source: adapted from 64.1-DISPATCH-CHECK.py.txt check_plan :1328-1427 (shape kept, legs reduced)
HEADING = "## Permitted paths (v6.6 dispatch rule)"
DIR_PREFIXES = [("- src/: ", "src/"), ("- schemas/: ", "schemas/"), ("- tests/: ", "tests/"),
                ("- docs/: ", "docs/"), ("- scripts/: ", "scripts/"),
                ("- .planning/ (only these): ", ".planning/")]
base = set(subprocess.run(["git", "ls-tree", "-r", "--name-only", BASE], capture_output=True,
                          check=True, cwd=ROOT).stdout.decode().splitlines())
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| 62/63/64 dispatch checks judge the tree since the base at HEAD | v6.6 check reads plan text and `ls-tree` at the pinned base only | D65-06 | Cannot turn red from later commits |
| Disarm by module-wide patch | clause-scoped exec copy | CR641-W2 | Proves the clause, not the whole predicate |
| `isinstance` citation predicate | exact-type | D65-03 | Closes the subclass bypass; matches `_pinned_records_bound` |

**Deprecated/outdated:** `62-DISPATCH-CHECK.py.txt` and `63-DISPATCH-CHECK.py.txt` (fail at HEAD, superseded); `64-DISPATCH-CHECK-R2.py.txt` and `64.1-DISPATCH-CHECK.py.txt` remain the checks of record for v6.5 only.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | "The DEMO-1A/1B chain" means the union listed in Section 4 (45 pinned files, `docs/demo1a/**`, `docs/demo1b/**`, `schemas/demo1[ab]_*`, test helpers). No ruling defines it. | Section 4 | The rule under-protects, or over-refuses a path a later phase needs. Put to the developer with the rule text (OQ3). |
| A2 | The 35 crash-matrix nodes are the complete set of existing nodes that change outcome. Measured over all 38 `tests/test_run_service_*.py` files; 21 nodes are masked by the scratch loader (Section 1b), and files outside `test_run_service_*` were not rehearsed. | Section 1b | A missed node is a surprise at GREEN time; the real committed run decides. |
| A3 | Recommended resolution of OQ1 is option A (edit the next-invocation overrides of rows 46, 47, 101 to supply the bound set). Not measured. | OQ1 | Option A may disturb other pinned crash-matrix properties (tree-checked rows); needs its own RED/GREEN. |
| A4 | The classifier's `PRIOR` kind is the right way to pre-register the 15 reds (must stay red). | Section 5 | If `PRIOR` carries other semantics in the pins, use `CARRIED`; check by running its `--self-test` on the copy. |
| A5 | `.planning/v6.6-DISPATCH-CHECK.py` stays outside `tests/test_aa4_suite_*` walks and is only subject to the lint-regression pins. Verified for the four walkers read; not verified for every sweep in the 9,387-node suite. | Section 4 | A surprise red in the baseline run; the baseline is the right place to find it, and D65-09 handles it. |
| A6 | `ruff` is available in the venv for the single-file check. Not probed (the guard denied probing while a pytest was live). | Section 4 | Use the lint regression test as the authority instead. |

## Open Questions

1. **OQ1 (blocking, before the rule is committed): 35 existing crash-matrix nodes change under D65-02.**
   - Known: the stop refuses the finishing invocation of rows 46, 47, 101 and 102 (exit 34, nothing written) where the matrix expects BLOCKED exit 30 (for 101 and 102, where it expects the invocation to reach its crash point). Measured: 35 nodes newly red, 0 outside the crash matrix.
   - Unclear: whether the developer wants those rows changed or the stop narrowed.
   - Options for the developer: (A, recommended, consistent with D65-02) edit `tests/test_run_service_crash_matrix.py` so the finishing invocation of rows 46, 47, 101 and 102 supplies the bound set while the invocation that builds the BLOCKED NOT_BOUND record keeps the seam set (edit points: `_seal_arguments(..., sealing=False)` and the `finish_blocked` branch of `_extra_seal_set_up`; row 45 and the other `input` rows must keep the seam set, so the change is per row; the 17 meta-tests then follow if the tables they iterate stay equal). The file then joins the Phase 65 seam. (B) amend D65-02: exempt a stored terminal record whose reason is `SVC_APPLICABILITY_NOT_BOUND` from the stop (no test edit, a behaviour narrowing). (C) accept the 35 reds and carry them to Phase 66 (not recommended: breaks "every phase end stays green" practice and SC5).
   - Recommendation: ask the developer through the main session before plan 65-01 fixes the seam. Record the 35 node ids verbatim in the question (generate the list by script from the RED run).

2. **OQ2: `.py` versus `.py.txt` for the check.** D65-05 locks `.planning/v6.6-DISPATCH-CHECK.py`. v6.5 used `.py.txt` to avoid the lint gate. Recommendation: honour D65-05, make the file 100-column-clean and ruff-clean, and run `tests/test_lint_line_length_regression.py` right after the commit. If it goes red, ask the developer before renaming.

3. **OQ3: Definition of "the DEMO-1A/1B chain".** Put the Section 4 resolution to the developer as part of the rule text.

4. **OQ4: ROADMAP goal says the rule records the seam "for all 14 requirements"; D65-07 says 66-69 are appended per phase.** D65-07 is later and locked. The rule should say so explicitly, list 66-69 as "seam to be appended by ruling", and the verifier should read SC1 as "for the requirements known at Phase 65 plus the never-edited set".

5. **OQ5: CLAUDE.md "first 8091 bytes".** Committed CLAUDE.md is 9,477 bytes and its 8,091-byte prefix does not equal the pinned sha. The pin matches the developer's uncommitted working copy. Recommendation: the rule says "the first 8091 bytes of the CLAUDE.md the developer swaps in (sha256 0555b210...)"; the check refuses any plan listing `CLAUDE.md`. Do not assert bytes against HEAD.

6. **OQ6: `str`-subclass residual.** A citation value that is a `str` subclass with a lying `__eq__` could still satisfy `citations[0] != wanted`. Not named by DDEBT-02 or the review; not folded in. Surface to the developer as possible new debt after Phase 65, with a plan-time probe to confirm it before claiming it.

7. **OQ7: the check does not exist when the Phase 65 plans are checked.** Recommendation as in Section 4: manual check at plan time, scripted check as the first act of plan 65-01.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| venv Python | everything | yes | 3.12.10 | none (CLAUDE.md) |
| git | check, baseline | yes | 2.56.1.windows.1 | none |
| base commit `fdd84a4be9` | check | yes, ancestor of HEAD | count 1 | none |
| `pwsh` | Kernel-Power read | yes | present | `powershell.exe` with same script |
| Windows System event log | Kernel-Power | not probed this session | log must cover the window (script returns `log-does-not-cover-window`) | re-read once |
| other venv python processes | baseline | 0 running at probe | n/a | wait |
| `.pytest-temp` | baseline | exists, holds two `test_a_fault_after_the_package*` entries (not inspected for dangling links) | n/a | walk before shard 1 |

**Missing dependencies with no fallback:** none found.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest in the project venv, `-p tests.aa4_suite_netblock` |
| Config file | `pyproject.toml` (pinned basetemp, line-length 100); `tests/suite_shards.json` (manifest) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_run_service_applicability_pin.py` |
| Full suite command | six shards via `SUITE-SHARD-PROCEDURE.md` (orchestrator, `run_in_background`, about 5.5 h); never in an executor |

### Phase Requirements -> Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| DGOV-01 | every v6.6 plan carries a permitted-paths section; every existing path inside the seam; refuses out-of-seam | script self-test + run | `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py --self-test` (last line a pass count) and `... .planning/v6.6-DISPATCH-CHECK.py` (`PROBLEMS 0`) | No, created in 65-01 |
| DGOV-01 | the script is lint-clean and does not move the E501 pins | pytest | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py` | yes |
| DREG-01 (baseline) | six shards, background, Kernel-Power reads, classified, committed before the first DDEBT commit | script + git order | `./.venv/Scripts/python.exe -B <65-WREG-CLASSIFY.py.txt> --self-test`; classifier run last line `FINDINGS 0` or per-test rulings; `git log --format=%H%x09%s` order check | No, created in 65-02 |
| DDEBT-01 | FINISH_SEAL refuses a non-2.0.3 set on both arms; leaves the run open; bound set finishes it | unit/integration, named | `.../pytest -q -p tests.aa4_suite_netblock tests/test_run_service_applicability_pin.py -k "finish"` | No, Wave 0 (`test_finish_seal_over_miscited_applicability_records_is_refused_on_both_arms`, `test_the_finish_seal_applicability_stop_is_load_bearing`, `test_the_finish_seal_stop_precedes_both_arms`) |
| DDEBT-01 | no other outcome changes | existing nodes | the 35 crash-matrix nodes (`-k "46-input or 47-input or 101-finish_blocked or 102-finish_blocked"` plus the 17 meta-tests) and the full run-service set | yes; outcome per OQ1 |
| DDEBT-02 | dict subclass with lying `.get` refused through `run()` (fresh and VERIFY) | named | `... tests/test_run_service_applicability_pin.py -k "subclass"` | No, Wave 0 (`test_a_dict_subclass_with_an_overridden_get_is_refused_through_run`, `test_the_exact_type_check_is_load_bearing`, `test_applicability_bound_uses_no_isinstance_on_its_inputs`) |
| DDEBT-02 | launcher agreement unchanged | existing | `... tests/test_run_service_entry_sources.py -k "agrees_with_the_launcher"` | yes |
| DDEBT-03 | clause-specific disarm, call count 1, `rebuilt == [1]`, golden bytes | named (rewritten) | `... tests/test_run_service_applicability_pin.py -k "load_bearing"` | rewrite of `test_the_verify_applicability_binding_check_is_load_bearing` (Wave 0 for the helper) |

### Sampling Rate
- **Per task commit:** the quick run command above plus `ruff check <edited file>` (single file) and `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_entry_sources.py tests/test_run_service_entry_gates.py` (background if it nears 60 s).
- **Per wave merge:** all `tests/test_run_service_*.py` in the background (1,460 nodes, 38 files, about 7 minutes measured; after the src edit is committed), then `tests/test_lint_line_length_regression.py`.
- **Phase gate:** the Phase 65 baseline is the full-suite evidence; the end-of-milestone full run is Phase 69. The phase does not run a second full suite.

### Wave 0 Gaps
- [ ] `.planning/v6.6-DISPATCH-CHECK.py` and its self-test (DGOV-01)
- [ ] `65-WREG-EXPECTED.txt`, `65-WREG-CLASSIFY.py.txt` (DREG-01)
- [ ] The named DDEBT-01/02 tests and the `_verify_over_miscited(records=...)` additive helper edit, all in `tests/test_run_service_applicability_pin.py`
- [ ] Framework install: none

## Security Domain

`security_enforcement` is not set in `.planning/config.json` (treated as enabled). This phase adds no endpoint, credential or network use; the relevant control is that a mitigation names its enforcing check (CLAUDE.md).

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2/V3 Authentication, Session | no | n/a |
| V4 Access Control | yes (seam enforcement) | the dispatch check, `test_..._refuses_out_of_seam` negative controls |
| V5 Input Validation | yes | exact-type predicate; `type(...) is` assertions |
| V6 Cryptography | no | none added; sha256 pins reuse `chain.sha256_hex` |

### Known Threat Patterns
Each `mitigate` row names its enforcing check, per CLAUDE.md. Names marked (new) are created by a task in the same plan.

| Pattern | STRIDE | Disposition | Enforcing check |
|---------|--------|-------------|-----------------|
| FINISH_SEAL finishes a run over a miscited set | Tampering | mitigate | (new) `test_finish_seal_over_miscited_applicability_records_is_refused_on_both_arms`; load-bearing `test_the_finish_seal_applicability_stop_is_load_bearing`; order `test_the_finish_seal_stop_precedes_both_arms` |
| Dict-subclass `.get` lies past the binding check | Spoofing/Tampering | mitigate | (new) `test_a_dict_subclass_with_an_overridden_get_is_refused_through_run`; `test_the_exact_type_check_is_load_bearing` |
| Load-bearing leg disarms more than the clause (a leg that proves nothing) | Repudiation | mitigate | (rewritten) `test_the_verify_applicability_binding_check_is_load_bearing` asserting `len(calls) == 1`, `rebuilt == [1]`, golden bytes |
| A plan edits an out-of-seam or never-edited file | Tampering/EoP | mitigate | `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py --self-test` negative controls and `... PROBLEMS 0` over the plans |
| The dispatch check silently turns vacuous (glob matches nothing, zero plans) | Repudiation | mitigate | self-test non-vacuity control (counts 28/43/24/12/6/2) and a `PLANS n >= 1` assertion |
| Baseline expected set derived after the fact | Repudiation | mitigate | `git log` order check: the expected-set commit is an ancestor of the first shard's start and the classifier pins `EXPECTED_SHA256` (`CLASS.expected_pin`) |
| Baseline corrupted by Modern Standby or a concurrent pytest | Denial of service | mitigate | `CLASS.kp_unread`, `CLASS.rerun_unjustified`, `CLASS.cut`, `CLASS.collected` in the classifier; the guard hook's one-pytest rule |
| Agent rules on a divergence or approves the baseline checkpoint | Spoofing/Repudiation | mitigate | `checkpoint:human-verify` answered through the orchestrator's own `AskUserQuestion`, never auto-approved; recorded verbatim in `65-WREG-RULINGS.md` (CLAUDE.md human-checkpoint rule) |
| `str`-subclass `__eq__` in a citation value | Tampering | accept (not in DDEBT-02; OQ6) | rationale: unreachable via `main` (`json.loads`), not named by the review; surfaced as possible new debt |

## Rehearsal results

- The loader and plugin are session scratch, not committed: `rehearse65b.py` writes a patched copy of the entry module to a scratch directory and loads it under the real module name. Patches: the FINISH_SEAL stop exactly as in Section 1 and the exact-type rewrite exactly as in Section 2.
- Patched, all 38 `tests/test_run_service_*.py`: 56 failed, 1,404 passed (413 s). Control, same loader, no patch: 21 failed, 1,439 passed (426 s). Difference: 35 nodes red only with the patch, 0 green only with the patch (Section 1b).
- Exact-type rewrite alone (no stop), same loader, all 38 files: 21 failed, 1,439 passed (435 s), the same count as the control, so D65-03 changes no existing run-service test outcome (the 21 are the loader-masked set). Combined with the launcher agreement test passing, the exact-type predicate is outcome-neutral for existing tests; its changes are for subclass inputs only (Section 2 table).
- The launcher agreement test `tests/test_run_service_entry_sources.py::test_the_applicability_check_agrees_with_the_launcher_original` is in neither failure list, so it passes under the patch.

## Sources

### Primary (HIGH confidence)
- `src/hayes_verify/run_service_entry.py` at HEAD `02126909ad` (read; lines cited above)
- `tests/test_run_service_applicability_pin.py`, `tests/test_run_service_entry_sources.py`, `tests/test_run_service_resume.py`, `tests/test_run_service_retained_gaps.py`, `tests/test_run_service_crash_matrix.py`, `tests/test_run_service_pins.py`, `tests/test_lint_line_length_regression.py` (read)
- `.planning/phases/64.1-close-gap-wbind-01-verify-path-citation-binding/` 64.1-REVIEW.md, 64.1-WREG-BASELINE-F.txt, -EXPECTED.txt, -CLASSIFY.py.txt, -RESULT.md, 64.1-RUN-RECORD.md, 64.1-04-PLAN.md, 64.1-DISPATCH-CHECK.py.txt
- `.planning/v6.5-DISPATCH-RULE.md`, `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, `.planning/phases/64-*/64-14-SUMMARY.md` (Kernel-Power script text)
- `.planning/v6.6-MILESTONE-START-RULINGS.md`, `.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md:3006-3031`, `.planning/v6.5-AUDIT-R2-RULINGS.md` § R2-3
- git object store at `fdd84a4be9` (`ls-tree`, `cat-file`, `rev-list`)
- In-memory rehearsal via a scratchpad plugin (repository untouched)

### Secondary / Tertiary
- none (no web or library documentation was needed; no external package is used)

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH, nothing new.
- Architecture (FINISH_SEAL, predicate, disarm): HIGH for placement and call-site enumeration; HIGH for the 35-node measurement (21 nodes masked by the scratch loader); MEDIUM for the OQ1 resolution (A3).
- Dispatch check design: MEDIUM-HIGH; the never-edited resolution is an agent reading (A1).
- Baseline mechanics: HIGH (artifacts re-read, hashes recomputed).
- Pitfalls: HIGH.

**Research date:** 2026-11-26
**Valid until:** until the first v6.6 source edit (the line citations are at HEAD `02126909ad`); re-check function names, not line numbers, after that.
