# Phase 50: Test Governance, Expected Failures & Nyquist - Discussion Log

> **Audit trail only.** Not consumed by downstream agents. Decisions are in `50-CONTEXT.md`.

**Date:** 2026-11-05
**Phase:** 50-test-governance-expected-failures-nyquist
**Instruction (verbatim):** "then start /gsd-discuss-phase 50"; later "keep going unattended". Neither rules any fork.
**Relay path:** every question was asked through the orchestrator's own `AskUserQuestion` in the main
session: four questions in each of calls 1-3, three in call 4, then one confirmation question in
call 5. No subagent sat between any question and its answer. The forks were drafted from an
agent's read-only scoping table (session scratchpad `50-scope/scope50.md`, HEAD 7968012f2e). The
orchestrator re-read the key cited facts at HEAD before asking. No free-text note was given on any
question.

---

## Call 1

### scripts/
**Question as asked:** F1 (scripts/ route). The v6.1 dispatch rule reads start ruling Q7 as giving scripts/ no permitted-path route, so any scripts/ edit is a developer stop. Phase 50 needs scripts/suite_shard_tools.py for two things: the B3 tool hardening (HTST-04), and any change to the 13-id EXPECTED_FAILED_IDS list (:249, HXF-02). Phase 51's governed six-shard suite runs on this tool. How should scripts/ be handled in Phase 50?

| Option | Description | Selected |
|---|---|---|
| Phase 50 may list the tool (Recommended) | A Phase 50 plan may list scripts/suite_shard_tools.py, and only that file, among its permitted paths, the same way it lists tests/ paths. Every edit lands before Phase 51's freeze. No other scripts/ file is opened. | ✓ |
| Expected-failure list only | The tool may be edited only to change the live expected-failure set under the HXF rulings. The B3 hardening items are recorded, not fixed. | |
| No scripts/ edit in v6.1 | B3 is recorded as stated limits, and the expected-failure list cannot change in the tool. Any HXF fix that would shrink the list becomes a stop or is deferred. | |

**Selection (verbatim):** "Phase 50 may list the tool (Recommended)"

### Diagnosis
**Question as asked:** F2 (HXF-01 diagnosis form). Each of the 13 EXPECTED_FAILED_IDS needs a written diagnosis, 'read from code and measured where measurable', committed before any fix plan. The recorded causes fall into five clusters: 3 DEMO-1A certification tests (DI-31-SUITE-01, evidence/ present); 4 empty-origin/main-reflog tests (DI-28-SUITE-01; the reflog file is 0 bytes); 2 Phase 14 fence-mask tests (DI-26-01/02); 2 demo0 determinism 180 s timeouts (DI-26-06, build measured 178.6-190.6 s); 2 live-EMS provenance tests. How should the diagnosis be made?

| Option | Description | Selected |
|---|---|---|
| One plan, measured (Recommended) | Plan 50-01 writes 50-XF-DIAGNOSIS.md: each id with its node, file:line, cause from code and records, and read-only measurements. It also does one background run of exactly the 13 node ids (pre-registered '13 failed') and one timed demo0_summary build for the timeout margin. It is committed alone, with no fix plan before that commit, and it authorizes no code, count or assertion change. | ✓ |
| Code and records only | The same record, but nothing is run. Causes are quoted from DI-26/28/31 and the Phase 40 rulings; 'measured' means only non-pytest reads (reflog bytes, evidence/ presence, the headings). | |
| Each id run alone | As the first option, but 13 separate background runs, so each cause is isolated. This is slower (the provenance pair alone took 751 s). | |

**Selection (verbatim):** "One plan, measured (Recommended)"

### Fix or keep
**Question as asked:** F3 (HXF-02 fix-or-keep). After the diagnosis is committed, each of the 13 ids must be fixed with a named test or kept by your recorded ruling. Known constraints: the 2 provenance tests cannot be fixed by regenerating the DEMO-0 record (generated/ is always forbidden); the 3 DEMO-1A tests would need DEMO-1A re-certification; the 4 reflog tests' own remedy is a dated supersession record, not a fetch. When and how do you rule?

| Option | Description | Selected |
|---|---|---|
| Checkpoint after diagnosis (Recommended) | After the diagnosis commit, a blocking checkpoint:human-verify asks fix-or-keep per cluster (3/4/2/2/2), quoting the diagnosis. No HXF fix plan is written before your answers. A partial answer closes only the clusters it names, and it is never auto-approved. | ✓ |
| Pre-rule by cluster now | Rule defaults now: keep certification 3, keep reflog 4, fix fence-mask 2, fix timeout 2 by a measured budget, keep provenance 2. The diagnosis can still raise a stop if it contradicts a recorded cause. | |
| Keep all 13 now | The diagnosis is written and committed, and every id is kept by this ruling. The expected-failure list does not change. | |

**Selection (verbatim):** "Checkpoint after diagnosis (Recommended)"

### List change
**Question as asked:** F4 (how the expected-failure list changes). The 13 are pinned in three places. First, the historical constants in scripts/suite_shard_tools.py (KNOWN_FAILED_IDS :57, S13_TIMEOUT_IDS, EXPECTED_FAILED_IDS :249). Second, three committed measurement records (Phases 39/40/45) that must never be regenerated. Third, readers that pin 13, including test_suite_shard_six_tools.py, test_suite_shard_six_measurement.py, test_suite_shard_phase45_measurement.py and test_v6_closing_packet.py:1964. union-check and measure-record default to EXPECTED_FAILED_IDS, so an id fixed while still listed is reported 'absent' at Phase 51. How should a ruled change be made, and what does a kept id need?

| Option | Description | Selected |
|---|---|---|
| New live constant (Recommended) | Historical constants and records stay byte-unchanged. One new constant, e.g. V61_EXPECTED_FAILED_IDS = the 13 minus each id ruled fixed, becomes the default of union-check and measure-record for Phase 51, pinned by new tests. A kept id needs a diagnosis entry, your verbatim ruling and its place in the new constant. Authorizes that constant, those defaults and the new tests; no existing assertion changes. | ✓ |
| Edit the list in place | EXPECTED_FAILED_IDS shrinks. Every reader that pins 13 changes, and the record tests get a literal 13-tuple so the committed records still validate. This edits Phase 40/45 certified tests. | |
| No list change in v6.1 | The list stays at 13. Any fix is deferred, because a fixed-but-listed id would stop Phase 51. HXF-02 is met by keeping all 13 by ruling. | |

**Selection (verbatim):** "New live constant (Recommended)"

## Call 2

### T-44-118
**Question as asked:** F5 (T-44-118, HTST-01). test_the_enumeration_pins_and_the_independent_tree_reader_hold (tests/test_run_service_crash_matrix.py:8481) runs its nine-label enumeration check only under `if sys.platform == "win32" and sys.version_info[:2] == (3, 12)` (:8486). On any other interpreter the check silently doesn't run and the test passes; the rest of the test still runs, so it doesn't fail open. Today's acceptance (R44-98) is an orchestrator selection. The venv is 3.12.10; a 3.14 interpreter is installed outside it. How should it be ruled?

| Option | Description | Selected |
|---|---|---|
| Fail closed (Recommended) | The expected label set becomes a function of (platform, version): the nine for (win32, 3.12), and a named failure for any other pair. A new named test presents (3,13), (3,14) and a non-win32 platform in memory and asserts the failure. The :8486 if-block is replaced and the docstring scoped. Nothing changes on this venv; an interpreter upgrade goes red until its set is measured and ruled. Authorizes that block, the docstring and one test. | ✓ |
| Derive the set for 3.13+ | The nine minus ENUMERATION_ABSENT_FROM_3_13's two pathlib members gives seven labels for 3.13+; another platform fails. It is checked once by an isolated -I probe on the installed 3.14, which is the first ruled exception to CLAUDE.md's venv-only interpreter binding. | |
| Accept, recorded verbatim | Your ruling replaces R44-98, the docstring is corrected, and the behaviour stays. SC1 asks for a named test, so its test leg stays unmet and is recorded as such. | |

**Selection (verbatim):** "Fail closed (Recommended)"

### T-44-119
**Question as asked:** F6 (T-44-119, HTST-02). The frame and traceback introspection sweep (crash_matrix :9009-9128) is a denylist of 21 names with an empty allowlist TRACKED_SRC_FRAME_REACH = () (:9033). Three spellings evade it: the debugger route (pdb.Pdb / set_trace, QR44-01), traceback reached as an attribute, and a field string held in a variable (QR44-04). At HEAD, git grep finds 0 pdb/bdb/breakpoint sites in src, and traceback appears only in docstrings. The acceptance (R44-102/104) is an orchestrator selection. How should it be ruled?

| Option | Description | Selected |
|---|---|---|
| Widen, accept the rest (Recommended) | Add rules for a pdb/bdb import, the breakpoint name, and traceback as an attribute, each with one sample giving exactly one site and a named test planting each spelling. The variable-held-string residual is accepted by your verbatim ruling in a Phase 50 accept row. A new hit at HEAD is a stop. TRACKED_SRC_FRAME_REACH stays (); no existing assertion changes. | ✓ |
| Invert to an allowlist | Pin the import and attribute closure of the 82 other tracked src modules, which closes the class. It is large, every later src import trips it, and it needs one load-bearing leg per rule. | |
| Accept the class verbatim | No test change. Your ruling replaces R44-102/104 in a Phase 50 record. The 44-SECURITY rows aren't edited, because tests/v6_closing_packet.py:2348 quotes them. | |

**Selection (verbatim):** "Widen, accept the rest (Recommended)"

### T-44-120
**Question as asked:** F7 (T-44-120 with IN41-05, HTST-03). Two checks let a CRLF-only change pass on a file whose committed blob is LF: the crash matrix HEAD-blob test (:8745-8747) and pin_problems (tests/test_run_service_pins.py:72-73), whose plant at :148-150 asserts exactly that tolerance. IN41-05: the pin test reads only the working tree, never HEAD. At HEAD, 7 tracked src files are LF in git and CRLF on disk: five P1-pinned aa4_* files plus stream_adapter_aa4.py and stream_adapter_cpp3.py. How should it be ruled?

| Option | Description | Selected |
|---|---|---|
| Allowlist the seven (Recommended) | CR-stripped matching is allowed only for a pinned literal tuple of the 7 measured paths; every other LF-blob file must match its raw bytes, in both checks. Named tests plant CRLF-only on a non-allowlisted file in a temp copy (reported) and on an allowlisted one (passes). IN41-05's HEAD leg is added via reader.walk_blobs. No file is converted and porcelain is unchanged. Authorizes :8745-8747 and its docstrings, pins :72-73, flipping the :148-150 assertion for a non-allowlisted path, and the new tests. | ✓ |
| Strict, convert the seven | Raw-bytes match for every LF blob. The 7 named files are converted CRLF to LF on disk (blobs unchanged), then the index is refreshed. Same assertion changes, but it mutates the protected worktree, including five P1-pinned files, by name. | |
| Accept, plus HEAD leg only | T-44-120 is accepted by your verbatim ruling, replacing R44-101. Only the additive IN41-05 HEAD leg is added; no assertion changes. | |

**Selection (verbatim):** "Allowlist the seven (Recommended)"

### UR44-07
**Question as asked:** F8 (UR44-07, HTST-04). Seven 44-SECURITY.md rows carry `mitigate` with 'No repository test enforces this property' and name only a scratch $PROBE script, which breaks the CLAUDE.md threat-model rule: T-44-54f, 74d, 89d (:367, :368, :372) and T-44-134, 54g, 74e, 89e (:382, :388, :389, :393). UR44-07's other two parts are already done. SC2 requires each to name an in-tree check or carry accept. How should they be ruled?

| Option | Description | Selected |
|---|---|---|
| Addendum: accept 5, re-point 2 (Recommended) | A Phase 50 record re-dispositions T-44-54f/g, 74d/e and 134 as accept (one-time edit-scope and RED-reason properties of executed plans, which no test can re-check). It re-points T-44-89d/e (the shard-6 ceiling) to the in-tree ceiling checks in test_suite_shard_phase45_measurement.py and test_suite_shard_partition.py:407. 44-SECURITY.md is not edited. | ✓ |
| Edit the rows in place | The same dispositions, made as one-line, line-neutral edits to 44-SECURITY.md. The quoted T-44-118/119/120/136 rows are untouched. | |
| Write in-tree checks | Add a test for every row that can have one, and accept the rest. The edit-scope rows can't be checked after the fact, so this is the first option plus more tests. | |

**Selection (verbatim):** "Addendum: accept 5, re-point 2 (Recommended)"

## Call 3

### Shard tool
**Question as asked:** F9 (B3 hardening of scripts/suite_shard_tools.py plus the procedure text, HTST-04; the tool is now listable per F1). The open items are:
- CR40-09: xfail/xpass outside the expected set pass, and the run count is unchecked.
- CR40R4-08: the count includes duplicates.
- CR40R4-09/10: no manifest tie, and output_sha256 is never compared.
- CR40R4-11: CEILING and REFUSED share exit 1, and tests/test_suite_shard_six_tools.py:680-682 asserts exit 1.
- CR40R4-12: one measured_on per record.
- CR40R4-13/14/15: hard-coded statements, rounded weights, and PROBLEMS 0 on empty input.
- CR40R5-03: a prior pass is not required to have needed a second pass.
- CR40R5-04: commit_ok peels tags and keeps GIT_* in env.
- CR40R5-06: the 'Launches nothing' docstring.
- CR40R7-02: a double read.
- CR40-20: junit stem collision.
- Procedure: CR40R4-17 (re-sharding omits 'signed manifest edit').
Phase 51's governed suite runs on this tool. How much should land?

| Option | Description | Selected |
|---|---|---|
| Additive, exits unchanged (Recommended) | Fix CR40R5-06 (docstring), CR40R5-04 (exact commit type, GIT_* dropped), CR40R7-02 (single read), CR40R4-08 (distinct count printed), CR40-09 (xfail/xpass reported), CR40R4-15 (empty whole reported) and CR40-20 (repeated stem refused), each with a new named test. CR40R4-09/10/11/12/13/14 and CR40R5-03 go into the procedure's Stated limits, with the CR40R4-17 sentence. No existing assertion or record shape changes. | ✓ |
| Full hardening | As above, plus CEILING exit 2 (changes six_tools :680-682 and the procedure), per-run measured_on (new records only), parameterized statements, a --manifest flag and the prior-pass check. Each is an assertion change authorized by name. | |
| Docstring and procedure only | Fix CR40R5-06 and the procedure sentences; record every code item with file:line. Nothing changes on the code path Phase 51 runs. | |

**Selection (verbatim):** "Additive, exits unchanged (Recommended)"

### Ph40 checkers
**Question as asked:** F10 (B1/B2, the Phase 40 signed-list and completeness checkers, HTST-04). The items:
- CR40-04: gate_plan_problems (tests/test_suite_shard_signed_list.py:1250).
- CR40-05: touched_paths (test_suite_shard_completeness.py:64) doesn't see a new conftest.py.
- CR40-06: manifest_change (:202) uses loose equality.
- CR40-14: record_answer :1129 / derived_status :885.
- CR40-15..18: preamble digest, date floor, the empty typed answer, a lone surrogate.
These checkers served the Phase 40 gate, which has been performed. Its record 40-CHECKPOINT-SHARD-EDITS.md must stay byte-identical, and the bound test must still read 'content'. How should they be ruled?

| Option | Description | Selected |
|---|---|---|
| Record as single-use limits (Recommended) | Each limit is stated in its function's docstring, including CR40-17's 'an empty typed answer counts as asked'. No behaviour or assertion change. The gate these checkers guard is closed, and no later plan depends on them. | ✓ |
| Fix additively, except CR40-14(c) | Each reviewer fix lands with planted controls: one autonomous key, a non-empty human task, a new conftest/__init__/pytest.ini reported, type-strict manifest comparison, ask-order refusals, the date floor and a UTF-8 check. Each is re-checked against the committed record and the bound test. derived_status is left alone. | |
| Fix all, including derived_status | As the second option, plus the typed-D2 status. The committed Phase 40 record would then derive differently, so this is a stop on that record. | |

**Selection (verbatim):** "Record as single-use limits (Recommended)"

### Test gaps
**Question as asked:** F11 (self-evidence gaps and test names, HTST-04). The items:
- CR43-11: the env recorder drives 7 outcomes (tests/test_run_service_command.py:221-229). Exits 35-pre-run, 33-mid-run, RAISED, PUBLISH_REFUSED and Phase 48's exit 36 are undriven; OUTCOMES is also read at :444.
- R5-IN42-02/03: the namespace rule's module-wide bound set, and its duplicate reports (test_run_service_store_gates.py:658-695).
- CR45R2-I1: test_replay_of_a_failed_retained_run_rederives_its_cause's name contradicts its assertion; only planning files cite the name.
- CR45R2-I3: a docstring doesn't say the from-import branches are unproven.
- CR40R7-03: the byte plant sits only above the -rA block.
- CR40-19: the 'eleven' test checks 9 by count; its name is kept by D40-07.
- CR40-20 (test half).
- CR40R8-02: a local named `eleven` holds 13.
How should they be ruled?

| Option | Description | Selected |
|---|---|---|
| Additive fixes + two renames (Recommended) | CR43-11: a new outcome tuple for the five undriven exits (OUTCOMES unchanged), with values/__len__ recorded. R5-IN42-02: loads resolved by binding scope. R5-IN42-03: one report per name. CR45R2-I1: test renamed. CR45R2-I3: one docstring sentence. CR40R7-03: two more plants. CR40-19: the nine pinned by literal, name kept. CR40-20: the stray text fed through. CR40R8-02: local renamed to `expected`. Authorizes the two renames and the new tests; no existing assertion changes. | ✓ |
| Additive, no renames | As the first option, but CR45R2-I1 and CR40R8-02 are recorded with file:line, not renamed. | |
| Record all with file:line | No test edits. Every item is carried to the Phase 51 gate. | |

**Selection (verbatim):** "Additive fixes + two renames (Recommended)"

### Estimates
**Question as asked:** F12 (HTST-05, estimate-row suffix). HTST-05 names 'the two estimate rows' (test_v6_closing_gate.py and test_v6_closing_packet.py, per 46-VERIFICATION.md:114). ROADMAP SC3 says 'No row of tests/suite_estimates.json carries a (h:mm:ss) suffix'. At HEAD, four rows carry one: :18 (applicability_pin), :48 (crash_matrix), :243 and :248. Only the summary-line text would change. The seconds, weights and shard manifest don't move, and load_estimates accepts both forms. How should it be done?

| Option | Description | Selected |
|---|---|---|
| Strip all four, text only (Recommended) | Remove ' (h:mm:ss)' from the four summary_line values, with the seconds unchanged. Commit tests/suite_estimates.json alone by explicit path. Add a named test that no row carries the suffix. Run the partition test and the six_tools estimates test. The manifest is unchanged, and no shard is re-assigned. Authorizes the four text changes and one new test. | ✓ |
| Only the two named rows | Strip :243 and :248 only. SC3's 'no row' is then unmet for :18 and :48, which are recorded as residuals. | |
| Re-measure by procedure | Run each of the four files alone (D40-09) and write the new seconds without the suffix. The seconds change, but nothing is re-assigned. This needs four single-file runs; the crash matrix alone is about 4.5 min. | |

**Selection (verbatim):** "Strip all four, text only (Recommended)"

## Call 4

### Nyquist
**Question as asked:** F13 (HNYQ-01, Nyquist pass over 40-46-VALIDATION.md). All seven are draft with wave_0_complete: false; 43, 45 and 46 already read nyquist_compliant: true. The gaps are mostly unfilled status markers, Wave 0 checkboxes and sign-off boxes. Constraints: 47-DEBT-ALL-CHECK.py.txt requires 43-VALIDATION.md to stay 109 LF lines with GC43-IN-08's name on line 65; lines 41:24, 42:33 and 43:27 are cited elsewhere; the shard-6 test-count margin is 74. It runs after Phase 50's last code commit. How should it be done?

| Option | Description | Selected |
|---|---|---|
| Record-first, line-neutral (Recommended) | Per file, map each requirement row to its named test at HEAD, and update markers and boxes in place, keeping the line count and cited lines. Set both flags true where every row maps to a passing named test. A row with no test becomes a listed gap, put to you at an end-of-phase checkpoint as a residual. No new tests, no /gsd-validate-phase auditor. | ✓ |
| Run /gsd-validate-phase 40..46 | The nyquist auditor may add tests: in new files, each with a manifest row and an estimates entry in the same commit, or in existing files within the shard-6 margin. Each plan needs its own permitted-path list. | |
| Record all seven as residuals | No edit to the VALIDATION files. Each gap is listed for the Phase 51 gate. | |

**Selection (verbatim):** "Record-first, line-neutral (Recommended)"

### EMS record
**Question as asked:** F14 (SC4: record the ../ems sibling tree's HEAD and status, equal before and after HXF). The guard denies any agent command that names ../ems, so no agent can run git there. How should it be recorded?

| Option | Description | Selected |
|---|---|---|
| You run a ! command (Recommended) | Before the first HXF plan and after the last, you run an agent-prepared command with `!`. It prints git rev-parse HEAD, the branch, and the porcelain line count for C:\temp\standars\ems. The agent records the printed lines verbatim, and no agent command names the tree. | ✓ |
| Read tool only | The agent reads C:\temp\standars\ems\.git\HEAD and the ref it names with the Read tool, before and after. The HEAD leg is recorded; the status leg can't be measured and is recorded as unmeasured. | |
| Both | The Read-tool HEAD record by the agent, plus your ! status command. | |

**Selection (verbatim):** "You run a ! command (Recommended)"

### Test gate
**Question as asked:** F15 (Phase 50's test gate). Phase 49's gate was one background run of the run-service files, the v6 closing tests and every tests/test_demo0_*.py (about 1:54 post-move). Phase 50 touches the crash matrix, pins, store_gates, command, retained recovery and gates, the test_suite_shard_* files, and possibly DEMO-0/DEMO-1A tests (HXF). What is Phase 50's gate?

| Option | Description | Selected |
|---|---|---|
| Run-service, shard, v6, touched (Recommended) | One background run of every tests/test_run_service_*.py, every tests/test_suite_shard_*.py, test_demo3_debt_suite_measurement.py, both v6 closing tests and the files holding the 13 ids. Every tests/test_demo0_*.py is included only if an HXF fix touches a DEMO-0 test. The expected failures are pre-registered from the HXF rulings. The governed six-shard suite stays in Phase 51. | ✓ |
| Same as Phase 49 | Run-service, v6 and DEMO-0 only. The shard-tool and HXF files are run per plan. | |
| Governed suite as well | Also run the six-shard suite (about 5.5 h) at Phase 50's close, in addition to Phase 51's run. | |

**Selection (verbatim):** "Run-service, shard, v6, touched (Recommended)"

## Call 5

### Confirm
**Question as asked:** All 15 Phase 50 forks are ruled. Two agent readings will go into 50-CONTEXT.md labelled 'agent reading, not a ruling'. (1) HTST-03 is scoped to the two checks T-44-120 and IN41-05 name: the crash-matrix HEAD-blob test and pin_problems. Other CRLF tolerances, e.g. test_suite_shard_six_tools.py:383 record_unchanged_problems, are not in scope. (2) No non-venv interpreter is used, since F5's fail-closed option needs none. Also recorded: CR40R7-04, CR40R5-09, UR44-07 parts 1-2, the GC43B/C/D overlap, and CR40-09's skip half are closed by record. The determinism-timeout pair may pass by timing at Phase 51; that goes to the F3 checkpoint. Shall I write the context?

| Option | Description | Selected |
|---|---|---|
| Write the context (Recommended) | Write 50-CONTEXT.md (D50-01..15 from your selections, verbatim) and 50-DISCUSSION-LOG.md, commit both by explicit path, update STATE by hand, then proceed to /gsd-plan-phase 50 unattended. Stop only at a ruling gate. | ✓ |
| Rule the readings too | Before writing, ask one more call that turns the two agent readings into rulings: HTST-03 scope, and the venv-only binding. | |
| Hold for me | Answers are kept in the scratchpad; nothing is written or committed until you look. | |

**Selection (verbatim):** "Write the context (Recommended)"

## Claude's Discretion

Plan and wave split within the D50 ordering constraints; names of new constants and tests; docstring
and procedure wording.

## Deferred Ideas

See `50-CONTEXT.md` `<deferred>`.
