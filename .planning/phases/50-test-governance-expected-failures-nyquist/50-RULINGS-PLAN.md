# Phase 50 -- developer rulings during planning

Research (`50-RESEARCH.md`, measured at HEAD 356174b047) found the Q8 stops S1-S8, plus three open
questions. The orchestrator re-read the S2, S3 and S5 evidence at HEAD before asking:
- `tests/test_suite_shard_six_tools.py:589` pins the union-check summary line by equality;
- `tests/test_run_service_command.py:810` reads `OUTCOMES`;
- `tests/test_run_service_pins.py:7-8` states the CRLF tolerance.

The orchestrator then asked seven questions in two `AskUserQuestion` calls, in the main session on
2026-11-05. No subagent sat between any question and its answer. An option marked "(Recommended)"
was the orchestrator's recommendation, and selecting it is the developer's ruling. The standing
instruction "keep going unattended" rules none of these. No free-text note was given.

## R50-01, header "S2 count"

**Question as asked:** S2 (D50-09, CR40R4-08). The ruled fix prints 'the distinct count beside the length' in union-check's summary line. That line is pinned by exact equality at tests/test_suite_shard_six_tools.py:589 ('whole {count} runs [...] failed 13') and :1056-1057. An unconditional extra field changes both pinned assertions, which D50-09 ('no existing assertion changes') did not name. How should CR40R4-08 be done?

**Options offered, in order:**
- `Print only when they differ (Recommended)` -- "The summary line is unchanged when the run has no duplicate ids, which is the pinned case. When duplicates exist, a separate 'duplicates N' problem line is printed, and a new named test plants a duplicate. :589 and :1056-1057 stay unchanged."
- `Always print, change the pins` -- "Add 'distinct N' to every summary line, and authorize changing the :589 and :1056-1057 expected strings to match."
- `Record CR40R4-08 as a limit` -- "No code change. CR40R4-08 joins the procedure's Stated limits with the other recorded B3 items."

**Option selected (verbatim):** "Print only when they differ (Recommended)"

## R50-02, header "S3 env"

**Question as asked:** S3 (D50-11, CR43-11). The new outcome tuple for the five undriven exits (pre-run 35, mid-run 33, RAISED, PUBLISH_REFUSED, 36) needs a NEW test, because tests/test_run_service_command.py:810 asserts the observed cases equal OUTCOMES. Recording values/__len__ changes the shared _RecordingEnviron (:383-412), which the existing test at :795 also uses. If a newly driven path is found to read the environment, that is a src defect no Phase 50 plan may fix. How should CR43-11 be done?

**Options offered, in order:**
- `New test, extend recorder; src read is a stop (Recommended)` -- "Add a new test driving the five exits with its own tuple, so OUTCOMES and :810 are unchanged. Extend _RecordingEnviron to record values/__len__; the existing :795 test must still pass unchanged. If any newly driven path reads env, the executor stops and reports it as a src finding for you; nothing in src is edited."
- `New test, separate recorder` -- "As the first option, but with a new recorder subclass, so _RecordingEnviron stays byte-unchanged and :795 is untouched. A src env read is still a stop."
- `Record CR43-11 only` -- "No test change. The undriven exits and the recorder's blind spots are recorded with file:line and carried to the Phase 51 gate."

**Option selected (verbatim):** "New test, extend recorder; src read is a stop (Recommended)"

## R50-03, header "S4 scope"

**Question as asked:** S4 (D50-11, R5-IN42-02). The ruled change resolves each load to its binding scope in the namespace rule (tests/test_run_service_store_gates.py:658-695). Research measured in memory that this does not clear the review's own reproduction: the nested-walk count in _bindings_of (:644-646) still reports 'bound more than once'. Scoping _bindings_of too isn't named, and the load-bearing leg at :1826 monkeypatches it. With or without the change, all 79 plants keep their message; only namespace_bound_twice goes from 2 messages to 1, and :1824 still holds. How should it be done?

**Options offered, in order:**
- `Scope both, keep :1826 leg (Recommended)` -- "Scope both the load resolution and _bindings_of's walk to their binding scope, so the review's reproduction clears. A new named test plants it, and the :1826 load-bearing leg still monkeypatches _bindings_of and still fails as before. Authorizes namespace_bound_twice going from 2 messages to 1 and the new test; the other 78 plants are unchanged."
- `Loads only, record the rest` -- "Make exactly the ruled change (loads by scope). The _bindings_of nested-walk residual is recorded with file:line as carried debt. namespace_bound_twice goes 2 to 1."
- `Record R5-IN42-02 only` -- "No change to the namespace rule. R5-IN42-02 is recorded with file:line; R5-IN42-03 (one report per name) still lands as ruled."

**Option selected (verbatim):** "Scope both, keep :1826 leg (Recommended)"

## R50-04, header "Prose"

**Question as asked:** S5-S7 (prose only). Three ruled changes leave prose that would become false, and the rulings didn't name it. S5: the pins module docstring (tests/test_run_service_pins.py:7-8) states the CRLF tolerance as intended (D50-07). S6: crash-matrix comments :8875 and :9136-9137 describe the old comparison (D50-07). S7: crash-matrix :8991-9006 and :9109-9110 say other spellings are accepted under R44-102 (D50-06). None of these is an assertion. How should they be handled?

**Options offered, in order:**
- `Rewrite to match (Recommended)` -- "Each passage is rewritten in the same plan as its code change, to state the new behaviour and cite D50-06/D50-07. Comments and docstrings only, with no assertion change. The pins-file text rule (no 'subprocess', no other 40-hex literal, :186-189) still holds."
- `Append a correction line` -- "Leave the old text in place and add one line after each passage, noting it is superseded by D50-06/D50-07."

**Option selected (verbatim):** "Rewrite to match (Recommended)"

## R50-05, header "S8 EMS"

**Question as asked:** S8 (D50-14 ordering). D50-14 says your `!` EMS record (HEAD, branch, porcelain count of C:\temp\standars\ems) runs 'before the first HXF plan and after the last'. Plan 50-01, the diagnosis, is itself an HXF plan, and its one 13-id run and its timed demo0_summary build both read the EMS tree read-only. Disclosure: research already ran the 13 ids once (13 failed in 1137.64s) and read ems\.git\HEAD with the Read tool, before any bracket. Where does EMS record #1 go?

**Options offered, in order:**
- `Before 50-01 (Recommended)` -- "Record #1 is your `!` command before 50-01 starts, so the diagnosis's EMS-reading runs fall inside the bracket. Record #2 follows the last HXF fix plan. The research run is disclosed in the diagnosis as having run before the bracket. The command uses `git --no-optional-locks` so it can't write the EMS index."
- `Before the first fix plan` -- "50-01 runs outside the bracket and is disclosed as such. Record #1 is taken after the F3 checkpoint, before the first HXF fix plan."
- `Before 50-01 and after the checkpoint too` -- "Three records: before 50-01, after the checkpoint and after the last fix plan. Each pair must be equal."

**Option selected (verbatim):** "Before 50-01 (Recommended)"

## R50-06, header "S1 list"

**Question as asked:** S1 (D50-04, conditional on the F3 checkpoint). If any id is ruled fixed at the checkpoint, making the new live constant the default of union-check and measure-record breaks at least 12 of the 26 tests in tests/test_suite_shard_six_tools.py. They build plants from EXPECTED_FAILED_IDS and call the defaults (e.g. :361-371, :530-571, :589, :625-626, :680-682, :967-968, :1056-1057). The prior-record re-check at scripts/suite_shard_tools.py:811-813 also reads EXPECTED_FAILED_IDS, which D50-04 didn't name as a default. If all 13 are kept, nothing moves, provided the new constant equals EXPECTED_FAILED_IDS in the same order. When should this be ruled?

**Options offered, in order:**
- `Rule at the checkpoint (Recommended)` -- "The 50-02 fix-or-keep checkpoint also asks, only if any id is ruled fixed, how the six_tools plants and the :811-813 re-check follow. It quotes the measured set of affected tests. If all 13 are kept, the new constant equals EXPECTED_FAILED_IDS in order, and nothing moves."
- `Pre-authorize now` -- "If any id is ruled fixed, the six_tools tests that build plants from the defaults are re-pointed to the historical EXPECTED_FAILED_IDS by passing it explicitly; :811-813 keeps reading the historical list for the committed records. Authorizes those named re-points only."

**Option selected (verbatim):** "Rule at the checkpoint (Recommended)"

## R50-07, header "Nyq evidence"

**Question as asked:** Nyquist evidence (D50-13). The record-first pass sets both flags true where every requirement row maps to a 'passing named test'. About 25 test files named in 40-46-VALIDATION.md are outside the D50-15 gate run, so no ruled run gives them fresh passing evidence. What counts as passing evidence?

**Options offered, in order:**
- `One extra background run (Recommended)` -- "One background run of exactly the test files the seven VALIDATION files name that the D50-15 gate didn't cover, after the last code commit and before the Nyquist edits, pre-registered as 0 failed apart from listed known ids. Its summary line is cited per file."
- `Fold into the D50-15 gate` -- "Widen the D50-15 gate run to include those files, so one run serves both."
- `Existence at HEAD only` -- "A row maps when its named test exists at HEAD. Pass evidence is cited from the latest committed run that included it; rows with no such run become residuals for you."

**Option selected (verbatim):** "One extra background run (Recommended)"

## R50-08, header "More prose"

The plan check (round 1, 2026-11-06) found two docstrings that R50-04 does not name. One more
question was asked in the main session.

**Question as asked:** The plan check found two more prose passages that R50-04 ('Rewrite to match', which covered S5-S7) doesn't name. (1) In 50-05, scoping _bindings_of under R50-03 makes its docstring false: tests/test_run_service_store_gates.py:645 'How many times `name` is bound anywhere inside `scope`'. (2) In 50-03, the planner appends one sentence to _frame_introspection's docstring so it describes the three new D50-06 rules. Both are docstrings only, with no assertion change. How should they be handled?

**Options offered, in order:**
- `Rewrite to match, as R50-04 (Recommended)` -- "Both docstrings are rewritten in the same plan as their code change, to state the new behaviour and cite R50-03 / D50-06. Comments and docstrings only, with no assertion change. Any further prose found false during execution is a stop."
- `Leave them; disclose only` -- "Neither docstring is edited. The 50-05 SUMMARY discloses that the _bindings_of docstring is now inaccurate, with file:line, carried as debt."

**Option selected (verbatim):** "Rewrite to match, as R50-04 (Recommended)"

**Free-text notes (verbatim):** none

## Correction (orchestrator, after the rulings)

The R50-01 question as asked, and the preamble above, cite the pinned union-check summary lines
as `tests/test_suite_shard_six_tools.py:589` and `:1056-1057`. The plan check (round 1) measured
them at `:590` and `:1065-1066`; `:1056-1057` is `assert strict_refuses` / `lines = {}`. The
questions are kept verbatim as asked. R50-01's selected option keeps both pinned summary lines
unchanged, so the correction does not change what it covers. The R50-06 question's
`:1056-1057` citation has the same drift.

## What these rulings do not cover

- **Research open question 2 (CR40R5-04 needs a tag object).** The orchestrator's reading, not a
  ruling: the new test builds its annotated tag in a temporary `git init` repository under
  `tmp_path`. It does not depend on the local `v6.0` tag, which would repeat CR49-W3's
  workstation dependency. It uses no skip.
- **Any other code, count or assertion change outside D50-01..15 and R50-01..07** is a stop under
  Q8.
