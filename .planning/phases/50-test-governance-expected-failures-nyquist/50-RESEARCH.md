# Phase 50: Test Governance, Expected Failures & Nyquist - Research

**Researched:** 2026-11-05, at HEAD `356174b047` (`git diff --quiet 7968012f2e HEAD -- src schemas tests scripts` exits 0, so the code is Phase 49's close)
**Domain:** pytest governance gates, the shard tool `scripts/suite_shard_tools.py`, AST sweeps, git blob comparison, planning records
**Confidence:** HIGH for every measured figure and every file:line below (each was read or measured in this session); MEDIUM for the plan shape (agent reading, not a ruling)

Prepared by an agent. It rules on nothing. Each judgement of mine is labelled "agent reading, not a ruling". Where research shows a ruling cannot be carried out exactly as written, it is listed under § Q8 Stops with its evidence, and it is not re-decided here.

## Summary

All 15 rulings (D50-01..15) were traced through the code at HEAD. Most of them are additive, as ruled. Their surfaces are clean at HEAD:
- D50-06's widened frame sweep finds 0 sites, and all 30 existing samples still give exactly one site.
- D50-07's allowlist is exactly the set of files that match only after CR-stripping today (7 of 83). Every pinned file's HEAD blob equals its opening blob, so IN41-05's HEAD leg passes at HEAD.
- D50-11's renames are outside the D40-07 standing check. Both files were created after `409ceff8a2`.
- The tool, the procedure and `tests/suite_estimates.json` carry no blob or digest pin at HEAD.

Five findings need the developer before or during planning:
- **S1 (D50-04, conditional).** If the F3 checkpoint rules any id fixed, making the new constant "the default" of `union_problems`, `union-check` and `measure-record` flips at least 12 of the 26 tests in `tests/test_suite_shard_six_tools.py`. Those tests build their plants from `EXPECTED_FAILED_IDS` and call the defaults. The prior-record check at `scripts/suite_shard_tools.py:811-813` also reads `EXPECTED_FAILED_IDS`, and D50-04 does not name it. If all 13 are kept, nothing moves, provided the new constant equals `EXPECTED_FAILED_IDS` element by element and in order (`:371` compares tuples).
- **S2 (D50-09, CR40R4-08).** Printing the distinct count "beside the length" changes a line that two exact-equality assertions pin (`tests/test_suite_shard_six_tools.py:589`, `:1056-1057`).
- **S3 (D50-11, CR43-11).** Only a **new** test can drive the new tuple, because the existing test asserts that its observed cases equal `OUTCOMES` (`tests/test_run_service_command.py:810`). The recorder change is shared with the existing test. A runtime env read found on any path is a `src` defect, and no Phase 50 plan may fix it.
- **S4 (D50-11, R5-IN42-02).** The ruled change (resolving each load to its binding scope) does not clear the review's own reproduction. `_bindings_of` (`tests/test_run_service_store_gates.py:644-646`) still counts a nested parameter, so the input still reports a problem. This was measured in memory.
- **S8 (D50-14 ordering).** It is not clear whether the EMS `!` bracket opens before 50-01. 50-01's run and its timed build read `../ems`.

The 13-id run was made once, pre-registered as "13 failed". It gave **13 failed in 1137.64s (0:18:57)**, and each failure matches its recorded cause.

**Primary recommendation:** plan seven sequential waves of initial plans (one plan at a time, no worktrees):
1. 50-01, the diagnosis;
2. 50-02, the F3 checkpoint;
3. 50-03, crash matrix and pins;
4. 50-04, the shard tool, six_tools and estimates;
5. 50-05, the run-service self-evidence;
6. 50-06, records and docstring limits;
7. the gate and Nyquist plans, written now but run after the HXF re-plan.

Raise S1, S2, S3, S4 and S8 with the developer before or at the F3 checkpoint, verbatim, as stops.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

(Copied verbatim from `50-CONTEXT.md` § Implementation Decisions.)

The developer gave every answer below through the orchestrator's own `AskUserQuestion` in the main
session on 2026-11-05. There were five calls: four fork calls, then one confirmation. Each question
and answer is quoted verbatim in `50-DISCUSSION-LOG.md`.

An option marked "(Recommended)" was the orchestrator's recommendation, and selecting it is the
developer's ruling. Every fork was drafted from an agent's scoping table, made at HEAD `7968012f2e`.
The orchestrator re-read the key facts at HEAD before asking:
- the four suffix rows;
- the `:8486` version guard;
- `EXPECTED_FAILED_IDS :249`;
- the pins plant at `:148-150`;
- the six_tools assertion at `:680-682`;
- the seven `i/lf w/crlf` src files;
- the partition ceiling test `:407`;
- the 7-row `OUTCOMES`.

The developer's standing instruction "keep going unattended" rules none of these forks.

**Start ruling Q8 applies throughout.** A ruled option authorizes only the codes, counts and
assertions it names. Any other change to a code, count or assertion is a developer stop.

#### Standing route
- **D50-01 (F1, `scripts/` route):** "Phase 50 may list the tool (Recommended)".
  - A Phase 50 plan may name `scripts/suite_shard_tools.py`, and only that file, under its
    `## Permitted paths (v6.1 dispatch rule)`, as it names `tests/` paths.
  - Every edit to it lands before Phase 51's freeze.
  - No other `scripts/` file is opened.
  - This resolves the `.planning/v6.1-DISPATCH-RULE.md` § "Agent reading" stop for this one file
    only.

#### Expected failures (HXF-01/02)
- **D50-02 (F2, diagnosis form):** "One plan, measured (Recommended)".
  - The first plan, 50-01, writes `50-XF-DIAGNOSIS.md`. For each of the 13 ids it gives:
    - the node and its file:line;
    - the cause, read from code and prior records (DI-26-01/02/06, DI-28-SUITE-01, DI-31-SUITE-01,
      `40-RULINGS-EXPECTED-IDS.md`, `40-RULINGS-PASS1-ACCEPT.md` Addendum 3);
    - read-only measurements: reflog bytes, `evidence/` presence, the `14-14-SUMMARY.md` headings.
  - It also makes exactly **one** background run of the 13 node ids, pre-registered as
    "13 failed".
  - It also makes exactly **one** timed `demo0_summary` build, to measure the S13 margin against
    `_SUMMARY_BUILD_TIMEOUT = 180`.
  - The diagnosis is committed alone. No HXF fix plan is written before that commit.
  - It authorizes no code, count or assertion change.
- **D50-03 (F3, fix-or-keep):** "Checkpoint after diagnosis (Recommended)".
  - After the diagnosis commit, a blocking `checkpoint:human-verify` asks fix-or-keep for each
    cluster. There are five clusters: DEMO-1A certification 3, reflog 4, fence-mask 2, S13 timeouts
    2, provenance 2.
  - It asks at most four per call, so it takes two calls, and it quotes the diagnosis.
  - No HXF fix plan is written before the answers.
  - A partial answer closes only the clusters it names.
  - It is never auto-approved, and never satisfied by agent text.
  - The HXF fix plans are therefore planned **after** the checkpoint, as a re-plan or gap-plan step,
    not in the initial plan set.
- **D50-04 (F4, list change):** "New live constant (Recommended)".
  - These stay byte-unchanged:
    - the historical `KNOWN_FAILED_IDS` (`scripts/suite_shard_tools.py:57`), `S13_TIMEOUT_IDS` and
      `EXPECTED_FAILED_IDS` (`:249`);
    - the committed `SUITE-MEASURE-PHASE-39/40/45.json` records (never regenerated);
    - every reader that pins 13.
  - One new top-level constant (for example `V61_EXPECTED_FAILED_IDS`) equals the 13 minus each id
    ruled fixed. It becomes the default of `union_problems`, `union-check`, `measure-record` and the
    record's `known_failed_ids`, for Phase 51.
  - New tests pin it by literal, and show that a fixed id is reported if it fails again.
  - A kept id needs a diagnosis entry, the developer's verbatim ruling, and its place in the new
    constant.
  - Authorizes exactly that constant, those defaults and the new tests. No existing assertion
    changes.
- **D50-14 (F14, EMS record):** "You run a ! command (Recommended)".
  - Before the first HXF plan and after the last, the developer runs an agent-prepared command with
    `!`. It prints `git rev-parse HEAD`, the branch and the porcelain line count for
    `C:\temp\standars\ems`.
  - The agent records the printed lines verbatim.
  - No agent command names the tree, because the guard denies it.
  - The phase stops for the developer at each of those two points.

#### Crash-matrix gate items (HTST-01..03)
- **D50-05 (F5, T-44-118):** "Fail closed (Recommended)".
  - In `test_the_enumeration_pins_and_the_independent_tree_reader_hold`
    (`tests/test_run_service_crash_matrix.py:8481`), the expected label set becomes a function of
    (platform, version). It returns the nine for (win32, 3.12), and a named failure for any other
    pair.
  - The `:8486` `if` block is replaced, and the docstring (`:8482-8483`) is scoped to win32 3.12.
  - A new named test presents (3, 13), (3, 14) and a non-win32 platform in memory, and asserts the
    failure.
  - Nothing changes on this venv (3.12.10).
  - Authorizes that block, the docstring and the one test.
- **D50-06 (F6, T-44-119):** "Widen, accept the rest (Recommended)".
  - New rules, each with one sample giving exactly one site:
    - a debugger-module import rule (`pdb`, `bdb`);
    - a `breakpoint` name rule;
    - `traceback` matched as an attribute.
  - A named test plants each spelling.
  - The variable-held field-string residual (QR44-04, the R44-82 class) is accepted by this ruling,
    in a Phase 50 `accept` row.
  - A new hit at HEAD is a stop. The measured count at HEAD is 0 `pdb`/`bdb`/`breakpoint` sites, and
    `traceback` appears in docstrings and comments only.
  - `TRACKED_SRC_FRAME_REACH` stays `()`. The `44-SECURITY.md` rows are not edited, because
    `tests/v6_closing_packet.py:2348-2365` quotes them.
- **D50-07 (F7, T-44-120 with IN41-05):** "Allowlist the seven (Recommended)".
  - CR-stripped matching is allowed only for a pinned literal tuple of the 7 measured `i/lf w/crlf`
    src files:
    - `aa4_git_object_provider.py`, `aa4_github_app_launcher.py`, `aa4_live_runtime.py`;
    - `aa4_real_evidence.py`, `aa4_run_orchestration.py`;
    - `stream_adapter_aa4.py`, `stream_adapter_cpp3.py`.
  - Every other LF-blob file must match its raw bytes. This applies in both
    `test_every_swept_src_file_matches_its_head_blob` (`:8745-8747`) and `pin_problems`
    (`tests/test_run_service_pins.py:72-73`).
  - Named tests plant a CRLF-only change in a temporary copy:
    - on a non-allowlisted file, it is reported;
    - on an allowlisted file, it passes.
  - IN41-05's HEAD leg is added. For each pinned path, `reader.walk_blobs(HEAD)` is compared with
    the opening blob. It uses no `subprocess` and no literal blob list (`:186-189`).
  - No working-tree file is converted, and porcelain is unchanged.
  - Authorizes:
    - the `:8745-8747` comparison and its docstring passages (`:8665-8667`, `:8730-8733`,
      `:8879-8880`);
    - `pin_problems :72-73`;
    - the `:148-150` assertion flipping to a reported problem for a non-allowlisted path;
    - the new tests.
  - `HEAD_SRC_LISTING_BODY` (`:8696-8709`) and `_head_src_python_blobs` are not touched.

#### Test-governance debt (HTST-04)
- **D50-08 (F8, UR44-07):** "Addendum: accept 5, re-point 2 (Recommended)".
  - A Phase 50 record re-dispositions T-44-54f/g, T-44-74d/e and T-44-134 as `accept`. They are
    one-time edit-scope and RED-reason properties of executed plans, which no test can re-check.
  - It re-points T-44-89d/e (the shard-6 ceiling) to:
    - `tests/test_suite_shard_partition.py::test_every_measured_shard_is_under_the_sixty_minute_ceiling`
      (`:407`);
    - the Phase 45 ceiling checks in `tests/test_suite_shard_phase45_measurement.py`.
  - `44-SECURITY.md` is not edited.
  - UR44-07 parts 1-2 (the SR44-07 re-point and T-44-122's correction) are recorded as already done
    (`44-SECURITY.md:97-110`).
- **D50-09 (F9, B3 tool hardening and procedure):** "Additive, exits unchanged (Recommended)".
  - In `scripts/suite_shard_tools.py`, each with a new named test:
    - CR40R5-06: the docstring becomes "Launches no test run".
    - CR40R5-04: `commit_ok` checks for an exact `commit` type, and `GIT_*` is dropped from `env`.
    - CR40R7-02: the collect-only output is read once.
    - CR40R4-08: the distinct count is printed beside the length.
    - CR40-09: xfail and xpass ids outside the expected set are reported. The skip half is already
      fixed at `:411-420`.
    - CR40R4-15: an empty whole is reported.
    - CR40-20 (tool half): a repeated junit stem is refused.
  - Into `SUITE-SHARD-PROCEDURE.md` § Stated limits: CR40R4-09/10/11/12/13/14 and CR40R5-03, plus
    the CR40R4-17 sentence ("a signed manifest edit") and the CR40R4-15 procedure sentence.
  - CEILING keeps exit 1 (`tests/test_suite_shard_six_tools.py:680-682` is unchanged). The record
    shape does not change, and no existing assertion changes.
  - `EXECUTOR-DISPATCH-TEMPLATE.md` is not edited (blob `6de48d7211`).
- **D50-10 (F10, the Phase 40 checkers):** "Record as single-use limits (Recommended)".
  - CR40-04, 05, 06, 14, 15, 16, 17 and 18 are each stated as a limit in their function's
    docstring, including CR40-17's "an empty typed answer counts as asked".
  - There is no behaviour change and no assertion change.
  - `40-CHECKPOINT-SHARD-EDITS.md` stays byte-identical, and the bound test still reads `content`.
- **D50-11 (F11, self-evidence and names):** "Additive fixes + two renames (Recommended)".
  - CR43-11: a new outcome tuple drives the five undriven exits: the pre-run 35, the mid-run store
    33, RAISED, PUBLISH_REFUSED, and Phase 48's 36. `values`/`__len__` are recorded. `OUTCOMES`
    (`tests/test_run_service_command.py:221-229`) is unchanged, because `:444` reads it.
  - R5-IN42-02: loads are resolved to their binding scope (`tests/test_run_service_store_gates.py:658-695`).
  - R5-IN42-03: one report per name. The plants match with `in`, so none changes.
  - CR45R2-I1: `test_replay_of_a_failed_retained_run_rederives_its_cause`
    (`tests/test_run_service_retained_recovery.py:296`) is renamed. Only planning files cite it.
  - CR45R2-I3: one docstring sentence says the `from … import` branches are unproven
    (`tests/test_run_service_retained_gates.py:537-539`).
  - CR40R7-03: two plants, one with the byte in a `FAILED … -` tail and one inside an id.
  - CR40-19: the nine are pinned by literal. The name is kept, per D40-07.
  - CR40-20 (test half): the stray text is sent straight to `file_case_counts_from_xml`.
  - CR40R8-02: the local `eleven` is renamed to `expected`.
  - Authorizes the two renames (CR45R2-I1 and CR40R8-02) and the new tests and plants. No existing
    assertion changes.
  - Note: `test_suite_shard_completeness.py:712-722` forbids renaming a test def that existed at
    `409ceff8a2`. The CR45R2-I1 test postdates that commit, and the planner must re-check this.
- **D50-12 (F12, HTST-05):** "Strip all four, text only (Recommended)".
  - ` (h:mm:ss)` is removed from the `summary_line` of `tests/suite_estimates.json` `:18`, `:48`,
    `:243` and `:248`. The seconds are unchanged.
  - The file is committed alone, by explicit path.
  - A named test asserts that no row carries the suffix.
  - The partition test and the six_tools estimates test are run.
  - The manifest is unchanged, and no shard is re-assigned.
  - Authorizes the four text changes and the one test.
  - HTST-05's wording "the two rows" is met and exceeded. SC3's "no row" governs.

#### Nyquist (HNYQ-01)
- **D50-13 (F13):** "Record-first, line-neutral (Recommended)".
  - It runs after Phase 50's last code or test commit, as the last wave.
  - For each of `40-VALIDATION.md` to `46-VALIDATION.md`:
    - each requirement row is mapped to its named test at HEAD;
    - the markers and boxes are updated in place, keeping the line count and every cited line;
    - both flags are set to true where every row maps to a passing named test.
  - A row with no test becomes a listed gap. Those gaps are put to the developer at a blocking
    end-of-phase checkpoint, as ruled residuals.
  - No new tests, and no `/gsd-validate-phase` auditor.
  - `43-VALIDATION.md` stays 109 LF lines, with GC43-IN-08's name on line 65
    (`47-DEBT-ALL-CHECK.py.txt:116-123`). `41:24`, `42:33` and `43:27` keep their text.

#### Phase gate
- **D50-15 (F15):** "Run-service, shard, v6, touched (Recommended)".
  - One background run, uncut, covering:
    - every `tests/test_run_service_*.py`;
    - every `tests/test_suite_shard_*.py`;
    - `tests/test_demo3_debt_suite_measurement.py`;
    - `tests/test_v6_closing_packet.py` and `tests/test_v6_closing_gate.py`;
    - the files holding the 13 ids.
  - Every `tests/test_demo0_*.py` is included only if an HXF fix touches a DEMO-0 test.
  - The expected failures are pre-registered from the HXF rulings.
  - The governed six-shard suite stays in Phase 51.

#### Agent readings (not rulings; the developer was shown both in the confirmation call)
- HTST-03 is scoped to the two checks that T-44-120 and IN41-05 name: the crash-matrix HEAD-blob
  test and `pin_problems`. Other CRLF tolerances, such as `tests/test_suite_shard_six_tools.py:383`
  `record_unchanged_problems`, are not in scope.
- No non-venv interpreter is used. D50-05 needs none, and CLAUDE.md's binding stands unamended.

#### Closed by record (no fork; evidence at HEAD)
- **CR40R7-04:** the review's fix is "None required. Disclose" (`40-REVIEW-R7.md:139-150`).
- **CR40R5-09:** the review rates it "acceptable" (`40-REVIEW-R5.md:325-340`).
- **UR44-07 parts 1-2:** see D50-08.
- **The GC43B/C/D overlap:** closed in Phase 49 (`49-HARDENING-RECORD.md`, D49-08).
- **CR40-09's skip half:** `scripts/suite_shard_tools.py:411-420`.
- **CR45R2-I3, partly:** the existing comment at `tests/test_run_service_retained_gates.py:538-539`.
  The rest is in D50-11.

### Claude's Discretion
- How the plans and waves are split, subject to these orders:
  1. 50-01 (the diagnosis) comes first.
  2. The F3 checkpoint follows its commit.
  3. HXF fix plans come after the checkpoint.
  4. The EMS `!` records bracket the HXF work.
  5. Nyquist is last.
- The names of the new constants and tests, provided each is pinned and has a negative control.
- The wording of docstring limits and procedure sentences.

### Deferred Ideas (OUT OF SCOPE)
- Other CRLF tolerances in governance tests (for example `test_suite_shard_six_tools.py:383`): out of HTST-03 scope by agent reading, so carry them to the Phase 51 gate list if wanted.
- B3 items recorded as stated limits (CR40R4-09/10/11/12/13/14, CR40R5-03): candidates for a later milestone.
- The Phase 40 checker limits (D50-10): recorded, not fixed.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| HTST-01 | The enumeration label-set check no longer passes by silently skipping off CPython 3.12 (T-44-118) | D50-05 traced. See § Ruling traces, D50-05: the block is `:8486-8497`, nothing else reads it, and the test name must stay (`44-SECURITY.md:334` cites it). |
| HTST-02 | The frame and traceback introspection class is closed, widened or accepted (T-44-119) | D50-06. 0 widened sites at HEAD. All 30 samples still give one site, and each of 6 candidate samples gives one site (`frame_widen.py`). |
| HTST-03 | A CRLF-only change to an LF-blob file is detected or allowlisted, with IN41-05's HEAD leg (T-44-120) | D50-07. Of 83 src files, 76 match raw and 7 match only after stripping, and those 7 are the allowlist exactly. Of 45 pinned files, 40 match raw and 5 after stripping. HEAD blob equals the opening blob for 45 of 45 (`crlf50.py`). |
| HTST-04 | The remaining DEBT_ALL test-governance items are each fixed or recorded | The 34 ids are mapped to D50-08/09/10/11 or to closed by record (§ HTST-04 id map). Stops S2, S3 and S4 apply. |
| HTST-05 | The estimate rows lose the `(h:mm:ss)` suffix through the procedure, and the partition test passes | D50-12. 4 rows (`:18`, `:48`, `:243`, `:248`). The only reader is `tests/test_suite_shard_six_tools.py:40`/`:186`, and no digest pins it. |
| HXF-01 | A written diagnosis of each of the 13, measured where measurable, before any fix plan | The 13-id run: 13 failed in 1137.64s, each with its recorded cause (§ Pre-registration A). Timed-build pitfall P2. |
| HXF-02 | Each of the 13 is fixed or kept by ruling; the list changes only by ruling; `../ems` is unchanged | D50-03/04/14. Stop S1, the six_tools readers of the default. Stop S8, the bracket ordering. EMS command form P3. |
| HNYQ-01 | Each 40-46 VALIDATION.md is Nyquist-compliant, or its gaps are ruled residuals | D50-13. Line counts, flags, cited lines and the post_state constraints are in § Pre-registration G. Open question Q3 is the "passing" evidence for files outside the gate. |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- **The threat-model rule.** Every `mitigate` row names an executable check (a test function, a schema constraint, or a command with its assertion) that exists in the tree or is created by a task in the same plan. Otherwise the row is `accept` with a rationale. A `checkpoint:human-verify` is never satisfied by agent text and never auto-approved. A partial ruling closes only what it names.
- **The interpreter.** Use only `./.venv/Scripts/python.exe` (T-1-28). The venv is Python 3.12.10, and `hayes_verify` resolves to this tree's `src/` (Phase 49 pre-registration).
- **The protected worktree** (T-1-11):
  - never run `git clean`, `reset`, `stash`, `checkout --` or `restore`;
  - never run `ruff check --fix` or a repo-wide ruff;
  - lint only the edited files.
- **Scope.** Fixture-only: no live run, push, merge, workflow dispatch or binding activation. The v4.1 DEMO-1B amendment does not apply to v6.1.
- **Never stage** `CLAUDE.md` (sha256 `0555b210993a59cb...`, ` M`) or `tests/demo3_run_request_draft.py`.
- **Anti-patterns.**
  - Workflow steps emit bare `python`.
  - Code review's Tier-3 fallback over-scopes, so pass `--files`.
  - A `cd` persists between Bash calls, so use absolute paths.
- **Dispatch rule (v6.1).**
  - Each PLAN.md has `## Permitted paths (v6.1 dispatch rule)`.
  - `scripts/suite_shard_tools.py` may be listed (D50-01), and no other `scripts/` file.
  - Never permitted: `pyproject.toml`, `.gitignore`, any `conftest.py`, `tests/__init__.py`, `generated/`, `contracts/`, `../ems`.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Label-set, frame sweep and HEAD-blob gates (D50-05/06/07) | Test governance (`tests/test_run_service_crash_matrix.py`) | — | Each is a test-only check over `src`; no `src` edit is permitted |
| Pin and HEAD leg (D50-07, IN41-05) | Test governance (`tests/test_run_service_pins.py`) | git object reader (`src/hayes_verify/demo1a_git_reader.py`, read-only use) | The HEAD leg must use `reader.walk_blobs`, because `:186-189` bans process starts and literal blobs |
| Expected-failure baseline (D50-04) | Measurement tool (`scripts/suite_shard_tools.py`) | Its tests (`tests/test_suite_shard_six_tools.py`) | The tool's defaults are what Phase 51's `union-check` and `measure-record` use |
| Tool hardening (D50-09) | Measurement tool | Procedure text (`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`) | Code fixes go in the tool; the limits that are not fixed go in § Stated limits |
| Estimates text (D50-12) | Data file `tests/suite_estimates.json` | `load_estimates` (tool) | Text only; `_FINAL_RE` (`:62-64`) already accepts both forms |
| UR44-07, accept rows, closed-by-record items (D50-06/08) | Planning records | — | `44-SECURITY.md` is not edited |
| Nyquist (D50-13) | Planning records (`40..46-VALIDATION.md`) | — | Record-first and line-neutral; no new tests |

## Standard Stack

No new libraries. Everything uses what is in the tree.

| Tool | Version (measured) | Use |
|------|-------------------|-----|
| CPython (venv) | 3.12.10 (`./.venv/Scripts/python.exe --version`) | The only interpreter |
| pytest | 8.4.2 (`-m pytest --version`) | Always with `-p tests.aa4_suite_netblock` and never with `--basetemp`. `.pytest-temp` is git-ignored (`git check-ignore`) |
| git | 2.54.0.windows.1 | Read-only verbs only. `core.autocrlf=false` |
| `hayes_verify.demo1a_git_reader` | in tree | Verbs: `cat-file`, `rev-parse`, `for-each-ref`, `merge-base` (`:102-104`). Functions include `walk_blobs(commit, repository_root=)` (`:421`), `resolve_head_commit` (`:626`), `resolve_ref` (`:548`) and `read_blob_bytes` (`:534`) |
| `ast` (stdlib) | — | All the sweeps |

## Package Legitimacy Audit

Phase 50 installs no external package. slopcheck was not run because no package is recommended. **Packages removed:** none. **Packages flagged:** none.

## Ruling traces (Q8 surface, item by item)

### D50-05: T-44-118
- **Site.** `tests/test_run_service_crash_matrix.py:8481-8503`. The guard is at `:8486`, the nine labels at `:8487-8497`, and the docstring at `:8482-8484`.
- **Readers.** `sys.version_info` appears only at `:8486` and `:8970`. The test name is cited by `44-SECURITY.md:334` (T-44-100b, "Named test(s) exist exactly once under tests/ at HEAD"), so **do not rename it**.
  - No test elsewhere reads this block.
  - `v6_closing_packet` quotes the T-44-118 row and PR44-03 by marker, and it is evaluated at the recorded K `06438fc021...` (`46-RED-OBSERVATIONS.md:3074`; `tests/v6_closing_packet.py:146-154`). Later test edits therefore do not move it.
- **Constraints on the new function and test:**
  - No `subprocess`. `test_the_tracked_src_listing_runs_only_git_ls_files` (`:6493-6523`) pins the owners to exactly `_tracked_src_python_files` and `_head_src_python_blobs`.
  - No line over 100 characters (`tests/test_lint_line_length_regression.py` pins the carve-out set).
  - The (3, 13)/(3, 14)/non-win32 cases are pure calls, with no `sys` rebinding.
- **Existing helpers to reuse.** `ENUMERATION_ABSENT_BY_VERSION :8922-8925` and `ENUMERATION_ABSENT_FROM_3_13 :8926-8930` stay unchanged. The new function only fails closed off (win32, 3.12).
- **Q8 result:** no unnamed movement. Agent reading, not a ruling.

### D50-06: T-44-119
- **Sites.**
  - `FRAME_INTROSPECTION_NAMES :9009-9031` (21 names);
  - `FRAME_INTROSPECTION_MODULE :9032`;
  - `TRACKED_SRC_FRAME_REACH = () :9033`;
  - `FRAME_INTROSPECTION_SAMPLES :9035-9066` (30 samples);
  - `_frame_introspection :9069-9103`;
  - `test_no_other_tracked_src_module_introspects_frames :9106-9128`.
- **Counts are asserted nowhere else.** `git grep` finds no reader of `FRAME_INTROSPECTION*`, `_frame_introspection` or `TRACKED_SRC_FRAME_REACH` outside the crash matrix. Neither "21" nor "30" is asserted. The only asserted relations are at `:9112-9114`: every name has a sample, and each sample gives exactly one site.
- **Measured in memory** (`50-research/frame_widen.py`, which reuses the module's own `_frame_introspection`):
  - The 30 existing samples each still give **1** site under the widened rules.
  - Each of these candidate samples gives **1** site:
    - `import pdb`;
    - `from bdb import Bdb`;
    - `from pdb import set_trace`;
    - `import pdb as debugger`;
    - `breakpoint()` (kind `name`, text `breakpoint`);
    - `logging.traceback.walk_stack(None)` (one attribute site, `logging.traceback`).
  - Over the 82 tracked src modules other than entry (83 listed), the current sites are **0** and the widened sites are **0**. `git grep -nE "\b(pdb|bdb|breakpoint)\b" -- 'src/*.py'` finds 0. `\btraceback\b` occurs only in prose: `demo0_authority_record.py:94,148,656`, `demo1b_run.py:419`, and `run_service_entry.py:2039,2085,2099` (entry is excluded).
- **Design note (agent reading).** Keep `breakpoint` **out of** `FRAME_INTROSPECTION_NAMES`. Adding it there would also make it an attribute, keyword and string-argument match, which is wider than the ruled "name rule" and changes the 21-name relation. Use separate constants (for example `DEBUGGER_MODULES = ("pdb", "bdb")` and `BREAKPOINT_NAME = "breakpoint"`), appending one sample per member to `FRAME_INTROSPECTION_SAMPLES`.
- **Stale prose (soft stop S7).** The block comment `:8991-9006` ("this sweep claims only the listed spellings") and the test docstring `:9109-9110` ("Other spellings are accepted under R44-102") read narrower than the code once it is widened. D50-06 names no comment or docstring edit.

### D50-07: T-44-120 with IN41-05
- **The crash-matrix comparison** is at `:8741-8748`, and the ruled line is `:8745-8747`.
- **Readers of that comparison:**
  - `_raw_blob_id` (`:8890-8896`) and its sample test (`:8899-8905`) stay unchanged;
  - `test_no_swept_src_file_holds_a_cr_after_crlf_stripping` (`:9145-9157`) stays valid. It covers files committed raw with CRLF, and there are none (`git ls-files --eol -- src`: `75 i/lf w/lf`, `7 i/lf w/crlf`, `1 i/none w/none` = `src/hayes_verify/pilots/__init__.py`);
  - `HEAD_SRC_LISTING_BODY :8696-8709` and `_head_src_python_blobs` are not touched.
- **Measured** (`crlf50.py`, read-only):
  - Of 83 src `.py` files at HEAD, **76** match raw, **7** match only after stripping, and **0** drift.
  - The strip-only set equals the D50-07 tuple exactly, in sorted order. So the allowlisted comparison yields `drifted == []` at HEAD.
- **A planted test needs a callable comparison.** Today it is inline in the test body. Extracting it into a helper (for example `_head_blob_drift(files, blobs, allowlist)`) moves the whole loop `:8741-8748`, not only `:8745-8747`. Agent reading, not a ruling: the change is inside "the `:8745-8747` comparison". Disclose it in the SUMMARY.
- **Stale prose outside the named passages (soft stop S6):**
  - `:8875` (history: "which now passes a file whose raw bytes or CR-stripped bytes hash");
  - `:9136-9137` ("44-21's HEAD-blob comparison accepts a file whose CR-stripped bytes hash to its blob").
- **`pin_problems`** is at `tests/test_run_service_pins.py:62-76`, and the ruled lines are `:72-73`.
- **Its plant** `test_a_planted_drift_is_reported :140-178` uses `aa4_planted.py`, which is not allowlisted. So `:148-150` flips to `[f"{lf_path}: blob differs from the one at {OPENING_COMMIT}"]`, which is named.
  - The `cr_path` leg (`:158-162`) keeps the committed-CR behaviour.
  - Every other leg is unchanged.
- **Measured over the 45 pinned files:**
  - **40** match raw, **5** match only after stripping (the five `aa4_*` CRLF files), and 0 drift.
  - The two `stream_adapter_*` files are not in the pinned set (prefixes `aa4_`, `demo1a_`, `demo1b_`, `demo2_`, `demo3_`; `PIN_NAMED` `:35-38`). Their allowlist entries are therefore inert in `pin_problems`, but required in the crash matrix.
- **The IN41-05 HEAD leg:**
  - `git diff --name-status ba327723bc HEAD -- <pinned globs>` gives **0** lines, and the in-memory check gives "HEAD blob != opening blob: 0".
  - So the new leg passes at HEAD.
  - It must use `reader.resolve_head_commit(repository_root=REPO_ROOT)` (already used at `:182`), then `reader.walk_blobs(head, repository_root=REPO_ROOT)`. `walk_blobs` requires an object name and has no `HEAD` literal path.
  - The HEAD tree has 120 subtrees (121 `cat-file tree` reads); the opening tree has 107.
- **The `:186-189` constraint is a pitfall (P1).** `re.findall(r"\b[0-9a-f]{40}\b", source) == [OPENING_COMMIT]` and `("sub" + "process") not in source` are **substring checks over the whole file source, comments and docstrings included**. Two consequences:
  - The new docstrings must not contain the word "subprocess". The ruling's own phrase "uses no subprocess" cannot be written in that file.
  - No 40-hex literal other than `OPENING_COMMIT` may appear.
- **Stale module docstring (soft stop S5).** `tests/test_run_service_pins.py:7-8` says "A working-tree CRLF is read as LF only where the committed blob holds no CR, so a checkout's line endings are not drift". After D50-07 this is false for non-allowlisted paths. D50-07 does not name it.
- **Where the allowlist tuple lives (agent reading).** It can be one literal in `tests/test_run_service_pins.py`, imported by the crash matrix, or two literals plus an equality test. The crash matrix does not import the pins module today (`:28-49`). Adding the import is allowed by the subprocess-owner pin, which is about `subprocess` only.

### D50-04: the new live constant
**Where each default lives:**
- `union_problems(whole_ids, run_texts, expected_failed=EXPECTED_FAILED_IDS)` is at `scripts/suite_shard_tools.py:387`.
- `_cmd_union_check` calls `union_problems(whole, texts)` (`:624`), so it takes the default.
- `_cmd_measure_record` calls `union_problems(whole, texts)` (`:702`). The prior-record re-check at **`:811-813`** compares `one["failed_ids"] == sorted(EXPECTED_FAILED_IDS) == old["known_failed_ids"]` and `sum(...) == len(EXPECTED_FAILED_IDS)`.
- `measurement_record` hard-codes `"known_failed_ids": sorted(EXPECTED_FAILED_IDS)` (`:521`). This is a body literal, not a parameter.
- The CLI (`main`, `:847`) has no flag that sets the expected set.

**Readers that must stay unchanged, and stay green because they read the historical constant:**
- `tests/test_suite_shard_six_measurement.py:44`, `:412-424`;
- `tests/test_suite_shard_phase45_measurement.py:44`, `:70`, `:167-170`;
- `tests/test_demo3_debt_suite_measurement.py:305`, `:409-411`;
- `tests/test_v6_closing_packet.py:1959-1969` (reads `SUITE-MEASURE-PHASE-45.json`);
- `tests/test_suite_shard_signed_list.py:214` (E7a; read only over OPENING to BOUND).

**`PINNED_RECORDS`** (`tests/test_suite_shard_six_tools.py:45-60`) pins the Phase 39 record, `39-DISPOSITION.md` and the Phase 38 checkpoint. None of them is a tool or estimates file, so D50-04 does not touch them.

**Readers of the defaults** (Q8: see stop S1). If the new constant differs from the 13, these turn red. All are in `tests/test_suite_shard_six_tools.py`:
- `test_the_demo0_provenance_ids_rule_is_load_bearing :352-371`. Its assertions at `:361` and `:363` call the default, and `:371` asserts `default == TOOLS["EXPECTED_FAILED_IDS"]`.
- `_record_plant :530-571` plants exactly `TOOLS["EXPECTED_FAILED_IDS"]` as failures. It feeds:
  - `:583-595` (`failed 13`, `PROBLEMS 0`, exit 0);
  - `:598-643` (`:611` exit 0, `:625-626`);
  - `:646-659`;
  - `:662-686`, the ceiling test: it would REFUSE instead of printing CEILING, so `:678-682` changes;
  - `:731`;
  - `:764-783` (`_skip_plant`);
  - `:786-815`;
  - `:818-855` (the control at `:854`);
  - `:858`;
  - `:955` (`:967-968`);
  - `:1043-1075` (`:1056-1057` "failed 13").

If all 13 are kept, the new constant must equal `EXPECTED_FAILED_IDS` in the same order for `:371` to hold. Then nothing moves.

**The 13 at HEAD:**
- `KNOWN_FAILED_IDS` (9, `:57`, from `_KNOWN_FAILED_PAIRS :18-55`);
- `S13_TIMEOUT_IDS` (2, `:239-248`);
- `EXPECTED_FAILED_IDS` (13, `:249-258`).

### D50-09: tool hardening (each item's Q8 check)
**Is the tool pinned?** No. The tool, the procedure and the estimates file have no blob or digest pin at HEAD:
- E6, E7 and E7a are checked only over OPENING to BOUND (`tests/test_suite_shard_completeness_bound.py:28`, `BOUND = e052f4612d...`) and OPENING to `0bee44c6cd` (`tests/test_suite_shard_completeness.py:676-690`). Neither commit is HEAD.
- `git grep 98f38d8ecf` (the procedure blob) finds nothing.
- `scripts/suite_shard_tools.py` has no `test_` def, so the D40-07 standing check (`:712-722`, which covers `tests/` and `scripts/`) cannot be tripped by it.

| Item | Change | Existing assertions it could move | Verdict |
|---|---|---|---|
| CR40R5-06 | `:1` docstring "Launches no test run" | none (no test reads `__doc__` of the tool) | clean |
| CR40R5-04 | `commit_ok` (`:657-667`): exact type, `GIT_*`-dropped `env` | `:818-855` expects `REFUSED run commit is not a commit in the repository: {zeros}` and `: {blob}`; keep the message text. A blob gives type `blob`, and zeros fail, so both stay refused | clean if the messages are kept. The test needs a tag object: see open question Q2 |
| CR40R7-02 | read `args.whole` once (`:698`, `:741`) | `:604-616`, `:1066-1075` compare `output_sha256` with the sha of the file; same bytes | clean |
| CR40R4-08 | distinct count "beside the length" (`:638`) | **`:589`** `out == [f"whole {count} runs [14, 1, 1, 1, 1, 1] failed 13", "PROBLEMS 0"]` and **`:1056-1057`** `summary = f"whole {..} runs ..."; lines["bad"] == [summary, "PROBLEMS 0"]` | **stop S2** unless the count is printed only when it differs from the length |
| CR40-09 | report xfail/xpass ids in `union_problems` (`:387-421`) | none. No plant has XFAIL or XPASS (`_run` `:98-108`). Real `xfail` markers at HEAD: **0** (`git grep` finds only plant strings in `test_demo1b_live_package_replay.py:199` and `test_demo1b_run.py:1136,1143`) | clean |
| CR40R4-15 | empty whole reported. Agent reading: in `_cmd_collect_check` (`:609-617`) only, not in `collection_partition_problems` | `collect-check` is called by no test; `collection_partition_problems` is called at `tests/test_suite_shard_partition.py:455-460` with non-empty inputs | clean if placed in the CLI |
| CR40-20 (tool) | refuse a repeated stem in `file_case_counts_from_xml` (`:268`) (and `file_seconds_from_xml` `:95` if the planner applies it there) | `:138-170`, `tests/test_suite_shard_partition.py:481-484` use distinct stems. The real manifest has **0** duplicate stems over 288 files | clean |

**Other constraints for the procedure and the template:**
- **The procedure** (`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, 265 LF lines; § Stated limits `:259-265`, § Re-sharding rule `:244-257`) is read by `test_the_documented_shard_commands_use_the_bound_interpreter_and_no_selection_flags` (`tests/test_suite_shard_partition.py:487-499`). Any fenced command added must use `./.venv/Scripts/python.exe -m pytest` with allowlisted tokens only. **Add prose only, with no fence.** `pytest_command_count(procedure) >= 3` must still hold.
- **The template** blob `6de48d7211...` is unchanged (`git hash-object` measured).

### D50-10: Phase 40 checkers (docstring limits)
**The functions at HEAD:**
- `tests/test_suite_shard_signed_list.py`: `_DATE :110`, `derived_status :885`, `preamble_digest :976`, `checkpoint_problems :997`, `record_answer :1129`, `gate_plan_problems :1250`, `TYPED_FORMS :1457`;
- `tests/test_suite_shard_completeness.py`: `touched_paths :64`, `manifest_change :202`.

**Docstring edits shift line numbers.** Nothing pins these files' lines:
- `git grep -nE "test_(suite_shard_...|run_service_...)\.py:[0-9]+" -- tests scripts` finds nothing;
- no `inspect.getsource` or `__doc__` read exists in these files.

**The bound test** reads OPENING to BOUND trees only, so `facts[2] == "content"` (`tests/test_suite_shard_completeness_bound.py:52`) is unaffected. `40-CHECKPOINT-SHARD-EDITS.md` is not opened.

**Q8 result:** clean.

### D50-11: self-evidence and names
- **The renames are outside D40-07.** `tests/test_run_service_retained_recovery.py` and `tests/test_suite_shard_six_tools.py` are both **absent at `409ceff8a2`** (`git cat-file -e` fails), so `removed_tests` in `:712-722` never reads them.
- **Who cites the CR45R2-I1 name.** Only `45-04-PLAN.md`, `45-08-PLAN.md`, `45-08-SUMMARY.md`, `45-REVIEW-2.md`, `50-CONTEXT.md` and `50-DISCUSSION-LOG.md` (`grep -rl`). No VALIDATION file, test or v6 quote cites it.
- **`v6_closing_packet` is not affected by the rename.** It resolves quoted test names at K (`defined_test_names`, `tests/v6_closing_packet.py:1702-1712`, `UNRESOLVED_TEST_NAMES = ()` `:1691`), so a rename after K does not move it.
- **CR40R8-02 renames the local at `:967` only.** It is used at `:967`, `:968` and `:981`. The `eleven` at `:354` (in `test_the_demo0_provenance_ids_rule_is_load_bearing`) really holds 11 and **must not** be renamed.
- **CR43-11:**
  - `OUTCOMES :221-229` is read by `:444-447` and by `test_the_command_reads_no_environment_variable_at_run_time :795-826`. Its line `:810` asserts `sorted(observed names) == sorted(OUTCOMES names)`, so the new tuple must be driven by a **new** test (stop S3 explains the remaining risk).
  - Drivers already exist:
    - exit 36 and RAISED: `_plant_escaping_failure :243-264` and `ESCAPE_TARGETS :237-240`;
    - PUBLISH_REFUSED: `tests/test_run_service_entry.py:706` (`"package_refused"`);
    - the pre-run 35 for an unreadable fixture: `tests/test_run_service_entry.py:380` (planted `OSError`);
    - an exit 33 reached before `run()`: `tests/test_run_service_command.py:987`.
  - `_RecordingEnviron :383-412` today records `get`, `__getitem__`, `__contains__`, `__iter__`, `keys` and `items`.
- **R5-IN42-02/03** (`tests/test_run_service_store_gates.py:649-695`). Measured in memory (`ns_scope.py`), with a scope-resolved and de-duplicated variant swapped into the module object (no file written):
  - Of 80 cases (the real store plus 79 `MUTATION_PLANTS`), **1** differs: `namespace_bound_twice` goes from 2 messages to 1.
  - **79 of 79** plants keep their expected message.
  - `test_the_round_five_rules_are_load_bearing` asserts `set(record_mutation_problems(twice)) == {twice_expected}` (`:1824`) and `record_mutation_problems(annotated) == [annotated_expected]` (`:1823`). Both still hold.
  - The review's own input, `def g2(namespace): return namespace.get('x')` nested beside `namespace = globals()`, goes from `['namespace name bound more than once: namespace', 'attribute of a namespace: get']` to `['namespace name bound more than once: namespace']`. It is still red, because `_bindings_of` walks nested scopes (stop S4).
  - A plant that shows the ruled load fix:

    ```
    def f():
        namespace = globals()
        return namespace["x"]
    namespace = {}
    def g():
        return namespace.get("x")
    ```

    The current rule reports `attribute of a namespace: get`; the scoped rule reports nothing.
- **CR45R2-I3.** `test_the_transport_importer_gate_is_load_bearing` (`tests/test_run_service_retained_gates.py:537`) has no docstring today, only the comment at `:538-539`. Adding a docstring moves no pin.
- **CR40-20 (test half).** The fix is `:156-163` (`stray` passed through a one-element loop over `merged_junit`). Add a direct `file_case_counts_from_xml(stray, known)` call.

### D50-12: the estimate suffix
- **The rows.** Four rows carry the suffix:
  - `:18` `"4 passed in 72.49s (0:01:12)"`;
  - `:48` `"687 passed in 264.25s (0:04:24)"`;
  - `:243` `"63 passed in 72.36s (0:01:12)"`;
  - `:248` `"50 passed in 270.05s (0:04:30)"`.
- **The file.** It is 49 entries, 251 LF lines, no CR, blob `e0b38e7db7...`.
- **Readers.** The only test reader is `tests/test_suite_shard_six_tools.py:40`/`:186-200`, and it needs the file to end in LF with no CR. No test, record or v6 quote pins the blob. `v6_closing_packet` has no `suite_estimates` reference.
- **The new test** should match `r" \(\d+:\d\d:\d\d\)$"` on every `summary_line`: 4 hits at HEAD, 0 after.
- **Disclosure.** Procedure `:88-95` defines an estimate as recorded "with the summary line it came from". After the strip the text is no longer verbatim pytest output. This is ruled as text-only, so disclose it in the SUMMARY; it is not a stop.

### D50-13: Nyquist
- **Line-cited references** to 40-46 VALIDATION (`git grep -noE "4[0-6]-VALIDATION\.md:[0-9]+"`):
  - `41:24` (41-VERIFICATION ×2, 41-HUMAN-UAT);
  - `42:33` (42-HUMAN-UAT, 42-RULINGS-REVIEW-2);
  - `43:27` (43-RULINGS-REVIEW);
  - `43:65` (REQUIREMENTS, 43-08 PLAN/SUMMARY, 43-REVIEW-GAPCLOSURE ×2, 47-CONTEXT, 47-DEBT-DISPOSITION, 47-DISCUSSION-LOG, 47-02 PLAN/SUMMARY ×3 each, v6.0-MILESTONE-AUDIT).
- **Not read by any test.** No test reads any 40-46 VALIDATION file. `v6_closing_packet` does not quote them. No 40-49 VERIFICATION carries a digest over them.
- **`post_state`** (`47-DEBT-ALL-CHECK.py.txt:116-123`) needs `43-VALIDATION.md` to have:
  - exactly 109 `\n`, a final LF and no CR;
  - `OLD_NAME` 0 times;
  - `NEW_NAME` (`test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate`) **exactly once**, on line 65.

  So the row mapping must not write that test name a second time (pitfall P6).

## Q8 Stops (each needs the developer; file:line)

| # | Ruling | What the ruled change would also move (not named) | Evidence |
|---|---|---|---|
| **S1** | D50-04 | If any id is ruled fixed, the new constant as the default flips ≥12 six_tools tests (list in § D50-04). The prior-record re-check `scripts/suite_shard_tools.py:811-813` reads `EXPECTED_FAILED_IDS` and is not named as a "default". If all 13 are kept: no movement, provided order is identical. | `tests/test_suite_shard_six_tools.py:361`, `:363`, `:371`, `:530-571`, `:588-589`, `:611`, `:625-626`, `:653`, `:668`, `:678-682`, `:783`, `:806`, `:854`, `:967-968`, `:1056-1057`; `scripts/suite_shard_tools.py:521`, `:811-813` |
| **S2** | D50-09 CR40R4-08 | An unconditional "distinct count beside the length" changes the `union-check` summary line that two exact-equality assertions pin | `tests/test_suite_shard_six_tools.py:589`, `:1056-1057`; `scripts/suite_shard_tools.py:638` |
| **S3** | D50-11 CR43-11 | Driving the new tuple inside the existing test changes `:810`. Recording `values`/`__len__` changes the recorder that the existing `:795` test uses, so a `values()`/`len()` read on one of the seven existing paths would turn that test red. Any env read found on a new path is a `src` defect, and no plan may fix it. | `tests/test_run_service_command.py:383-412`, `:795-826`, `:810`; `.planning/phases/43-*/43-REVIEW.md:351-367` ("I found no env read on the undriven paths by inspection"; not run) |
| **S4** | D50-11 R5-IN42-02 | The ruled load-scoping leaves the review's own reproduction red, through `_bindings_of`'s nested walk. Clearing it would need `_bindings_of` scoped as well (`:644-646`), which is not named, and `_bindings_of` is monkeypatched by the load-bearing leg at `:1826` | measured, `50-research/ns_scope.py`; `42-REVIEW-5.md:204-216` |
| **S5** | D50-07 | The pins module docstring states the CRLF tolerance as design | `tests/test_run_service_pins.py:7-8` |
| **S6** | D50-07 | Prose outside the named passages describes the old comparison | `tests/test_run_service_crash_matrix.py:8875`, `:9136-9137` |
| **S7** | D50-06 | The comment and docstring say other spellings are accepted under R44-102 and that only the listed spellings are claimed | `tests/test_run_service_crash_matrix.py:8991-9006`, `:9109-9110` |
| **S8** | D50-14 | "Before the first HXF plan": 50-01 is HXF-01's plan, and its 13-id run and timed `demo0_summary` build read `../ems` (`tests/test_demo0_summary.py:41`, `_provenance_mismatches :373-379`). It is unclear whether the bracket opens before 50-01 or before the first fix plan. Disclosure: this research made one read-only 13-id run (which reads EMS) at HEAD before any bracket, and read `C:\temp\standars\ems\.git\HEAD` (`ref: refs/heads/feature/ems-aa3-archive-applicability-authority`) with the Read tool. | `50-CONTEXT.md` D50-14 |

S5, S6 and S7 are prose only: docstrings and comments, not codes, counts or assertions. Agent reading, not a ruling: they are stops only if the developer treats prose as in scope. D50-05 and D50-07 named docstring lines explicitly, which suggests prose needs naming. Ask once, covering all three.

## Shard and floor arithmetic

Measured with the partition test's own `ast_floor` (`50-research/floor50.py`), against the manifest (`measured: true`, `unsharded_collected` 7227, 288 files):

| Shard | Recorded | Floor | **Margin** | Recorded s |
|---|---|---|---|---|
| shard-1 | 46 | 8 | 38 | 2992.53 |
| shard-2 | 1493 | 746 | 747 | 3296.49 |
| shard-3 | 1151 | 751 | 400 | 3074.73 |
| shard-4 | 1497 | 896 | 601 | 3586.83 |
| shard-5 | 1305 | 806 | 499 | 3241.42 |
| shard-6 | 1735 | 1661 | **74** (re-measured: same) | 2923.06 |

| File touched by Phase 50 | Shard | AST defs | Planned new defs (agent estimate) |
|---|---|---|---|
| `tests/test_run_service_crash_matrix.py` | 6 | 123 | 3-4 (D50-05: 1, D50-06: 1, D50-07: 1-2) |
| `tests/test_run_service_pins.py` | 6 | 6 | 2-3 (allowlisted plant, non-allowlisted plant, HEAD leg) |
| `tests/test_run_service_command.py` | 6 | 19 | 1 |
| `tests/test_run_service_store_gates.py` | 6 | 21 | 1-2 |
| `tests/test_run_service_retained_recovery.py` | 6 | 8 | 0 (rename) |
| `tests/test_run_service_retained_gates.py` | 6 | 14 | 0 (docstring) |
| `tests/test_suite_shard_six_tools.py` | 2 | 26 | 10-14 (D50-09 ×7, D50-11 ×3, D50-12 ×1, D50-04 ×2 in re-plan) |
| `tests/test_suite_shard_signed_list.py` | 2 | 9 | 0 |
| `tests/test_suite_shard_completeness.py` | 3 | 4 | 0 |

- **Shard-6 total.** About 7-10 new defs against a margin of 74, so it fits. Shard-2 has room for about 14 against 747.
- **No new test file is needed.** Everything fits in existing, manifest-listed files. So no manifest row and no estimates entry (procedure § A new test file, `:98-109`) is required, and SC5's "any test added is listed in `tests/suite_shards.json`" holds through the file rows.
- **Agent recommendation, not a ruling:** create no new file. A new file would also need a single-file timing run for its estimate.
- **Note.** `ast_floor` counts `def`s, so a parametrised test adds 1 to the floor however many ids it yields.

## Pre-registration figures (measured by this research; executors compare, never derive)

### A. The 13 ids (one background run, `-p tests.aa4_suite_netblock -rA -q`, at HEAD `356174b047`)
- **Result.** `13 failed in 1137.64s (0:18:57)`, EXIT 1. Output: `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\f94c4009-e147-462f-8f4a-cafd953e9b5c\scratchpad\50-research\xf13-run.txt`.

| # | Node | Observed first failure |
|---|---|---|
| 1 | `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest` | `AssertionError: evidence/demo1a_runs` / `assert not True` (`evidence/demo1a_runs` exists) |
| 2 | `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces` | `assert True is False` on `(REPO_ROOT / 'evidence').exists()` |
| 3 | `...certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify` | same as #2 |
| 4 | `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch` | `assert None is not None` |
| 5 | `...readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim` | `assert False is True` |
| 6 | `...readonly_proof.py::test_no_reflog_identity_enters_the_record` | "the reflog line carries no identity segment" |
| 7 | `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` | bytes differ, "At index 4381 diff: b'f' != b't'" |
| 8 | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` | `14-14-SUMMARY.md :: 118` and `:: 124` headings hidden |
| 9 | `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` | unmutated baseline not green (because of #8) |
| 10 | `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected` | `subprocess.TimeoutExpired` on `hayes_verify.demo0_summary --output ...` |
| 11 | `...terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` | same as #10 |
| 12 | `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` | `['ems_commit', ..., 'EXTERNAL_REPOSITORIES_MODIFIED'] == []` (2 items) |
| 13 | `...demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` | same as #12 |

**Note for 50-01.** D50-02 allocates 50-01's own single run. This research run is not a substitute for it, and is a prior measurement for comparison only. The S13 pair timed out again, so the timed build is still needed for the margin.

### B. Collected and passed counts of every file Phase 50 touches
- **Collected.** One combined `--collect-only` over 24 files gave 1400 tests in 3.19 s, EXIT 0.
- **Passed.** One background run of 13 governance and run-service files gave **`273 passed in 176.37s (0:02:56)`**, EXIT 0, with 0 FAILED, 0 SKIPPED and 0 ERROR (`govrun50.txt`).
- **The crash matrix and v6 files** were not re-run. They passed in the Phase 49 gate at `ec0c2c37d9` (`49-VERIFICATION.md:278-298`: 1408 run-service, 50 v6 packet and 63 v6 gate, all passed), and `git diff --quiet 7968012f2e HEAD -- src schemas tests scripts` exits 0.

| File | Collected | Passed (source) |
|---|---|---|
| `tests/test_run_service_crash_matrix.py` | 691 | all (Phase 49 gate) |
| `tests/test_run_service_pins.py` | 6 | 6 (govrun50) |
| `tests/test_run_service_command.py` | 20 | 20 |
| `tests/test_run_service_store_gates.py` | 105 | 105 |
| `tests/test_run_service_retained_recovery.py` | 8 | 8 |
| `tests/test_run_service_retained_gates.py` | 14 | 14 |
| `tests/test_suite_shard_six_tools.py` | 26 | 26 |
| `tests/test_suite_shard_partition.py` | 11 | 11 |
| `tests/test_suite_shard_signed_list.py` | 9 | 9 |
| `tests/test_suite_shard_completeness.py` | 4 | 4 |
| `tests/test_suite_shard_completeness_bound.py` | 1 | 1 |
| `tests/test_suite_shard_six_measurement.py` | 18 | 18 |
| `tests/test_suite_shard_phase45_measurement.py` | 9 | 9 |
| `tests/test_demo3_debt_suite_measurement.py` | 42 | 42 |
| `tests/test_v6_closing_packet.py` | 50 | all (Phase 49 gate) |
| `tests/test_v6_closing_gate.py` | 63 | all (Phase 49 gate) |
| `tests/test_demo1a_certification_gate_record.py` | 64 | 63 + 1 expected failure (inferred, not run whole) |
| `tests/test_demo1a_certification_replay.py` | 11 | 9 + 2 expected (inferred) |
| `tests/test_demo1a_readonly_proof.py` | 33 | 30 + 3 expected (inferred) |
| `tests/test_demo1a_reconciliation.py` | 134 | 133 + 1 expected (inferred) |
| `tests/test_governance_coverage_phase_fourteen_checkpoint.py` | 19 | 18 + 1 expected (inferred) |
| `tests/test_governance_gate_mutation_kills.py` | 4 | 3 + 1 expected (inferred) |
| `tests/test_demo0_terminal_determinism.py` | 14 | 12 + 2 expected (R49-06 solo run: `2 failed, 12 passed in 380.18s`) |
| `tests/test_demo0_summary.py` | 44 | 42 + 2 expected (inferred) |

The "inferred" rows are not measured. The D50-15 gate is the first run that measures those files whole.

### C. Suffix rows
4 rows: `tests/suite_estimates.json:18`, `:48`, `:243`, `:248` (texts in § D50-12). The other 45 rows carry no suffix.

### D. CRLF src files
`git ls-files --eol -- src` gives 7 files as `i/lf w/crlf`, each `attr/` empty:
- `aa4_git_object_provider.py`, `aa4_github_app_launcher.py`, `aa4_live_runtime.py`, `aa4_real_evidence.py`, `aa4_run_orchestration.py`;
- `stream_adapter_aa4.py`, `stream_adapter_cpp3.py`.

`core.autocrlf=false`. 76 files match raw, 7 match only after stripping, 0 drift. Pinned: 40 raw, 5 strip-only, and 0 of 45 have a HEAD blob that differs from the opening blob.

### E. T-44-119 widened at HEAD
0 sites (current 0). 30 of 30 existing samples give one site, and 6 of 6 candidate samples give one site.

### F. R5-IN42 in memory
Of 80 cases, 1 differs (`namespace_bound_twice`, 2 messages to 1), and 79 of 79 plants keep their expected message.

### G. VALIDATION files
Raw bytes were measured in Python, because Git Bash `grep -c $'\r'` misreports. All seven are LF, with no CR. `git ls-files --eol` gives `i/lf w/lf`.

| File | LF lines | status | nyquist_compliant | wave_0_complete | ⬜ | ✅ | ❌ | `- [ ]` |
|---|---|---|---|---|---|---|---|---|
| 40 | 110 | draft | false | false | 1 | 49 | 1 | 6 |
| 41 | 86 | draft | false | false | 1 | 1 | 1 | 8 |
| 42 | 86 | draft | false | false | 1 | 1 | 1 | 13 |
| 43 | 109 | draft | true | false | 28 | 1 | 1 | 9 |
| 44 | 112 | draft | false | false | 24 | 7 | 18 | 14 |
| 45 | 98 | draft | true | false | 19 | 9 | 9 | 12 |
| 46 | 90 | draft | true | false | 15 | 3 | 13 | 10 |

- **Method.** Each marker character was counted per line. This differs from the scoping table's counts, which used another method. Executors should re-measure with the same script (`50-research/nyq50.py`).
- **Named tests.** Every `test_<name>` named in the seven files exists as a def under `tests/` at HEAD. The only unresolved tokens are globs (`test_run_service_`, `test_demo0_`) and one file stem (`test_demo0_summary`).

### H. Other pins
- Porcelain is `268`, before and after this research.
- `CLAUDE.md` sha256 starts `0555b210993a59cb`.
- `tests/suite_estimates.json` blob is `e0b38e7db7`; `scripts/suite_shard_tools.py` is 892 LF lines with blob `fd2733a3d4`; the procedure blob is `98f38d8ecf`; the template blob is `6de48d7211`.
- `v6.0` is an annotated tag: `git cat-file -t v6.0` gives `tag`, object `9b79806b07fc90120ed66f5e0e435e88b15e7d94`.

## HTST-04 id map (34 ids)

| Ruling | Ids |
|---|---|
| D50-09 code (tool) | CR40-09, CR40R4-08, CR40R4-15 (code), CR40R5-04, CR40R5-06, CR40R7-02, CR40-20 (tool half) |
| D50-09 procedure § Stated limits | CR40R4-09, -10, -11, -12, -13, -14, CR40R5-03, CR40R4-17, CR40R4-15 (sentence) |
| D50-10 docstrings | CR40-04, -05, -06, -14, -15, -16, -17, -18 |
| D50-11 | CR43-11, R5-IN42-02, R5-IN42-03, CR45R2-I1, CR45R2-I3, CR40R7-03, CR40-19, CR40-20 (test half), CR40R8-02 |
| D50-08 | UR44-07 |
| Closed by record | CR40R7-04, CR40R5-09 |

That is 34 ids. With IN41-05 (D50-07) and "the 13" (D50-02/03/04), there are 36 owner-50 rows (`47-DEBT-DISPOSITION.md:189-296`).

## Architecture Patterns

### Plan and wave shape (agent reading, not a ruling)

```
[developer ! EMS record #1]  <-- S8: before 50-01 (recommended) or before the first fix plan
        |
W1  50-01  HXF diagnosis -> 50-XF-DIAGNOSIS.md (1 run of the 13, pre-registered "13 failed";
           1 timed demo0_summary build with --output to scratch). Committed alone.
        |
W2  50-02  F3 checkpoint:human-verify, BLOCKING, 2 AskUserQuestion calls (clusters 3/4/2/2/2,
           <=4 per call), quotes the diagnosis; record of verbatim answers committed alone.
           Carries stops S1 (and S8 if unresolved) as separate questions.
        |
W3  50-03  crash matrix + pins: D50-05, D50-06, D50-07, IN41-05
W4  50-04  tool + six_tools: D50-09 code items, D50-11 six_tools items, D50-12
           (estimates file committed alone, then its test)
W5  50-05  run-service self-evidence: D50-11 command / store_gates / retained_*
W6  50-06  records + prose: D50-08 addendum, D50-06 accept row, closed-by-record items,
           D50-10 docstrings, procedure § Stated limits (D50-09)
        |
    -- re-plan after 50-02's answers (not in the initial set) --
W7+ 50-07.. HXF fix plans for the clusters ruled "fix"; D50-04 constant plan (tool + six_tools),
           which needs S1 resolved
[developer ! EMS record #2]  after the last HXF plan
        |
Wn  50-0G  D50-15 gate: one background uncut run, expected failures pre-registered from 50-02
Wn+1 50-0N Nyquist (D50-13) record-first, line-neutral -> blocking end-of-phase checkpoint for gaps
```

Agent reading, not a ruling: W3-W6 do not depend on the HXF answers. They can run while the re-plan is prepared, but still one at a time.

### File ownership (no two plans edit one file except in sequence)

| Plan | Permitted paths |
|---|---|
| 50-01 | none under `src/`, `schemas/`, `tests/`, `scripts/`; planning `50-XF-DIAGNOSIS.md` |
| 50-02 | planning `50-CHECKPOINT-XF.md` (name at the planner's discretion) only |
| 50-03 | `tests/test_run_service_crash_matrix.py`, `tests/test_run_service_pins.py` |
| 50-04 | `scripts/suite_shard_tools.py`, `tests/test_suite_shard_six_tools.py`, `tests/suite_estimates.json` |
| 50-05 | `tests/test_run_service_command.py`, `tests/test_run_service_store_gates.py`, `tests/test_run_service_retained_recovery.py`, `tests/test_run_service_retained_gates.py` |
| 50-06 | `tests/test_suite_shard_signed_list.py`, `tests/test_suite_shard_completeness.py`; planning `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, a Phase 50 record |
| D50-04 plan (re-plan) | `scripts/suite_shard_tools.py`, `tests/test_suite_shard_six_tools.py` (after 50-04) |
| HXF fix plans | per ruling; DEMO-0/DEMO-1A tests only if ruled; never `generated/`, `evidence/`, `../ems` |
| Nyquist | `.planning/phases/4[0-6]-*/4[0-6]-VALIDATION.md` only |

### Pattern: a load-bearing leg, in memory
Every new rule (D50-05/06/07, D50-09's new problem strings, R5-IN42-02) gets a `test_<rule>_is_load_bearing` leg. The leg clears or swaps the rule through the `monkeypatch` fixture **parameter**, never `with ... as monkeypatch:`. An on-disk disarm is denied by the classifier, and RED evidence is never an `ImportError`.

### Anti-patterns to avoid
- **Driving new outcomes through `OUTCOMES`.** Use a new tuple and a new test (S3).
- **Adding `breakpoint` to `FRAME_INTROSPECTION_NAMES`.** That is wider than ruled (D50-06 note).
- **Any `pytest.skip` in a new test.** A skip outside `known_skips` (`scripts/suite_shard_tools.py:411-420`) is a Phase 51 `union-check` problem.
- **A new `run_service_*` module or new test file.** It turns the crash-matrix module-name lists red and needs a manifest row (procedure `:98-109`).
- **The word "subprocess" or a second 40-hex anywhere in `tests/test_run_service_pins.py`.**

## Don't Hand-Roll

| Problem | Don't build | Use instead | Why |
|---------|-------------|-------------|-----|
| Reading HEAD blobs in the pins test | a `git ls-tree` call or a literal blob list | `reader.resolve_head_commit` + `reader.walk_blobs` | `:186-189` forbids both; the reader is the four-verb, `GIT_*`-hardened reader |
| Blob ids | a new hash helper | `git_blob_id` (pins `:42-44`); `_raw_blob_id` (crash matrix `:8890`) | already pinned by tests |
| Folded string arguments | a new folder | `_folded_string` (crash matrix) | `_frame_introspection` already uses it |
| Undriven exit drivers | new plants | `_plant_escaping_failure` (`test_run_service_command.py:243`), `test_run_service_entry.py:380`/`:706` plants | the existing plants are proven in earlier phases |
| Binding scope | a new scope walker | `_binding_scope` (`store_gates :617-624`) | ruled reuse ("the existing `_binding_scope`", 42-REVIEW-5 fix) |

## Common Pitfalls

1. **P1: substring bans in the pins file.** `("sub"+"process") not in source` and the single-40-hex rule cover docstrings and comments too (`tests/test_run_service_pins.py:186-189`). The IN41-05 docstring cannot say "no subprocess".
2. **P2: the timed build writes `generated/` by default.** `python -m hayes_verify.demo0_summary` without `--output` writes `DEFAULT_OUTPUT_PATH = generated/demo/demo_0_summary.json` (`src/hayes_verify/demo0_summary.py:87`, `:2568`), which is a forbidden path. 50-01's timed build must pass `--output` to a scratch path, as the test does (`tests/test_demo0_terminal_determinism.py:76-90`). It runs over a minute, so run it in the background.
3. **P3: EMS `!` command form.** `git status` may refresh and write the EMS index. Prepare:

   ```
   git -C C:/temp/standars/ems rev-parse HEAD
   git -C C:/temp/standars/ems rev-parse --abbrev-ref HEAD
   git --no-optional-locks -C C:/temp/standars/ems status --porcelain | wc -l
   ```

   These are for the developer's `!` only. An agent never runs them, because the guard denies them. Memory notes that DEMO-0 provenance also depends on the EMS branch and the exact untracked counts.
4. **P4: line length.** `tests/test_lint_line_length_regression.py` pins the E501 single-token carve-outs. A new long node-id literal (the V61 constant pin, the CR40-19 nine) must be split by implicit concatenation, as `EXPECTED_FAILED_IDS` is. Run that file after lint.
5. **P5: order equality.** `:371` compares tuples, so a reordered "all-kept" V61 is red.
6. **P6: `NEW_NAME` count.** `43-VALIDATION.md` must hold the GC43-IN-08 new name exactly once, on line 65, with 109 LF lines.
7. **P7: the 7 CRLF files read clean only through the stat cache.** Never run `git update-index --refresh`. D50-07 converts nothing.
8. **P8: concurrent pytest and basetemp.** One process at a time. Check `ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0 first, and never pass `--basetemp`.
9. **P9: the scratch prefix.** Per-agent scratch prefixes. A stray untracked file escapes a tracked-only baseline, so compare the full porcelain count (268) after each executor.

## Code Examples

```python
# D50-05 shape (agent sketch; names at the planner's discretion)
ENUMERATION_LABELS_WIN32_312: Final[frozenset[str]] = frozenset({...the nine at :8488-8496...})

def _expected_enumeration_labels(platform: str, version: tuple[int, int]) -> frozenset[str]:
    if (platform, version) == ("win32", (3, 12)):
        return ENUMERATION_LABELS_WIN32_312
    raise AssertionError(f"no measured enumeration label set for {platform} {version}")
```

```python
# D50-07 pin_problems :72-73 shape
if b"\r" not in committed[path] and path in CRLF_WORKING_TREE_ALLOWLIST:
    data = data.replace(b"\r\n", b"\n")
```

```python
# IN41-05 HEAD leg shape (no process start, no literal blob)
head = reader.resolve_head_commit(repository_root=REPO_ROOT)
at_head = reader.walk_blobs(head, repository_root=REPO_ROOT)
pinned, _committed = committed_map()
assert [p for p in sorted(pinned) if at_head.get(p, (None, None))[1] != pinned[p]] == []
```

## State of the Art

| Old | Current (after Phase 50) | Impact |
|-----|--------------------------|--------|
| A silent pass off win32 3.12 (R44-98, an orchestrator selection) | A named failure off (win32, 3.12) | An interpreter upgrade goes red until a set is measured and ruled |
| 21 names plus site kinds (R44-102) | plus debugger import, `breakpoint` name, `traceback` attribute | The variable-held field string stays accepted (developer ruling) |
| CRLF tolerated for every LF blob (R44-101) | tolerated only for 7 pinned paths; HEAD leg added | A new CRLF file is reported |

## Assumptions Log

| # | Claim | Section | Risk if wrong |
|---|-------|---------|---------------|
| A1 | The crash matrix and v6 files still pass at HEAD, because the code equals Phase 49's gate commit | Pre-registration B | low; the D50-15 gate re-measures them |
| A2 | The "inferred" passed counts for the 13-id files | Pre-registration B | medium; first measured whole in the D50-15 gate |
| A3 | No env read on the five undriven CR43-11 paths | S3 | high; a read is a `src` defect, and no plan may fix it |
| A4 | The planner's estimate of new test defs (shard-6 about 7-10) | Shard arithmetic | low against a margin of 74 |

## Open Questions

1. **Q1 (S1).** If an id is ruled fixed, how do the six_tools plants and the `:811-813` re-check follow? This needs a ruling at or after the F3 checkpoint.
2. **Q2 (CR40R5-04 test).** The exact-type test needs a non-commit object that `^{commit}` peels. The only in-repo candidates are local annotated tags (for example `v6.0` → tag object `9b79806b07...`). They exist in this repository but not in a fresh clone, and a skip is forbidden. The alternative is a copied tool over a scratch repository. Recommendation: put it to the developer as a test-design choice. Agent reading, not a ruling.
3. **Q3 (D50-13 "passing").** The 40-46 VALIDATION files name about 25 test files outside the D50-15 gate set. Examples:
   - `tests/test_lint_line_length_regression.py`, `test_demo1a_profile_boundaries.py`, `test_demo1b_consumption_record.py`;
   - 41's `test_aa4_*` files, and 46's `test_demo3_run_request_*` files.

   No ruled run covers them at HEAD; the last governed evidence is Phase 45's SHARD-05. The Nyquist plan needs either one extra background run of those files or a citation. The developer chooses at the end-of-phase checkpoint, or by a stop before it.
4. **Q4 (S8).** Does EMS record #1 come before 50-01?

## Environment Availability

| Dependency | Required by | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| venv CPython | everything | ✓ | 3.12.10 | none; never bare `python` |
| pytest + `tests.aa4_suite_netblock` | runs | ✓ | 8.4.2 | — |
| git (read-only) | reader, ls-files | ✓ | 2.54.0.windows.1 | — |
| `C:\Programs\Python\Python314` | not used (D50-05 needs none) | present per scoping | 3.14 | — |
| `../ems` | DEMO-0 reads (read-only), D50-14 | developer `!` only | — | — |

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 on CPython 3.12.10 (venv) |
| Config file | `pyproject.toml` (never edited); plugin `tests/aa4_suite_netblock.py` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <the plan's files>` (background if over 1 min) |
| Full suite command | D50-15 gate: one background, uncut run of `tests/test_run_service_*.py tests/test_suite_shard_*.py tests/test_demo3_debt_suite_measurement.py tests/test_v6_closing_packet.py tests/test_v6_closing_gate.py` and the 8 files holding the 13 ids (+ `tests/test_demo0_*.py` only if an HXF fix touches DEMO-0). The governed six-shard suite is Phase 51 |

### Phase Requirements → Test Map
Test names are proposals, at the planner's discretion.

| Req | Behavior | Type | Automated command | File exists? |
|-----|----------|------|-------------------|-------------|
| HTST-01 | non-(win32,3.12) pairs fail by name | unit | `... tests/test_run_service_crash_matrix.py -k "enumeration"` | ✅ file; new test in 50-03 |
| HTST-02 | each new spelling planted → one site; HEAD 0 | unit + real-tree | `... tests/test_run_service_crash_matrix.py -k "introspect"` | ✅; new test in 50-03 |
| HTST-03 | CRLF-only on a non-allowlisted copy reported; allowlisted passes; HEAD leg | unit + real-tree | `... tests/test_run_service_pins.py` and `-k "head_blob"` on the crash matrix | ✅; new tests in 50-03 |
| HTST-04 | each tool fix plus each self-evidence plant | unit | `... tests/test_suite_shard_six_tools.py`, `tests/test_run_service_command.py`, `tests/test_run_service_store_gates.py` | ✅ |
| HTST-05 | no `summary_line` has ` (h:mm:ss)` | unit | `... tests/test_suite_shard_six_tools.py tests/test_suite_shard_partition.py` | ✅; new test in 50-04 |
| HXF-01 | diagnosis record | record | 13-id run: `13 failed` | n/a |
| HXF-02 | new constant pinned by literal; a fixed id re-failing is reported | unit | `... tests/test_suite_shard_six_tools.py` | re-plan |
| HNYQ-01 | flags and markers | record | `nyq50.py`-style byte check; `post_state` for 43 | n/a |

### Sampling Rate
- **Per task commit.** The touched file(s) alone, in the background if over a minute. Then `tests/test_lint_line_length_regression.py` after lint.
- **Per plan.** The plan's files plus `tests/test_suite_shard_partition.py`. For 50-03, also `tests/test_run_service_retained_gates.py`, which imports the pins module.
- **Phase gate.** The D50-15 run, green apart from the pre-registered expected failures, before `/gsd-verify-work`.

### Wave 0 Gaps
None. The existing test infrastructure covers every requirement, and no new test file is needed.

## Security Domain

`security_enforcement` and `nyquist_validation` are absent from `.planning/config.json`, so both are treated as enabled.

| ASVS category | Applies | Control |
|---------------|---------|---------|
| V2/V3/V4 | no | — |
| V5 Input validation | yes (tool CLI inputs) | `measure-record` refusals stay exact (`tests/test_suite_shard_six_tools.py:818-855`) |
| V6 Cryptography | no (SHA-1 is used as git object ids only, accepted under R44-88) | — |
| V14 Configuration / integrity | yes | blob pins, the HEAD leg, `GIT_*` dropped from the env |

| Threat | STRIDE | Mitigation (named check) |
|--------|--------|--------------------------|
| CRLF-only drift hides an edit | Tampering | D50-07 tests plus `test_every_swept_src_file_matches_its_head_blob` |
| A committed-then-reverted pinned file | Tampering | IN41-05 HEAD-leg test (new, 50-03) |
| `GIT_DIR` redirect makes `commit_ok` read another repository | Spoofing | CR40R5-04 test (new, 50-04) |
| An agent records a ruling not given | Repudiation | `checkpoint:human-verify` 50-02 and the end-of-phase checkpoint, never auto-approved |
| A fixed id silently stays expected, or an expected id silently passes | Repudiation | D50-04 constant tests (re-plan); `union_problems` "absent" report |

## Sources

### Primary (HIGH, read or measured this session at `356174b047`)
- **Code:** `tests/test_run_service_crash_matrix.py`, `tests/test_run_service_pins.py`, `tests/test_run_service_command.py`, `tests/test_run_service_store_gates.py`, `tests/test_run_service_retained_{recovery,gates}.py`, `tests/test_suite_shard_*.py`, `tests/test_demo3_debt_suite_measurement.py`, `tests/v6_closing_{packet,gate}.py`, `scripts/suite_shard_tools.py`, `src/hayes_verify/demo1a_git_reader.py`, `src/hayes_verify/demo0_summary.py`.
- **Records:** `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, `.planning/v6.1-DISPATCH-RULE.md`, `40-REVIEW*.md`, `41-REVIEW.md`, `42-REVIEW-5.md`, `43-REVIEW.md`, `44-SECURITY.md`, `45-REVIEW-2.md`, `47-DEBT-DISPOSITION.md`, `47-DEBT-ALL-CHECK.py.txt`, `49-VERIFICATION.md`, `49-PREREGISTRATION.md`.
- **Measurement scripts** (scratch, in-memory or read-only), all in `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\f94c4009-e147-462f-8f4a-cafd953e9b5c\scratchpad\50-research\`:
  - scripts: `floor50.py`, `frame_widen.py`, `ns_scope.py`, `crlf50.py`, `nyq50.py`, `bytes50.py`;
  - outputs: `xf13-run.txt`, `collect50.txt`, `govrun50.txt`.

### Secondary
- The scoping table `50-scope/scope50.md` was verified, not trusted. Where its counts differ from these (the VALIDATION markers), this file's method is stated.

## Metadata

**Confidence:**
- Ruling traces: HIGH (read at HEAD).
- Measurements: HIGH (run once each).
- Plan shape: MEDIUM (agent reading).

**Research date:** 2026-11-05.
**Valid until:** the next commit that touches `src/`, `tests/`, `scripts/` or the manifest. Re-measure § Pre-registration at the planner's HEAD (the Phase 49 practice).
