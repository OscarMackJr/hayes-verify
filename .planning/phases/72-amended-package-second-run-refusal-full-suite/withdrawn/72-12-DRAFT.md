---
phase: 72-amended-package-second-run-refusal-full-suite
plan: 12
type: execute
wave: 10
depends_on: [72-11]
gap_closure: true
files_modified:
  - src/hayes_verify/riskmvp_fetch.py
  - tests/test_riskmvp_fetch.py
  - tests/test_v67_consumption_record.py
  - tests/test_run_service_store_gates.py
  - tests/test_demo1a_profile_boundaries.py
  - tests/test_v67_run_package.py
  - docs/v67_run_package/RUN_PACKAGE.md
  - docs/v67_run_package/WALKTHROUGH.md
  - .planning/phases/72-amended-package-second-run-refusal-full-suite/72-12-SUMMARY.md
autonomous: true
requirements: [RREC-01, RPKG-01, RREG-01]
must_haves:
  truths:
    - "R72-E10 / CR72-IN-05 (fetch half): the fetch refuses with the distinct code FETCH_REPOSITORY_ROOT_REFUSED (exit 3, nothing requested, nothing written) when the `.planning` directory of the root it derives from its own location is not a directory, checked first inside `_consumption_problem`, so after the arguments and before `_output_problem` (tests/test_riskmvp_fetch.py::test_fetch_refuses_when_its_repository_root_has_no_planning_directory); the check is load-bearing in memory (::test_the_fetch_repository_root_check_is_load_bearing)"
    - "R72-E9 / CR72-IN-04: the fetch's close-marker clause alone is load-bearing in memory, V67_CLOSE_MARKER_PATHS patched to () inside a MonkeyPatch.context (::test_the_fetch_close_marker_clause_is_load_bearing), and a dangling close-marker link refuses the fetch (::test_fetch_refuses_on_a_dangling_close_marker_link)"
    - "R72-E4 / CR72-WR-04: v6.7 sweep rule (d) resolves the root by value: a run/main/replay/publish call is flagged when its `repository_root=` keyword, a `**` mapping's `repository_root` entry, or the element after a `--repository-root` string in an argv list (literal or bound name) refers to `__file__`, to a name bound from an expression holding `__file__`, or to one of the spellings REPO_ROOT, REPOSITORY_ROOT, _REPO_ROOT, ROOT; each new plant fires exactly once and is lost with (d) dropped (tests/test_v67_consumption_record.py::test_rule_d_resolves_the_real_root_by_value); the real sweep stays green"
    - "R72-E12 / CR72-IN-07: the v6.7 sweep decodes each swept file strictly inside a try and reports a failure as rule (e) (::test_an_undecodable_source_is_reported_as_rule_e); the swept set is unchanged; a red names untracked offenders apart from tracked ones (::test_the_sweep_message_names_untracked_offenders_apart)"
    - "R72-E7 / CR72-IN-02: every `_remove_temporary` caller name is checked whatever the count; a lone stray caller is refused (::test_a_lone_stray_remove_temporary_caller_is_refused, ::test_the_lone_caller_rule_is_load_bearing); tests/test_run_service_store_gates.py::test_the_no_delete_gate_passes_a_clean_synthetic_store stays green with its expectation unedited; no other store gate turns red"
    - "R72-E4 / CR72-WR-03: the CR71-WR-05 check runs over the real tree, restricted to `git ls-files -z --others --exclude-standard -- src/hayes_verify`, read through `v6_closing_packet._git_out` (R72-E19 "Use _git_out helper (Rec.)"), and to its top-level `*.py` entries (R72-E20 "Top-level only (Rec.)") (tests/test_demo1a_profile_boundaries.py::test_no_untracked_src_module_bypasses_the_fallback, ::test_the_untracked_src_listing_reads_only_src_hayes_verify, ::test_the_untracked_src_check_is_load_bearing)"
    - "R72-E11 / CR72-IN-06: RUN_PACKAGE.md and WALKTHROUGH.md say the record is written 'before acquisition', and the pinned RECORD_WRITE_STATEMENT says the same (tests/test_v67_run_package.py::test_the_package_describes_the_v67_consumption_record, ::test_the_package_says_the_record_is_written_before_acquisition)"
    - "R72-E21 / R72-E15 / R72-E14 / R72-E17: RUN_PACKAGE.md and WALKTHROUGH.md name FETCH_REPOSITORY_ROOT_REFUSED (fetch, exit 3), SVC_REPOSITORY_ROOT_NOT_OWN and SVC_OWN_ROOT_NOT_A_REPOSITORY (run service, exit 35, both committed by 72-11), the own-root binding for the v6.7 id only, and the consumption-point BLOCKED seal (reason SVC_RESUME_AUTHORIZATION_REFUSED, cause SVC_AUTHORIZATION_EXPIRED or SVC_CONSUMPTION_RECORD_EXISTS), through pinned statements whose code strings and exit values are read from the module constants, never written as literals (tests/test_v67_run_package.py::test_the_package_documents_the_root_and_seal_refusals, ::test_the_root_and_seal_statements_are_load_bearing)"
    - "R72-E13 / CR72-IN-08: the draft proofs read the v6.7 drafts from HEAD blobs, as `_v66_text` reads the v6.6 drafts (::test_the_draft_proofs_read_the_committed_drafts)"
  artifacts:
    - path: "src/hayes_verify/riskmvp_fetch.py"
      provides: "FETCH_REPOSITORY_ROOT_REFUSED, V67_PLANNING_DIRECTORY, _repository_root_problem, called first in _consumption_problem"
      contains: "def _repository_root_problem("
    - path: "tests/test_run_service_store_gates.py"
      provides: "SYNTHETIC_REMOVE_TEMPORARY_CALLER, REMOVE_TEMPORARY_CALLER_RULE_ARMED, the per-caller check in record_mutation_problems"
      contains: "REMOVE_TEMPORARY_CALLER_RULE_ARMED"
    - path: "tests/test_v67_consumption_record.py"
      provides: "rule (d) by value, strict decode as rule (e), the offender message, the IN-02 tests"
      contains: "def test_rule_d_resolves_the_real_root_by_value("
    - path: "tests/test_demo1a_profile_boundaries.py"
      provides: "UNTRACKED_SRC_LISTING_ARGS, _untracked_src_module_names, the real-tree WR-03 test"
      contains: "def test_no_untracked_src_module_bypasses_the_fallback("
    - path: "tests/test_v67_run_package.py"
      provides: "_draft_bytes from HEAD blobs; RECORD_WRITE_STATEMENT 'before acquisition'; FETCH_ROOT_STATEMENT, OWN_ROOT_STATEMENT and SEAL_STATEMENT appended to CONSUMPTION_STATEMENTS (R72-E21)"
      contains: "def test_the_package_documents_the_root_and_seal_refusals("
    - path: "docs/v67_run_package/RUN_PACKAGE.md"
      provides: "§ Consumption record names the fetch root refusal, the v6.7-only own-root binding and the consumption-point seal (R72-E21)"
      contains: "FETCH_REPOSITORY_ROOT_REFUSED"
    - path: "docs/v67_run_package/WALKTHROUGH.md"
      provides: "steps 4 and 7 name the same (R72-E21)"
      contains: "SVC_REPOSITORY_ROOT_NOT_OWN"
  key_links:
    - from: "riskmvp_fetch._consumption_problem"
      to: "riskmvp_fetch._repository_root_problem"
      via: "first statement of _consumption_problem, looked up as a module global at call time"
      pattern: "_repository_root_problem\\(\\)"
    - from: "tests/test_riskmvp_fetch.py::recorded_fetch"
      to: "riskmvp_fetch.V67_PLANNING_DIRECTORY"
      via: "monkeypatch.setattr to the fixture's temporary home, beside the record and marker paths"
      pattern: "\"V67_PLANNING_DIRECTORY\""
    - from: "tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record"
      to: "v67_reach_problems"
      via: "raw bytes of every rglob-swept file; undecodable bytes reach rule (e)"
      pattern: "read_bytes\\(\\)"
    - from: "tests/test_demo1a_profile_boundaries.py::test_no_untracked_src_module_bypasses_the_fallback"
      to: "untracked_fallback_bypasses"
      via: "called with `_untracked_src_module_names` as its population"
      pattern: "untracked_fallback_bypasses\\(_untracked_src_module_names"
    - from: "tests/test_v67_run_package.py::OWN_ROOT_STATEMENT"
      to: "run_service_entry.SVC_REPOSITORY_ROOT_NOT_OWN"
      via: "f-string interpolation of the module constant committed by 72-11, never a literal code name"
      pattern: "entry\\.SVC_REPOSITORY_ROOT_NOT_OWN"
---

<objective>
Gap closure for the Phase 72 code review (72-REVIEW.md, 665129393b), before the suite (D72-10, D72-11). It covers
exactly CR72-WR-03 and CR72-WR-04 (R72-E4, option selected verbatim "Fix all 4 in gap plan (Rec.)", whose option
text reads "WR-03 applies the check to untracked src/hayes_verify only; WR-04 widens rule (d) with plants"),
CR72-IN-02 (R72-E7 "Fix (Recommended)"), CR72-IN-04 (R72-E9 "Fix (Recommended)"), the FETCH half of CR72-IN-05
(R72-E10 "Fix both sides (Recommended)"; the run-service half is plan 72-11's), CR72-IN-06 (R72-E11 "Fix
(Recommended)"), CR72-IN-07 (R72-E12 "Fix (Recommended)") and CR72-IN-08 (R72-E13 "Fix (Recommended)"). WR-03's git listing is
ruled by R72-E19 (option selected verbatim "Use _git_out helper (Rec.)") and its scope by R72-E20 ("Top-level only
(Rec.)"). The package documents for the new codes are ruled by R72-E21 ("Document in 72-12 (Rec.)"), whose option
text reads "72-12 adds the new codes, the v6.7 own-root binding and the consumption-point seal to RUN_PACKAGE.md and
WALKTHROUGH.md, with pinned statements in test_v67_run_package.py." The documented facts follow R72-E15 ("v6.7 id
only (Recommended)": the own-root checks apply to the v6.7 id only; the argument-root refusals stay for every id),
R72-E14 ("Redesign via pinned site (Rec.)") and R72-E17 ("Reason/cause shape (Rec.)"). Each ruling
covers only the finding its question named. CR72-CR-01, CR72-CR-02, CR72-WR-01, CR72-WR-02, CR72-IN-01, CR72-IN-03
and the run-service half of CR72-IN-05 are plan 72-11's and are not touched here.

**Dispatch precondition (hard).** Plan 72-11 has executed: `.planning/phases/72-amended-package-second-run-refusal-full-suite/72-11-SUMMARY.md`
exists at HEAD, and `72-09-SUMMARY.md` does not. 72-PLAN-RULINGS.md at HEAD holds `## R72-E2 .. R72-E13` and
`## R72-E14 .. R72-E21` with the selected options above. The run-service codes the R72-E21 statements name are
committed by 72-11 and absent at the planning HEAD: at dispatch, `git grep -c "^SVC_REPOSITORY_ROOT_NOT_OWN: Final"
HEAD -- src/hayes_verify/run_service_entry.py` and `git grep -c "^SVC_OWN_ROOT_NOT_A_REPOSITORY: Final" HEAD --
src/hayes_verify/run_service_entry.py` each print `...:1`, and
`./.venv/Scripts/python.exe -B -c "from hayes_verify import run_service_entry as e; print([e.exit_code_of({'reason_code': c}) for c in (e.SVC_REPOSITORY_ROOT_NOT_OWN, e.SVC_OWN_ROOT_NOT_A_REPOSITORY)])"`
prints `[35, 35]`. A missing constant or another exit is a STOP. 72-11-SUMMARY.md must record that the own-root
checks apply to the v6.7 id only (R72-E15) and that the consumption-point seal has reason
SVC_RESUME_AUTHORIZATION_REFUSED with cause SVC_AUTHORIZATION_EXPIRED or SVC_CONSUMPTION_RECORD_EXISTS (R72-E14,
R72-E17); if it records otherwise, STOP, because the pinned statements would misdescribe the code. The dispatch
prompt quotes R72-E4, R72-E7, R72-E9, R72-E10, R72-E11, R72-E12, R72-E13, R72-E19, R72-E20 and R72-E21 verbatim
(question and option selected), and the options selected of R72-E14, R72-E15 and R72-E17. The executor checks all
of it in Step 0 of Task 1 and STOPs if any part fails.

Agent picks (not rulings), each marked so in the SUMMARY. The first draft's P2, P5 and P6 are now developer rulings
(R72-E21, R72-E20, R72-E19). They keep their slots below so the numbering holds, but they are labelled as rulings
and are never called agent picks:
- (P1) The fetch code name `FETCH_REPOSITORY_ROOT_REFUSED`, the constant `V67_PLANNING_DIRECTORY`, and the
  function `_repository_root_problem`, called as the first statement of `_consumption_problem`. That is "after
  argument parsing, before `_output_problem`" (the 72-03 placement). Its detail is `the repository root has no
  .planning directory`, with no path. The `recorded_fetch` fixture redirects the constant to its temporary home.
- (former P2; now ruled by R72-E21, "Document in 72-12 (Rec.)") The package documents name the new fetch code, the
  two new run-service codes, the v6.7-only own-root binding and the consumption-point seal, through three new pinned
  statements (P10). The pinned FETCH_STATEMENT is left unchanged.
- (P3) IN-02 admits the synthetic store's one caller through a separate constant, SYNTHETIC_REMOVE_TEMPORARY_CALLER
  = "publish". R72-E7's question gives this as its example: "allowing the synthetic store's own caller there".
  REMOVE_TEMPORARY_CALLERS stays the R72-E1 pair, and the 2+ rule still requires that pair only. A named test proves
  the real store defines no function of the synthetic name. The rule's on/off switch is the module flag
  REMOVE_TEMPORARY_CALLER_RULE_ARMED, in the store-gate file's existing `*_ARMED` style. The IN-02 tests live in
  tests/test_v67_consumption_record.py beside 72-02's allowlist test. No MUTATION_PLANTS row is added, so the
  store-gate collect count does not move.
- (P4) WR-04 resolves the root by value, using the "or" form of the review's fix text. The rule flags names bound
  from a `__file__` expression and inline `__file__` expressions, plus four spellings
  (REPO_ROOT, REPOSITORY_ROOT, _REPO_ROOT, ROOT). An attribute named by a spelling also counts, because a
  cross-module binding cannot be resolved. Covered call shapes: the `repository_root=` keyword, a `**` dict
  literal, a `dict(...)` call, or a name bound to either, and the element after `--repository-root` in a list or
  tuple, literal or bound to a name. The rule does not use the review's first form, "flag unless tmp_path/_case".
- (former P5; now ruled by R72-E20, "Top-level only (Rec.)") The WR-03 population is the top-level `*.py` entries, other than `__init__.py`, that
  `git ls-files -z --others --exclude-standard -- src/hayes_verify` lists directly under `src/hayes_verify/`. This
  is `_MODULE_DIR`'s scope, which is also the tracked population's. The ten subpackage entries under
  `evaluator_families/` are outside both.
- (former P6; now ruled by R72-E19, "Use _git_out helper (Rec.)") The git listing goes through `v6_closing_packet._git_out` (precedent: tests/test_v61_closing_packet.py
  imports `v6_closing_packet as packet46` and calls `packet46._git_out`). The reason is that
  tests/test_demo1a_profile_boundaries.py carries `demo1b_run` in a string constant, and v4.1 sweep rule (l) bans
  `subprocess` in such a file. The file never names `subprocess`.
- (P7) IN-07's rule (e) accepts raw bytes. `v67_reach_problems` takes `dict[str, str | bytes]`: bytes are decoded
  strictly in a try, and undecodable bytes reach every rule as bytes. Rules (a) to (d) return `[]` for any
  non-AST input, and rule (e) reports `(e) <name>: undecodable`. A new pure helper `v67_offender_message(offenders,
  tracked)` builds the failure text.
- (P8) Threat IDs T-72-120..T-72-138 start well above plan 72-11's range (T-72-70..T-72-81 when measured), to avoid a collision.
- (P9) IN-08 makes `_draft_bytes` read `packet46.blob_at(REPO_ROOT, "HEAD", "docs/v67_run_package/<name>")` and
  return None on the OSError `_git_out` raises for an absent blob.
- (P10) The R72-E21 wording and placement. Three constants, FETCH_ROOT_STATEMENT, OWN_ROOT_STATEMENT and
  SEAL_STATEMENT (texts in Task 3), are appended to CONSUMPTION_STATEMENTS as indices 5-7, so the existing D72-07
  test and leg cover them as well. RUN_PACKAGE.md takes them as bullets in § Consumption record; WALKTHROUGH.md takes
  FETCH_ROOT_STATEMENT in step 4 and the other two in step 7.

Output: commits C72-12-FETCH, C72-12-SWEEP, C72-12-TREE and C72-12-DOCS, plus `72-12-SUMMARY.md`.
</objective>

<execution_context>
@$HOME/.claude/get-shit-done/workflows/execute-plan.md
@$HOME/.claude/get-shit-done/templates/summary.md
</execution_context>

<context>
@CLAUDE.md
@.planning/v6.7-DISPATCH-RULE.md
@.planning/phases/72-amended-package-second-run-refusal-full-suite/72-CONTEXT.md
@.planning/phases/72-amended-package-second-run-refusal-full-suite/72-REVIEW.md
@.planning/phases/72-amended-package-second-run-refusal-full-suite/72-PLAN-RULINGS.md
@.planning/phases/72-amended-package-second-run-refusal-full-suite/72-11-SUMMARY.md
</context>

## Pre-registered facts (planner-measured at HEAD 8152f33b25dc08ef874c928e488ac422f4940662; function names are the anchors, line numbers informational)

Fact sets (F1) to (F3) are files plan 72-11 does not list. Fact set (F4) covers files plan 72-11 also edits, so the
executor re-measures it at dispatch, after 72-11's commits. A difference in (F1)-(F3) is a STOP. In (F4), only a
difference that removes a named anchor is a STOP.

- (F1) `src/hayes_verify/riskmvp_fetch.py` has 922 lines. It holds `REPOSITORY_ROOT = Path(__file__).resolve().parents[2]`
  (~:154) and `V67_CONSUMPTION_RECORD_PATH`/`V67_CLOSE_MARKER_PATHS` built from it (~:155-161). `_consumption_problem()`
  (~:699) checks the markers (`exists() or is_symlink()`) and then the record. `main` calls it right after
  `_parse_arguments` and before `_output_problem`. There are 13 `FETCH_*` codes (:137-149) and `EXIT_REFUSED = 3`.
  `git grep -c "FETCH_REPOSITORY_ROOT_REFUSED" -- src tests docs` prints nothing.
- (F1) `tests/test_riskmvp_fetch.py` has 2341 lines. `recorded_fetch` (~:136) redirects `V67_CONSUMPTION_RECORD_PATH`
  and `V67_CLOSE_MARKER_PATHS` to `tmp_path_factory.mktemp("v67guard")`. The helpers `_guard_name`,
  `_guard_problem`, `_assert_guard_refused`, `_assert_record_refused`, `_run`, `_argv_for` and `_outs` exist, and
  so does the leg `test_the_fetch_consumption_refusal_is_load_bearing`, which disarms the whole function. No test
  pins the set of `FETCH_*` codes (grep).
- (F1) Symlink creation works on this machine (planner probe: `os.symlink` to an absent target gave `is_symlink()`
  True and `exists()` False).
- (F2) `tests/test_demo1a_profile_boundaries.py` has 1702 lines. It names `demo1b_run.py` in a string constant (~:1531),
  so v4.1 sweep rule (l) applies to it. It imports no `subprocess` and no `v6_closing_packet`.
  `untracked_fallback_bypasses(outside_glob, tracked_names, bypasses_of)` (~:1141) is called only with stubs. Its
  docstring and that of `test_the_outside_glob_routing_exemptions_are_the_measured_set` say it is not run over the
  real worktree. No other file references `untracked_fallback_bypasses`.
- (F2) `git ls-files --others --exclude-standard -- src/hayes_verify` lists 11 entries: 10 under
  `src/hayes_verify/evaluator_families/` and 1 top-level module. `_fallback_bypasses(_MODULE_DIR, <that one>)` is
  `[]`, and `untracked_fallback_bypasses()` with defaults is `[]` (planner script
  `C:/Users/OMack/AppData/Local/Temp/claude/s/108095367919/scratchpad/p72/72-12p-wr03.py`). These are the
  developer's untracked files. If the count differs at dispatch, record it. If a bypass is listed, STOP.
- (F3) `tests/test_run_service_store_gates.py` has 4009 lines. `REMOVE_TEMPORARY_CALLERS` (~:109) is
  `{"_publish_exclusive", "publish_v67_consumption_record"}`. `record_mutation_problems` (~:937) checks caller
  names only under `elif len(remove_calls) > 1 and (...)` (~:1010). `_CLEAN_STORE` (~:1133) has one caller,
  `publish`. `::test_the_no_delete_gate_passes_a_clean_synthetic_store` (~:1641) asserts `== []`. Existing flags
  use the form `<NAME>_ARMED: Final = True`.
- (F3) Planner scan (`.../p72/72-12p-in02.py`) over every `*_PLANTS` table text, alone and appended to
  `_CLEAN_STORE`: only the MUTATION_PLANTS row `second_remove_temporary_call` holds a `_remove_temporary` caller
  outside `REMOVE_TEMPORARY_CALLERS | {"publish"}` (its caller is `extra`). Its expectation is checked by
  membership (`expected in problems`), so the new problem does not break it.
- (F3) Regen byte-pin: none of the eight edited non-planning paths is in `candidate_paths` (19 candidates, computed
  by `.../p72/72-12p-candidates.py`) or in `64-WOUT-EDITS.json`. No other test pins the bytes of the two package
  documents (grep).
- (F4, re-measured at dispatch) In `tests/test_v67_consumption_record.py`, `_rule_d` matches only `REAL_ROOT_NAME`
  (`"REPO_" + "ROOT"`) as a `Name`/`Attribute` on the `repository_root` keyword. `RUN_CALL_NAMES` is run, main,
  replay and the publish name. `V67_RULES` has 5 rules. `test_no_test_writes_the_real_v67_record` reads
  `read_text(encoding="utf-8")` over `_swept_names_by_rglob()`. `test_each_v67_sweep_rule_is_load_bearing` holds an
  `also` tuple. `test_the_remove_temporary_allowlist_admits_only_the_two_named_callers` asserts
  `_problems_of(tmp_path, "clean", _CLEAN_STORE) == []`.
- (F4) Planner prototype of the widened rule (d) (`.../p72/72-12p-ruled.py`): over the 363 rglob-swept files at HEAD
  it gives 0 hits. Each of six plants fires once: the REPOSITORY_ROOT keyword, inline `Path(__file__)...`, a name
  derived from `__file__`, a main argv literal, a main argv bound name, and a `**` dict. Neither clean shape (a
  tmp_path keyword, a tmp_path argv) fires. All 363 files decode as strict UTF-8, and 13 untracked `tests/**/*.py`
  exist. Re-run the prototype at dispatch. Any hit outside the sweep's home is a STOP.
- (F4) `tests/test_v67_run_package.py`: `_draft_bytes` reads `PACKAGE_DIR / name` from disk; `_v66_text` reads
  `packet46.blob_at(REPO_ROOT, "HEAD", ...)`; `RECORD_WRITE_STATEMENT` holds `before any target read`. Each of
  RUN_PACKAGE.md (§ Consumption record), WALKTHROUGH.md (step 6) and the test holds `before any target read` exactly
  once (re-measure; a count other than 1 is a STOP).
- (F5, planner-measured at d2a74c3882) `git grep -c "SVC_REPOSITORY_ROOT_NOT_OWN\|SVC_OWN_ROOT_NOT_A_REPOSITORY"
  HEAD -- src tests docs` prints nothing: both codes are committed by 72-11 (72-11 draft: constants beside
  `V67_RUN_AUTHORIZATION_ID` in run_service_entry.py, string values equal to their names, added to the exit-35 tuple
  of `exit_code_of`). Present now: `entry.SVC_AUTHORIZATION_EXPIRED`, `entry.SVC_CONSUMPTION_RECORD_EXISTS`,
  `entry.EXIT_RUN_BLOCKED` (30), `entry.EXIT_ARGUMENTS_REFUSED` (35), `terminal.SVC_RESUME_AUTHORIZATION_REFUSED`
  (run_service_terminal.py), and `exit_code_of` maps a bare `{"reason_code": c}` envelope through its exit-35 tuple.
  `CONSUMPTION_STATEMENTS` has 5 entries; `RSA_V67_ID` is defined in tests/test_v67_run_package.py. RUN_PACKAGE.md §
  Consumption record and WALKTHROUGH.md steps 4, 6 and 7 name none of the three new codes and no own-root binding or
  seal. The 72-11 draft records this gap as its hand-off to 72-12.
- (F4) The dispatch check prints `PROBLEMS 0` at HEAD; porcelain is 266 lines (re-measured as PORC0 at dispatch).
- Collect counts (`--collect-only -q`) of the five edited test files are not planner-measured: another pytest
  held the one-pytest slot for the whole planning window. The executor records them in Task 1 Step 0 (before)
  and in the SUMMARY (after); plan 72-09 sums them.

<tasks>

<task type="auto" tdd="true">
  <name>Task 1: Fetch repository-root refusal (IN-05 fetch half) and the close-marker clause leg plus dangling link (IN-04) (C72-12-FETCH)</name>
  <files>src/hayes_verify/riskmvp_fetch.py, tests/test_riskmvp_fetch.py</files>
  <read_first>
    - 72-REVIEW.md § CR72-IN-04, § CR72-IN-05; 72-PLAN-RULINGS.md § R72-E9, § R72-E10
    - src/hayes_verify/riskmvp_fetch.py: the `FETCH_*` constants, `REPOSITORY_ROOT` and the two v6.7 path constants with their comment, `_consumption_problem`, `main`, the module docstring
    - tests/test_riskmvp_fetch.py: `recorded_fetch`, `_Recorded`, `_run`, `_argv_for`, `_outs`, `_listing`, `_guard_name`, `_guard_problem`, `_assert_guard_refused`, `_assert_record_refused`, and every test from `test_fetch_refuses_when_the_v67_consumption_record_exists` to the end of the file
    - tests/test_v67_consumption_record.py `test_the_fetch_and_the_run_service_name_the_same_record_and_markers` (it must stay green)
  </read_first>
  <behavior>
    - With `V67_PLANNING_DIRECTORY` pointing at an absent path, a fetch is refused with exactly the lines `refusal: FETCH_REPOSITORY_ROOT_REFUSED` and `detail: the repository root has no .planning directory`, exit 3, empty stderr, no request and no output written. This holds even with a close marker and the record also present (the root check comes first).
    - Inside `recorded_fetch`, `_guard_problem()` is None (the fixture points the constant at its existing temporary home).
    - Disarmed in memory (`_repository_root_problem` replaced by `lambda: None` inside `pytest.MonkeyPatch.context() as patch`), the root-refusal helper raises AssertionError; restored, it passes.
    - With a close marker written and `V67_CLOSE_MARKER_PATHS` patched to `()` in memory, the marker-refusal helper raises AssertionError; restored, it passes.
    - A close marker that is a dangling symbolic link (each of the two slots) refuses the fetch with FETCH_AUTHORIZATION_EXPIRED, detail `the v6.7 close marker exists: <name>`.
  </behavior>
  <action>
Step 0. Confirm the dispatch precondition (objective), including the two run-service constants committed by 72-11
and their exit 35 (missing = STOP, per R72-E21 and (F5)). Then confirm:
- `ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0 before every pytest of this plan. If it does not, wait and
  re-check; never start a second pytest.
- Every fact in (F1)-(F3) still holds. Record the results in `SCRATCH/72-12-start.txt`.
- Re-measure (F4) after 72-11 into the same file. Re-run the planner prototypes if they exist; if absent, write
  equivalent scripts under `SCRATCH` with the Write tool.
- Record the `--collect-only -q` counts of the five edited test files.
- Record PORC0 = `git status --porcelain | wc -l`, PLAN_BASE = HEAD.
- Save the PLAN_BASE bytes of all eight edited tracked files to `SCRATCH/72-12-<name>.before.bytes`. This is the
  only hand-revert: write the bytes back with `pathlib.Path.write_bytes` and delete nothing else.

RED first, in tests/test_riskmvp_fetch.py. Reach the new names through `_guard_name` so that RED is an
AssertionError. Add one line to `recorded_fetch`: set `riskmvp_fetch.V67_PLANNING_DIRECTORY` to the fixture's
`home` with `monkeypatch.setattr`, beside the existing two redirects, with a comment citing R72-E10. Add four tests
after `test_the_fetch_consumption_refusal_is_load_bearing`, each under a `# T-72-NN` comment like the existing ones:
1. `test_fetch_refuses_when_its_repository_root_has_no_planning_directory` (R72-E10, T-72-128). Patch the constant to
   `tmp_path / "no-planning"` (absent) inside a `pytest.MonkeyPatch.context() as patch`. Assert the refusal through
   `_assert_guard_refused` with the code name `FETCH_REPOSITORY_ROOT_REFUSED`. Then, with a marker and the record
   both written, assert the same code again. Finally assert no line names `tmp_path` in either spelling.
2. `test_the_fetch_repository_root_check_is_load_bearing` (T-72-128). Armed, the helper above passes. Disarmed
   (`patch.setattr(riskmvp_fetch, "_repository_root_problem", lambda: None)`),
   `pytest.raises(AssertionError) as caught`. Restored, it passes.
3. `test_the_fetch_close_marker_clause_is_load_bearing` (R72-E9, T-72-126). Write marker slot 0 and assert
   FETCH_AUTHORIZATION_EXPIRED. Disarm with `patch.setattr(riskmvp_fetch, "V67_CLOSE_MARKER_PATHS", ())` and expect
   AssertionError. Restored, it passes again. Unlink the marker in a `finally`.
4. `test_fetch_refuses_on_a_dangling_close_marker_link`, parametrized over slots 0 and 1 with ids `planning` and
   `archived` (R72-E9, T-72-127). Run `marker.symlink_to(home / "absent-target")`. On OSError, skip with the reason
   printed. Assert `marker.is_symlink() and not marker.exists()`, then assert the refusal and unlink in a `finally`.

Each leg prints `RED <leg> <type(caught.value).__name__>` under `capsys.disabled()` from the caught exception,
never a constant. Never write `as monkeypatch`, `sys.modules`, `globals`, `vars`, `importlib`, `exec` or `eval`.
Run the file with `-s`, backgrounded, to `SCRATCH/72-12-red1.txt`. The new tests must fail with AssertionError, not
ImportError, NameError or AttributeError.

GREEN in src/hayes_verify/riskmvp_fetch.py, per R72-E10 and agent pick P1:
- Add `FETCH_REPOSITORY_ROOT_REFUSED: Final[str] = "FETCH_REPOSITORY_ROOT_REFUSED"` after
  `FETCH_CONSUMPTION_RECORD_EXISTS`.
- Add `V67_PLANNING_DIRECTORY: Final[Path] = REPOSITORY_ROOT / ".planning"` after `V67_CLOSE_MARKER_PATHS`, with a
  comment line citing R72-E10 / CR72-IN-05.
- Add `_repository_root_problem() -> tuple[str, str] | None` before `_consumption_problem`. It returns
  `(FETCH_REPOSITORY_ROOT_REFUSED, "the repository root has no .planning directory")` when
  `not V67_PLANNING_DIRECTORY.is_dir()`, else None, reading the module global at call time. Its docstring cites
  R72-E10 and says that a non-editable install derives a root under the interpreter's library directory, where no
  record or marker can exist.
- Make `problem = _repository_root_problem()` / `if problem is not None: return problem` the first statements of
  `_consumption_problem`. Extend its docstring and `main`'s by one sentence each: the root check comes first.

Do not change the existing marker and record clauses. Add no import and no new exit value.

Run, backgrounded and one at a time, each to `SCRATCH/72-12-t1-<k>.txt`:
1. `tests/test_riskmvp_fetch.py -s`: 0 failed, and exactly two new distinct `RED ` lines, one for each of the two
   legs this task adds, plus the existing RED lines.
2. `tests/test_v67_consumption_record.py tests/test_v67_run_package.py`.
3. `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`.

Lint the two files with `./.venv/Scripts/python.exe -m ruff check <file> <file>` (never `--fix`), then run
`tests/test_lint_line_length_regression.py`. Commit the two files alone: `fix(72-12): the fetch refuses when its
derived root has no .planning directory; close-marker clause leg and dangling link (CR72-IN-05 fetch, CR72-IN-04,
R72-E9, R72-E10)`. Record C72-12-FETCH and audit `git show --name-status --format= HEAD` (two `M`).
  </action>
  <verify>
    Background runs; judge from the summary lines and the `^FAILED`/`^ERROR` lines only.
    <automated>for k in 1 2 3; do tail -1 "$SCRATCH/72-12-t1-$k.txt"; done; grep -cE "ImportError|NameError|AttributeError" "$SCRATCH/72-12-red1.txt"; grep -oE "RED test_the_fetch_(repository_root_check|close_marker_clause)_is_load_bearing AssertionError|RED [a-z_]+ AssertionError" "$SCRATCH/72-12-t1-1.txt" | sort | uniq -c; grep -c "def _repository_root_problem(" src/hayes_verify/riskmvp_fetch.py; grep -c "FETCH_REPOSITORY_ROOT_REFUSED" src/hayes_verify/riskmvp_fetch.py; git show --name-status --format= HEAD</automated>
  </verify>
  <acceptance_criteria>
    - Each of the three summary lines has `passed` and no `failed`/`error`, except that run 1 may have `skipped` only for the dangling-link test, and only with its printed OSError reason (the planner probe says it will not skip).
    - The RED grep prints `0`; `SCRATCH/72-12-red1.txt` shows the new tests failing.
    - `grep -c "def _repository_root_problem(" src/hayes_verify/riskmvp_fetch.py` prints `1`; `grep -c "FETCH_REPOSITORY_ROOT_REFUSED" src/hayes_verify/riskmvp_fetch.py` prints at least `2`.
    - `git diff PLAN_BASE C72-12-FETCH -- src/hayes_verify/riskmvp_fetch.py | grep -cE "^-[^-]"` prints the number of replaced docstring lines only, and the SUMMARY quotes each one.
    - `grep -cE "as monkeypatch|sys\.modules|importlib" tests/test_riskmvp_fetch.py` prints its PLAN_BASE count.
    - C72-12-FETCH name-status is exactly two `M` lines.
  </acceptance_criteria>
  <done>C72-12-FETCH: the fetch refuses a derived root without `.planning`; that check and the close-marker clause each have an in-memory leg; a dangling marker link is refused.</done>
</task>

<task type="auto" tdd="true">
  <name>Task 2: v6.7 sweep rule (d) by value (WR-04), strict decode as rule (e) and the untracked-offender message (IN-07), lone-caller allowlist (IN-02) (C72-12-SWEEP)</name>
  <files>tests/test_v67_consumption_record.py, tests/test_run_service_store_gates.py</files>
  <read_first>
    - 72-REVIEW.md § CR72-WR-04, § CR72-IN-02, § CR72-IN-07; 72-PLAN-RULINGS.md § R72-E4, § R72-E7, § R72-E12
    - tests/test_v67_consumption_record.py: `REPO_ROOT`, `SWEEP_HOME`, `V67_REAL_PATH_ATTRIBUTES`, `RUN_CALL_NAMES`, `REAL_ROOT_NAME`, `_folded_text`, `_callee_name`, `_rule_a` .. `_rule_e`, `V67_RULES`, `v67_reach_problems`, `_swept_names_by_rglob`, `_tracked_test_names`, `test_no_test_writes_the_real_v67_record`, `V67_PLANTS`, `_assert_plant_refused`, `test_each_v67_sweep_rule_is_load_bearing`, the R72-E1 block (`_two_caller_store`, `_problems_of`, `test_the_remove_temporary_allowlist_admits_only_the_two_named_callers`), and whatever 72-11 added (72-11-SUMMARY.md)
    - tests/test_run_service_store_gates.py: `_REMOVE_TEMPORARY`, `REMOVE_TEMPORARY_CALLERS`, the `*_ARMED` flags near :152, `record_mutation_problems`, `_CLEAN_STORE`, `test_the_no_delete_gate_passes_a_clean_synthetic_store`
  </read_first>
  <behavior>
    - Rule (d): each of these fires exactly one `(d)` problem: `planted.run(repository_root=REPOSITORY_ROOT)`; `planted.run(repository_root=Path(__file__).resolve().parents[1])`; `HERE = Path(__file__).resolve().parents[1]` then `planted.replay(repository_root=HERE)`; `entry.main(["--store-root", "s", "--repository-root", str(REPO_ROOT)])`; `argv = ["--repository-root", str(ROOT)]` then `entry.main(argv)`; `kw = {"repository_root": _REPO_ROOT}` then `planted.run(**kw)`; `planted.run(**dict(repository_root=REPO_ROOT))`. With (d) dropped from the rule tuple, each gives no problem (AssertionError in `_assert_plant_refused`).
    - Clean, no problem: `entry.run(repository_root=tmp_path)`, `entry.main(["--repository-root", str(tmp_path / "repo")])`, `planted.run(**{"repository_root": tmp_path})`, and every clean shape already listed.
    - `v67_reach_problems({PLANT_NAME: b"\xff\xfe\x00planted"})` is `{PLANT_NAME: ["(e) " + PLANT_NAME + ": undecodable"]}`; with (e) dropped it is `{}`; a `str` source and UTF-8 bytes of the same text give the same result.
    - `v67_offender_message({"tests/a.py": [p1], "tests/b.py": [p2]}, tracked={"tests/a.py"})` names `tests/a.py` under tracked offenders and `tests/b.py` under untracked offenders; empty offenders give an empty string.
    - record_mutation_problems on `_CLEAN_STORE` with `def publish(` renamed `def publish_other(` (one caller) holds `_remove_temporary caller not allowlisted: publish_other`; with `REMOVE_TEMPORARY_CALLER_RULE_ARMED` False in memory it does not; `_CLEAN_STORE`, the R72-E1 admitted store and the real store each still give `[]`.
  </behavior>
  <action>
Step 0: re-confirm `ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0 and that (F4) still holds as recorded in
Task 1.

RED first, in tests/test_v67_consumption_record.py. Add five tests below `test_each_v67_sweep_rule_is_load_bearing`:
- `test_rule_d_resolves_the_real_root_by_value` (R72-E4, T-72-122). Use a module tuple `V67_RULE_D_PLANTS` holding
  the seven plants of the behavior. Build every spelling from fragments, e.g. `"REPOSITORY_" + "ROOT"`, and keep
  every needle of rule (a) out of the plants. For each plant: armed, `_assert_plant_refused` gives one problem that
  starts with `(d) `; with (d) dropped from the tuple, AssertionError, and the leg prints
  `RED v67_rule_d_<index> <type name>`; restored, it gives the same problem. Also assert the three new clean shapes
  give `{}`.
- `test_an_undecodable_source_is_reported_as_rule_e` (R72-E12, T-72-131). Run the bytes plant armed, with (e)
  dropped (AssertionError, printed `RED v67_rule_e_bytes ...`), and restored. Assert that the str and UTF-8 bytes
  forms of `V67_PLANTS[0][1]` give equal results.
- `test_the_sweep_message_names_untracked_offenders_apart` (R72-E12, T-72-131). Exercise the pure helper only.
- `test_a_lone_stray_remove_temporary_caller_is_refused` (R72-E7, T-72-123). Plant `_CLEAN_STORE` with
  `_PUBLISH_DEF` renamed `def publish_other(data, record_path):` through `_problems_of`. Assert the new problem is
  present and that `_REMOVE_TEMPORARY + " call sites: "` appears in no problem.
- `test_the_lone_caller_rule_is_load_bearing` (R72-E7, T-72-123). Armed, it passes. With
  `patch.setattr(store_gates, "REMOVE_TEMPORARY_CALLER_RULE_ARMED", False)` inside
  `pytest.MonkeyPatch.context() as patch`, AssertionError, printed. Restored, it passes.
- `test_the_real_store_defines_no_function_named_as_the_synthetic_caller` (P3, T-72-124). Walk the AST of
  `SRC_STORE`: no `FunctionDef`/`AsyncFunctionDef` is named `store_gates.SYNTHETIC_REMOVE_TEMPORARY_CALLER`. Assert
  the constant equals `"publish"` and is not in `REMOVE_TEMPORARY_CALLERS`.

Reach every new name through `getattr(..., None)` with a callability or None assertion first, so that RED is an
AssertionError. Run the file with `-s`, backgrounded, to `SCRATCH/72-12-red2.txt`.

GREEN in tests/test_run_service_store_gates.py (R72-E7, test-only; P3). After `REMOVE_TEMPORARY_CALLERS`, add
`SYNTHETIC_REMOVE_TEMPORARY_CALLER: Final[str] = "publish"`, with a one-line comment citing R72-E7 and the synthetic
`_CLEAN_STORE`. Beside the other flags, add `REMOVE_TEMPORARY_CALLER_RULE_ARMED: Final = True`. In
`record_mutation_problems`, directly after the existing call-site clause and before the mkstemp-argument loop, add
one loop. When the flag is armed, every caller name not in `REMOVE_TEMPORARY_CALLERS | {SYNTHETIC_REMOVE_TEMPORARY_CALLER}`
appends `f"{_REMOVE_TEMPORARY} caller not allowlisted: {name}"`, using `<module>` for None. It runs whatever the
count. Leave the 0-call clause, the 2+ clause, the mkstemp-argument loop, `_CLEAN_STORE`, `MUTATION_PLANTS`,
`STORE_ATTRIBUTE_NAMES` and every test function of this file unedited. In particular, do not edit
`test_the_no_delete_gate_passes_a_clean_synthetic_store`.

GREEN in tests/test_v67_consumption_record.py (R72-E4 / P4, R72-E12 / P7):
- Add the constant `REAL_ROOT_SPELLINGS: Final[frozenset[str]]`, holding the four fragment-built spellings, and
  `ROOT_FLAG: Final[str] = "--repository-" + "root"`.
- Add helpers `_bound_values(tree)` (Assign/AnnAssign/NamedExpr targets that are `Name`), `_file_derived_names`,
  `_refers_to_real_root(node, real_names)` (any sub-node: a `Name` in the set or `__file__`, or an `Attribute`
  whose `attr` is in the set), `_argv_names_real_root` and `_mapping_names_real_root`, as the prototype
  `.../p72/72-12p-ruled.py` measured.
- Rewrite `_rule_d`'s body to flag a call in `RUN_CALL_NAMES` once when any keyword, `**` mapping or argv sequence
  refers to the real root. Its docstring names R72-E4 and the shapes.
- Change the guard of `_rule_a` .. `_rule_d` from `isinstance(tree_or_text, str)` to
  `not isinstance(tree_or_text, ast.AST)`.
- `_rule_e` reports `(e) <name>: undecodable` for bytes and keeps `unparseable` for str.
- `v67_reach_problems` takes `dict[str, str | bytes]`. It decodes bytes with `decode("utf-8", errors="strict")`
  inside `try`/`except UnicodeDecodeError` (undecoded bytes pass on as bytes), then parses as before. Its docstring
  names R72-E12.
- Add `v67_offender_message(offenders, tracked) -> str`.
- In `test_no_test_writes_the_real_v67_record`, read `(REPO_ROOT / name).read_bytes()`, compute
  `offenders = v67_reach_problems(sources)`, and assert `offenders == {}` with the message
  `v67_offender_message(offenders, tracked)`. The swept set, the subset check and `len(V67_RULES) == 5` are
  unchanged.
- Update the module docstring with one bullet each for WR-04, IN-02 and IN-07.

The existing `also` entry `entry.main([], repository_root=x.REPO_ROOT)` stays and must still fire once.

Run, backgrounded and one at a time, each to `SCRATCH/72-12-t2-<k>.txt`:
1. `tests/test_v67_consumption_record.py -s`.
2. `tests/test_run_service_store_gates.py -rA`. Then `grep -c "^PASSED tests/test_run_service_store_gates.py::test_the_no_delete_gate_passes_a_clean_synthetic_store$"` prints 1.
3. `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record tests/test_v61_closing_packet.py::test_the_selfkey_outcome_follows_the_c1_fix tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants`.

Per R72-E7, any store-gate red other than a test this task adds is a STOP. Report the node and do not commit; the
only undo is `.before.bytes`. Lint both files, then run the line-length regression test. Commit the two files
alone: `fix(72-12): v6.7 sweep rule (d) resolves the root by value, strict decode as rule (e), lone
_remove_temporary caller checked (CR72-WR-04, CR72-IN-07, CR72-IN-02, R72-E4, R72-E12, R72-E7)`. Record
C72-12-SWEEP and audit it (two `M`).
  </action>
  <verify>
    Background runs; summary lines only.
    <automated>for k in 1 2 3; do tail -1 "$SCRATCH/72-12-t2-$k.txt"; done; grep -cE "ImportError|NameError|AttributeError" "$SCRATCH/72-12-red2.txt"; grep -oE "RED v67_rule_(d_[0-9]+|e_bytes) AssertionError|RED [a-z_]+ AssertionError" "$SCRATCH/72-12-t2-1.txt" | sort | uniq -c; grep -c "^PASSED tests/test_run_service_store_gates.py::test_the_no_delete_gate_passes_a_clean_synthetic_store$" "$SCRATCH/72-12-t2-2.txt"; git diff PLAN_BASE HEAD -- tests/test_run_service_store_gates.py | grep -cE "^[-+]def test_"; git show --name-status --format= HEAD</automated>
  </verify>
  <acceptance_criteria>
    - The three summary lines have `passed` and no `failed`/`error`. The RED grep prints `0`.
    - Run 1 shows seven `RED v67_rule_d_<n> AssertionError` lines, one `RED v67_rule_e_bytes AssertionError` and one lone-caller RED line, plus the existing RED lines. The clean-store `PASSED` grep prints `1`.
    - `git diff PLAN_BASE C72-12-SWEEP -- tests/test_run_service_store_gates.py`: the `^[-+]def test_` count prints `0`. It adds only the two constants with their comment lines and the one loop in `record_mutation_problems`, and removes no line.
    - `grep -cE "as monkeypatch|sys\.modules|demo1b_run|CONSUMPTION\.json|AUDIT\.md" tests/test_v67_consumption_record.py` prints `0`.
    - C72-12-SWEEP name-status is exactly two `M` lines.
  </acceptance_criteria>
  <done>C72-12-SWEEP: rule (d) catches the real root under any spelling or shape the review named; undecodable files are rule (e); untracked offenders are named apart; a lone stray caller is refused; every store gate is still green.</done>
</task>

<task type="auto" tdd="true">
  <name>Task 3: WR-03 over the real untracked src/hayes_verify modules (C72-12-TREE); 'before acquisition' (IN-06), drafts from HEAD (IN-08) and the new codes documented per R72-E21 (C72-12-DOCS); verify set; SUMMARY</name>
  <files>tests/test_demo1a_profile_boundaries.py, tests/test_v67_run_package.py, docs/v67_run_package/RUN_PACKAGE.md, docs/v67_run_package/WALKTHROUGH.md, .planning/phases/72-amended-package-second-run-refusal-full-suite/72-12-SUMMARY.md</files>
  <read_first>
    - 72-REVIEW.md § CR72-WR-03, § CR72-IN-06, § CR72-IN-08; 72-PLAN-RULINGS.md § R72-E4, § R72-E11, § R72-E13, § R72-E14, § R72-E15, § R72-E17, § R72-E19, § R72-E20, § R72-E21
    - 72-11-SUMMARY.md (the own-root scope and the seal shape it records); src/hayes_verify/run_service_entry.py: `SVC_REPOSITORY_ROOT_NOT_OWN`, `SVC_OWN_ROOT_NOT_A_REPOSITORY` (committed by 72-11), `SVC_AUTHORIZATION_EXPIRED`, `SVC_CONSUMPTION_RECORD_EXISTS`, `EXIT_RUN_BLOCKED`, `EXIT_ARGUMENTS_REFUSED`, `exit_code_of`; run_service_terminal.py `SVC_RESUME_AUTHORIZATION_REFUSED`; riskmvp_fetch.py `FETCH_REPOSITORY_ROOT_REFUSED` (Task 1)
    - tests/test_demo1a_profile_boundaries.py: imports, `_MODULE_DIR`, `_outside_glob_module_names`, `_tracked_module_names`, `_fallback_bypasses`, `test_the_outside_glob_routing_exemptions_are_the_measured_set`, `untracked_fallback_bypasses`, `_assert_untracked_bypass_surfaced`, `test_an_untracked_outcome_assigning_module_is_surfaced`
    - tests/test_v61_closing_packet.py lines that call `packet46._git_out` (the precedent R72-E19 names); tests/v6_closing_packet.py `_git_out`, `blob_at`
    - tests/test_v67_run_package.py: `_text`, `_v66_text`, `_draft_bytes`, `_draft`, the two draft tests, `RECORD_WRITE_STATEMENT` .. `test_each_consumption_statement_is_load_bearing`
    - docs/v67_run_package/RUN_PACKAGE.md § Consumption record; WALKTHROUGH.md steps 4, 6 and 7
  </read_first>
  <behavior>
    - `UNTRACKED_SRC_LISTING_ARGS == ("ls-files", "-z", "--others", "--exclude-standard", "--", "src/hayes_verify")`.
    - `_untracked_src_module_names(lambda: b"src/hayes_verify/zz_a.py\0src/hayes_verify/sub/zz_b.py\0src/hayes_verify/__init__.py\0scripts/zz_c.py\0src/hayes_verify/zz_d.txt\0")` is `("zz_a.py",)`.
    - `untracked_fallback_bypasses(_untracked_src_module_names)` over the real tree is `[]`.
    - With a stub listing naming a plant and a stub reporter flagging it, the real-tree assertion helper raises AssertionError; with the real listing and real reporter, it passes.
    - RUN_PACKAGE.md and WALKTHROUGH.md hold `before acquisition` once each and `before any target read` nowhere; RECORD_WRITE_STATEMENT holds `before acquisition`.
    - `_draft_bytes(REQUEST_DRAFT) == packet46.blob_at(REPO_ROOT, "HEAD", "docs/v67_run_package/RUN_REQUEST_DRAFT.json")`, and the same holds for the authorization draft.
    - `CONSUMPTION_STATEMENTS` has 8 entries; its last three are FETCH_ROOT_STATEMENT, OWN_ROOT_STATEMENT and SEAL_STATEMENT, and each is in the `_flat` text of RUN_PACKAGE.md and of WALKTHROUGH.md exactly once.
    - `entry.exit_code_of({"reason_code": code}) == entry.EXIT_ARGUMENTS_REFUSED` for both run-service codes; `fetch.EXIT_REFUSED == 3`; `entry.EXIT_RUN_BLOCKED == 30`; `RSA_V67_ID == entry.V67_RUN_AUTHORIZATION_ID`.
    - Removing any one of the three new statements from either document's flat text gives exactly that statement's problem; removed from WALKTHROUGH.md, `_assert_statements_present` raises AssertionError; restored, it passes.
  </behavior>
  <action>
Step 0: re-confirm the pytest process count prints 0, that the WR-03 population matches (F2) or is recorded as
changed, and that the two `git grep -c` checks of the dispatch precondition still print `...:1` (the run-service
constants committed by 72-11; missing = STOP).

RED first.

In tests/test_demo1a_profile_boundaries.py, per R72-E4 ("WR-03 applies the check to untracked src/hayes_verify
only"), R72-E20 ("Top-level only (Rec.)") and R72-E19 ("Use _git_out helper (Rec.)"), add three tests after `test_an_untracked_outcome_assigning_module_is_surfaced`:
- `test_the_untracked_src_listing_reads_only_src_hayes_verify` (T-72-121). Assert the argv constant and the parser
  over the stub listing in the behavior.
- `test_no_untracked_src_module_bypasses_the_fallback` (T-72-120). Through a helper
  `_assert_no_untracked_bypass(listing, bypasses_of)`, assert
  `untracked_fallback_bypasses(_untracked_src_module_names, _tracked_module_names) == []` over the real tree, and
  print `untracked src modules: <count>` under `capsys.disabled()`. The count may be 0.
- `test_the_untracked_src_check_is_load_bearing` (T-72-120). Use a stub listing naming `zz_untracked.py`, and a stub
  reporter that flags it, both passed as parameters. The helper raises AssertionError, printed as
  `RED untracked_src <type name>`. With a routed stub reporter it passes, and with the real defaults it passes.

RED form for this file (rule (l) forbids `globals` here and the file must not import itself): add the three
tests, the helper and `UNTRACKED_SRC_LISTING_ARGS` first, with `_untracked_src_module_names` returning `()`; the
parser test and the leg's planted-listing branch then fail with AssertionError. Run backgrounded to `SCRATCH/72-12-red3.txt`.
GREEN for this file is the first bullet of GREEN below. Then run 1 (below), lint the file, run the line-length
regression test, and commit the file alone: `fix(72-12): WR-05 check over the real untracked src/hayes_verify
modules (CR72-WR-03, R72-E4, R72-E19, R72-E20)`. Record C72-12-TREE and audit it (one `M`).

In tests/test_v67_run_package.py, add `test_the_package_says_the_record_is_written_before_acquisition` (R72-E11,
T-72-130). It asserts `"before acquisition" in RECORD_WRITE_STATEMENT` and `"before any target read"` absent from
`_flat(_text(name))` for both documents. Add `test_the_draft_proofs_read_the_committed_drafts` (R72-E13, T-72-132).
It asserts `_draft_bytes(name) == packet46.blob_at(REPO_ROOT, "HEAD", "docs/v67_run_package/" + name)` for both
drafts, and that `_draft_bytes("NO_SUCH_DRAFT.json") is None`.

Also in tests/test_v67_run_package.py (R72-E21, P10), after `FETCH_ONCE_STATEMENT`'s neighbours and before
`consumption_statement_problems`, add three `Final[str]` constants built as f-strings. Every code string and exit
value is read from its module constant; no code name is written as a string literal (the v6.7 sweep and T-72-137).
Their flat texts, with each `{...}` read from the named constant:
- FETCH_ROOT_STATEMENT: "The fetch refuses with `{fetch.FETCH_REPOSITORY_ROOT_REFUSED}` (exit {fetch.EXIT_REFUSED})
  when the repository root it derives from its own location has no `.planning` directory, before the record and
  marker checks (R72-E10)."
- OWN_ROOT_STATEMENT: "For a run under `{RSA_V67_ID}` only (R72-E15), the run service also binds its own repository
  root, which the caller cannot choose: a start whose `--repository-root` is not that root is refused with
  `{entry.SVC_REPOSITORY_ROOT_NOT_OWN}`, a start is refused with `{entry.SVC_OWN_ROOT_NOT_A_REPOSITORY}` when that
  root has no `.planning` directory (exit {entry.EXIT_ARGUMENTS_REFUSED} for both), and a record or close marker
  under that root refuses the start as one under `--repository-root` does; under any other id only
  `--repository-root` is checked."
- SEAL_STATEMENT: "At the run's consumption point, a run that meets a v6.7 close marker is sealed BLOCKED with reason
  `{terminal.SVC_RESUME_AUTHORIZATION_REFUSED}` and cause `{entry.SVC_AUTHORIZATION_EXPIRED}`, and a run under
  `{RSA_V67_ID}` that meets another run's record is sealed BLOCKED with the same reason and cause
  `{entry.SVC_CONSUMPTION_RECORD_EXISTS}` (exit {entry.EXIT_RUN_BLOCKED}); neither writes the record (R72-E14,
  R72-E17)."
Append the three, in that order, to the end of `CONSUMPTION_STATEMENTS`; change no other entry. Move `RSA_V67_ID`
above the statements only if Python needs it defined first (it is at ~:969, above them; record a move if made).
Add two tests after `test_each_consumption_statement_is_load_bearing`:
- `test_the_package_documents_the_root_and_seal_refusals` (R72-E21, T-72-136, T-72-137): the second, third and
  fourth behavior bullets above about CONSUMPTION_STATEMENTS, the exits and the id.
- `test_the_root_and_seal_statements_are_load_bearing` (R72-E21, T-72-136): for both documents and each new index
  5-7, removing the statement from the flat text gives exactly `[f"{name}: consumption statement {index} missing"]`.
  Then, with OWN_ROOT_STATEMENT removed from WALKTHROUGH.md's flat text,
  `pytest.raises(AssertionError) as caught` around `_assert_statements_present`, print
  `RED root_seal_statements <type(caught.value).__name__>` under `capsys.disabled()`, and assert the restored text
  passes.
Run the file with `-s`, backgrounded, to `SCRATCH/72-12-red4.txt` (AssertionError RED: the documents do not yet
carry the new statements or `before acquisition`; the existing D72-07 test and leg are red for the same reason).
An AttributeError at import means a 72-11 constant is missing: STOP.

GREEN.
- tests/test_demo1a_profile_boundaries.py: add `import v6_closing_packet as packet46` in the third-party/test import
  group, sorted as ruff requires. Add `UNTRACKED_SRC_LISTING_ARGS: Final[tuple[str, ...]]` with a comment citing
  R72-E4 / CR72-WR-03 and the protected worktree (CLAUDE.md). Add `_untracked_src_listing() -> bytes` returning
  `packet46._git_out(REPO_ROOT, *UNTRACKED_SRC_LISTING_ARGS)`. Implement
  `_untracked_src_module_names(listing: Callable[[], bytes] = _untracked_src_listing) -> tuple[str, ...]`: split on
  NUL, keep `src/hayes_verify/<name>.py` with exactly two slashes, drop `__init__.py`, and return the sorted names.
  Reword the two docstrings that say the check is not run over the real worktree, so they now name
  `test_no_untracked_src_module_bypasses_the_fallback` and the listing restriction. No `subprocess`, `sys.modules`,
  `globals`, `vars`, `importlib`, `__import__`, `exec` or `eval` appears as code.
- tests/test_v67_run_package.py (P9): `_draft_bytes` returns
  `packet46.blob_at(REPO_ROOT, "HEAD", f"docs/v67_run_package/{name}")` and returns None on `OSError`. Its docstring
  is reworded: the committed draft, as `_v66_text` reads v6.6. In `RECORD_WRITE_STATEMENT`, replace
  `before any target read` with `before acquisition`, and nothing else.
- docs/v67_run_package/RUN_PACKAGE.md § Consumption record and WALKTHROUGH.md step 6 (R72-E11): replace
  `before any target read` with `before acquisition`.
- The same two documents (R72-E21, P10): in RUN_PACKAGE.md § Consumption record, add FETCH_ROOT_STATEMENT as a
  bullet after the fetch bullet, and OWN_ROOT_STATEMENT and SEAL_STATEMENT as two bullets after the close-marker
  bullet. In WALKTHROUGH.md, add FETCH_ROOT_STATEMENT to step 4 after its last sentence, and OWN_ROOT_STATEMENT and
  SEAL_STATEMENT to step 7 after `refused with `SVC_AUTHORIZATION_EXPIRED` (exit 35).`. The document text writes
  the code names and exit numbers out (documents are not swept for them), with the same backticks as the
  statements. Nothing else changes.
- Re-wrap only the edited bullets or steps to the file's existing width. Each file keeps its PLAN_BASE line endings
  and encoding. Check with a Write-tool script under `SCRATCH` and record its output: for each document,
  `_flat(new)` with the three new statements removed (then re-flattened) equals the PLAN_BASE `_flat` text with
  `before any target read` replaced by `before acquisition`.

Then run runs 2-4 (below), lint tests/test_v67_run_package.py, run the line-length regression test, and commit the
three files alone: `docs(72-12): 'before acquisition', drafts proved from HEAD, the root refusals and the
consumption-point seal documented (CR72-IN-06, CR72-IN-08, R72-E11, R72-E13, R72-E21)`. Record C72-12-DOCS and
audit it (three `M`).

Run, backgrounded and one at a time, each to `SCRATCH/72-12-t3-<k>.txt`:
1. `tests/test_demo1a_profile_boundaries.py -s`.
2. `tests/test_v67_run_package.py tests/test_v66_run_package.py -s`.
3. `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record`.
4. `tests/test_demo1a_control_collectors.py tests/test_demo3_module_surface.py tests/test_ems_v2_decision_reader_purity.py`.

Run 1 precedes the C72-12-TREE commit; runs 2-4 precede the C72-12-DOCS commit.

Verify set over the committed tree. Run each selection once, one pytest at a time, run_in_background,
`-q -rA -p tests.aa4_suite_netblock`, redirected (never piped) to `SCRATCH/72-12-v<k>.txt`:
1. `tests/test_riskmvp_fetch.py tests/test_v67_consumption_record.py tests/test_v67_run_package.py tests/test_v66_run_package.py tests/test_v66_gate_records.py tests/test_demo1a_profile_boundaries.py`.
2. `tests/test_demo1b_consumption_record.py tests/test_aa4_suite_credential_sweep.py tests/test_lint_line_length_regression.py tests/test_ems_v2_decision_reader_purity.py`.
3. `tests/test_run_service_store_gates.py tests/test_v61_closing_packet.py` (long).
4. `tests/test_v6_closing_packet.py tests/test_v62_closing_packet.py`. This run may show exactly the R71-E1 node `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs` failed, and nothing else.
5. `tests/test_ems_v2_output_regen.py` (long).
6. `tests/test_suite_shard_partition.py tests/test_suite_shard_completeness.py`.

Any other failure is a STOP, reported per test and never repaired here. Then:
- `find .planning -name "v6.7-RISKMVP-*"` and `find .planning -name "v6.7-MILESTONE-AUDIT*"` print nothing.
- The dispatch check prints `PROBLEMS 0`, and `--self-test` prints its SELF-TEST line all passing.
- Porcelain equals PORC0.

Write `72-12-SUMMARY.md` with the Write tool, LF. It records:
- the four commits, every summary line verbatim, and the RED lines;
- the before/after collect counts of the five test files (plan 72-09 sums them);
- the (F1)-(F4) confirmations and re-measurements;
- the WR-03 population count;
- the agent picks P1, P3, P4, P7, P8, P9 and P10, each marked "agent pick (not a ruling)", and the former P2, P5
  and P6 recorded as rulings R72-E21, R72-E20 and R72-E19, never as picks;
- the ten rulings R72-E4, R72-E7, R72-E9, R72-E10, R72-E11, R72-E12, R72-E13, R72-E19, R72-E20 and R72-E21 quoted
  verbatim (option selected), and R72-E14, R72-E15 and R72-E17 cited for the facts the new statements describe;
- the 72-11-SUMMARY.md lines that confirm the own-root scope and the seal shape (dispatch precondition);
- plan-named outcome changes: none, additions only, and the R71-E1 node if it shows.
  </action>
  <verify>
    Background runs; summary lines only.
    <automated>for k in 1 2 3 4; do tail -1 "$SCRATCH/72-12-t3-$k.txt"; done; for k in 1 2 3 4 5 6; do tail -1 "$SCRATCH/72-12-v$k.txt"; done; grep -E "^FAILED" "$SCRATCH/72-12-v4.txt"; grep -cE "^import subprocess|^from subprocess|subprocess\." tests/test_demo1a_profile_boundaries.py; grep -c "before any target read" docs/v67_run_package/RUN_PACKAGE.md docs/v67_run_package/WALKTHROUGH.md tests/test_v67_run_package.py; grep -c "before acquisition" docs/v67_run_package/RUN_PACKAGE.md docs/v67_run_package/WALKTHROUGH.md tests/test_v67_run_package.py; grep -cE "[\"'](FETCH_REPOSITORY_ROOT_REFUSED|SVC_REPOSITORY_ROOT_NOT_OWN|SVC_OWN_ROOT_NOT_A_REPOSITORY|SVC_RESUME_AUTHORIZATION_REFUSED)" tests/test_v67_run_package.py; grep -c "FETCH_REPOSITORY_ROOT_REFUSED\|SVC_REPOSITORY_ROOT_NOT_OWN\|SVC_OWN_ROOT_NOT_A_REPOSITORY\|SVC_RESUME_AUTHORIZATION_REFUSED" docs/v67_run_package/RUN_PACKAGE.md docs/v67_run_package/WALKTHROUGH.md; grep -c "RED root_seal_statements AssertionError" "$SCRATCH/72-12-t3-2.txt"; git show --name-status --format=%h HEAD~1 HEAD; ./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt | tail -1; git status --porcelain | wc -l</automated>
  </verify>
  <acceptance_criteria>
    - The four task-run summary lines and verify runs 1, 2, 3, 5 and 6 have no `failed` or `error`. Run 4's only `FAILED` line, if any, is the R71-E1 node.
    - The `subprocess` grep prints `0`. The `before any target read` counts print `0`, `0`, `0`. The `before acquisition` counts print `1`, `1` and at least `2` (the statement and the new test).
    - `SCRATCH/72-12-t3-1.txt` holds one `RED untracked_src AssertionError` line and one `untracked src modules: <n>` line.
    - The quoted-code-name grep over tests/test_v67_run_package.py prints `0` (every code read from its constant). The documents' code-name line counts are non-zero for each document (the exact text is pinned by the test). `RED root_seal_statements AssertionError` appears once in `SCRATCH/72-12-t3-2.txt` (run 2 is with `-s`).
    - The flat-text comparison script prints equality for both documents.
    - `PROBLEMS 0`. Porcelain equals PORC0 before the SUMMARY is written and PORC0 + 1 after it.
    - C72-12-TREE name-status is exactly one `M` line (tests/test_demo1a_profile_boundaries.py); C72-12-DOCS is exactly three `M` lines (tests/test_v67_run_package.py and the two documents).
  </acceptance_criteria>
  <done>C72-12-TREE: WR-05's blind spot is closed on the real untracked top-level src/hayes_verify modules (R72-E19, R72-E20). C72-12-DOCS: the package says 'before acquisition', the draft proofs read committed blobs, and the package names the fetch root refusal, the v6.7-only own-root binding and the consumption-point seal through constant-read pinned statements (R72-E21). The verify set is green except R71-E1; the SUMMARY is written.</done>
</task>

</tasks>

## Permitted paths (v6.7 dispatch rule)

- src/: `src/hayes_verify/riskmvp_fetch.py`
- schemas/: none
- tests/: `tests/test_riskmvp_fetch.py`, `tests/test_v67_consumption_record.py`, `tests/test_run_service_store_gates.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_v67_run_package.py`
- docs/: `docs/v67_run_package/RUN_PACKAGE.md`, `docs/v67_run_package/WALKTHROUGH.md`
- scripts/: none
- .planning/ (only these): `.planning/phases/72-amended-package-second-run-refusal-full-suite/72-12-SUMMARY.md`

## Dispatch

Executor plan, gap closure, no checkpoint. It runs after 72-11 and before 72-09/72-10 (D72-11); the orchestrator
renumbers the later waves. The dispatch prompt cites `.planning/v6.7-DISPATCH-RULE.md` and states:
- this PLAN file's sha256, PLANS_COMMIT, PLAN_BASE, PORC0, SCRATCH and the prefix `72-12-`;
- the 72-11 close commit;
- R72-E4, R72-E7, R72-E9, R72-E10, R72-E11, R72-E12, R72-E13, R72-E19, R72-E20 and R72-E21 verbatim (question and
  option selected), and the options selected of R72-E14, R72-E15 and R72-E17;
- that each ruling covers only its finding;
- agent picks P1, P3, P4, P7, P8, P9 and P10, each marked "agent pick (not a ruling)", and that the former P2, P5
  and P6 are rulings R72-E21, R72-E20 and R72-E19.

Never edited:
- CLAUDE.md, `.gitignore`, `pyproject.toml`, `tests/suite_shards.json` (no new file is added);
- `docs/v66_run_package/**`, `tests/test_v66_run_package.py`, the five R70-03 modules, `scripts/`;
- `demo1a_*`/`demo1b_*` src, `tests/v6_closing_packet.py`, `src/hayes_verify/run_service_*.py`, every
  `tests/test_run_service_*.py` other than the store-gate file;
- the regen byte-pin candidates, and both v6.7 JSON drafts.
- In tests/test_run_service_store_gates.py: no test function, `_CLEAN_STORE`, `MUTATION_PLANTS`,
  `STORE_ATTRIBUTE_NAMES` or `STORE_NAMESPACE_SHAPES`.

Never created in the real tree: the v6.7 record and the two v6.7 markers. No test passes or derives the real
repository root into a run, main, replay or publish call. The WR-03 test reads only the listing
`git ls-files -z --others --exclude-standard -- src/hayes_verify` and the files it names under `src/hayes_verify/`.

Test-file constructs:
- `monkeypatch` is bound only as a function parameter; context-manager targets are `patch`.
- No `sys.modules`, `globals`, `vars`, `importlib`, `__import__`, `exec` or `eval` as code in any edited test file,
  and no `subprocess` in tests/test_demo1a_profile_boundaries.py.
- `demo1b_run` is never named in a file that did not name it at PLAN_BASE. `CONSUMPTION` + `.json` and `AUDIT` +
  `.md` are never written as one constant.
- No Phase 15 discovery token (`applicability_state`, `run_evaluation`, `EvaluatorRegistry`,
  `collect_repository_evidence`, `live_evaluat`) and no new `ems_v2_decision_reader` token.
- Lines are at most 100 columns, ASCII, with no tab.
- In tests/test_v67_run_package.py no fetch or run-service code name is written as a string literal; every one is
  read from its module constant (R72-E21).

Hard acceptance:
- Every load-bearing leg shows armed green, disarmed AssertionError and restored green, in memory.
- RED is printed from the caught exception's type name. It is never ImportError, NameError or AttributeError.

Forbidden:
- bare `python`;
- `git clean/reset/stash/checkout --/restore/push/merge*/rebase`, `commit --amend`, `add -A`, `add .`;
- `ruff --fix`, repo-wide ruff;
- the full suite, concurrent pytest, foreground pytest over a minute, `--basetemp`;
- `VAR=... &&` prefixes;
- fetch, run, network, token;
- gsd-sdk state/roadmap/requirements/commit helpers; STATE/ROADMAP/REQUIREMENTS edits;
- piped exit codes; heredoc scripts.

Hand-revert: before a commit, write back `SCRATCH/72-12-<name>.before.bytes` with `pathlib.Path.write_bytes`. A
committed step is never undone by a git verb; it is a STOP.

STOP rules:
- the precondition fails, or an (F1)-(F3) fact differs;
- `SVC_REPOSITORY_ROOT_NOT_OWN` or `SVC_OWN_ROOT_NOT_A_REPOSITORY` is not defined in run_service_entry.py at HEAD, or
  either does not map to exit 35, or 72-11-SUMMARY.md records an own-root scope other than the v6.7 id (R72-E15) or
  a seal shape other than R72-E17's;
- (F4) loses a named anchor;
- the WR-03 real-tree population lists a bypass, or the rule (d) prototype finds a hit outside the sweep's home;
- any store-gate red other than a test this plan adds (R72-E7);
- any existing test in the Task 3 verify set changes outcome (R71-E1 alone excepted);
- any need to touch a file outside this plan's list or the Phase 72 seam.

<verification>
- The four commits pass their task runs. The verify set is green, with R71-E1 excepted. `PROBLEMS 0`. No v6.7
  record or marker exists under `.planning/`.
</verification>

<success_criteria>
- CR72-WR-03, CR72-WR-04, CR72-IN-02, CR72-IN-04, the fetch half of CR72-IN-05, CR72-IN-06, CR72-IN-07 and CR72-IN-08
  are each fixed as their ruling's selected option says, with the named tests below. No other finding is touched.
- Per R72-E21, both package documents name FETCH_REPOSITORY_ROOT_REFUSED, SVC_REPOSITORY_ROOT_NOT_OWN,
  SVC_OWN_ROOT_NOT_A_REPOSITORY, the v6.7-only own-root binding (R72-E15) and the consumption-point seal (R72-E14,
  R72-E17), pinned by tests/test_v67_run_package.py::test_the_package_documents_the_root_and_seal_refusals.
</success_criteria>

<output>
Create `.planning/phases/72-amended-package-second-run-refusal-full-suite/72-12-SUMMARY.md` when done.
</output>

<threat_model>
## Trust Boundaries

| Boundary | Description |
|----------|-------------|
| developer `!` fetch -> repository `.planning/` | the fetch's second-run refusal reads files under the root it derives from its own location |
| test tree -> real `.planning/` record | a test that reaches the real root could write the one v6.7 record |
| untracked working tree -> routing sweep | uncommitted modules in the protected worktree |

## STRIDE Threat Register

| Threat ID | Category | Component | Disposition | Mitigation Plan |
|-----------|----------|-----------|-------------|-----------------|
| T-72-120 | Tampering | an uncommitted `src/hayes_verify` module bypassing the fallback stays invisible before its commit (CR72-WR-03) | mitigate | `tests/test_demo1a_profile_boundaries.py::test_no_untracked_src_module_bypasses_the_fallback` and `::test_the_untracked_src_check_is_load_bearing` (Task 3) |
| T-72-121 | Information disclosure | the WR-03 check reads the developer's unrelated Wave 2D paths outside `src/hayes_verify` | mitigate | `tests/test_demo1a_profile_boundaries.py::test_the_untracked_src_listing_reads_only_src_hayes_verify` (Task 3: the argv constant ends `--`, `src/hayes_verify`, and the parser drops `scripts/` and subpackage entries) |
| T-72-122 | Tampering | a test runs the v6.7 id against the real root under another spelling or call shape (CR72-WR-04) | mitigate | `tests/test_v67_consumption_record.py::test_rule_d_resolves_the_real_root_by_value` (Task 2, seven plants with a leg each) and `::test_no_test_writes_the_real_v67_record` over the real tree (Tasks 2-3) |
| T-72-123 | Tampering | a lone stray `_remove_temporary` caller is admitted by the store gate (CR72-IN-02) | mitigate | `tests/test_v67_consumption_record.py::test_a_lone_stray_remove_temporary_caller_is_refused` and `::test_the_lone_caller_rule_is_load_bearing` (Task 2) |
| T-72-124 | Elevation of privilege | the synthetic caller name `publish` admits a real-store function of that name | mitigate | `tests/test_v67_consumption_record.py::test_the_real_store_defines_no_function_named_as_the_synthetic_caller` (Task 2) and existing `tests/test_run_service_store_gates.py::test_the_store_offers_no_delete_and_no_overwrite` (Task 2 run 2) |
| T-72-125 | Denial of service | the IN-02 change turns an existing store gate red | mitigate | existing `tests/test_run_service_store_gates.py::test_the_no_delete_gate_passes_a_clean_synthetic_store` (expectation unedited; Task 2 run 2 `PASSED` grep prints 1) and the whole `tests/test_run_service_store_gates.py` file with `-rA`, 0 failed (Task 2 run 2, Task 3 verify run 3); any other red is a STOP (R72-E7) |
| T-72-126 | Tampering | the fetch's close-marker clause is disarmed silently (CR72-IN-04) | mitigate | `tests/test_riskmvp_fetch.py::test_the_fetch_close_marker_clause_is_load_bearing` (Task 1) |
| T-72-127 | Tampering | a dangling close-marker link evades the fetch refusal (CR72-IN-04) | mitigate | `tests/test_riskmvp_fetch.py::test_fetch_refuses_on_a_dangling_close_marker_link` (Task 1, both slots) |
| T-72-128 | Spoofing | a fetch loaded from a non-editable install derives a root where no record or marker can exist, so the refusal passes silently (CR72-IN-05) | mitigate | `tests/test_riskmvp_fetch.py::test_fetch_refuses_when_its_repository_root_has_no_planning_directory` and `::test_the_fetch_repository_root_check_is_load_bearing` (Task 1) |
| T-72-129 | Denial of service | the new fetch code breaks an existing fetch or package pin | mitigate | Task 1 runs 1-2: the whole `tests/test_riskmvp_fetch.py` and `tests/test_v67_run_package.py::test_the_package_describes_the_v67_consumption_record`, each 0 failed |
| T-72-130 | Repudiation | the package says the record is written "before any target read", broader than the code (CR72-IN-06) | mitigate | `tests/test_v67_run_package.py::test_the_package_says_the_record_is_written_before_acquisition` (Task 3) and existing `::test_the_package_describes_the_v67_consumption_record` with the updated `RECORD_WRITE_STATEMENT` |
| T-72-131 | Denial of service | an undecodable or rule-hitting untracked test file makes the v6.7 sweep error or go red ambiguously (CR72-IN-07) | mitigate | `tests/test_v67_consumption_record.py::test_an_undecodable_source_is_reported_as_rule_e` and `::test_the_sweep_message_names_untracked_offenders_apart` (Task 2) |
| T-72-132 | Tampering | the draft proof reads the working tree, so a committed draft differing from it passes (CR72-IN-08) | mitigate | `tests/test_v67_run_package.py::test_the_draft_proofs_read_the_committed_drafts` (Task 3) and existing `::test_the_v67_request_draft_is_proven_against_head` |
| T-72-133 | Tampering | a test in an edited file writes the real v6.7 or v4.1 record, or binds `monkeypatch`/`sys.modules` where the sweeps forbid it | mitigate | `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record` and `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`, run in every task, and the Task 3 command `find .planning -name "v6.7-RISKMVP-*"` printing nothing |
| T-72-134 | Tampering | the WR-03 git read brings `subprocess` into a file v4.1 sweep rule (l) covers | mitigate | `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` (its rule (l) refuses `subprocess` in a file carrying `demo1b_run`; Task 3 run 3) and the Task 3 acceptance grep counting `import subprocess`, `from subprocess` and `subprocess.` in tests/test_demo1a_profile_boundaries.py, which prints 0 (0 at PLAN_BASE) |
| T-72-135 | Repudiation | an agent pick of this plan is later read as a developer ruling, or a ruling (R72-E19, R72-E20, R72-E21) as a pick | accept | No ruling is recorded by this plan; P1, P3, P4, P7, P8, P9 and P10 are labelled "agent pick (not a ruling)" here and in the SUMMARY, the former P2, P5 and P6 are labelled as rulings R72-E21, R72-E20 and R72-E19, and the ten rulings are quoted verbatim from 72-PLAN-RULINGS.md, which this plan does not edit |
| T-72-136 | Repudiation | the package omits or misstates the new refusal codes, the v6.7-only own-root binding or the consumption-point seal (R72-E21) | mitigate | `tests/test_v67_run_package.py::test_the_package_documents_the_root_and_seal_refusals` and `::test_the_root_and_seal_statements_are_load_bearing` (Task 3), and existing `::test_each_consumption_statement_is_load_bearing` over the appended statements |
| T-72-137 | Tampering | a documented code name or exit value drifts from the code because the test pins a literal | mitigate | `tests/test_v67_run_package.py::test_the_package_documents_the_root_and_seal_refusals` (Task 3) asserts `entry.exit_code_of` gives `entry.EXIT_ARGUMENTS_REFUSED` for both run-service codes, and every statement reads its codes from module constants; the Task 3 acceptance grep for quoted code names in that file prints 0 |
| T-72-138 | Denial of service | 72-12 dispatches before 72-11's constants exist, so the statement constants raise AttributeError at import and the whole package file turns red | mitigate | Task 1 Step 0 and Task 3 Step 0: `git grep -c "^SVC_REPOSITORY_ROOT_NOT_OWN: Final" HEAD -- src/hayes_verify/run_service_entry.py` and `git grep -c "^SVC_OWN_ROOT_NOT_A_REPOSITORY: Final" HEAD -- src/hayes_verify/run_service_entry.py` each print `...:1`, else STOP |
</threat_model>
