# Phase 38: Closing Gate -- Run Request & Blocking Ruling - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-10-11
**Phase:** 38-closing-gate-run-request-blocking-ruling
**Areas discussed:** What the request asks for, How the target is named, Endpoint enumeration, What GATE-02 asks

**Relay path.** Every question was asked through the orchestrator's own `AskUserQuestion` in the main
session, one question per call; no subagent sat between any question and its answer. An option marked
"(Recommended)" was the orchestrator's recommendation, presented as such; a selection of it is the
developer's choice. None of these answers is a ruling on any GATE-02 item.

**Area selection (multi-select).** Question as asked: "Which areas do you want to discuss for Phase 38
(Closing Gate)?" Selected (verbatim): "What the request asks for, How the target is named, Endpoint
enumeration, What GATE-02 asks"

---

## What the request asks for

### Q1 — With live-reachable at 0 of 21, what should the prepared request ask for?

| Option | Description | Selected |
|--------|-------------|----------|
| Both, as gate options (Recommended) | The request describes two candidate runs with their pre-registered outcomes: one as things stand (21 refusals expected, proves the new path live but evaluates nothing) and one conditional on EMS answering W1. You pick, or decline both, at GATE-02. Nothing is pre-decided by an agent. | ✓ |
| A run as things stand | The request asks for one run now. The expected outcome is stated plainly: 21 of 21 EMS_NOT_APPLICABLE_RULE_ABSENT, the same as v4.1. Simple, but the request is for a run known to evaluate no control. | |
| Only conditional on W1 | The request asks for a run only after EMS publishes not_applicable_rule. No expected count beyond 0 can be stated until then, so the request is closer to a statement of readiness. | |

**User's choice:** "Both, as gate options (Recommended)"

### Q2 — For the run conditional on a W1 answer, what may the request say about its expected outcome?

| Option | Description | Selected |
|--------|-------------|----------|
| Unknown, with the reason (Recommended) | It states live-reachable 0 as pre-registered, and that the figure after an EMS answer is not known because Hayes may not assume an EMS value. The fixture-evaluable 16 is shown separately, labelled as resting on the test-only seam and never as a live prediction. | ✓ |
| An upper bound of 16 | It states that at most the 16 fixture-evaluable controls could be reached if EMS marked every one applicable. More informative, but it reads a seam figure as a live ceiling and presumes an EMS answer shape. | |
| You decide | Leave the wording to the planner, within the rule that no EMS value is assumed. | |

**User's choice:** "Unknown, with the reason (Recommended)"

### Q3 — Two records carry a pre-registered live-reachable count (Phase 34's and the post-criteria one; both read 0). Which does 'the pre-registered live-reachable count' name?

| Option | Description | Selected |
|--------|-------------|----------|
| Both, with digests (Recommended) | The request cites each record by path and sha256 and states both figures, plus the Phase 37 observed figure beside them. Matches D36-06 and D37, where the comparison was made against both. A fidelity test reads all three from the source records. | ✓ |
| Post-criteria only | Cite EXPECTED_COUNTS_POST_CRITERIA.json alone, as the expectation the evaluators were actually built under. Shorter, but drops the Phase 34 record the roadmap wording originally pointed at. | |
| Phase 34 only | Cite EXPECTED_COUNTS.json alone, as the roadmap text was written before the second record existed. | |

**User's choice:** "Both, with digests (Recommended)"

### Q4 — The observed live-reachable figure comes from a rule known to be loose (G3 / CR37-W7: a malformed-applicability stop would count as reached). How should Phase 38 treat it?

| Option | Description | Selected |
|--------|-------------|----------|
| Tighten first, bytes unchanged (Recommended) | An opening plan fixes the rule RED-first and additively. The committed comparison record must rebuild to identical bytes (the figure stays 0); if it does not, that is a developer stop. The request then quotes a figure from a sound rule. | ✓ |
| Carry and disclose | No code change. The packet states the looseness beside the figure as a named disclosure, with its direction (over-counting, masked at 0). Keeps Phase 38 documents-only, but the request quotes a figure from a rule known to be loose. | |
| Put it to the gate | The packet describes G3 and GATE-02 asks whether to fix it before any future run. Nothing is changed in Phase 38. | |

**User's choice:** "Tighten first, bytes unchanged (Recommended)"

**Continue check:** "Next area"

---

## How the target is named

### Q1 — GATE-01 requires the request and the draft amendment to name the target. Where does that name come from?

| Option | Description | Selected |
|--------|-------------|----------|
| The v4.1 tuple, as a proposal (Recommended) | The request names RiskMVP at 42aa362c, copied from the CLAUDE.md v4.1 amendment and the consumption record, labelled a proposal you confirm or replace at GATE-02. Satisfies GATE-01 from committed records only; no agent looks anything up. | ✓ |
| Placeholders, named at the gate | As in Phase 27: the drafts carry <TARGET>, <SHA>, <OWNER> slots and you supply them by free text at GATE-02. Nothing is presumed, but the documents name no target until the ruling, which sits awkwardly with GATE-01's wording. | |
| You name it now | You give the target and SHA in this discussion and the request is built on them. I record your text verbatim and verify nothing. | |

**User's choice:** "The v4.1 tuple, as a proposal (Recommended)"

### Q2 — The v4.1 SHA (42aa362c) was pinned on 2026-09-27 and RiskMVP may have moved since. How should the request treat the commit?

| Option | Description | Selected |
|--------|-------------|----------|
| Same SHA, staleness stated (Recommended) | The proposal keeps 42aa362c, the only SHA with a committed record behind it, and states that no agent has checked whether it is still the commit you would want. You confirm or give another 40-hex SHA at the gate; a new SHA is recorded verbatim and unverified. | ✓ |
| Repository only, SHA at the gate | The request names the repository and leaves the SHA for you to supply at GATE-02. Avoids proposing a possibly stale commit, but the drafted amendment is incomplete until you rule. | |
| You decide | Leave it to the planner, provided no agent contacts or inspects the repository. | |

**User's choice:** "Same SHA, staleness stated (Recommended)"

### Q3 — The v4.1 amendment recorded owner approval as 'Developer is the sole owner and committer; approval is this ruling. Dated.' That approval was for one consumed run. How does the new request handle owner approval?

| Option | Description | Selected |
|--------|-------------|----------|
| Fresh statement at the gate (Recommended) | The request says the v4.1 approval is consumed and cannot be reused, and GATE-02 asks for a new owner-approval statement in your own words, recorded verbatim. The draft amendment carries a slot bound mechanically to that text if you adopt it. | ✓ |
| Reuse the v4.1 wording as a proposal | The draft carries the same sentence, labelled a proposal, for you to confirm or edit at the gate. Less typing, but it puts words of approval in a draft before you have given them. | |
| You decide | Leave it to the planner within CLAUDE.md § Human checkpoints. | |

**User's choice:** "Fresh statement at the gate (Recommended)"

### Q4 — Which control profile and evidence classes does the request propose for a future run? v4.1 ran 'Full profile: 21 controls' under 'All six classes'.

| Option | Description | Selected |
|--------|-------------|----------|
| Full 21, all six classes (Recommended) | The same scope as v4.1 and as start ruling Q2. The four supplied-artifact classes (030, 052, 062, 075) are listed as needing an artifact you supply, with their synthetic-placeholder limitation. Per-control consequences are shown, without a recommendation label at the gate. | ✓ |
| Only API-reachable classes | Propose repository and platform classes only (17 controls), since the other four have no real exemplar. Narrower and more honest about what a GitHub-only run can read, but departs from the approved profile's scope. | |
| Both, measured, at the gate | As in D27-05: the packet lays out both scopes with the controls each excludes, and GATE-02 asks which. Adds an item to the checkpoint. | |

**User's choice:** "Full 21, all six classes (Recommended)"

**Continue check:** "Next area"

---

## Endpoint enumeration

### Q1 — What does 'every endpoint a live run could reach' cover?

| Option | Description | Selected |
|--------|-------------|----------|
| Two labelled lists (Recommended) | List A: the four GET paths the built, certified transport already allows. List B: every further source the 21 design rows name, marked NOT BUILT and needing allowlist growth that this milestone does not do. A reader sees both what exists and what a full run would need. | ✓ |
| Design-needed only | One list of everything the 21 rows would read. Complete for the request's purpose, but does not show that most of it has no transport behind it today. | |
| Built transport only | Only the four allowed paths. Strictly what code could reach today, but it leaves out most of what the design rows read, so the request under-states a real run's reach. | |

**User's choice:** "Two labelled lists (Recommended)"

### Q2 — The design rows name sources as codes (GITHUB_REST_BRANCH_PROTECTION, GITHUB_GRAPHQL_PULL_REQUESTS and so on), not URL paths. How precise should the not-built list be?

| Option | Description | Selected |
|--------|-------------|----------|
| Source codes, paths not asserted (Recommended) | List B is derived by code from the design record's slot sources, one entry per source with the controls that read it. It states that concrete paths and methods are not yet designed. Nothing is invented, and a fidelity test ties it to the record. | ✓ |
| Concrete paths and methods | The researcher maps each source to its published GitHub path and HTTP method, and the request lists those. More useful for authorizing a run, but they are agent-written from documentation, not from any Hayes code, and need a 'proposed, unverified' label. | |
| Codes, plus paths as an annex | The code-derived list is the request's content; a separate, clearly labelled annex gives proposed paths from published documentation. Both exist, and only the first is fidelity-tested. | |

**User's choice:** "Source codes, paths not asserted (Recommended)"

### Q3 — One source, GITHUB_GRAPHQL_PULL_REQUESTS (the issue-linkage control), would need POST to the GraphQL endpoint. The certified transport allows GET only, and every Scope amendment so far says 'read-only'. How does the request treat it?

| Option | Description | Selected |
|--------|-------------|----------|
| Flag it as a named exception (Recommended) | The request lists it in the not-built list with a named note: it needs a method the transport refuses today, and a future amendment would have to say so explicitly. It is not folded into 'read-only API access'. Whether to allow it is not decided here. | ✓ |
| Exclude that control from any run | The request proposes the run leave that control UNSUPPORTED rather than ever ask for POST. Keeps the GET-only invariant, but it is an agent narrowing the approved profile's reach. | |
| Put it to the gate | GATE-02 gets its own item asking whether a future request may include the GraphQL read. Adds a checkpoint item. | |

**User's choice:** "Flag it as a named exception (Recommended)"

### Q4 — Where does the endpoint and evidence-class enumeration live?

| Option | Description | Selected |
|--------|-------------|----------|
| Inside the request record, built by code (Recommended) | The run request is one JSON record under docs/demo3/ with a closed schema and a rendered .md. Its endpoint and class sections are built by code from the design record and the transport's allowlist, and a rebuild test requires the committed bytes to equal the builder's output. This closes audit item F11 (no single artifact lists them). | ✓ |
| A separate reach record | A standalone docs/demo3/ record lists endpoints and classes; the request cites it by digest. Reusable by a later milestone, at the cost of one more record, schema and test set. | |
| You decide | Leave the file layout to the planner, provided the list is code-built and fidelity-tested. | |

**User's choice:** "Inside the request record, built by code (Recommended)"

**Continue check:** "Next area"

---

## What GATE-02 asks

### Q1 (multi-select) — Which of these items should the checkpoint carry beyond the core decision (request a new authorization for run A, run B, or neither)? The core decision and a fresh owner-approval statement are already in from your earlier answers.

| Option | Description | Selected |
|--------|-------------|----------|
| Scope draft wording | As in Phase 27: adopt the draft amendment as drafted, adopt with edits, or not adopt now. CLAUDE.md is not edited in v5.0 whatever you choose. | ✓ |
| Target and SHA confirmation | Confirm the proposed RiskMVP tuple or give another, recorded verbatim and unverified. Needed because the request carries it only as a proposal. | ✓ |
| W1 transmission | Whether, and to whom, the untransmitted W1 request to EMS is sent. Sending is your act; nothing is sent by an agent. Marked as not a precondition of the run decision. | ✓ |
| Carried open items | Each as its own item, marked not a run precondition: the 3600 s re-sharding threshold (open since Phase 34) and the orchestrator decisions listed in 37-EXECUTION-RULINGS.md. | ✓ |

**User's choice:** "Scope draft wording, Target and SHA confirmation, W1 transmission, Carried open items"

### Q2 — The carried open items are the 3600 s re-sharding threshold and four orchestrator decisions from Phase 37 (the reused OUTPUT_UNDER_PROTECTED_TREE code, the CRLF allowance in a stdout test, the eight review Warnings left out of the gap plan, and a test file repaired at phase close). How are they asked?

| Option | Description | Selected |
|--------|-------------|----------|
| One item each (Recommended) | Five separate items, each offering let stand, overrule (free text, recorded verbatim) or Not ruling now. A ruling covers only what its question named, so nothing is swept in under another item. About ten items in total, asked over three calls. | ✓ |
| Re-sharding alone, decisions grouped | Re-sharding is its own item; the four orchestrator decisions are one item with 'all stand' or free text naming any you overrule. Fewer questions, but a single answer covers four different things. | |
| Re-sharding only | Only the re-sharding threshold goes to the gate. The four orchestrator decisions stay disclosed in the packet and open, unasked. | |

**User's choice:** "One item each (Recommended)"

### Q3 — May Phase 38 and milestone v5.0 close if you leave some items 'Not ruling now', or decline both runs?

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, closes with an honest record (Recommended) | As D27-02 and D27-03: once the gate is reached and each answer is recorded verbatim, the phase closes. Unruled items stay NOT YET RULED and carry forward; declining both runs is recorded and no gap plan is spawned. No run or amendment follows from any answer; a later milestone's opening would apply an adopted amendment. | ✓ |
| Core decision must be ruled | The phase closes only when the run-request decision itself has an answer (run A, run B or neither). The other items may stay unruled. | |
| Every item must be ruled | The phase stays open until all items have an answer. Strictest, but it turns 'Not ruling now' into a blocker. | |

**User's choice:** "Yes, closes with an honest record (Recommended)"

### Q4 — Beyond the four pinned Phase 37 limitations, which known weaknesses does the packet show you before you rule? Each would be quoted from its source record, with no agent assessment.

| Option | Description | Selected |
|--------|-------------|----------|
| Those that bear on a live run (Recommended) | The audit's items a real run would meet: G2 (a document is assembled over a refused acquisition), G5 (the git reader honours replace refs), G7 (slot-id case mismatch), the Windows-only entry and launcher, and the 11 known suite failures. Each cited to the audit or review that found it. | ✓ |
| The full audit debt list | Everything in the v5.0 audit's tech-debt list, about forty items across five phases. Complete, but long, and most of it does not bear on the run decision. | |
| The four limitations only | Only what Phase 37 pinned. Shortest, and exactly what SC2 requires, but you would rule without the run-relevant audit findings in front of you. | |

**User's choice:** "Those that bear on a live run (Recommended)"

### Closing question — We've discussed what the request asks for, how the target is named, endpoint enumeration and what GATE-02 asks. Which gray areas remain unclear?

Options offered, in order: `I'm ready for context`; `More on GATE-02`; `Explore more gray areas`

**User's choice:** "I'm ready for context"

**Free-text notes, all questions:** none

---

## Claude's Discretion

- File, module, schema, record and test names; item ids and order; constant spellings.
- One draft amendment with a run slot, or one per candidate run.
- How the "draft is not applied to CLAUDE.md" check is made.
- Shard placement of new test time.

No question was answered "You decide".

## Not asked (orchestrator notes recorded in CONTEXT.md)

- That no live entry exists for the `demo3_*` layer, so either candidate run needs later build work.
- The draft amendment's remaining clauses (milestone, expiry, who starts a run).
- How the builder reads the transport allowlist without a network-capable import.
- Citing committed phase records in place of the untracked audit file.
- Run mode (D38-17), carried from D34-21, D36-17 and D37-17.

## Deferred Ideas

- Concrete endpoint paths and methods, and transport allowlist growth.
- Whether a future run may use the GraphQL read (POST).
- A live entry for the `demo3_*` layer.
- Fixing G2, G5 and G7; the unenforced guarantees not shown in the packet (G4, G6, I2, I4, F10, F12).
- Applying an adopted amendment to CLAUDE.md at a later milestone's opening.
