# Phase 51 -- Planning Rulings (R51-01..R51-04)

Recorded 2026-11-07 by the orchestrator during `/gsd-plan-phase 51`, after `51-RESEARCH.md` raised Open
Questions 1-4. All four were asked in ONE call of the orchestrator's own `AskUserQuestion` in the main
session. Each selection below is the developer's answer, copied verbatim from the tool result. In each
question the first option carried "(Recommended)", which was the orchestrator's recommendation; selecting
it is the developer's ruling. No free-text notes were given.

Research Open Questions 5 and 6 were NOT put to the developer. They are recorded below as orchestrator
decisions, not developer rulings.

## R51-01 -- Allowlist wiring (Open Question 1; amends the "replaces" wording of D51-01)

**Question as asked:** "D51-01 says the rule-(c) allowlist 'replaces' the shape denylist (namespace_binding_problems, tests/test_run_service_store_gates.py:675). Research measured that swapping it in place makes 7 existing tests fail (e.g. test_every_scope_escape_found_in_review_is_reported_by_rule_c, test_the_round_four_rules_are_load_bearing), which is a forced assertion change. Also, the allowlist alone misses builtins.globals() and sys.modules[__name__].__dict__, which the existing gate catches. The rule reads only a node's parent and nearest enclosing def name (as a label), not scope resolution. How should Phase 51 wire it?"

**Options offered, in order:**
1. "Add beside the denylist (Recommended)": New allowlist function + pinned 10-site inventory + 33 must-fail plants (six families, import os prepended) + an attribute rule for builtins/sys.modules, appended at the end of the file. No existing assertion changes; denylist and R50-25's accepted false positive stay.
2. "Replace and re-point tests": Remove the denylist and change the 7+ existing tests' assertions to the allowlist. Shifts cited line numbers (:943, :1400, :1915) and touches Nyquist-baseline tests.
3. "Not ruling now": Planning pauses on 51-01 until you rule.

**Option selected (verbatim):** "Add beside the denylist (Recommended)"

## R51-02 -- Quoting Q11 selections that contain "(Recommended)" (Open Question 2)

**Question as asked:** "D51-12 requires each of the eight Q11 questions to quote the orchestrator's selection verbatim, but those selections contain the literal '(Recommended)' (e.g. R44-98: \"Accept; correct the record (Recommended)\"), and the gate's own sweeps ban that string and PREFERENCE_RE matches it in all pinned question text. How should the quote be handled?"

**Options offered, in order:**
1. "Exempt a delimited quote span (Recommended)": The quote sits in a delimited span checked byte-equal to the 44-RULINGS-REVIEW.md source slice; only that span is exempt from the '(Recommended)' ban and PREFERENCE_RE, and the exemption gets its own in-memory disarm leg.
2. "Quote in the packet only": The question names the packet section holding the verbatim quote; the question text itself carries no '(Recommended)'. A weaker reading of D51-12.
3. "Not ruling now": Planning pauses on the gate text until you rule.

**Option selected (verbatim):** "Exempt a delimited quote span (Recommended)"

## R51-03 -- Question volume (Open Question 3; reading of D51-08)

**Question as asked:** "D51-08 says each open or agent-only item gets its own question. Research counts about 58-71 such items (e.g. CR49-W1..W5, CR49-I1..I3, CR50-I1..I5, IN48-01..05, the DEBT_ALL '51 gate' rows), which is 15-18 AskUserQuestion calls plus the group ratifications. Does a question that names every id of one source family (e.g. 'CR50-I1..I5') count as each item's own question?"

**Options offered, in order:**
1. "One question per family (Recommended)": One question per source family, naming every id it covers; the ruling covers only the ids it names. Roughly 20-25 questions. Any id you want separated can be split out via Other at the gate.
2. "Strictly one per item": Literal D51-08: about 58-71 single questions in 15-18 calls.
3. "Not ruling now": Planning pauses on the item shape until you rule.

**Option selected (verbatim):** "One question per family (Recommended)"

## R51-04 -- The twelve further agent-only picks (Open Question 4; alongside D51-13)

**Question as asked:** "D51-13 limits the Q11 questions to the eight named picks. Research found twelve more agent-only picks: R44-96, 97, 99, 100, 103, 105, 113, 114, 115, 119 (under R44-95) and CR45R2-W2/W3. 47-DEBT-DISPOSITION.md routes ten of them to 'ratify or reopen at the gate'. How should the packet and gate treat these twelve?"

**Options offered, in order:**
1. "Disclose, and name in a group ratify (Recommended)": The packet lists all twelve as a disclosure; the Phase 44/45 DEBT_ALL group-ratify question names them explicitly, so a ruling covers them. They are not asked singly. Keeps D51-13's eight singles.
2. "Disclosure only": Strict D51-13: listed in the packet, not covered by any question; they stay NOT YET RULED.
3. "Ask each singly": Each of the twelve gets its own Ratify/Reopen/Not ruling now question, like the eight.

**Option selected (verbatim):** "Disclose, and name in a group ratify (Recommended)"

## Orchestrator decisions (NOT developer rulings)

- **OD51-01 (research Open Question 5).** The R50-30 scratch-script rows (T-50-114, T-50-115, T-50-122)
  are quoted in the packet with their open state. The lost scratch scripts are not recreated, because a
  new script cannot prove what the old one measured. The gate puts the item to the developer as its own
  question (D51-08).
- **OD51-02 (research Open Question 6).** The judge for the Phase 51 measurement record is a pure
  function, plus a state-tolerant on-disk test written BEFORE F, so the post-F records commit adds no
  test file (D51-04).

## R51-05 -- Further sweeps inside the Q11 quote span (raised by the planner; extends R51-02)

Asked 2026-11-07 in a second, single-question call of the orchestrator's own `AskUserQuestion`, after
the orchestrator re-ran `51-Q11-SWEEP-PROBE.py.txt` and reproduced the planner's finding. The first
option carried "(Recommended)", the orchestrator's recommendation. No free-text notes were given.

**Question as asked:** "R51-02 exempts the delimited, byte-checked Q11 quote span only from the '(Recommended)' ban and PREFERENCE_RE. Running the phase's sweeps over the eight verbatim source slices (51-Q11-SWEEP-PROBE.py.txt, reproduced by the orchestrator) shows three more sweeps fire inside every slice: AGENT_CONCLUSION_PATTERN ('should', 'Recommend'), assessment_problems ('should', 'recommend', and 'critical' in R44-104), and ruling_text_problems. Authorizing-terms, BARE_WORD and DISCOVERY_TOKENS find nothing. How should the quote span be treated?"

**Options offered, in order:**
1. "Extend the span exemption (Recommended)": The span (byte-equal to the 44-RULINGS-REVIEW.md slice) is also skipped by AGENT_CONCLUSION_PATTERN, assessment_problems and ruling_text_problems, each with its own in-memory disarm leg. All other text, and the authorizing/BARE_WORD/DISCOVERY sweeps inside the span, stay fully swept.
2. "Quote in the packet only": The question names the packet section holding the verbatim quote; the question text itself carries no source quote. This also supersedes R51-02's span approach.
3. "Not ruling now": 51-02 Task 3 (the Q11 question text) stops until you rule.

**Option selected (verbatim):** "Extend the span exemption (Recommended)"
