---
phase: 20-read-only-reconciliation-of-origin-main
plan: 02
subsystem: testing
tags: [mutation-testing, jsonschema, ast, pytest, demo1a, origin-main, line-endings]

requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "plan 20-01's builder, schema, 289-row record, presence-class rule and judgement loader"
  - phase: 18-aa4-reuse-runtime-gap-classification
    provides: "the strict reuse test (D18-06) and the derived precedence with mutation kill (D18-07)"
  - phase: 19-outputs-tooling-guarantees-the-terminal-gate
    provides: "the mutation-harness and schema-negative-control shapes, and the D19-18 requirement-amendment precedent"
provides:
  - twelve schema negative controls proving every D20-07 structural rule actually fires
  - a reuse judgement refused when its own origin blob carries a first-party or subprocess import
  - citation resolution against the two pinned commits, and a ruling-claim sweep the writer enforces
  - derive_authority_blocked as a separate function, so each of the two authority inputs can be mutated alone
  - M20-01..M20-16 killed and ledgered with their observed RED lines
  - RECON-01 and ROADMAP Phase 20 criterion 1 naming five states
affects: [20-03, 20-04, 20-05, 20-06, 20-07, 20-08, 20-09, 20-10, phase-21, phase-22]

actuals:
  tokens: 22587
  tasks: 3
  commits: 5
  plan_head_before: 18059c1e59759ffbd54e16ba13e32e2400dd320b

tech-stack:
  added: []
  patterns:
    - "Mutate one named input at a time and pin the kill with a measured count, never with a restatement of the code"
    - "A sweep that has never been observed firing proves nothing about a clean result"
    - "Amend a mixed-ending planning file by byte replacement with a measured delta, never with a line-oriented editor"
    - "Classify the committed blob's bytes with ast; the working-tree twin at the same path is never parsed"

key-files:
  created:
    - tests/test_demo1a_reconciliation_schema.py
    - tests/test_demo1a_reconciliation_mutation_kills.py
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-RED-OBSERVATIONS.md
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-MUTATION-LEDGER.md
  modified:
    - src/hayes_verify/demo1a_reconciliation.py
    - tests/test_demo1a_reconciliation.py
    - .planning/REQUIREMENTS.md
    - .planning/ROADMAP.md

key-decisions:
  - "The schema needed no change: plan 20-01 already encoded every D20-07 rule, so this plan writes the negative controls that prove they fire and the record's bytes are unchanged"
  - "python_import_facts takes bytes, never a path, so it cannot be handed a working-tree twin; the caller adds the path to the refusal message"
  - "_semantic_contradictions keeps its own inline re-derivation of authority_blocked rather than calling derive_authority_blocked, so the writer's check stays an independent second opinion on build_record's"
  - "write_record gained an optional repository_root keyword rather than a required one, so plan 20-01's existing call sites keep working unchanged"
  - "ROADMAP criterion 1 received the same five-state amendment as RECON-01 (D20-06 left this to the planner): a reader comparing the two files should not find four states in one and five in the other"

patterns-established:
  - "A rebuild cache keyed by the identity of every mutable attribute: a mutated run can never be served an unmutated record, and an eight-second build is not paid sixteen times"
  - "Input-kind mutants pin a predicate's table cells; function and constant mutants prove the table is actually consulted"
  - "Judgement slices for a refusal test live outside the repository entirely, so a protected worktree never carries a scratch file"

requirements-completed: [RECON-01]

coverage:
  - id: D1
    description: "Every D20-07 structural rule has a named negative control: rationale, citations, charter clause, the commit:path:blob citation shape, the derived-only fifth state, the authority-dependency reason, and the developer-review const"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_schema.py#test_a_judgement_without_a_rationale_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_schema.py#test_a_citation_that_is_not_commit_path_blob_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_schema.py#test_the_fifth_state_cannot_be_judged_as_a_technical_state"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_schema.py#test_the_record_cannot_claim_developer_review"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_schema.py#test_the_unmutated_committed_record_validates"
        status: pass
    human_judgment: false
  - id: D2
    description: "A reuse judgement of a .py origin blob carrying a first-party import or a subprocess import is refused, and reuse stays available for a blob with neither"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_reuse_is_refused_for_code_with_a_first_party_import"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_reuse_is_refused_for_code_that_imports_subprocess"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_reuse_stays_available_for_code_with_neither_import"
        status: pass
    human_judgment: false
  - id: D3
    description: "Every judgement citation resolves to the blob it names at the commit it names, a planted wrong blob makes the writer refuse and write nothing, and every judgement cites its own origin blob"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_citation_resolves_to_its_recorded_blob"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_a_citation_with_a_wrong_blob_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_judgement_cites_its_own_origin_blob"
        status: pass
    human_judgment: false
  - id: D4
    description: "The authority override reads both inputs and covers all eight predicate cells: reuse and adapt become blocked-pending-authority only when blocked, reference-only and not-relevant never do"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_authority_blocked_function_reads_both_inputs"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_authority_override_outranks_reuse_and_adapt"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_blocked_authority_never_hides_reference_only_or_not_relevant"
        status: pass
    human_judgment: false
  - id: D5
    description: "Every contracts/authorities/ path is blocked whatever its own status text reads, a judged dependency on unheld authority blocks on its own, and the 42 rule-blocked rows carry their origin status text verbatim beside NON_AUTHORITATIVE"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_origin_main_authority_record_is_blocked_whatever_its_status_text"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_a_judged_dependency_on_unheld_authority_blocks_reuse"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_origin_status_text_is_recorded_verbatim_and_labelled_non_authoritative"
        status: pass
    human_judgment: false
  - id: D6
    description: "No judgement text claims a developer ruling; the sweep is observed firing on each of four injected phrases before the clean result is believed, and the writer refuses a record carrying one"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_no_judgement_text_claims_a_developer_ruling"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_ruling_claim_sweep_fires_on_an_injected_claim"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_writer_refuses_a_record_carrying_a_ruling_claim"
        status: pass
    human_judgment: false
  - id: D7
    description: "M20-01..M20-16 are killed and ledgered: each predicate cell, a predicate ignoring authority, a predicate over-blocking, the authority-basis rules, both registry status vocabularies, the CRLF normalisation rule, group derivation, the writer's contradiction check, the consistency refusal and each of the two authority-blocked inputs"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_mutation_kills.py#test_every_declared_mutant_is_killed_by_its_named_control"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_mutation_kills.py#test_the_mutation_ledger_matches_the_registry"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_mutation_kills.py#test_the_precedence_arms_are_pinned"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_mutation_kills.py#test_the_mutation_harness_restores_every_attribute"
        status: pass
    human_judgment: false
  - id: D8
    description: "RECON-01 and ROADMAP Phase 20 criterion 1 name five states with dated amendment lines; both files keep their line-ending profile byte-for-byte outside the amended lines and the checkbox stays unticked"
    requirement: "RECON-01"
    verification:
      - kind: other
        ref: "20-02-PLAN.md Task 3 raw-byte one-liner (REQ_NEW 1, REQ_AMEND 1, UNTICKED 1, REQ_CR 0, RM_NEW 1, RM_AMEND 1, LONE_CR 2, LONE_LF 3, RM_OLD 0), EXIT=0"
        status: pass
      - kind: other
        ref: "git diff --numstat -- .planning/REQUIREMENTS.md .planning/ROADMAP.md prints 5/3 and 3/2"
        status: pass
    human_judgment: false
  - id: D9
    description: "Whether each judged technical state is substantively right against the DEMO-1 charter"
    verification: []
    human_judgment: true
    rationale: "Unchanged from plan 20-01 and unchanged by this plan. Everything added here constrains the form of a judgement and the evidence behind it -- never the conclusion. The schema, the consistency refusals, the citation resolution and the ruling-claim sweep cannot decide whether `adapt` is the right call for a given blob. The record still carries the schema const AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER, and it stays that way until the developer's Phase 21 contracts review. No agent may record that ruling."

duration: 39 min
completed: 2026-09-15
status: complete
---

# Phase 20 Plan 02: Unfakeable Judgements and Mutation-Proven Authority Summary

**Every D20-07 structural rule now has a negative control observed rejecting, a `reuse` judgement that contradicts its own origin blob's imports is refused before the record is built, and all sixteen mutants of the authority predicate and its inputs were seen RED and ledgered — including the D20-17 normalisation mutant, which moved the untracked split from 38/10 to 14/34 exactly as pre-registered.**

## Performance

- **Duration:** 39 min (first plan commit 2026-09-15T22:15:33-04:00 to SUMMARY write)
- **Tasks:** 3 of 3
- **Files created:** 4 · **modified:** 4
- **Longest single step:** the DEMO-0 regression, 1325.68s (22:05)

## Accomplishments

- Twelve schema negative controls (24 parametrized cases) prove every D20-07 rule actually fires, beside the positive control that the unmutated committed record validates. No schema byte changed, so the record's bytes are unchanged by this plan.
- `judgement_consistency_refusals` refuses a `reuse` judgement of a `.py` origin blob carrying a first-party or `subprocess` import, parsed with `ast` from the committed blob's bytes — never the working-tree twin at the same path.
- `citation_resolution_problems` re-reads every cited `commit:path` through the two pinned blob maps, and `ruling_claim_hits` sweeps every rationale and authority reason. The writer refuses on either, and both were observed firing on a planted violation before the clean result was believed.
- `derive_authority_blocked` splits the two authority inputs into their own function, which is what lets M20-15 and M20-16 turn each off independently and be killed.
- Sixteen mutants killed and ledgered, each of the eleven swappable ones observed RED uncaught at `EXIT=1`.
- RECON-01 and ROADMAP criterion 1 amended to five states by byte replacement, with the line-ending delta measured and asserted on both sides of the write.

## Measured against the pre-registration

Every figure was pre-registered by the orchestrator or the planner **before** this plan ran. Nothing was tuned toward a prediction.

| Figure | Pre-registered | Measured | |
|---|---|---|---|
| First-party import (never `reuse`) | `tests/test_aa4_live_evaluator.py` | `{first_party: True, subprocess: False}` | match |
| `subprocess` import | `src/hayes_verify/onboarding_checkout.py` | `{first_party: False, subprocess: True}` | match |
| Neither import | `src/hayes_verify/evaluator_registry.py` | `{first_party: False, subprocess: False}` | match |
| Rows with non-empty `origin_status_fields` | 42 | 42 | match |
| M20-09 candidate/draft registries | 10 → 7 | 10 → 7 | match |
| M20-10 candidate/draft registries | 10 → 2 | 10 → 2 | match |
| M20-11 `UNTRACKED_SAME`/`UNTRACKED_DIFF` | 38/10 → 14/34 | 38/10 → 14/34 | match |
| `.planning/REQUIREMENTS.md` line endings | 0 CRLF, 0 lone CR, 262 lone LF | identical | match |
| `.planning/ROADMAP.md` line endings | 1240 CRLF, 2 lone CR, 3 lone LF | identical | match |

## Task Commits

1. **Task 1 RED: schema negative controls and the new guards** — `1f7a0f97e7` (test)
2. **Task 1 GREEN: the refusals, citation resolution and the ruling-claim guard** — `749a93c7e1` (feat)
3. **Task 2 RED: the M20-01..M20-16 mutation harness** — `4742a437ec` (test)
4. **Task 2 GREEN: the mutation ledger** — `d5a5e91bed` (feat)
5. **Task 3: the five-state amendment** — `d1ee9d27c7` (docs)

`commits: 5` is measured, not narrated: `git rev-list --count 18059c1e59..HEAD` at SUMMARY-write time, against the base recorded on disk before the first commit.

## Files Created/Modified

- `src/hayes_verify/demo1a_reconciliation.py` — `CONSISTENCY_REFUSAL_CODES`, `python_import_facts`, `judgement_consistency_refusals`, `derive_authority_blocked`, `pinned_blob_maps`, `citation_resolution_problems`, `RULING_CLAIM_PATTERNS`, `RULING_CLAIM_FIELDS`, `ruling_claim_hits`; `write_record` gained an optional `repository_root`
- `tests/test_demo1a_reconciliation_schema.py` — the twelve schema negative controls
- `tests/test_demo1a_reconciliation.py` — sixteen appended tests for the refusals, citations, the authority override and the ruling-claim sweep
- `tests/test_demo1a_reconciliation_mutation_kills.py` — `Mutant`, `apply_constant_mutant`, `LEDGER_PATH`, `_MUTANTS`, `observe_red`, nine killers and four tests
- `20-RED-OBSERVATIONS.md` — the pytest RED, the ruling-claim non-vacuity run and the first-party refusal run
- `20-MUTATION-LEDGER.md` — the M20-01..M20-16 table and one verbatim RED line per swappable mutant
- `.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md` — the five-state amendments

## Decisions Made

- **The schema was already right.** Plan 20-01 encoded every D20-07 constraint. This plan therefore adds no schema byte and writes the controls that prove the constraints fire — which is why `git diff --quiet` on the record exits 0 after a full regeneration.
- **`python_import_facts` takes bytes, never a path.** 48 population paths have untracked twins on disk. A function that accepted a path could be handed the wrong one; a function that accepts only bytes cannot. The path is added to the refusal message by the caller that already has it.
- **`_semantic_contradictions` keeps its own inline re-derivation** of `authority_blocked` rather than calling `derive_authority_blocked`. The plan asked for the replacement in `build_record`; leaving the writer's copy independent means the writer is a genuine second opinion on the builder rather than a restatement of it.
- **ROADMAP criterion 1 got the same amendment as RECON-01.** D20-06 left this to the planner and the plan chose to amend both; a reader comparing the two files should not find four states in one and five in the other.

## Deviations from Plan

### 1. [Disclosure — TDD discipline vs. a single-commit acceptance criterion] Task 1 and Task 2 were each split into a RED and a GREEN commit

- **Found during:** Task 1, at the first commit.
- **Conflict:** the dispatch requires RED → GREEN → REFACTOR for both tdd tasks. Each task's `<acceptance_criteria>` says `git show --name-status --format= HEAD` lists exactly the task's files, which assumes one commit per task.
- **What I did:** followed the dispatch and split. The **union** of each task's commits is exactly the planned file set, which is what that criterion exists to check (override 14, protected worktree):
  - Task 1: `1f7a0f97e7` lists the two test files; `749a93c7e1` lists `src/hayes_verify/demo1a_reconciliation.py` and `20-RED-OBSERVATIONS.md`. Union = the four planned files, nothing else.
  - Task 2: `4742a437ec` lists the harness; `d5a5e91bed` lists the ledger. Union = the two planned files, nothing else.
- **Why the split wins:** a test-first commit is strictly more evidence than a combined one, and the criterion's purpose — proving no stray file entered a commit — is fully served by the union check, which was run and recorded.

### 2. [Disclosure — tooling, not a RED defect] `gsd_run check tdd-red-evidence` still cannot classify a pytest run

- **Found during:** Tasks 1 and 2, RED phases.
- **What it is:** the gate parses its `output` field as `node --test` TAP (`^# tests N`, `^not ok N - `). pytest emits none of those tokens, so a valid pytest RED returns `INVALID_RED` / `zero_tests_discovered`. It also expects camelCase keys that `tdd.md` does not document. Identical to plan 20-01's finding; re-confirmed rather than assumed.
- **What I did not do:** no TAP lines were synthesized. Hand-writing `not ok 1 - <test name>` would forge exactly the artifact the gate exists to verify.
- **The real RED, recorded instead:** Task 1 `15 failed, 60 passed, 1 error in 69.70s`, of which two are behavioural (`DID NOT RAISE ReconciliationRefusedError` — the builder ran the planned path over all 289 rows and did not refuse). Task 2 `1 failed, 18 passed in 101.77s`, failing on `mutation ledger not found`. Both read from pytest's own summary line, both written verbatim into `20-RED-OBSERVATIONS.md`, plus two uncaught interpreter runs.

### 3. [Disclosure] The twelve schema negative controls were GREEN from their first run, deliberately

- **Found during:** Task 1, RED phase.
- **What happened:** all 24 parametrized schema cases passed at RED time, because plan 20-01 had already written every constraint into the schema.
- **Why that is correct and not a gap:** they are not a RED-then-GREEN cycle and are not claimed as one. They are the negative controls CLAUDE.md requires beside a structural constraint — the proof that a constraint already in the tree actually *fires*, which nothing before this plan established. Their non-vacuity rests on `test_the_unmutated_committed_record_validates` and on the accept-leg inside `test_the_fifth_state_cannot_be_judged_as_a_technical_state`. Recorded in full in `20-RED-OBSERVATIONS.md` rather than left for a reviewer to discover.

### 4. [Rule 3 — Blocking, minor] `write_record` needed a repository root to resolve citations

- **Found during:** Task 1.
- **Issue:** citation resolution needs the two pinned commits' blob maps, which need a repository root; `write_record` had no such parameter and plan 20-01's call sites pass none.
- **Fix:** added `repository_root: Path | None = None`, defaulting to the module's own `REPOSITORY_ROOT`. Every existing call site keeps working unchanged. `pinned_blob_maps` is exported alongside the plan's named exports so a test can walk the maps once per module.
- **Verification:** `test_the_committed_record_equals_a_fresh_build` (a 20-01 test calling the old signature) still passes.

### 5. [Deliberate non-execution] No tracking helper was called and `.planning/STATE.md` was not touched

- **Conflict:** the generic dispatch criteria ask for STATE.md and ROADMAP progress updates. Plan override 10 and the dispatch's own hard constraint 9 forbid exactly that: no `state.*`, `roadmap.*` or `requirements.*` SDK helper, no STATE.md edit, no phase-progress checkbox.
- **What I did:** followed the plan. `.planning/STATE.md` is untouched, no checkbox was ticked, and `.planning/ROADMAP.md` was changed only by Task 3's own byte-level amendment, which the plan owns. `.planning/WINDOWS.md` was also left alone: this plan produced no stub, no skipped test and no unrun verify, and the file is a shared cross-phase register that the plan does not authorize touching.

---

**Total deviations:** 3 disclosures, 1 auto-fixed blocking issue (Rule 3), 1 deliberate non-execution of a generic dispatch criterion under a binding plan override.
**Impact on plan:** no scope creep; no pin was moved; no measured figure was adjusted; no schema byte and no record byte changed.

## Known Stubs

None. Every symbol named in the plan's artifact table exists and is exercised by a named test, and every `mitigate` row in the plan's threat register names a check that now exists:

| Threat | Enforcing check, as shipped |
|---|---|
| T-20-13 | `test_every_declared_mutant_is_killed_by_its_named_control`, `test_the_precedence_arms_are_pinned`, `test_the_mutation_ledger_matches_the_registry` |
| T-20-14 | `test_every_origin_main_authority_record_is_blocked_whatever_its_status_text`, `test_origin_status_text_is_recorded_verbatim_and_labelled_non_authoritative`, `test_origin_status_fields_cannot_be_labelled_authoritative` |
| T-20-15 | the four judgement-structure controls, beside `test_the_unmutated_committed_record_validates` |
| T-20-16 | `test_the_fifth_state_cannot_be_judged_as_a_technical_state` |
| T-20-17 | the two refusal tests, the non-vacuity test, and M20-14 |
| T-20-18 | `test_every_citation_resolves_to_its_recorded_blob`, `test_a_citation_with_a_wrong_blob_is_refused`, `test_every_judgement_cites_its_own_origin_blob` |
| T-20-19 | the three ruling-claim tests and `test_the_record_cannot_claim_developer_review` |
| T-20-20 | M20-11, killed by `killer_presence_counts`, with its RED line in `20-MUTATION-LEDGER.md` |
| T-20-21 | Task 3's raw-byte gate (EXIT=0) and its `git diff --numstat` acceptance |
| T-20-22 | porcelain comparison and `git show --name-status` per commit |

## Threat Flags

None. This plan adds no network endpoint, no auth path and no schema at a trust boundary. It adds one new parser — `ast.parse` over a committed blob's bytes — which executes nothing and is reached only for a `.py` path already judged `reuse`.

## Verification

| Check | Result |
|---|---|
| Task 1 RED (`_schema.py` + `_reconciliation.py`) | **15 failed, 60 passed, 1 error in 69.70s** |
| Task 1 GREEN (same two files) | **76 passed in 87.72s**, 0 FAILED/ERROR lines |
| DEMO-0 regression (`test_demo0_*.py` + portfolio gate) | **1133 passed in 1325.68s (22:05)**, 0 FAILED/ERROR lines — identical count to plan 20-01 |
| Task 2 RED (`_mutation_kills.py`) | **1 failed, 18 passed in 101.77s**, failing on `mutation ledger not found` |
| Task 2 GREEN (same file) | **19 passed in 106.67s**, 0 FAILED/ERROR lines |
| `observe_red` M20-06..M20-16 | 11 of 11 `EXIT=1`, each verbatim line in the ledger |
| Record regeneration | `BUILD_EXIT=0`, `RECORD_UNCHANGED=0` |
| `--summary-only` counts | 289 / 282-7 / 219-19-3-38-10 / 14-5-2-11-10-247 / judged 2 / INCOMPLETE_JUDGEMENT |
| Ruling-claim acceptance one-liner | `HITS []` then `INJECTED 1` |
| Ledger id sweep | `IDS 16 M20-01 M20-16`, CR bytes 0 |
| `20-RED-OBSERVATIONS.md` | CR bytes 0; carries `ruling_claim_hits` and `REUSE_REQUIRES_IMPORT_REWRITE` beside fenced verbatim blocks |
| Task 3 raw-byte gate | `EXIT=0`; REQ_LF 262→264, ROADMAP CRLF 1240→1241, lone CR 2 and lone LF 3 unchanged |
| `git diff --numstat` (Task 3) | `5 3 .planning/REQUIREMENTS.md`, `3 2 .planning/ROADMAP.md` |
| `ruff check` on the three edited `.py` files | clean |
| Line-length regression gate | 8 passed (run after each staging) |
| `git status --porcelain` | **265 lines / 258 untracked** — identical to the session baseline |
| `refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` — unmoved |

No pass/fail was judged from a piped exit code; every verdict above was read from pytest's own summary line in a captured file outside the repository. Only one pytest process ran at a time. No `git clean`, `reset`, `stash`, `checkout --`, `restore` or `switch` was run at any point, and no fetch, merge, cherry-pick or push touched `origin/main`. Every scratch file lived in the session scratchpad or an interpreter temporary directory, never inside the repository.

## TDD Gate Compliance

| Task | Gate | Commit | State |
|---|---|---|---|
| 1 | RED | `1f7a0f97e7` `test(20-02)` | present — 15 failed / 60 passed / 1 error, two failing behaviourally on `DID NOT RAISE` |
| 1 | GREEN | `749a93c7e1` `feat(20-02)` | present — 76 passed |
| 1 | REFACTOR | — | not needed; no cleanup was warranted, so no empty commit was made |
| 2 | RED | `4742a437ec` `test(20-02)` | present — 1 failed / 18 passed, failing on its own `mutation ledger not found` assertion |
| 2 | GREEN | `d5a5e91bed` `feat(20-02)` | present — 19 passed |
| 2 | REFACTOR | — | not needed |

Both RED→GREEN sequences are intact and in order. The `check tdd-red-evidence` verdict would be `INVALID_RED (zero_tests_discovered)` for the framework reason in Deviations §2, not because either RED phase was defective.

## Issues Encountered

- **The DEMO-0 regression took 22m05s**, consistent with plan 20-01's 21m55s and again well above `20-VALIDATION.md`'s 10–15 minute estimate. It was backgrounded, so the 600s executor watchdog was never at risk. Later waves should keep budgeting pessimistically.
- **`core.autocrlf=true` with no `.gitattributes` on this branch** continues to warn `LF will be replaced by CRLF` for every new file. All four new files are LF on disk and LF in their blobs, so the 0-CR pins hold today. This is the same standing condition plan 20-01 flagged, and it is precisely the hazard M20-11 now guards.
- **`requirements-completed: [RECON-01]` is the plan's own frontmatter, copied verbatim as the template requires, and it does not mean RECON-01 is satisfied.** 287 of the 289 rows are still unjudged; plans 20-06..20-10 judge them. The RECON-01 checkbox in `REQUIREMENTS.md` is deliberately left `- [ ]`, and Task 3's gate asserts it.

## Next Phase Readiness

Ready for plan 20-03 (wave 3). It consumes, unchanged: `build_record`, `write_record` (now with its optional `repository_root`), `derive_final_state`, `derive_authority_blocked`, `citation_resolution_problems`, `ruling_claim_hits`, `pinned_blob_maps` and the schema.

Three standing conditions a later wave must respect:

- **The counts are living pins.** `killer_presence_counts`, `killer_group_counts` and `killer_authority_basis_counts` measure the live working tree. An unrelated Wave 2D edit to any of the 48 untracked twins turns M20-11's killer red with no mutation applied. That red is correct; the response is a dated supersession record, never a re-pin.
- **The new refusals will fire on later waves' judgements.** Plans 20-06..20-10 judge 287 rows, many of them `.py`. Any `reuse` judgement of a blob carrying a first-party or `subprocess` import will now be refused at build time, and every citation must resolve. The pre-registered import facts in `20-02-PLAN.md` § objective name the paths this will bite.
- **`judgement_review_state` stays `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`** until the developer's Phase 21 contracts review. No agent may author, infer or record that ruling.

## Self-Check: PASSED

- All 8 created and modified files exist on disk; all 6 code and record files are tracked (`git ls-files --error-unmatch`: `ALL_TRACKED`).
- All 5 commit hashes resolve in `git log --oneline --all`.
- `git status --porcelain` is 265 lines / 258 untracked, identical to the session baseline; the 21 uncommitted paths under `src/`, `tests/` and `.planning/` were enumerated and are all pre-existing Wave 2D files, none created by this plan.
- `refs/remotes/origin/main` still reads `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.
- Task 3's raw-byte gate exits 0 and `git diff --numstat` printed exactly `5 3` and `3 2` before the commit.

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-15*
