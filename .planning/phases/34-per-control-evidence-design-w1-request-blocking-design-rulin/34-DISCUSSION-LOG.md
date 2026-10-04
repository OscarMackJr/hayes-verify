# Phase 34: Per-Control Evidence Design, W1 Request & Blocking Design Ruling - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-10-04
**Phase:** 34-per-control-evidence-design-w1-request-blocking-design-rulin
**Areas discussed:** Measurement sources, Design record shape, Derivation vs the ruling, W1 request & checkpoint

**Provenance.** Every question below was asked by the orchestrator's own AskUserQuestion in the main
session; no subagent sat between any question and its answer. An option marked "(Recommended)" was the
orchestrator's recommendation, presented as such. Selections are quoted verbatim. No free-text notes
were given on any question.

**Not a DESIGN-03 ruling.** The area-selection question was headed "implementation only — the
DESIGN-03 forks themselves are reserved for the blocking checkpoint", and no question below asked any
DESIGN-03 fork: the seam, criteria source, no-criterion outcome, vocabulary or presence-only controls,
EMS acquisition, or CTRL-033.

---

## Area selection

**Question as asked:** Which areas do you want to discuss for Phase 34 (implementation only — the DESIGN-03 forks themselves are reserved for the blocking checkpoint)? (multi-select)

**Options:** Measurement sources; Design record shape; Derivation vs the ruling; W1 request & checkpoint

**Selected (verbatim):** "Measurement sources, Design record shape, Derivation vs the ruling, W1 request & checkpoint"

---

## Measurement sources

| Option | Description | Selected |
|--------|-------------|----------|
| Package: lengths only (Recommended) | Read the sealed package read-only; commit only per-field max/min lengths, character classes and counts, no values; plus committed sources; write nowhere under evidence/ | ✓ |
| Committed sources only | Never open the sealed package; fields with no committed exemplar get no cap, recorded "shape unknown" | |
| Package, values allowed | Commit example values where non-sensitive; RiskMVP is private, so each committed value is a disclosure | |

**Question:** DESIGN-04 needs real value lengths/shapes. The only real RiskMVP values sit in the untracked, private sealed v4.1 package. What may the measurement read?
**User's choice:** "Package: lengths only (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| No cap, recorded unknown (Recommended) | Field uncapped or structurally bounded only; listed "no real exemplar"; the pinning test asserts the list | ✓ |
| Generous cap, disclosed | e.g. 256, labelled "not measured", with a test pinning the label | |

**Question:** When a design-record field has no real exemplar anywhere, how is its cap handled?
**User's choice:** "No cap, recorded unknown (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Phase 34 schemas + a reusable table (Recommended) | Pin this phase's caps; commit the measurement as a table that Phases 35-37 must cite by test | ✓ |
| Phase 34 schemas only | Later phases measure again | |
| All anticipated v5.0 fields now | Measure fields not yet designed; more speculative | |

**Question:** Which schemas does DESIGN-04's "every cap pinned against measured values" cover in Phase 34?
**User's choice:** "Phase 34 schemas + a reusable table (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| docs/demo3/ JSON + script (Recommended) | Measurement JSON per source and field, produced by a committed re-runnable script; a test pins caps against it | ✓ |
| .planning record only | Markdown record; tests carry the numbers as constants | |

**Question:** Where does the measurement record live and in what form?
**User's choice:** "docs/demo3/ JSON + script (Recommended)"

**Continue check:** "Next area"

---

## Design record shape

| Option | Description | Selected |
|--------|-------------|----------|
| JSON + closed schema + .md (Recommended) | docs/demo3/ JSON, closed sibling schema with const "Hayes proposal" label and negative controls, one renderer for a checked .md view | ✓ |
| JSON + schema only | No rendered view | |

**Question:** What form does the 21-row per-control design record take?
**User's choice:** "JSON + closed schema + .md (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Structured fields + prose (Recommended) | Closed fields with unruled thresholds listed as "unruled", plus a short prose statement | ✓ |
| Prose only | A sentence per control | |
| Predicate id only | Design lives in Phase 36 code | |

**Question:** How is each row's proposed criterion expressed?
**User's choice:** "Structured fields + prose (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Closed code enum + note (Recommended) | Closed reason-code set pinned by equality test, plus a free-text note | ✓ |
| Free text | One reason sentence per row | |

**Question:** How is a row's "unsupported reason" expressed?
**User's choice:** "Closed code enum + note (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Named slots per control (Recommended) | Slot id, class, source, measured or declared minimum count; not the invented minimum of 2 | ✓ |
| Class only | Slot detail deferred to Phase 35/36 | |
| You decide | Planner chooses | |

**Question:** Row granularity for evidence slots: how are the required slots for a control described?
**User's choice:** "Named slots per control (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Tag forks, propose neutrally (Recommended) | Closed list of DESIGN-03 fork ids per row; propose without presuming; packet groups rows by fork | ✓ |
| Alternative proposals per fork | One proposal per possible answer | |
| Mark UNSUPPORTED until ruled | AWAITING_DESIGN_03, rewritten after | |

**Question:** Some rows' proposals only make sense under a particular DESIGN-03 answer. How should rows handle that before the ruling?
**User's choice:** "Tag forks, propose neutrally (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Record frozen; ruling applied separately (Recommended) | Pre-ruling record digest-pinned; the ruling's effect is a separate layer citing both | ✓ |
| Amend rows in place | One current record; history in git | |

**Question:** After the DESIGN-03 ruling, how does the design record change?
**User's choice:** "Record frozen; ruling applied separately (Recommended)"

**Continue check:** "Next area"

---

## Derivation vs the ruling

| Option | Description | Selected |
|--------|-------------|----------|
| Ruling as explicit input (Recommended) | derive(rows, ruling) written before the checkpoint; each fork an admitted value or NOT_RULED, which resolves conservatively | ✓ |
| Function after the ruling | Define terms in words first; write the function after | |

**Question:** DESIGN-02 says the function and definitions exist before the checkpoint, and the counts are pre-registered after. How does the derivation handle the unruled forks?
**User's choice:** "Ruling as explicit input (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, computed by function (Recommended) | Packet figures from the derivation, with a fidelity test; no agent-authored numbers | ✓ |
| No, rows only | Avoids anchoring on numbers | |

**Question:** Should the checkpoint packet show the computed per-fork consequence?
**User's choice:** "Yes, computed by function (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| New src demo3 module (Recommended) | Pure module, import-closure test, SEC-23-01 pre-registered; reused by Phase 37 | ✓ |
| tests-resident helper | Like Phase 32's builders | |

**Question:** Where does the derivation function live?
**User's choice:** "New src demo3 module (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| State + reason per control, two counts (Recommended) | fixture_evaluable and live_reachable, each a boolean plus reason; sums to 21 asserted | ✓ |
| Single closed state enum | One state per control | |

**Question:** What per-control states does the derivation emit?
**User's choice:** "State + reason per control, two counts (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| From the real applicability result (Recommended) | Input is the W1-02 result at pin 62a8955d; measured, not a constant | ✓ |
| From the rows | Rows declare a live path; W1 applied as a separate gate | |
| Both, reported separately | Plus a "live path exists, blocked by W1" disclosure column | |

**Question:** How does the derivation decide live_reachable for each control?
**User's choice:** "From the real applicability result (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| docs/demo3/ JSON + .md, built by code (Recommended) | Built from the frozen record plus the ruling; cites digests and the ruling commit; expectation, not measurement; binding test | ✓ |
| .planning record | Markdown pre-registration | |

**Question:** The pre-registered counts record, committed after the DESIGN-03 ruling and before Phase 36. What form?
**User's choice:** "docs/demo3/ JSON + .md, built by code (Recommended)"

**Continue check:** "Next area"

---

## W1 request & checkpoint

| Option | Description | Selected |
|--------|-------------|----------|
| docs/demo3/ JSON + .md (Recommended) | Closed schema, 21 ids from profile, const NOT_TRANSMITTED, no answer, cites EMSREQ-APPLIC-RULES; sweep test | ✓ |
| Markdown only | One .md with a sweep test | |

**Question:** W1-01: where and in what form is the W1 request filed?
**User's choice:** "docs/demo3/ JSON + .md (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Digests + pin (Recommended) | W1 prediction sha256, acceptance packet and record digests, EMS pin, target tuple; recomputed by test | ✓ |
| Pin + prediction only | Pre-run measurement only | |

**Question:** How is the request "bound to the v4.1 measurement"?
**User's choice:** "Digests + pin (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Git reads at the pin, plus a live-path sweep (Recommended) | Same reader basis as test_demo1a_w1_diagnosis; 21/21 through the real resolution; a sweep of the new layer with a planted negative control | ✓ |
| Reuse the existing tests by citation | Cite the existing test; add only the new sweep | |

**Question:** W1-02 "under real EMS authority": what basis does the named test use?
**User's choice:** "Git reads at the pin, plus a live-path sweep (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| One question per fork, each with 'Not ruling now' (Recommended) | Six questions, asked by the orchestrator only, at most 4 per call, recorded verbatim; NOT_RULED resolves conservatively | ✓ |
| Per-group criteria too | Plus per-group criteria rulings | |
| Per-control criteria | Plus 21 criteria rulings | |

**Question:** DESIGN-03 checkpoint structure: how are the forks put to you?
**User's choice:** "One question per fork, each with 'Not ruling now' (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Phase 32 pattern (Recommended) | Packet committed first; checkpoint .md with the verbatim ruling committed alone; closed JSON ruling record built by code and bound to the commit; "not performed" if not performed | ✓ |
| Checkpoint .md only | Derivation parses the .md | |

**Question:** What does the checkpoint record consist of?
**User's choice:** "Phase 32 pattern (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Close on the ruled part, carry the rest (Recommended) | Counts pre-registered with unruled forks as NOT_RULED; dependent Phase 35/36 work blocked | ✓ |
| Phase cannot close | Every fork must be ruled first | |

**Question:** If a fork is answered "Not ruling now", what happens to the phase?
**User's choice:** "Close on the ruled part, carry the rest (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Unattended to the gate (Recommended) | Plan and execute without stopping; stop at DESIGN-03 | ✓ |
| Stop after planning | Pause to review the plans | |

**Question:** Run mode for executing Phase 34?
**User's choice:** "Unattended to the gate (Recommended)"

**Closing question:** "We've discussed Measurement sources, Design record shape, Derivation vs the ruling, and W1 request & checkpoint. Which gray areas remain unclear?"
**User's choice:** "I'm ready for context"

---

## Claude's Discretion

- File names under docs/demo3/, schema ids, the module name, test names; the final reason-code and
  fork-id sets; the DESIGN-03 question wording and options (without presuming answers); handling of
  absence of the sealed package (skip with a named reason).

## Deferred Ideas

None.
