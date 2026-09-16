---
phase: 20-read-only-reconciliation-of-origin-main
plan: 11
subsystem: security
tags: [recon-01, t-20-19, cr-02, gap-closure, ruling-claim-sweep, narrative-disclaimer, claude-md-human-checkpoints, demo1a]

requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "plan 20-02's RULING_CLAIM_PATTERNS, RULING_CLAIM_FIELDS, ruling_claim_hits and the writer's RULING_CLAIM_IN_RECORD refusal, and its STRIDE register row T-20-19; plan 20-03's phase-governance bare-interpreter sweep; plans 20-06..20-10's 289 authored judgements, which the widened sweep now reads alongside the three narrative statements"
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "the close audits that found the gap -- 20-SECURITY.md's T-20-19 (high, open) and 20-REVIEW.md's CR-02 -- and D20-19, the developer's authorization to close it by widening or by narrowing"
provides:
  - a ruling-claim sweep covering all five places this record carries agent-authored prose, observed firing on every one of the six patterns at each of the three previously-unswept narrative statements before being trusted
  - narrative_disclaimer_problems, a shipped requirement that each of the three authored statements discloses its own agent authorship, with a non-vacuity leg per block
  - the sweep surface pinned by `==` rather than containment, so a dropped location fails instead of narrowing the sweep silently
  - a T-20-19 register row that names checks which exist, with a dated correction recording what it used to say and which direction D20-19 was closed in
  - the measured finding that the non-vacuity corpus exercised four of six patterns, and a check that ties the corpus to the pattern tuple from here on
affects: [phase-21, phase-22]

actuals:
  tokens: 3935
  tasks: 3
  commits: 3
  plan_head_before: ab1ea5e982d4bb64299b1b8498f63067fcc77526

tech-stack:
  added: []
  patterns:
    - "Widen the control to match the claim, rather than narrowing the claim to match the control -- where the unswept surface is the text a human actually reads, narrowing would make the row honest and leave the most-read prose unguarded"
    - "Pin a control's surface by `==` against an independently spelled copy in the test, so a location dropped from the shipped tuple fails rather than silently shrinking the sweep"
    - "Tie a non-vacuity corpus to the tuple it exercises by length, so a pattern cannot be added to a control without evidence that it fires"
    - "Pair a refusal with a disclosure requirement: one refuses a statement for claiming a review that did not happen, the other refuses it for going quiet about the fact that none did -- a statement can fail the second while passing the first simply by deleting a sentence"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo1a_reconciliation.py
    - tests/test_demo1a_reconciliation.py
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-02-PLAN.md

key-decisions:
  - "Widened, not narrowed. D20-19 authorised either. The three narrative statements are rendered verbatim into sections 3, 4 and 5 of the markdown a Phase 21 contracts review reads, so narrowing T-20-19's Component to 'a rationale' would have produced an honest row over an unswept surface -- and that surface is the most-read prose in the record. T-20-60, T-20-70 and T-20-78 already scope themselves honestly to 'a rationale' and were left exactly as they are."
  - "The widening is additive by construction and by test. The per-row loop over RULING_CLAIM_FIELDS is untouched; the narrative locations are swept after it in a separate loop. `::test_the_ruling_claim_sweep_still_reaches_every_judgement_field` exists so the widening cannot be delivered by moving the sweep off the rows -- which would have closed the audit finding while opening a larger one."
  - "The disclaimer requirement was made a property of the shipped builder rather than of the author. All three statements already carried 'no developer review'; only one had it enforced, by a test in another file scoped to the read-only proof. A phrase held in place by whoever last edited the narrative is not a control, and the record's own judgement_review_state pin has no force over prose that stops mentioning it."
  - "The sweep surface is asserted by `==` against a tuple spelled out independently in the test file, not imported from the module under test. An assertion of the module's tuple against the module's tuple is a tautology; the second copy is what makes a dropped location a red test."
  - "RULING_CLAIM_PHRASES was extended from four phrases to six, one per pattern. The plan asserted the corpus already held six; it held four, so `\\bratified\\b` and `\\breviewed and (approved|accepted)\\b` had never been observed firing anywhere while the register row was read as covering all six patterns. This is the same defect class the phase's audit was about, found inside its own repair."
  - "An E501 on a comment line was fixed by rewording, not by adding a carve-out. The line-length regression gate pins the exact single-token carve-out set, so extending it to accommodate a long test-path reference in a comment would have traded a lint fix for a red gate."

patterns-established:
  - "A gap-closure plan that repairs a 'claim wider than its control' finding must check its own repair for the same defect -- here the corpus audit found the plan's own 'six patterns' to be a four-pattern corpus"
  - "A control whose clean result is green on contact with today's content must be observed firing at every location and on every pattern before the clean result is recorded as evidence"

requirements-completed: [RECON-01]

coverage:
  - id: D1
    description: "A claim that a developer ruled, approved or reviewed anything is refused wherever it is written in the record -- in a judgement rationale, in an authority dependency reason, or in any of the three authored narrative statements -- and the widened sweep was observed firing on every one of the six patterns at every one of the three new locations before it was trusted"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_ruling_claim_sweep_fires_on_a_claim_in_a_narrative_statement"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_no_judgement_text_claims_a_developer_ruling"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_writer_refuses_a_record_carrying_a_ruling_claim_in_a_narrative_statement"
        status: pass
      - kind: integration
        ref: "RED observed uncaught before implementation: 18 of the 24 failures are this test's 6 patterns x 3 locations, each on `assert []`"
        status: pass
    human_judgment: false
  - id: D2
    description: "All three authored narrative statements are required by shipped code to carry the agent-authorship disclaimer, not by author discipline alone, and the requirement was observed firing on a statement with the phrase removed -- once per block"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_narrative_statement_carries_the_agent_authorship_disclaimer"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_disclaimer_requirement_fires_on_a_statement_that_drops_the_phrase"
        status: pass
      - kind: integration
        ref: "narrative_disclaimer_problems called from _check_record, raising NARRATIVE_DISCLAIMER_PROBLEM after the ruling-claim sweep and before the capability check"
        status: pass
    human_judgment: false
  - id: D3
    description: "The widening is additive: the two-field per-row sweep is unchanged, and the sweep surface is pinned by `==` so a dropped location fails rather than narrowing the sweep silently"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_ruling_claim_sweep_still_reaches_every_judgement_field"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_sweep_locations_are_the_five_declared_places_text_is_authored"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_ruling_claim_pattern_has_a_phrase_in_the_non_vacuity_corpus"
        status: pass
    human_judgment: false
  - id: D4
    description: "The module docstring says exactly what the sweep reaches -- five named places -- and the T-20-19 row in 20-02-PLAN.md names the widened check rather than the two-field one, with every cited test resolving to a real def"
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "The plan's own T-20-107 command over the rewritten row: CITED 10, UNRESOLVED [] (pre-edit CITED 4, UNRESOLVED [])"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase_governance.py#test_no_phase_twenty_document_or_test_invokes_a_bare_python"
        status: pass
    human_judgment: false
  - id: D5
    description: "The record's content is byte-unchanged: no file under docs/demo1a was touched, and the committed record still equals a fresh build"
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "git diff --stat -- docs/demo1a empty; 0 paths under docs/demo1a in ab1ea5e982..HEAD"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_committed_record_equals_a_fresh_build"
        status: pass
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation --summary-only -- EXIT=0, counts equal to the pre-registered ground truth"
        status: pass
    human_judgment: false
  - id: D6
    description: "Whether widening was the right direction for T-20-19, and whether requiring a fixed disclaimer phrase in shipped code is the right form of that control"
    verification: []
    human_judgment: true
    rationale: "D20-19 authorised closing the gap in either direction and this plan chose widening, on the reasoning recorded above: the unswept surface is the prose a Phase 21 reviewer reads. That reasoning is the planner's and this executor's, not the developer's. A reviewer may reasonably hold that a fixed phrase requirement is brittle -- it pins `no developer review` as a literal, so a statement rewritten to say the same thing in different words would be refused by the builder -- and that the honest form of a disclosure requirement is a human reading rather than a substring test. The narrower risk is the converse: the phrase can be satisfied by a statement that carries it and then contradicts it elsewhere, which only the paired ruling-claim sweep catches, and only for the six patterns it knows. Neither question is settled by any test this plan ships, and neither was ruled on. judgement_review_state remains AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER."

duration: ~35m
completed: 2026-09-16
status: complete
---

# Phase 20 Plan 11: Widening the Ruling-Claim Sweep to Every Authored Text

**T-20-19 and CR-02 closed by making the check as wide as the claim -- `ruling_claim_hits` now reaches all five places this record carries agent-authored prose, and each of the three narrative statements is required by shipped code to disclose its own agent authorship, both observed failing at every location and on every pattern before either was written.**

## Performance

- **Duration:** ~35m. **An estimate, not an instrumented measurement** -- no start timestamp was captured. The measured components are the six test runs: 119.61 + 111.83 + 81.12 + 1.79 + 1.45 + 0.17 = **315.97s (5m 16s)**.
- **Tasks:** 3 of 3
- **Files created:** 0 - **modified:** 3
- **Longest single step:** the RED run, 119.61s, 108 cases
- **New tests:** 7 test functions (6 named in the plan plus one disclosed in deviation 1); `tests/test_demo1a_reconciliation.py` went from 67 top-level `test_` defs to 74, and from 104 to 133 collected cases in its verify set

## Accomplishments

- **The sweep now reaches all five places, and every one of the three new ones was observed firing before being trusted.** The gap was precise: `ruling_claim_hits` iterated `record["rows"]` over `RULING_CLAIM_FIELDS`, so `read_only_proof.statement`, `capability_figures.statement` and `demo0_scope_limitation.statement` -- top-level record keys -- were swept by nothing at all. Measured before any edit with the bound interpreter: injecting `The developer reviewed and approved this record.` into `read_only_proof.statement` returned `[]`, while the identical text in a row rationale returned 2 hits. The RED run reproduced that 18 times, once per pattern per location.
- **The widening is additive, and a test exists to keep it that way.** The per-row loop is untouched; the three narrative locations are swept in a second loop. `::test_the_ruling_claim_sweep_still_reaches_every_judgement_field` asserts the per-row behaviour independently, so the widening cannot be delivered by moving the sweep off the rows -- a repair that would have closed the audit finding while opening a larger one.
- **The writer's refusal widened with it, because `_check_record` reuses the sweep.** Injecting a claim into `capability_figures.statement` and calling `write_record` produced `DID NOT RAISE` at RED and `RULING_CLAIM_IN_RECORD` at GREEN, with neither the output nor its `.tmp` sibling left behind.
- **The agent-authorship disclaimer is now a requirement of the builder rather than a habit of the author.** All three statements already carried the sentence `This statement is agent-authored: it records no developer review, and none has taken place.` Only one was enforced, by `tests/test_demo1a_readonly_proof.py::test_the_read_only_proof_limits_statement_names_each_unprovable_case`, which is scoped to the read-only proof. `narrative_disclaimer_problems` now checks all three and `_check_record` refuses on the first problem. Because it lands green on today's content, it was observed failing once per block first.
- **The plan's own 'six patterns' claim was audited and found to be a four-pattern corpus.** `RULING_CLAIM_PHRASES` held four phrases, exercising four of the six patterns; `\bratified\b` and `\breviewed and (approved|accepted)\b` had never been observed firing anywhere. This is the same defect class the phase's audit was about -- a claim wider than the evidence behind it -- found inside its own repair. Deviation 1 records the fix and the check that prevents it recurring.
- **The T-20-19 row now names checks that exist, and that was proven rather than asserted.** The plan's own T-20-107 command, run against the pre-edit row on 2026-09-16 (`CITED 4`, `UNRESOLVED []`), prints `CITED 10`, `UNRESOLVED []` after the rewrite. The Component cell is unchanged, because widening is the compliant direction.
- **Nothing about the record's content moved.** No file under `docs/demo1a/` was touched, `git diff --stat -- docs/demo1a` is empty, 0 paths under `docs/demo1a` appear in the plan's commit range, and `test_the_committed_record_equals_a_fresh_build` is green without a rebuild.

## Task Commits

1. **Task 1 RED: the sweep and the disclaimer, observed failing at all three narrative locations** - `ba385223a8` (test)
2. **Task 2 GREEN: sweep all five authored texts, require the narrative disclaimer** - `432802d6de` (feat)
3. **Task 3: the T-20-19 register row brought level with the check that now enforces it** - `80ca13c2b1` (docs)

`commits: 3` is **measured, not narrated**: `git rev-list --count ab1ea5e982..HEAD` against the dispatch-recorded base, which was the session's starting HEAD. The commit carrying this SUMMARY is the fourth.

`git diff --name-only ab1ea5e982..HEAD` lists **exactly the plan's three declared files** and nothing else.

## Files Modified

- `src/hayes_verify/demo1a_reconciliation.py` (91,823 bytes, CR 0, 2,083 LF) - `NARRATIVE_STATEMENT_LOCATIONS`, `NARRATIVE_DISCLAIMER_PHRASE`, `NARRATIVE_DISCLAIMER_MISSING`, `_ruling_claim_patterns_in`, `narrative_disclaimer_problems`, the widened `ruling_claim_hits`, the new `_check_record` refusal, and the corrected module docstring
- `tests/test_demo1a_reconciliation.py` (91,259 bytes, CR 0, 1,974 LF) - `NARRATIVE_SWEEP_LOCATIONS`, an extended `RULING_CLAIM_PHRASES`, and the seven named tests
- `.planning/phases/.../20-02-PLAN.md` (44,237 bytes, CR 0, 495 LF) - the T-20-19 row and a dated correction paragraph under the register

## Decisions Made

- **Widen rather than narrow, on where the text is read.** Both directions close the finding. Narrowing T-20-19's Component to "a rationale" would have produced a row that is honest about a check which never touches the three statements a Phase 21 contracts review reads in rendered sections 3, 4 and 5. The register already scopes T-20-60, T-20-70 and T-20-78 to "a rationale" honestly; those were left alone, and only T-20-19's unqualified "text" was brought level, by moving the check.
- **The location tuple is spelled out twice, deliberately.** `NARRATIVE_STATEMENT_LOCATIONS` ships in the module; `NARRATIVE_SWEEP_LOCATIONS` is spelled independently in the test file and the two are asserted `==`. Importing the module's tuple and asserting it against itself would pass whatever the tuple said. The test also parametrizes from its own copy, so the non-vacuity legs cannot shrink when the shipped tuple does.
- **`_ruling_claim_patterns_in` was extracted rather than the pattern loop duplicated.** The row sweep and the narrative sweep need the same per-value pattern scan with the same non-string guard. Writing it twice would let the two surfaces drift apart under a later edit -- which is the precise shape of the defect being repaired here.
- **The disclaimer check takes the record, not the text.** `capability_statement_problems` and `disclosure_statement_problems` each take a single `text`, because each guards one block. `narrative_disclaimer_problems` guards three and must be able to name which one failed, so it takes the record and returns `NARRATIVE_DISCLAIMER_MISSING: <block>`. The return shape -- a sorted list of problem strings, empty when clean -- follows `disclosure_statement_problems` exactly, as the plan directed.
- **The new refusal sits after the ruling-claim sweep and before the capability check**, as the plan specified. A record carrying both a ruling claim and a missing disclaimer reports the ruling claim, which is the more serious of the two.
- **An E501 on a comment line was fixed by rewording, not by a carve-out.** The offending line was a single long token -- a `tests/...::test_...` reference at 112 characters. The line-length regression gate pins the exact single-token carve-out set, so adding this one would have turned that gate red while leaving `ruff` green. The reference was split across two comment lines instead.

## Deviations from Plan

### 1. [Rule 2 - Missing critical functionality] The plan's "six phrases already in `RULING_CLAIM_PHRASES`" was a four-phrase corpus

- **Found during:** Task 1, before any test was written, by the pre-registration measurement rather than by a failure.
- **Issue:** Task 1's action reads "parametrized over the six `m.RULING_CLAIM_PATTERNS` phrases already in `RULING_CLAIM_PHRASES`", and Task 3 directs the T-20-19 row to cite `::test_the_ruling_claim_sweep_fires_on_an_injected_claim` as "six patterns x two judgement fields". The committed tuple held **four** phrases -- `approved by the developer`, `the developer reviewed this`, `signed-off`, `ruled acceptable` -- matching patterns 1, 2, 4 and 3 respectively. `\bratified\b` and `\breviewed and (approved|accepted)\b` were exercised by nothing, in this file or any other, while the register row was read as covering all six.
- **Why this is Rule 2 and not a cosmetic fix:** writing the new legs over a four-phrase corpus and then citing them as "six patterns" in the register row would have reproduced, inside the repair for a claim-wider-than-control finding, exactly that finding. The plan's cited figure would have been false the moment it was written.
- **Fix:** `RULING_CLAIM_PHRASES` extended to six, one per pattern, in the tuple's own order, with `ratified` and `reviewed and approved` added and the existing four reordered to match. A bijection was measured first: each of the six phrases matches exactly the pattern it sits beside. `::test_every_ruling_claim_pattern_has_a_phrase_in_the_non_vacuity_corpus` was added to tie the two tuples together by length and by mutual coverage, so a pattern cannot be added to the module without evidence that it fires.
- **Knock-on effect, disclosed:** the pre-existing `::test_the_ruling_claim_sweep_fires_on_an_injected_claim` gained 4 legs (2 new phrases x 2 fields), from 8 to 12. All 12 pass. No existing leg was removed, weakened or reworded.
- **Files modified:** `tests/test_demo1a_reconciliation.py` -- inside Task 1's declared file set.
- **Committed in:** `ba385223a8`, with the RED.

### 2. [Disclosure] One test beyond the plan's six, and one citation beyond the plan's enumerated row contents

The plan's artifact table names six new test functions. Seven were written: the six, plus `::test_every_ruling_claim_pattern_has_a_phrase_in_the_non_vacuity_corpus` from deviation 1. Task 3's action enumerates the citations for the rewritten T-20-19 row; the seventh test was added to that list as well, because it is what makes the row's "six patterns" claim true. The row therefore cites **10** test names where the plan's enumeration implies 9. The plan's acceptance criterion is `UNRESOLVED []`, not a fixed `CITED` count, and it is met: `CITED 10, UNRESOLVED []`.

### 3. [Disclosure] Two of the seven new tests were green at RED, by design

`tdd.md` requires an unexpected green in the RED phase to be investigated rather than waved through. Both are explained and neither is unexpected:

- `::test_the_ruling_claim_sweep_still_reaches_every_judgement_field` is the **regression leg**. It asserts the behaviour that already existed and must survive the widening. There is no state in which it should have failed; a RED here would have meant the two-field sweep was already broken.
- `::test_every_ruling_claim_pattern_has_a_phrase_in_the_non_vacuity_corpus` was green because deviation 1's corpus fix landed in the same commit. Its honest RED is the measurement recorded in deviation 1 -- `len(RULING_CLAIM_PHRASES) == 4` against `len(RULING_CLAIM_PATTERNS) == 6` -- taken before the tuple was extended. Splitting the corpus fix into its own RED commit was considered and rejected: the fix and the check are one change, and committing a four-phrase corpus with a test asserting it holds six would have put a knowingly-red test in history.

The five tests covering behaviour this plan creates all failed, on their own assertions, and are quoted verbatim below.

### 4. [Disclosure] `NARRATIVE_DISCLAIMER_*` sits beside `NARRATIVE_STATEMENT_LOCATIONS`, not beside the per-block statement constants

The plan says to add the two constants "beside the other statement constants". Those live in two places -- `CAPABILITY_STATEMENT_*` at `:198-200` and `DEMO0_SCOPE_STATEMENT_*` at `:316-317` -- and each guards one block, while the disclaimer requirement guards all three. They were placed immediately after `NARRATIVE_STATEMENT_LOCATIONS`, which is the tuple they iterate, so the whole widened control reads as one block. A placement choice, disclosed rather than assumed.

### 5. [Disclosure] `_ruling_claim_patterns_in`, a private helper not in the plan's artifact table

The plan's artifact table names five shipped symbols; six were added. `_ruling_claim_patterns_in` extracts the per-value pattern scan shared by the row loop and the narrative loop, for the reason given under Decisions. It is private, exercised through `ruling_claim_hits` by all of that function's legs, and adds no behaviour of its own.

### 6. [Deliberate non-execution] Task 2's permitted test-file edit was not needed

Task 2 permits one narrow test-file edit -- "adding `NARRATIVE_DISCLAIMER_PHRASE`-derived helper text if a Task 1 test referenced a name that moved" -- and directs that if none did, the file not be touched and the SUMMARY say so. **No Task 1 test referenced a name that moved.** `tests/test_demo1a_reconciliation.py` was not touched in Task 2; `git show --name-status --format= 432802d6de` lists only `src/hayes_verify/demo1a_reconciliation.py`.

### 7. [Disclosure - tooling, not a RED defect] `gsd_run check tdd-red-evidence` was not run

The gate parses its `output` field as `node --test` TAP, which this suite never emits, so a valid RED from this runner classifies as `INVALID_RED`. Plans 20-01 through 20-10 each recorded hitting this, and the dispatch for this plan directed the same treatment. **Its verdict for plan 20-11 is therefore not recorded, because the gate was not run -- not because it passed.** No TAP was synthesized: hand-writing a `not ok` line would fabricate exactly the artifact the gate exists to verify. The real RED evidence is quoted verbatim below.

### 8. [Deliberate non-execution] `20-RED-OBSERVATIONS.md` was not touched, and no tracking write was made

Override 8 directs RED observations into this SUMMARY rather than into `20-RED-OBSERVATIONS.md`, following plans 20-06..20-10. Override 7 and hard constraint 7 forbid any `state.*`, `roadmap.*`, `requirements.*` or `phase.complete` helper, any STATE.md or ROADMAP.md edit and any REQUIREMENTS.md tick. `git diff --name-only ab1ea5e982..HEAD -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md` returns **0** paths, and no helper was invoked. `requirements-completed: [RECON-01]` above is this plan's own frontmatter copied verbatim as the template requires; it does **not** mean that checkbox should be ticked. Phase tracking is the orchestrator's, by hand, at phase close.

`20-SECURITY.md` and `20-REVIEW.md` were left byte-unchanged, as the plan directs: the first is the audit's own record and regenerates from the plans' registers, the second has finding IDs cited by two other documents. `git diff --quiet` over both prints `EXIT=0`.

`.planning/WINDOWS.md` was deliberately left alone: this plan produced no stub, no skipped test and no unrun `<verify>`.

---

**Total deviations:** 0 bugs, 1 missing-functionality fix (Rule 2), 5 disclosures, 2 deliberate non-executions under binding constraints.
**Impact on plan:** no scope creep; no pin was moved; no measured figure was adjusted to agree with a prediction; no existing test was weakened, removed, skipped or reworded; no detector, allowlist, killer or mutation-ledger row was touched; no file under `docs/demo1a/` was written to; no governing record, DEMO-0 artifact, protected tracked file or untracked twin was disturbed; `origin/main` was never fetched, merged, checked out or addressed by ref name in any read.

## Pre-registration

Every figure the orchestrator pre-registered at `ab1ea5e982` was reproduced independently with the bound interpreter before any edit, and every one agreed:

| Pre-registered | Reproduced |
|---|---|
| `len(RULING_CLAIM_PATTERNS) == 6` and `len(_RULING_CLAIM_REGEXES) == 6` | 6 and 6 |
| `ruling_claim_hits(committed_record)` returns `[]` | `[]` |
| Statement lengths 2019 / 764 / 861 | 2019 / 764 / 861, with 0 pattern hits each |
| Narrative injection returns `[]`; the same text in a rationale returns 2 hits | `[]` and 2 |
| 67 top-level `def test_` functions in `tests/test_demo1a_reconciliation.py` | 67 |
| Worktree baseline 265 lines / 258 untracked, 0 runner processes | 265 / 258 |
| `refs/remotes/origin/main` at `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` | unmoved, checked at start and at close |
| The plan's T-20-107 command on the pre-edit row: `CITED 4`, `UNRESOLVED []` | `CITED 4`, `UNRESOLVED []` |
| `20-02-PLAN.md` raw bytes, CR 0 | CR 0, LF 481 |

**The one figure the plan carried that did not reproduce** is deviation 1's: the plan's prose asserts `RULING_CLAIM_PHRASES` already held six phrases. It held four. This was **not** among the orchestrator's pre-registered figures; it was found by measuring the plan's own claim rather than adopting it.

## Known Stubs

None. A scan of all three modified files for `TODO`, `FIXME`, `NotImplemented`, `placeholder`, `XXX`, `HACK`, `xfail` and `@pytest.mark.skip` returned **nothing** in each. Every symbol in the plan's artifact table exists and is exercised by a named test. No inert helper was committed at any point.

Every `mitigate` row in this plan's threat register names a check that exists and ran:

| Threat | Enforcing check, as shipped |
|---|---|
| T-20-99 | `::test_the_ruling_claim_sweep_fires_on_a_claim_in_a_narrative_statement` (**6** patterns x 3 locations = 18 legs, observed failing at RED on `assert []`) and `::test_the_writer_refuses_a_record_carrying_a_ruling_claim_in_a_narrative_statement` (observed failing on `DID NOT RAISE`). **The plan's own register cell for this row says "7 patterns x 3 locations"** -- a residue of the seven-vs-six figure corrected in `ab1ea5e982`. The shipped leg count is 18, tied to `len(m.RULING_CLAIM_PATTERNS)` through the corpus check, not to a typed literal. The row's text is left as written, because `20-11-PLAN.md` is now an executed plan; this line is its correction. |
| T-20-100 | `::test_the_sweep_locations_are_the_five_declared_places_text_is_authored`, asserting `RULING_CLAIM_FIELDS` and `NARRATIVE_STATEMENT_LOCATIONS` by `==` against literal tuples; observed failing at RED on `AttributeError` for the absent tuple |
| T-20-101 | `narrative_disclaimer_problems` called from `_check_record`, enforced by `::test_every_narrative_statement_carries_the_agent_authorship_disclaimer` with non-vacuity `::test_the_disclaimer_requirement_fires_on_a_statement_that_drops_the_phrase` over all three blocks; all four observed failing at RED |
| T-20-102 | `::test_the_ruling_claim_sweep_still_reaches_every_judgement_field`, green throughout, plus the unchanged `::test_the_ruling_claim_sweep_fires_on_an_injected_claim` now at 12 legs over both judgement fields |
| T-20-103 | `git diff --stat -- docs/demo1a` empty; 0 paths under `docs/demo1a` in `ab1ea5e982..HEAD`; `::test_the_committed_record_equals_a_fresh_build` and `tests/test_demo1a_reconciliation_markdown.py::test_the_committed_markdown_equals_a_fresh_render` both green in Task 2's verify runs |
| T-20-104 | `tests/test_demo1a_phase_governance.py::test_no_phase_twenty_document_or_test_invokes_a_bare_python`, run after Task 3's edit and again against this SUMMARY before it was committed |
| T-20-105 | Porcelain compared against the 265/258 baseline after every task, returning to 265 after each commit; `git show --name-status --format= HEAD` listing exactly each commit's own file; every scratch file written to the session scratchpad outside this repository |
| T-20-106 | `git diff --quiet -- pyproject.toml; echo "EXIT=$?"` printing `EXIT=0` at Task 1 and Task 2. No package-manager install was run at any point, so no package-legitimacy audit applies |
| T-20-107 | The plan's literal command over the rewritten row: `CITED 10`, `UNRESOLVED []`, against `CITED 4`, `UNRESOLVED []` pre-edit |

## Threat Flags

None. This plan adds no network endpoint, no auth path, no file-access pattern and no schema change at a trust boundary. It adds no new module, so the Phase 15 discovery-token hazard could not fire -- `src/hayes_verify/demo1a_reconciliation.py` is an existing module and no `demo1a_*` file was created. The widened control only ever *refuses*; it can make the builder reject a record it previously accepted, and it cannot make it accept one it previously rejected.

## Verification

| Check | Result |
|---|---|
| **Task 1 RED, observed uncaught** | **24 failed, 84 passed in 119.61s (0:01:59)** -- all 24 failures are new tests |
| RED failure breakdown | 18 x `::test_the_ruling_claim_sweep_fires_on_a_claim_in_a_narrative_statement`, 3 x `::test_the_disclaimer_requirement_fires_on_a_statement_that_drops_the_phrase`, 1 each of the sweep-locations, writer-refusal and disclaimer-clean legs |
| RED failure kinds | 18 on `assert []` (behaviour), 1 on `Failed: DID NOT RAISE` (behaviour), 5 on `AttributeError` for the API Task 2 creates |
| **Task 2 verify 1** (`test_demo1a_reconciliation.py` + `_schema.py`) | **133 passed in 111.83s (0:01:51)**, 0 FAILED/ERROR |
| **Task 2 verify 2** (readonly_proof, capability_figures, demo0_byte_unchanged, markdown) | **116 passed in 81.12s (0:01:21)**, 0 FAILED/ERROR |
| **Task 2 verify 3** (`--summary-only`) | `EXIT=0`; no `Reconciliation` line on stderr, no traceback |
| Summary-only counts vs pre-registered ground truth | 289 judged / 289 population; ADDED 282, MODIFIED 7; ABSENT 219, TRACKED_DIFF 19, TRACKED_SAME 3, UNTRACKED_SAME 38, UNTRACKED_DIFF 10; `record_status` COMPLETE -- **exact match** |
| Task 2 acceptance one-liner | prints `3` and `[]` |
| **Task 3 verify 1** (raw bytes of `20-02-PLAN.md`) | `CR 0 LF 495`; pre-edit `CR 0 LF 481`; **+14 lines, exactly the lines this edit added**, corroborated by `git diff --numstat` reporting `15 1` (14 new lines + the 1 rewritten row) |
| **Task 3 verify 2** (`test_demo1a_phase_governance.py`) | **6 passed in 0.17s**, 0 FAILED/ERROR |
| Task 3 acceptance (T-20-107 command) | `CITED 10`, `UNRESOLVED []` |
| **The plan's `<verification>` block**, run last over all three files with this SUMMARY on disk | **139 passed in 115.02s (0:01:55)**, 0 FAILED/ERROR, no "no tests ran" -- the authoritative gate |
| Phase-governance gate re-run against this SUMMARY before committing it | **6 passed in 0.18s**; this file measures CR 0, 427 LF |
| Line-length regression gate + suite lint | **20 passed in 1.79s** at RED, **20 passed in 1.45s** at GREEN |
| `ruff check` on the two edited source files | clean, `RUFF_EXIT=0`, at every staging (one E501 found and reworded first -- see Decisions) |
| `git diff --stat -- docs/demo1a` | **empty**; `git status --porcelain -- docs/demo1a` 0 lines |
| Paths under `docs/demo1a` in `ab1ea5e982..HEAD` | **0** |
| `git diff --quiet -- pyproject.toml` | `EXIT=0` at Task 1 and Task 2 |
| `20-SECURITY.md` and `20-REVIEW.md` byte-unchanged | `EXIT=0` |
| Phase-tracking files in range | `.planning/STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md` -- **0 paths** |
| Paths in `git diff --name-only ab1ea5e982..HEAD` | **3**, exactly the plan's declared file set |
| `git show --name-status --format= HEAD` after each commit | exactly one file each: the test file, then the source file, then the plan file |
| All three modified files, CR bytes | 0 / 0 / 0 |
| `judgement_review_state` | `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` - unchanged |
| `refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` - unmoved, checked at start and at close |
| **`git status --porcelain` at close** | **265 lines / 258 untracked** - identical to the session baseline |

No pass or fail was judged from a piped exit code: every verdict above was read from the runner's own final summary line in a file captured outside this repository. Only one test process ran at a time, and every run over a minute was backgrounded. No `git clean`, `reset`, `stash`, `checkout --`, `restore`, `switch` or `--amend` was run at any point, and no fetch, merge, cherry-pick or push touched `origin/main`. Every command in this document and in every scratch file spells `./.venv/Scripts/python.exe`.

## TDD Gate Compliance

| Task | Gate | Commit | State |
|---|---|---|---|
| 1 | RED | `ba385223a8` `test(20-11)` | present - **24 failed, 84 passed in 119.61s**; nothing in `src/` touched; see deviation 3 for the two new tests that were green |
| 2 | GREEN | `432802d6de` `feat(20-11)` | present - **133 passed**, **116 passed**, `--summary-only` `EXIT=0` |
| 2 | REFACTOR | - | not needed; the only cleanup pass was the E501 rewording, made before the first commit, with the lint gates green after it |
| 3 | - | `80ca13c2b1` `docs(20-11)` | not a `tdd="true"` task; verified by raw-byte measurement and the phase-governance gate |

`check tdd-red-evidence` was not run for this plan; see deviation 7 for why, and for what is recorded in its place. The RED was verified the way the reference actually requires: the **target** tests failed, on assertions for the planned behaviour.

### RED evidence, verbatim

Summary line, read from the runner's own output:

```
24 failed, 84 passed in 119.61s (0:01:59)
```

The 18-leg behavioural failure -- the sweep not reaching a narrative statement. Every one of the 18 has this body, differing only in the block and phrase:

```
    @pytest.mark.parametrize("phrase", RULING_CLAIM_PHRASES)
    @pytest.mark.parametrize(("block", "field"), NARRATIVE_SWEEP_LOCATIONS)
    def test_the_ruling_claim_sweep_fires_on_a_claim_in_a_narrative_statement(
        fresh_record, phrase: str, block: str, field: str
    ) -> None:
        """The non-vacuity leg for the three narrative locations: every pattern, every location."""
        record = copy.deepcopy(fresh_record)
        record[block][field] = f"{record[block][field]} Prefix text. {phrase}. Suffix text."
        hits = m.ruling_claim_hits(record)
>       assert hits, (block, field, phrase)
E       AssertionError: ('read_only_proof', 'statement', 'approved by the developer')
E       assert []

tests\test_demo1a_reconciliation.py:1043: AssertionError
```

The writer's refusal not reaching the narrative surface:

```
    def test_the_writer_refuses_a_record_carrying_a_ruling_claim_in_a_narrative_statement(
        fresh_record, population, tmp_path
    ) -> None:
        record = copy.deepcopy(fresh_record)
        record["capability_figures"]["statement"] += " This was approved by the developer."
        output = tmp_path / "refused-narrative.json"
>       with pytest.raises(m.ReconciliationInvalidError, match="RULING_CLAIM_IN_RECORD"):
E       Failed: DID NOT RAISE <class 'hayes_verify.demo1a_reconciliation.ReconciliationInvalidError'>

tests\test_demo1a_reconciliation.py:1076: Failed
```

The three failing on the absent API, which the plan directed be recorded as such:

```
        assert m.RULING_CLAIM_FIELDS == ("rationale", "authority_dependency_reason")
>       assert m.NARRATIVE_STATEMENT_LOCATIONS == NARRATIVE_SWEEP_LOCATIONS
E       AttributeError: module 'hayes_verify.demo1a_reconciliation' has no attribute 'NARRATIVE_STATEMENT_LOCATIONS'
```

```
>       assert m.narrative_disclaimer_problems(fresh_record) == []
E       AttributeError: module 'hayes_verify.demo1a_reconciliation' has no attribute 'narrative_disclaimer_problems'
```

```
        record = copy.deepcopy(fresh_record)
        statement = record[block]["statement"]
>       assert m.NARRATIVE_DISCLAIMER_PHRASE in statement.lower(), block
E       AttributeError: module 'hayes_verify.demo1a_reconciliation' has no attribute 'NARRATIVE_DISCLAIMER_PHRASE'
```

The full failure list, all 24 of them new tests:

```
FAILED ...::test_the_ruling_claim_sweep_fires_on_a_claim_in_a_narrative_statement   (18)
FAILED ...::test_the_sweep_locations_are_the_five_declared_places_text_is_authored   (1)
FAILED ...::test_the_writer_refuses_a_record_carrying_a_ruling_claim_in_a_narrative_statement   (1)
FAILED ...::test_every_narrative_statement_carries_the_agent_authorship_disclaimer   (1)
FAILED ...::test_the_disclaimer_requirement_fires_on_a_statement_that_drops_the_phrase   (3)
```

## Issues Encountered

- **The plan's own "six phrases" figure was wrong, and it was found by measuring rather than by failing.** Deviation 1 has the detail. The instructive part is that the plan had just been corrected for a seven-vs-six error in `ab1ea5e982`, and the corpus figure was a *second*, independent instance of the same class that the first correction did not reach. Measuring the plan's claim instead of adopting it is what caught it; had the legs simply been parametrized over `RULING_CLAIM_PHRASES` as written, the RED would have been 12 legs instead of 18 and nothing would have looked wrong.
- **Both new controls land green on today's content**, which is exactly why the plan required them observed failing first. `ruling_claim_hits` returns `[]` on the committed record and all three statements already carry the disclaimer. A plan that shipped both and recorded the green would have recorded nothing: the defect class the phase's own audit was about is a control nobody has seen fire.
- **`actuals.tokens` came in at 3,935 against an estimate of 70,000** -- 0.06x, recorded as measured and not adjusted toward the estimate. The instrument is `chars/4` over the added lines of `git diff ab1ea5e982..HEAD`, the same one plan 20-10 used, and it measures realized diff rather than effort. For a control-widening plan the two diverge by more than an order of magnitude: the diff is ~15,700 characters across three files, while the work was reading two large modules, measuring eleven pre-registered figures and reasoning about which direction to close a register row. An estimate scoped to realized diff will mispredict every plan of this shape in the same direction.
- **The E501 was on a comment, and the obvious fix was the wrong one.** Adding the long test-path token to the line-length gate's carve-out set would have satisfied `ruff` and turned the regression gate red, because that gate pins the carve-out set exactly. Rewording cost two minutes and moved nothing.
- **The RED run took 119.61s**, over the 600s watchdog's comfort margin only by a factor of five, but it was backgrounded anyway along with both GREEN verify runs. The `fresh_record` fixture rebuilds the 289-row record once per module, which is the dominant cost in all three runs.

## Next Phase Readiness

**T-20-19 and CR-02 are closed.** The check is now as wide as the Component cell claims, the row names checks that exist, and the correction is dated and attributed to D20-19.

What follows from this plan, and the conditions on it:

- **`threats_open` is not yet 0.** T-20-38 remains open and is another plan's work; this plan closed one of the two `high` threats blocking the phase. `/gsd-secure-phase 20` has not been re-run and `20-SECURITY.md` was deliberately left byte-unchanged -- it regenerates from the plans' registers, so re-running it is the step that will observe this repair.
- **The record's content is untouched.** Every figure, judgement, count and citation is byte-identical to what plan 20-10 committed. This plan changed what the builder *refuses*, never what it *produces*.
- **The new refusal is a live gate on any future rebuild.** A later plan that regenerates the narrative with a statement lacking `no developer review`, or carrying any of the six ruling-claim patterns, will now be refused by `write_record` rather than writing the record and being caught later -- or not at all.
- **Phase 21's contracts review is unaffected and still blocking.** `judgement_review_state` remains `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`. Nothing in this plan records, infers or implies a developer review of any part of this record; the disclaimer requirement makes the *absence* of one harder to stop disclosing.
- **D6 above carries one open question to that gate:** whether widening was the right direction, and whether a fixed-phrase disclosure requirement is the right form of that control. Neither was ruled on and neither is settled by any test here.
- **Phase tracking is outstanding and was not performed.** `.planning/STATE.md`, `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` are untouched across all eleven plans, and RECON-01..04 are unticked.

## Self-Check: PASSED

- All three modified files exist on disk, are tracked, and are committed; no file was created and none was deleted.
- All three commit hashes resolve in `git log`, and `git rev-list --count ab1ea5e982..HEAD` reports **3** -- the same number recorded in `actuals.commits`, measured from the dispatch-recorded base.
- All seven new test functions resolve to real top-level `def`s: the file went from **67** to **74** top-level `test_` definitions, and the plan's own T-20-107 command resolves all 10 names the rewritten register row cites (`UNRESOLVED []`).
- The Task 2 acceptance one-liner prints `3` and `[]`, exactly as the plan specifies.
- Every pre-registered figure was reproduced before any edit and agreed; the table above lists all nine.
- `git diff --name-only ab1ea5e982..HEAD` lists **exactly 3** paths -- the plan's declared file set, with 0 under `docs/demo1a` and 0 phase-tracking files.
- `git status --porcelain` is **265 lines / 258 untracked**, identical to the session baseline, so nothing of this plan's is uncommitted and no unrelated Wave 2D path was disturbed.
- `refs/remotes/origin/main` still reads `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`, so D20-13's pin holds and nobody fetched.
- Every command spelled in this document uses the bound interpreter at `./.venv/Scripts/python.exe`, swept by the phase-governance gate before this file was committed.

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-16*
