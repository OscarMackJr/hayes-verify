# Phase 50: Test Governance, Expected Failures & Nyquist - Context

**Gathered:** 2026-11-05
**Status:** Ready for planning

<domain>
## Phase Boundary

This phase closes, or has ruled, the v6.1 test-governance debt. It covers 59 carried items:

- **HTST-01..03:** the crash-matrix gate items T-44-118, T-44-119 and T-44-120, with IN41-05.
- **HTST-04:** the 34 remaining DEBT_ALL test-governance ids. Owner 50 is set in
  `47-DEBT-DISPOSITION.md:189-296`.
- **HTST-05:** the estimate-row suffix.
- **HXF-01/02:** the 13 `EXPECTED_FAILED_IDS`, diagnosed before any fix is planned.
- **HNYQ-01:** the seven v6.0 VALIDATION.md files (phases 40-46), last.

Limits:
- Fixture-only: nothing is run against a live target.
- Nothing in `../ems` changes.
- The governed six-shard suite, the "51 gate" DEBT_ALL ids, the CR48/CR49 carried debt and the
  R44-95 ratifications belong to Phase 51.

</domain>

<decisions>
## Implementation Decisions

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

### Standing route
- **D50-01 (F1, `scripts/` route):** "Phase 50 may list the tool (Recommended)".
  - A Phase 50 plan may name `scripts/suite_shard_tools.py`, and only that file, under its
    `## Permitted paths (v6.1 dispatch rule)`, as it names `tests/` paths.
  - Every edit to it lands before Phase 51's freeze.
  - No other `scripts/` file is opened.
  - This resolves the `.planning/v6.1-DISPATCH-RULE.md` § "Agent reading" stop for this one file
    only.

### Expected failures (HXF-01/02)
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

### Crash-matrix gate items (HTST-01..03)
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

### Test-governance debt (HTST-04)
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

### Nyquist (HNYQ-01)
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

### Phase gate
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

### Agent readings (not rulings; the developer was shown both in the confirmation call)
- HTST-03 is scoped to the two checks that T-44-120 and IN41-05 name: the crash-matrix HEAD-blob
  test and `pin_problems`. Other CRLF tolerances, such as `tests/test_suite_shard_six_tools.py:383`
  `record_unchanged_problems`, are not in scope.
- No non-venv interpreter is used. D50-05 needs none, and CLAUDE.md's binding stands unamended.

### Closed by record (no fork; evidence at HEAD)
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

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and contract
- `.planning/v6.1-MILESTONE-START-RULINGS.md` — Q7 (permitted paths), Q8 (ruled forks), Q9
- `.planning/v6.1-DISPATCH-RULE.md` — the permitted-path rule; `scripts/` reading (resolved for one file by D50-01)
- `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md` — rules 1-15 (never edited)
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` — the shard procedure (D50-09 edits § Stated limits)
- `.planning/phases/50-test-governance-expected-failures-nyquist/50-DISCUSSION-LOG.md` — verbatim questions and answers
- `CLAUDE.md` — threat-model rule, interpreter binding, protected worktree, scope

### Source records of the items
- `.planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md` — owner 50 ids (`:189-296`), owner readings
- `.planning/phases/44-*/44-SECURITY.md` (T-44-118/119/120 `:355-357`, AR rows `:421-423`, UR44-07 rows), `44-VERIFICATION.md`, `44-REVIEW-GAPCLOSURE-10.md`, `44-REVIEW-GAPCLOSURE-12.md`
- `.planning/phases/40-*/40-REVIEW.md`, `40-REVIEW-R4.md`, `40-REVIEW-R5.md`, `40-REVIEW-R7.md`, `40-REVIEW-R8.md`, `40-RULINGS-EXPECTED-IDS.md`, `40-RULINGS-PASS1-ACCEPT.md`
- `.planning/phases/41-*/41-REVIEW.md` (IN41-05 `:244-252`), `42-*/42-REVIEW-5.md`, `43-*/43-REVIEW.md`, `45-*/45-REVIEW-2.md`
- DI-26 (`26-*/deferred-items.md`), DI-28-SUITE-01 (`28-*/deferred-items.md`), DI-31-SUITE-01 (`31-RED-OBSERVATIONS.md`)
- `.planning/phases/40-*/40-VALIDATION.md` .. `46-*/46-VALIDATION.md`

### Code
- `scripts/suite_shard_tools.py` — `_KNOWN_FAILED_PAIRS :18-55`, `EXPECTED_FAILED_IDS :249`, `union_problems :387`, CLI `:620-840`
- `tests/test_run_service_crash_matrix.py` — `:8481-8503`, `:8657-8749`, `:8870-8890`, `:8922-8985`, `:8991-9128`
- `tests/test_run_service_pins.py` — `:39`, `:62-76`, `:122-150`, `:186-189`
- `tests/suite_estimates.json`, `tests/suite_shards.json`, `tests/test_suite_shard_*.py`
- `tests/test_run_service_command.py :221-229, :444, :796`; `tests/test_run_service_store_gates.py :658-695`

</canonical_refs>

<code_context>
## Existing Code Insights

### Established Patterns
- Expected-failure readers pin 13 in `test_suite_shard_six_tools.py`, `test_suite_shard_six_measurement.py`, `test_suite_shard_phase45_measurement.py`, `test_suite_shard_signed_list.py:214`, `test_demo3_debt_suite_measurement.py:305` and `test_v6_closing_packet.py:1964`. D50-04 leaves all of them unchanged.
- Version-keyed enumeration absences already exist (`ENUMERATION_ABSENT_BY_VERSION :8922`, `ENUMERATION_ABSENT_FROM_3_13 :8926`).
- In-memory `test_<rule>_is_load_bearing` legs are the disarm route. On-disk disarms are denied by the classifier.

### Integration Points and pinned surfaces (Q8 risk)
- **Partition AST floor:** shard-6 margin 74, shard-1 38, shard-2 747. New test defs in shard-6 files (crash matrix, pins) count against 74.
- **Crash-matrix pins:** do not touch `HEAD_SRC_LISTING_BODY :8696-8709` or the module-name lists. A new `run_service_*` module turns four lists red.
- **`tests/v6_closing_packet.py` quotes:** do not edit the 44-SECURITY T-44-118/119/120/136 rows, the AR rows, the 44-VERIFICATION R44-98/101/102/104 bullets, `40-VERIFICATION.md`, `40-REVIEW-R5.md` or `45-VERIFICATION.md`. The 45 record's figure stays "13".
- **`test_suite_shard_completeness.py:712-722`:** no test def present at `409ceff8a2` may be removed or renamed.
- **Always forbidden:** `.gitignore`, `pyproject.toml`, any `conftest.py`, `generated/`, `../ems`.

</code_context>

<specifics>
## Specific Ideas

- The S13 timeout pair (#10-11) measured 178.6-190.6 s against a 180 s bound, so it can pass by timing. An expected-but-passing id makes `union-check` report `absent`. Raise this at the D50-03 checkpoint with the D50-02 measurement.
- The 7 CRLF src files read clean only through the stat cache (`core.autocrlf=false`). No plan runs `git update-index --refresh`, which would write the index.

</specifics>

<deferred>
## Deferred Ideas

- Other CRLF tolerances in governance tests (for example `test_suite_shard_six_tools.py:383`): out of HTST-03 scope by agent reading, so carry them to the Phase 51 gate list if wanted.
- B3 items recorded as stated limits (CR40R4-09/10/11/12/13/14, CR40R5-03): candidates for a later milestone.
- The Phase 40 checker limits (D50-10): recorded, not fixed.

</deferred>

---

*Phase: 50-test-governance-expected-failures-nyquist*
*Context gathered: 2026-11-05*
