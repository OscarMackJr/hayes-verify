# Phase 70: Governance & C8 Fixes - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md -- this log preserves the alternatives considered.

**Date:** 2026-12-04
**Phase:** 70-governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba
**Areas discussed:** The 8 swap reds, Where the doc fixes land, Fetch cleanup design, Store root vs retained set

**Relay path.** Every question was asked through the orchestrator's own AskUserQuestion in the main session. No
subagent sat between any question and its answer. No free-text notes were given. "(Recommended)" marks the
orchestrator's recommendation.

**Area selection (multiSelect).** The question was "Which Phase 70 areas do you want to discuss?" The options were:
- The 8 swap reds
- Where the doc fixes land
- Fetch cleanup design
- Store root vs retained set

All four were selected.

---

## The 8 swap reds

**Question:** The 8 tests your swap (e1d67fed21) turned red are v61/v62 closing_gate claude_md_is_unchanged and claude_md_pin_is_load_bearing (2 each), plus 4 in test_v61_closing_packet: review_packet_is_the_renderers_output, every_figure_traces_to_its_source, committed_packet_is_the_render_of_the_committed_inputs and unfixed_review_ids_are_listed_with_their_rulings. They read CLAUDE.md at HEAD, and Phase 73's amendment will change CLAUDE.md again. How should Phase 70 settle these 8?

| Option | Description | Selected |
|--------|-------------|----------|
| Re-pin to last 9477-B commit (Recommended) | A Phase 70 plan names all 8 and changes their CLAUDE.md reads from HEAD to 1673c996d8, the swap's parent and the last 9477-B commit. Test code only. If a committed v6.1/v6.2 record would have to change, stop and ask. This also survives the Phase 73 amendment. | ✓ |
| Rule them expected reds | No test edits. Record all 8 in a v6.7 ruled-reds file with the swap as the reason. RREG-01's full-suite comparison treats them as ruled. They stay red, and the amendment may add more. | |
| Measure first, ask per test | Phase 70 research measures each test's fix and any knock-on effects. Each of the 8 then comes back to you at plan time with a concrete fix before anything is edited. | |

**User's choice:** "Re-pin to last 9477-B commit (Recommended)"

**Follow-up (More/Next):** "Next area". The option text carried an agent pick: the re-pin sits in RFIX-02's seam.

---

## Where the doc fixes land

**Question:** RFIX-02/03 must reword the amendment draft, the walkthrough and the two ! commands. Where should those edits land? (Whatever Phase 70 picks also settles RPKG-01's open question for Phase 72: a new directory or an in-place edit.)

| Option | Description | Selected |
|--------|-------------|----------|
| New docs/v67_run_package/ (Recommended) | Leave docs/v66_run_package/ and test_v66_run_package.py byte-unchanged, as the record of what bc00f8ef1a approved. Phase 70 creates v67 with the fixed draft, walkthrough and RUN_PACKAGE.md, plus a new test_v67_run_package.py. Phase 72 adds the request and RSA draft there. | ✓ |
| Edit v66 in place | Fix docs/v66_run_package/ and repin test_v66_run_package.py (BYTE_STATEMENT, COMMAND_SAMPLES). The approved version stays only in git history at bc00f8ef1a. One package, no duplication. | |
| v67 now, v66 marked superseded | Same as the new directory, plus a one-line 'superseded by v67' note in v66's RUN_PACKAGE.md so nobody follows the stale 'past byte 8091' walkthrough. That note means one pin edit in test_v66_run_package.py. | |

**User's choice:** "New docs/v67_run_package/ (Recommended)"

**Follow-up (More/Next):** "Next area". The option text carried two agent picks:
- v67 says "append at the end of CLAUDE.md, whose committed base is 8091 B, sha256 0555b210…", with no offset;
- the RFIX-03 pair check lives in the v67 package test helper.

---

## Fetch cleanup design

**Question 1:** RFIX-01: after the 8 rename attempts fail, how should the fetch clean up <out>.partial?

| Option | Description | Selected |
|--------|-------------|----------|
| Retry, then name leftover (Recommended) | Retry the cleanup over the same RENAME_RETRY_WAITS_SECONDS through the _sleep seam (about 3.6 s at most). If <out>.partial still exists, the refusal detail names its path. This gives the best chance of leaving nothing, and a residue is never silent. | ✓ |
| One try, name leftover | Keep the single cleanup attempt, but check afterwards and name the leftover path if <out>.partial is still there. A smaller change, though a leftover is more likely. | |

**User's choice:** "Retry, then name leftover (Recommended)"

**Question 2:** RFIX-01 follow-on (raised in CR69-WR-01): if <out>.partial is left behind, the next fetch currently refuses at _output_problem with a bare FETCH_OUTPUT_REFUSED and no detail. Should that refusal also name the leftover sibling?

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, name it (Recommended) | _output_problem's temp-sibling refusal gains the detail 'temp sibling exists' with its path, plus a named test. You learn why the retry refused and which path to remove, and the change stays within riskmvp_fetch.py. | ✓ |
| No, leave as is | Fix only the refusal at exhaustion, which RFIX-01 strictly names. The next fetch still refuses with no detail. | |

**User's choice:** "Yes, name it (Recommended)"

**Follow-up (More/Next):** "Next area". The option text carried an agent pick: inject a failing shutil.rmtree with
raising=True, cover the "cleanup succeeds on retry" and "cleanup stays blocked" legs, and give each an in-memory
load-bearing leg.

---

## Store root vs retained set

**Question 1:** RFIX-03: the fetch's --out must equal the run's --retained-set. How should the store root relate to the retained set?

| Option | Description | Selected |
|--------|-------------|----------|
| Disjoint directories (Recommended) | Use distinct placeholders, <ABS RETAINED PARENT>/retained-riskmvp-42aa362c and <ABS STORE ROOT>. The pair check also refuses when either path is at or under the other. Nothing has to prove that the run service tolerates a foreign directory in its store root. | ✓ |
| Retained set may sit inside | Use distinct placeholders, but the check compares only --out with --retained-set. Research must show, with a fixture, that the run service accepts a store root that already holds the retained set. | |

**User's choice:** "Disjoint directories (Recommended)"

**Question 2:** RFIX-03: you fill both commands by hand on Windows. When the check compares --out with --retained-set, and the store root with the retained parent, how strict should the comparison be?

| Option | Description | Selected |
|--------|-------------|----------|
| Normalised, no filesystem (Recommended) | Both paths must be absolute. Compare them as Windows paths with case and separators normalised (C:\x equals c:/x). The filesystem is never touched, so the check stays fixture-safe. | ✓ |
| Exact string | The two values must be byte-identical strings. This is the simplest rule, but a slash or case difference refuses. | |

**User's choice:** "Normalised, no filesystem (Recommended)"

---

**Closing question:** "We've discussed the swap reds, where the doc fixes land, the fetch cleanup and the store root vs the retained set. Do any gray areas remain unclear?" The options were "I'm ready for context" and "Explore more gray areas". **Selected:** "I'm ready for context".

## Claude's Discretion

These were not asked. They are agent picks, not rulings:
- The dispatch check is named `.planning/v6.7-DISPATCH-CHECK.py.txt`.
- Its base commit is `e1d67fed21`.
- Placeholder spelling.
- Refusal detail wording.
- How the re-pin is expressed.
- Plan split.

## Deferred Ideas

None.
