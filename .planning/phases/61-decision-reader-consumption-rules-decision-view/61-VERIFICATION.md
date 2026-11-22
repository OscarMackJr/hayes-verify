---
phase: 61-decision-reader-consumption-rules-decision-view
verified: 2026-11-22T23:30:00Z
status: passed
score: 5/5 roadmap success criteria verified (SC5 judged from the committed transcripts, as instructed; runs A and B were not re-run)
overrides_applied: 0
re_verification: false
gaps: []
human_verification:
  - test: "Rule on the 61-14 agent recommendations and the T-61-181 accept rationale, which no question ever put to the developer"
    expected: "The developer accepts or corrects: (a) the type.__repr__ form for a non-`type` metaclass, used instead of the review's literal type.__dict__ read; (b) the str.__str__ exact-str copy before !a; (c) the extra test cases G2b, G3, G4, S1-S4, A1, A2; (d) T-61-181 (accept) in 61-14-PLAN.md:544, whose rationale says the colliding key's __eq__ is called 'once', which IN61R5-01 measured is not a bound (5, 1001 and 100001 calls, each still ending in a one-line DR00 refusal)."
    why_human: "R61E-05 asked no question because R5 is 0C/0W/1I (61-RULINGS-EXECUTE.md:145-147). The orchestrator's Info triage of IN61R5-01 (lines 149-151) says it is not a ruling. These are agent decisions that the developer has neither seen as a question nor ruled on."
  - test: "Confirm that the agent recommendations offered for striking in R61E-02, R61E-03 and R61E-04 stand, in particular the permissive-schema acceptance that IN61R2-03 calls looser than D61-05"
    expected: "The developer confirms that 'no note struck any' means they stand (eight flags pinned; the $id pin; the 32-level depth bound; the ': ' header-key ban; the loader-path checks; a permissive schema such as {} accepted with a well-shaped record; the DR13/DR20 partition; the exact-type DR00 checks; the one-read snapshot and the slot-count check). Otherwise the developer names the items to strike."
    why_human: "Each question listed them as strikeable, and the developer added no note. The orchestrator's own scope text says they 'remain unratified'. Whether silence counts as acceptance is the developer's call, not the verifier's."
---

# Phase 61: Decision Reader -- Consumption Rules and Decision View -- Verification Report

**Phase Goal:** Hayes reads the published v2 authority shape at the pin and shows each control's decision as published (E4). A new module `src/hayes_verify/ems_v2_decision_reader.py` applies the three consumption rules exactly:
- `NO_RULE_WILL_BE_PUBLISHED` is a decision, never "not applicable";
- `NOT_YET_DECIDED` shows as undecided;
- `UNKNOWN` never resolves to not-applicable.

The module takes the Phase 60 record as input. A committed decision view under `docs/ems_v2/` over the 80 controls is regenerated and checked by a test, and is not wired in (Q8). EREG-01 is verified here.

**Verified:** 2026-11-22
**Status:** human_needed. There is no gap. The open items are the two developer items above.
**Re-verification:** No, initial verification.

All evidence below comes from this verification run, not from SUMMARY files.

## Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| SC1 | Tests over synthetic throwaway repos show each consumption rule | VERIFIED | See SC1 below |
| SC2 | A test runs the reader over the vendored copy and the Phase 60 record; the per-state counts are read from the copy, not from the EMS notice | VERIFIED | See SC2 below |
| SC3 | The committed view lists all 80 controls with a decision state each; a test regenerates it and fails on any byte difference | VERIFIED | See SC3 below |
| SC4 | `git grep -l ems_v2_decision_reader -- src` lists only the module; the new-files-only checks print nothing for existing files | VERIFIED | See SC4 below |
| SC5 | The ten EREG-01 files at the phase end show no outcome change; a written record covers Phases 59, 60 and 61 | VERIFIED (from the committed records) | See SC5 below |

**Score:** 5/5

### Quick run

The process count was 0 beforehand. I ran the command once, unpiped, with output redirected to a scratch file:
`./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_ems_v2_decision_reader.py tests/test_ems_v2_decision_reader_purity.py tests/test_ems_v2_decision_view.py`

Result: exit 0, final line `67 passed in 4.46s`. There were 0 FAILED, ERROR, SKIPPED or XFAIL lines. The 67 nodes split 47 TR, 12 TP and 8 TV. Run C in the transcript (289 passed) covers these 67 nodes plus the four Phase 59 and 60 files.

### SC1 -- the three consumption rules (test bodies read)

All of the following are in `tests/test_ems_v2_decision_reader.py`. `_read_in_repo` writes the four inputs at their loader paths under `tmp_path` (the D22-08 throwaway repo) and reads them back through `load_inputs`. The inputs are the vendored copy and record, edited in memory: facts changed, and in one test a rule's condition order changed.

- **NO_RULE is a decision, never NOT_APPLICABLE.** `test_no_rule_published_is_a_decision_never_not_applicable` (line 222) sets all eight facts to KNOWN_FALSE. That is the strongest case, because both rules are then fully met and the three RULE_PUBLISHED controls go to NOT_APPLICABLE. Even so, every one of the 18 NO_RULE ids reads `(NO_RULE_WILL_BE_PUBLISHED, ALWAYS, APPLICABLE)`. The counts are `(59, 18, 3)` (unresolved, applicable, not applicable), and no NO_RULE row is NOT_APPLICABLE. This is exactly the probe requested.
- **NOT_YET_DECIDED is undecided.** `test_not_yet_decided_shows_undecided` (232) runs all facts KNOWN_TRUE, then KNOWN_FALSE, then UNKNOWN, each in its own throwaway repo. Under every assignment, all 59 NOT_YET ids read `(NOT_YET_DECIDED, ALWAYS, APPLICABILITY_UNRESOLVED)`.
- **UNKNOWN gives APPLICABILITY_UNRESOLVED.**
  - `test_unknown_named_field_is_unresolved` (241): with `production=UNKNOWN`, CTRL-030 and CTRL-039 read `ANY_NAMED_FIELD_UNKNOWN -> APPLICABILITY_UNRESOLVED`, and CTRL-052 stays APPLICABLE.
  - `..._even_when_another_condition_fails` (250): with a two-condition rule in both orders, a failing known condition does not short-circuit past the UNKNOWN one (`no_short_circuit`).
  - `test_unknown_never_resolves_to_not_applicable` (265): an exhaustive check over all 81 assignments of the four rule fields. Whenever a named field is UNKNOWN, the result is APPLICABILITY_UNRESOLVED and never NOT_APPLICABLE. A non-RULE_PUBLISHED control is never NOT_APPLICABLE. `seen_not_applicable > 0` proves the test is not vacuous.
- **Results follow the copy's rows.** With DR13 disarmed in memory, `test_the_result_follows_the_copy_rows_with_dr13_disarmed` (347) rotates each of the five resolution rows. Exactly the pre-registered 59, 18, 3, 3 and 2 controls under each row change to the rotated value, and no other control changes. With DR13 armed, each rotation is refused (R61G-01).
- **Code read.** `read_decisions` takes `result=table[(state, condition)]` from `resolution_table(doc)`, which is built from the copy's rows. `condition_key` checks every named field for a state outside `condition_states` before it compares any condition. `EXPECTED_RESOLUTION` is used only by DR13 (R61G-01, ruled).

### SC2 -- counts from the copy

- `test_the_view_counts_are_read_from_the_copy` (TV 183) parses the copy itself, independently of the reader, and counts `not_applicable_decision_state` with `collections.Counter`. It requires the view header's `decision_state_*` values to equal that count. A leg that moves one NOT_YET control to NO_RULE then requires the header to read 58/19/3. So the header follows the copy's data and is not a constant.
- `test_the_pre_registered_figures_hold` (TV 155) checks 3/18/59 and 21/0/59 against pre-registered literals in the test, never inside the module.
- `state_counts` and `result_counts` in `read_decisions` (lines 997-1004) are sums over `doc["controls"]` and the decisions, keyed by the copy's `decision_states` and `applicability_vocabulary`. The module holds no count literal and no notice constant.
- My own probe (`scratchpad/probe61.py`) recomputed everything from the copy and the record, with no reader code: states 59/18/3, results 21 APPLICABLE / 59 UNRESOLVED / 0 NOT_APPLICABLE, and all 80 table rows match (0 mismatches). The committed header shows the same figures.

### SC3 -- view and byte regeneration

- `test_the_decision_view_is_the_generator_output` (TV 207) is `VIEW_PATH.read_bytes() == _render(reader.load_inputs(REPO_ROOT))`, a byte comparison.
- `test_the_view_lists_every_control_once_in_order`: 80 rows, in copy order, unique, with every cell checked against the copy.
- `test_the_view_bytes_are_ascii_lf_with_one_final_newline` checks the encoding and line endings.
- Own checks:
  - The view has 80 `| EMS-CTRL-` rows, 0 CR bytes and 0 non-ASCII bytes.
  - `git show HEAD:<view> | cmp - <view>` reports the two equal.
  - The view, module and the three test files are clean in porcelain.
  - The view was added at `4b01d7bb52`.

### SC4 -- not wired, new files only

- `git grep -l ems_v2_decision_reader -- src` prints only `src/hayes_verify/ems_v2_decision_reader.py`. Across src, tests, scripts and schemas, only the module, the three Phase 61 tests and `tests/suite_shards.json` name it.
- `git diff --name-status --diff-filter=MDRT 2237ab9d23 HEAD -- src schemas tests scripts docs .gitignore` prints only `M	tests/suite_shards.json`. That diff is 7 added rows, one per `tests/test_ems_v2_*.py`, which is the R59-01 row-append exception.
- `test_no_other_src_module_names_the_decision_reader` and its load-bearing walk (TP) pin the not-wired property. The import allowlist and the environment, process and network name checks (TP) back D61-04. The module imports only `__future__`, `hashlib`, `json`, `collections.abc`, `pathlib`, `typing` and `jsonschema`.
- `59-DISPATCH-CHECK.py.txt --end HEAD` re-run: `PLANS 36`, `PROBLEMS 0`, exit 0.

### SC5 -- EREG-01

- I re-ran the committed comparison with the exact arguments in 61-EREG-RESULT.md. Output: `UNCOMPARED C PASSED=289`, `UNCOMPARED D PASSED=14`, `RUNS A B`, `CHANGES 0`, exit 0. This is identical to 61-EREG-RESULT.md lines 10-13.
- Independent check (`scratchpad/indep.py`, not the committed script). Per-node outcomes in the transcript against the baseline:
  - run A: 1089 nodes, all PASSED, 0 node differences;
  - run B: 342 distinct node ids (final line 348 passed, the same shape as the baseline), 0 differences.
  - Runs A, B, C and D all record `pytest_exit: 0`.
- Run A's command lists exactly the ten EREG-01 files named in REQUIREMENTS.md.
- The run commit `8a06f5918f` precedes only five docs commits. `git diff --name-status 8a06f5918f HEAD -- src schemas tests scripts docs .gitignore` is empty, so the runs measured the code that HEAD holds. The worktree diff names and sha256 equal the protected baseline set.
- Modern Standby events fall in the A and B windows and are recorded in the transcript. Both outcomes equal the baseline.
- Cross-phase record `61-EREG01-RECORD.md`: Phase 59 (59-EREG-SC5-RESULT.md), Phase 60 and Phase 61 each read `RUNS A B` / `CHANGES 0`. I re-ran both earlier comparisons and got `CHANGES 0`, exit 0, for each.
- Rulings records 59, 60 and 61 each read "No outcome change against the baseline; no question was asked.", which is consistent.
- INFO: the record also quotes `59-EREG-SC5-RESULT.md:23` `CHANGES 1` without context. That line is the superseded A-only comparison, and its one line was a FORMAT (run-B-absent) line, not an outcome change. 59-EREG-SC5-RESULT.md and 61-05-SUMMARY explain it. A reader of the record alone could misread it.

## Requirements coverage (orchestrator's derivation tested)

| Requirement | Status | Evidence |
|-------------|--------|----------|
| EREAD-01 | SATISFIED | The module exists, applies the three rules through the copy's rows, and takes the Phase 60 record through `RECORD_PATH`. Tests use tmp_path repos and the vendored copy. Every cited commit exists and touches the named files (75980ad9d9, e76eff2c36, the six gap commits, a14026f69e). |
| EVIEW-01 | SATISFIED | The view was committed at 4b01d7bb52, is regenerated byte-for-byte by a test, and is not wired in (SC4). |
| EREG-01 | SATISFIED | CHANGES 0 for Phases 59, 60 and 61, re-run here from the committed transcripts. The written record is at 9ee825e38b. |

The derivation in the Traceability table holds. No orphaned requirement maps to Phase 61.

## Review chain

- R1: 3C/6W/3I. R2: 0C/3W/4I. R3: 1C/1W/3I. R4: 0C/1W/1I. R5: 0C/0W/1I (frontmatter of each file).
- R61E-01..04 each selected the gap-close option verbatim, with no notes. R61G-01 (pin the five rows in DR13) and R61G-02 (disarm DR13 in memory in TV leg (a)) authorise the two changes to existing assertions.
- The fix commits are 8e1211d468, 28ef73d410, 9abc2bf555, 91fb0e36ca, 134967be60 and d391c484ed. R5 judges WR61R4-01 closed with no regression of earlier IDs.
- R61E-05: no question was asked (0C/0W). The checkpoint is recorded as not performed. That is correct under CLAUDE.md, but it leaves the 61-14 decisions unruled (human item 1).

### Disclosed, not ruled

1. **61-14 agent recommendations and T-61-181** (human item 1). IN61R5-01 shows that the accepted row's "once" is not a bound. The orchestrator's triage keeps it as Info, which is not a ruling.
2. **Standing agent recommendations from 61-06..61-12** (human item 2). They include accepting a permissive schema (`{}`) with a well-shaped record. IN61R2-03 reads this as looser than D61-05. It does not weaken SC1-SC5, because `load_inputs` always reads the committed schema.
3. **Mutation survivors carried as Info.** IN61R2-01: 7 of 19 gap checks could be deleted in memory without a failing test, and 61-10 later guarded two of them. IN61R4-01: either `_checked` guard alone survives deletion. There is no wrong output today, and none of these weakens an SC test. INFO.
4. **SUMMARY deviations.** The verify clauses were narrowed or substituted for pre-existing untracked Wave 2D src paths in 61-02, 61-03 and 61-11. The EV61-R3 commit subject is malformed (61-11). Verify one-liners were run from script files. None weakens a criterion. INFO.

## Required Artifacts

| Artifact | Status | Details |
|----------|--------|---------|
| `src/hayes_verify/ems_v2_decision_reader.py` | VERIFIED | 1079 lines, refusal rules DR00-DR22, pure core plus a thin loader, not wired in |
| `tests/test_ems_v2_decision_reader.py` | VERIFIED | 47 nodes pass: the consumption rules plus a load-bearing leg for each DR |
| `tests/test_ems_v2_decision_reader_purity.py` | VERIFIED | 12 nodes pass: the import allowlist, environment check, not-wired walk and crash-matrix sweeps |
| `tests/test_ems_v2_decision_view.py` | VERIFIED | 8 nodes pass: byte regeneration, counts from the copy, and follow-the-input legs |
| `docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md` | VERIFIED | 80 rows; 3/18/59 and 21/0/59; equals HEAD and the generator output |
| `61-EREG-RESULT.md`, `61-EREG-PHASE-END-RUN.txt`, `61-EREG-RULINGS.md`, `61-EREG01-RECORD.md` | VERIFIED | Comparison re-run: CHANGES 0 |

## Key links

| From | To | Status |
|------|----|--------|
| Vendored copy `resolution` rows | Each decision's `result` | WIRED: `resolution_table`, proved with DR13 disarmed |
| Phase 60 record | Facts used in `condition_key` | WIRED: `load_inputs` reads `RECORD_PATH`; tests change facts and the results move |
| Reader | Committed view | WIRED: `render_decision_view` output equals the file bytes |
| Reader | Evaluators, run service, CLI | NOT WIRED, by design (Q8); confirmed by `git grep` and the TP walk |

## Threat models (scripted, every row)

Script: `scratchpad/audit61.py`. It parses the LAST `<threat_model>` block that starts at the beginning of a line in each of the 15 plans, and asserts a nonzero row count per plan.

| Plans | Rows | mitigate | accept |
|-------|-----:|---------:|-------:|
| 61-01..61-15 | 150 | 140 | 10 |

Per-plan rows: 12, 9, 9, 6, 12, 12, 11, 9, 7, 13, 7, 13, 8, 14, 8.
- Every `test_*` name cited in a `mitigate` row is defined in the tree, or is an existing test file or a wildcard stem.
- Every `mitigate` row names at least one test or command. Result: PROBLEMS 0.
- I did not re-execute each plan's one-time scratch verify. INFO.

## Behavioral spot-checks

| Behavior | Command | Result |
|----------|---------|--------|
| Phase 61 tests | quick run (3 files) | 67 passed, exit 0 |
| View equals an independent recompute | `probe61.py` | 0 row mismatches; counts 3/18/59 and 21/0/59 |
| EREG comparison for Phases 59, 60 and 61 | `59-EREG-COMPARE.py.txt` | CHANGES 0 for each |
| Independent node comparison | `indep.py` | A and B: 0 node differences |
| SC4 diff and grep | git commands | `M tests/suite_shards.json` only; the module only |
| Dispatch check | `59-DISPATCH-CHECK.py.txt --end HEAD` | PLANS 36, PROBLEMS 0 |

## Anti-patterns

Debt-marker scan (TBD, FIXME, XXX, TODO, HACK, PLACEHOLDER, NotImplemented) over the module, the three tests and the view: no match. Each test file carries `test_the_module_never_bypasses_a_check`, which bans skip and xfail tokens, and it passes.

## Gaps summary

No gap. All five success criteria hold on evidence produced in this run. SC5 rests on the committed transcripts, which I checked with the committed script and with an independent comparison. The status is `human_needed` for two reasons. First, R61E-05 asked no question, so the 61-14 decisions and the T-61-181 rationale that IN61R5-01 corrects have never been ruled. Second, the gap-round agent recommendations stand only on the developer's silence.

---

_Verified: 2026-11-22_
_Verifier: Claude (gsd-verifier)_

## Human verification performed (orchestrator, 2026-11-22)

The developer ruled on V61-01..02 through the orchestrator's own `AskUserQuestion`. The rulings are recorded verbatim in `61-VERIFICATION-RULINGS.md` and were committed alone at `48637a642d`.
- V61-01, "Ratify; record the bound (Recommended)": the 61-14 decisions are ratified as built and T-61-181 stays `accept`. Its rationale's "once" is recorded as wrong: the caller's code chooses the number of `__eq__` calls (measured 5, 1001 and 100001, IN61R5-01), and each case ends in a one-line DR00 refusal. `61-14-PLAN.md` is not edited.
- V61-02, "Ratify all as built (Recommended)": the gap-plan agent recommendations listed at R61E-02..04 are ratified. This includes leaving the schema bytes unpinned in the pure core (IN61R2-03).

The status changed from `human_needed` to `passed` on that basis. The orchestrator made this change by hand. Nothing in the verifier's findings above is altered.
