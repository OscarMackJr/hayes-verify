# Phase 61 -- execution rulings

Written by script by the orchestrator (plan 61-04 Task 2) from the developer's answer as the tool returned it.

Relay path: asked on 2026-11-21 through the orchestrator's own AskUserQuestion in the main session, alone
(one question, multiSelect false), with no subagent between question and answer. The option marked
"(Recommended)" was the orchestrator's recommendation. Before asking, the orchestrator reproduced CR61-01,
CR61-02, CR61-03 and WR61-04 with its own in-memory probes from the session scratchpad
(`61-04-orch-repro.py`, `61-04-orch-repro2.py`; outputs `61-04-orch-repro.txt`, `61-04-orch-repro2.txt`); no
reviewed file was edited. Review: `61-REVIEW.md`, EV61-R 9a77115ff5cf13432ded86484600cb051c55d77a.

## R61E-01 -- The review findings

**Question as asked:** R61E-01: how should the Phase 61 review findings be handled? 61-REVIEW.md (EV61-R 9a77115ff5) has 3 Critical, 6 Warning and 3 Info (12 in all). I reproduced each Critical and the worst Warning myself with in-memory probes; none edits a reviewed file. CR61-01: nothing checks what condition_states holds. With UNKNOWN added to it, CTRL-052's rule set to UNKNOWN and the fact set to UNKNOWN, CTRL-052 reads NOT_APPLICABLE with 0 problems, while unknown_is_never_not_applicable is still true. CR61-02: DR13 checks only that each resolution row's result is in the vocabulary. With the ALWAYS and ANY_NAMED_FIELD_UNKNOWN rows sent to NOT_APPLICABLE, the read gives 77 NOT_APPLICABLE, 3 APPLICABLE, 0 refused. The existing test_the_result_follows_the_copy_resolution_rows requires this, so the fix changes that test's rotation, an existing assertion. CR61-03: a remote $ref in the schema bytes reaches urlopen (https://example.invalid/state.json), which breaks D61-04's no-network purity. Worst Warning, WR61-04: header values are rendered with no text check. An authority_id carrying a newline renders a forged 'result_NOT_APPLICABLE: 80' line above the real '... 0'. The other Warnings: WR61-01 condition_combination is never checked; WR61-02 the semantics flags can be false or missing, and an extra rule key is accepted; WR61-03 a permissive schema gives KeyError or TypeError instead of a refusal; WR61-05 duplicate JSON keys and NaN are accepted; WR61-06 deep nesting raises RecursionError. Info IN61-01..03 stay information. IN61-03 notes that DR16, DR19 and DR20 are agent recommendations; they are kept unless your notes strike any. The committed view, copy and record are correct as shipped: every finding needs a different input. Gap plans start at 61-06 and end with a re-review (61-REVIEW-R2.md). Criticals cannot be carried.

**Options offered, in order:**

- `Gap-close Criticals and Warnings (Recommended)` -- "Gap plans 61-06 onward fix CR61-01..03 and WR61-01..06 in the reader, with load-bearing legs for each new check. The CR61-02 fix changes the existing rotation assertion in test_the_result_follows_the_copy_resolution_rows. SRC_SWEEP and POST_ROW run after each commit, and a re-review to 61-REVIEW-R2.md follows before 61-05."
- `Gap-close Criticals; carry Warnings` -- "Gap plans fix only CR61-01..03, with the same test-assertion change for CR61-02. WR61-01..06 are carried as disclosed debt at phase close. A re-review to 61-REVIEW-R2.md follows before 61-05."

**Option selected (verbatim):** "Gap-close Criticals and Warnings (Recommended)"

**Free-text notes (verbatim):** none

## Scope as read by the orchestrator, stated so it can be corrected

- The gap plans (61-06 onward) close CR61-01, CR61-02, CR61-03, WR61-01, WR61-02, WR61-03, WR61-04, WR61-05 and
  WR61-06, and nothing else.
- The ruling permits the one existing-assertion change its option named: the rotation in
  `test_the_result_follows_the_copy_resolution_rows` (tests/test_ems_v2_decision_reader.py). Any other change to
  an existing assertion (for example, a new DR23 changing the 22-rule table test) was not named and goes back to
  the developer, unless the fix is folded into an existing rule so that no existing assertion changes.
- IN61-01, IN61-02 and IN61-03 stay information. DR16, DR19 and DR20 are kept, because no note struck them.
- The gap plans end with a re-review to `61-REVIEW-R2.md` (prefixes `CR61R2-`, `WR61R2-`, `IN61R2-`) and its ruling
  section `## R61E-02 -- ` in this file. Plan 61-05 does not start until that closure is complete.

## R61E-02 -- The re-review findings

Written by script by the orchestrator (plan 61-09 Task 2) from the developer's answer as the tool returned it.

Relay path: asked on 2026-11-22 through the orchestrator's own AskUserQuestion in the main session, alone
(one question, multiSelect false), with no subagent between question and answer. The option marked
"(Recommended)" was the orchestrator's recommendation. Review: `61-REVIEW-R2.md`, EV61-R2
c3befae4394cc3da00f23dc6eee6e14d8a5ebe1d (critical 0, warning 3, info 4). Before asking, the orchestrator
reproduced WR61R2-01, WR61R2-02 and WR61R2-03 with its own in-memory probe from the session scratchpad
(`61-09-orch-repro.py`, output `61-09-orch-repro.txt`; urlopen replaced by a recorder that raises, 0 calls); no
reviewed file was edited.

**Question as asked:** R61E-02: how should the second-round review findings be handled? 61-REVIEW-R2.md (EV61-R2 c3befae439) has 0 Critical, 3 Warning and 4 Info. All nine ruled IDs (CR61-01..03, WR61-01..06) are judged closed by EV61-F 8e1211d468, EV61-G 28ef73d410 and EV61-H 9abc2bf555. Both R61G-01 residual inputs are now refused (DR13), and no URL is opened in any probe. I reproduced all three Warnings myself in memory (61-09-orch-repro.py), with no reviewed file edited. WR61R2-01: a schema pattern 'a{4294967296}' makes DR15 raise OverflowError instead of refusing; 600 nested groups give RecursionError. WR61R2-02: an extra applicability_vocabulary entry is accepted; 'NOT_APPLICABLE:80' renders an extra header line 'result_NOT_APPLICABLE:80: 0'. WR61R2-03: ReaderInputs fields are not type-checked; a PurePosixPath record_path holding a newline renders a forged 'result_NOT_APPLICABLE: 80' line above the real '... 0'. This is reachable only through the public NamedTuple, not through load_inputs. Possible forced test change: pinning the vocabulary may make the two 61-08 DR20 vocabulary halves (the '|' and non-ASCII entries) also trip a second rule. The planner will look for a placement that keeps them single-tag; any forced change comes back to you. Info: IN61R2-01, 7 of 19 gap checks can be deleted in memory without any test failing (the DR13 vocabulary half, the DR15 record-target shape, DR20 on the paths, the commit and the prerequisite text, $recursiveRef); IN61R2-02, 1e400 parses as infinity, but no field the reader uses can carry it; IN61R2-03, the agent recommendations; IN61R2-04, the 'literals only in DR13' property holds but no committed test checks it. Agent recommendations (not rulings), which you may strike in the notes: all eight semantics flags pinned; the $id pin; the 32-level depth bound; the ': ' header-key ban; the loader-path checks; a permissive schema with a well-shaped record accepted (IN61R2-03 calls this looser than D61-05). Criticals: none.

**Options offered, in order:**

- `Gap-close all Warnings (Recommended)` -- "Gap plans 61-10 onward fix WR61R2-01..03 additively. DR15 refuses any check_schema exception; the vocabulary is pinned to exactly the three results; ReaderInputs field types are checked at DR00. Each fix gets load-bearing legs. SRC_SWEEP and POST_ROW run after each commit, and a re-review to 61-REVIEW-R3.md (R61E-03) follows before 61-05. Info items stay information unless your notes name them."
- `Carry the Warnings` -- "WR61R2-01..03 are carried as disclosed debt at the phase close. Gate R2_WARNINGS_CARRIED, so plan 61-05 (phase-end EREG runs) may start next. The agent recommendations stand unless your notes strike any; any note sends it back for re-planning."

**Option selected (verbatim):** "Gap-close all Warnings (Recommended)"

**Free-text notes (verbatim):** none

## Scope of R61E-02 as read by the orchestrator, stated so it can be corrected

- Gap plans 61-10 onward close WR61R2-01, WR61R2-02 and WR61R2-03, and nothing else. IN61R2-01..04 stay
  information. The agent recommendations stand, because no note struck any; they remain unratified.
- Every fix is additive. A forced change to an existing assertion (for example, a 61-08 DR20 vocabulary half that
  would also trip a second rule) comes back to the developer, since this question named it only as a possibility.
- The gap plans end with a re-review to `61-REVIEW-R3.md` (prefixes `CR61R3-`, `WR61R3-`, `IN61R3-`) and its ruling
  section `## R61E-03 -- ` in this file. 61-05 is re-waved line-neutrally after it.
- 61-09-SUMMARY.md is not written until the 61-10+ PLAN files are committed. Its gate line will be
  `Gate: STOP_R2_GAP_CLOSURE -- new gap plans and a re-review to 61-REVIEW-R3.md before 61-05.`

## R61E-03 -- The third-round review findings

Written by script by the orchestrator (plan 61-11 Task 2) from the developer's answer as the tool returned it.

Relay path: asked on 2026-11-22 through the orchestrator's own AskUserQuestion in the main session, alone
(one question, multiSelect false), with no subagent between question and answer. The option marked
"(Recommended)" was the orchestrator's recommendation. Review: `61-REVIEW-R3.md`, EV61-R3
b6d1160990d14eb9d81b070eeb6c874ace2faa49 (critical 1, warning 1, info 3). Before asking, the orchestrator
reproduced CR61R3-01 and WR61R3-01 with its own in-memory probe from the session scratchpad
(`61-11-orch-repro.py`, output `61-11-orch-repro.txt`; urlopen replaced by a recorder that raises, 0 calls); no
reviewed file was edited.

**Question as asked:** R61E-03: how should the third-round review findings be handled? 61-REVIEW-R3.md (EV61-R3 b6d1160990) has 1 Critical, 1 Warning and 3 Info. WR61R2-01..03 are closed by EV61-I 91fb0e36ca, none of the nine round-1 IDs regressed, and no probe opened a URL. I reproduced both findings myself in memory (61-11-orch-repro.py). CR61R3-01: read_decisions runs the checks on one read of its input, then parses and resolves from later reads, which are not checked. A ReaderInputs subclass whose authority_bytes property returns the real copy for the first 3 to 5 reads and then a forged copy (NO_RULE row -> NOT_APPLICABLE) is accepted. 18 NO_RULE_WILL_BE_PUBLISHED controls then read NOT_APPLICABLE (E4 rule 1), and the header shows the checked copy's blob, not the copy that was resolved. The reviewer notes the input here is caller-supplied code, not data, so you may regrade it in the notes. WR61R3-01: None or a plain 6-tuple makes read_decisions raise AttributeError instead of refusing. The likely fix is one container check (type(inputs) is ReaderInputs) plus resolving from the Parsed object the rules checked. That looks additive; any forced change to an existing assertion comes back to you. Info: IN61R3-01, loosening the exact-type check to isinstance survives all 61 tests; IN61R3-02, narrowing DR15's catch, or the DR13 partition done another way, also survives; IN61R3-03, no-retrieval for a foreign-dialect nested $schema holds only because of the referencing library, and no test pins it. Agent recommendations (not rulings), which you may strike in the notes: the eight flags; the $id pin; the 32-level depth bound; the ': ' key ban; the loader-path checks; a permissive schema accepted; the DR13/DR20 partition; the exact-type DR00 check over all six fields.

**Options offered, in order:**

- `Gap-close Criticals and Warnings (Recommended)` -- "Gap plans 61-12 onward fix CR61R3-01 and WR61R3-01 additively. read_decisions refuses unless type(inputs) is ReaderInputs, and resolves from the one checked parse. Load-bearing legs and the post-commit runs follow, then a re-review to 61-REVIEW-R4.md (R61E-04) before 61-05. Info items stay information unless your notes name them."
- `Gap-close Criticals; carry Warnings` -- "Gap plans fix CR61R3-01 only, and WR61R3-01 is carried as disclosed debt at the phase close. A re-review to 61-REVIEW-R4.md (R61E-04) still follows before 61-05."

**Option selected (verbatim):** "Gap-close Criticals and Warnings (Recommended)"

**Free-text notes (verbatim):** none

## Scope of R61E-03 as read by the orchestrator, stated so it can be corrected

- Gap plans 61-12 onward close CR61R3-01 and WR61R3-01, and nothing else. IN61R3-01..03 stay information. The agent
  recommendations stand, because no note struck any; they remain unratified. CR61R3-01 stays graded Critical,
  because no note regraded it.
- Every fix is additive. A forced change to an existing assertion comes back to the developer.
- The gap plans end with a re-review to `61-REVIEW-R4.md` (prefixes `CR61R4-`, `WR61R4-`, `IN61R4-`) and its ruling
  section `## R61E-04 -- ` in this file. 61-05 is re-waved line-neutrally after it.
- 61-11-SUMMARY.md is not written until the 61-12+ PLAN files are committed. Its gate line will be
  `Gate: STOP_R3_GAP_CLOSURE -- new gap plans and a re-review to 61-REVIEW-R4.md before 61-05.`

## R61E-04 -- The fourth-round review findings

Written by script by the orchestrator (plan 61-13 Task 2) from the developer's answer as the tool returned it.

Relay path: asked on 2026-11-22 through the orchestrator's own AskUserQuestion in the main session, alone
(one question, multiSelect false), with no subagent between question and answer. The option marked
"(Recommended)" was the orchestrator's recommendation. Review: `61-REVIEW-R4.md`, EV61-R4
32f0a726f4e0b4a3ae159e0b180396e206bd6022 (critical 0, warning 1, info 1). Before asking, the orchestrator
reproduced WR61R4-01 with its own in-memory probe from the session scratchpad (`61-13-orch-repro.py`, output
`61-13-orch-repro.txt`; urlopen replaced by a recorder that raises, 0 calls); no reviewed file was edited.

**Question as asked:** R61E-04: how should the fourth-round review findings be handled? 61-REVIEW-R4.md (EV61-R4 32f0a726f4) has 0 Critical, 1 Warning and 1 Info. CR61R3-01 and WR61R3-01 are closed by EV61-J 134967be60. None of the nine round-1 IDs or the three round-2 IDs regressed, and no probe opened a URL. I reproduced the Warning myself in memory (61-13-orch-repro.py). WR61R4-01: the new DR00 container problem text formats type(inputs).__name__ through the argument's own metaclass. A metaclass whose __name__ property raises, or whose __name__ has a repr that raises, makes both reader_problems and read_decisions raise RuntimeError instead of refusing; that is the WR61R3-01 class again, through the gap's own message. A __name__ repr holding a newline puts a second line into the refusal text. The read is still refused, and refusal text is never rendered into the view. The input is caller-supplied code, so you may regrade it in the notes. The fix is one line that keeps every committed message: read the name via type.__dict__['__name__'].__get__(type(inputs)). The reviewer checked it in 61-13-rv-fixcheck.py, and it needs no change to an existing assertion. Info IN61R4-01: the two guards that refuse a read with problems (_checked returning None, read_decisions checking problems) each survive deletion alone; only deleting both is caught. There is no wrong output today. Agent recommendations (not rulings), which you may strike in the notes: the eight flags; the $id pin; the 32-level depth bound; the ': ' key ban; the loader-path checks; a permissive schema accepted; the DR13/DR20 partition; the exact-type DR00 field check; the one-read snapshot, _checked shared by both entry points, and the container slot-count check (61-12).

**Options offered, in order:**

- `Gap-close all Warnings (Recommended)` -- "Gap plan 61-14 onward fixes WR61R4-01 additively: the type name is read without going through the argument's metaclass, with a new test case for a raising and a lying metaclass. Post-commit runs follow, then a re-review to 61-REVIEW-R5.md (R61E-05) before 61-05. IN61R4-01 stays information unless your notes name it."
- `Carry the Warnings` -- "WR61R4-01 is carried as disclosed debt at the phase close. Gate R4_WARNINGS_CARRIED, so plan 61-05 (the phase-end EREG runs and the EREG-01 record) may start next. The agent recommendations stand unless your notes strike any; any note sends it back for re-planning."

**Option selected (verbatim):** "Gap-close all Warnings (Recommended)"

**Free-text notes (verbatim):** none

## Scope of R61E-04 as read by the orchestrator, stated so it can be corrected

- Gap plans 61-14 onward close WR61R4-01 and nothing else. IN61R4-01 stays information. The agent recommendations
  stand, because no note struck any; they remain unratified. WR61R4-01 stays graded Warning, because no note
  regraded it.
- Every fix is additive. A forced change to an existing assertion comes back to the developer.
- The gap plans end with a re-review to `61-REVIEW-R5.md` (prefixes `CR61R5-`, `WR61R5-`, `IN61R5-`) and its ruling
  section `## R61E-05 -- ` in this file. 61-05 is re-waved line-neutrally after it.
- 61-13-SUMMARY.md is not written until the 61-14+ PLAN files are committed. Its gate line will be
  `Gate: STOP_R4_GAP_CLOSURE -- new gap plans and a re-review to 61-REVIEW-R5.md before 61-05.`

## R61E-05 -- The fifth-round review findings

Written by script by the orchestrator (plan 61-15 Task 2). It rules on nothing.

Review: `61-REVIEW-R5.md`, EV61-R5 a14026f69e56c16a6484679ad082704a2f9696cc (critical 0, warning 0, info 1).
WR61R4-01 is judged closed by EV61-K d391c484ed, and none of the earlier ruled IDs regressed.

No Critical and no Warning in 61-REVIEW-R5.md and no Info item regraded; no question was asked, so the checkpoint was not performed. Info items stay as information.

The agent recommendations listed in the gap SUMMARY files stand unratified: no question was asked, so none of them is ruled.

## Info triage by the orchestrator for R5 (not a ruling)

- IN61R5-01: stays Info -- the review's rubric makes a Warning a refusal path that fails open: a non-refusal exception, input silently normalised, unchecked text that forges or corrupts the view, or a semantics value read but never checked. The finding shows none of these. Every measured outcome, including 1001 and 100001 calls, is a refusal with one exact, one-line DR00 problem, and no input is accepted. The repeated `__eq__` calls are the caller's own code, run inside the caller's own class namespace. The reviewer's point stands as information: the accepted threat T-61-181 in 61-14-PLAN.md says "once", which is not a bound, and its rationale should be read that way.
