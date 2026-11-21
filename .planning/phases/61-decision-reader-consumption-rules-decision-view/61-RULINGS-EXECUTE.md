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
