# Phase 51: Closing Gate -- Review Packet, Governed Suite & Blocking Ruling - Research

**Researched:** 2026-11-07
**Domain:** test-governance closing gate for milestone v6.1 (AST gate redesign, review packet, governed six-shard suite, blocking developer checkpoint). No runtime stack, no new package.
**Confidence:** HIGH on the measured facts (rule (c) shapes, probes, shard arithmetic, traps, SC4); MEDIUM on the plan shape and on four design forks flagged in Open Questions; the item inventory is HIGH at group level and must be finished by code (see section 2).
**Repo state when measured:** HEAD `34ec28210a`, branch `planning/aa4-d8-milestone`, porcelain count N0 = 268 (before this file), Python 3.12.10, pytest 8.4.2.

<user_constraints>
## User Constraints (from CONTEXT.md)

Copied from `51-CONTEXT.md` (D51-01..13, gathered 2026-11-07). The rationale lines paraphrase the options and are not the developer's words.

### Locked Decisions

On 2026-11-07 the developer selected D51-01..D51-13 at the orchestrator's own `AskUserQuestion` in the main session. There were five calls: one area-selection call (all four areas selected) and four area calls. Every selection was the option marked "(Recommended)", which was the orchestrator's recommendation; selecting it is the developer's ruling. No free-text notes were given. The verbatim questions and options are in `51-DISCUSSION-LOG.md`.

**The self-key Critical (R50-27)**
- **D51-01 The allowlist is built before the gate:** "Allowlist before the gate (Recommended)".
  - A Phase 51 plan replaces rule (c)'s shape denylist (`namespace_binding_problems`, `tests/test_run_service_store_gates.py:675`) with an allowlist. The store module may use a namespace only in the exact shapes it uses today, and anything else fails.
  - The plan adds must-fail plants for all six known escape families, self-key included: 1. defaults and decorators; 2. lambdas and PEP 695 type params; 3. comprehension targets; 4. class bodies; 5. class attributes; 6. self-key.
  - Review rounds finish before the freeze commit. The packet then quotes the item as fixed.
  - No scope-resolution logic is added (see the rule-(c) memory). The researcher probes the allowlist against P0 (`git show fa2be5a67d~1:tests/test_run_service_store_gates.py`) and against the real store module, which must give `[]`.
  - Each plant is run with `import os` prepended, so that a false negative cannot come from `os` never being imported.
  - A disarm leg proves the rule load-bearing, in memory, as `test_<rule>_is_load_bearing`, because the classifier denies on-disk disarm edits.
- **D51-02 It binds the store module only:** "Store module only (Recommended)". The target is `src/hayes_verify/run_service_store.py`, the same as rule (c) today. The researcher measures that module's exact namespace shapes, and the plan pins them. No other run_service_* module is bound, so the crash matrix's four run_service name lists (R45-04) are not touched.
- **D51-03 HTST-04 is ticked by hand once the fix is verified:** "By hand after fix + verify (Recommended)". The tick is made by hand, with a written derivation, after the fix is verified and review shows 0 Critical; `requirements.mark-complete` is not used. The packet quotes the tick commit.

**The governed six-shard suite (HGATE-02)**
- **D51-04 F follows all code and gate tests:** "After all code + gate tests (Recommended)".
  - The frozen commit F comes after the allowlist fix, the packet and gate tests, and every review and fix round.
  - The six shards run serially at F, about 2.6 h by the Phase 45 figures.
  - After F there is only a records commit (the measurement record, and the packet's suite figures filled in). It lands before the checkpoint.
  - The suite therefore covers everything Phase 51 adds.
- **D51-05 The developer takes an EMS `!` record before and after the run:** "Your ! record before and after (Recommended)".
  - As D50-14, the developer runs an agent-prepared `!` command before shard 1 and again after shard 6. It records the EMS branch, HEAD and exact untracked counts.
  - The orchestrator writes each record verbatim and commits it alone.
  - If the two records differ, the packet discloses it.
  - These are two developer stops.
- **D51-06 A failed-id mismatch is a developer stop:** "Developer stop, recorded as measured (Recommended)". If the failed-id set is not exactly the 13 V61 ids, the record shows the ids as measured, and the orchestrator stops and asks the developer whether to diagnose, fix and re-run, or carry. There is no silent re-run, and no list edit.
- **D51-07 A shard over 3600 s is reported, not a stop:** "Reported, not a stop (Recommended)". The figure goes into the record and the packet exactly as measured, and is quoted at the gate. Nothing is adjusted or re-sharded in Phase 51.

**The gate's item shape (HGATE-01, HGATE-04)**
- **D51-08 Open items are asked singly, the rest by phase:** "Open items singly, rest by phase (Recommended)".
  - Any item whose outcome is still open, or accepted only by an agent, gets its own question. R50-30's scratch-script rows (T-50-114, T-50-115, T-50-122) are one example.
  - Items already fixed, or recorded under a developer ruling, are listed by source phase (47, 48, 49, 50, plus the v6.0 carried lists), with one ratify question per group.
  - A ruling covers only what its question names. The researcher builds the exact item list from the Phase 47-50 records and from the v6.0 lists named in start ruling Q1.
- **D51-09 Each item's answer options:** "Accept / Fix later / Not ruling (Recommended)". The options are "Accept the outcome as recorded", "Fix in a later milestone" and "Not ruling now", plus Other for free text. An item answered "Not ruling now" stays NOT YET RULED and carries forward, as D46-04 did.
- **D51-10 A rejection is recorded only:** "Record only, no gap plan (Recommended)". As D46-02 and D38-15, a reject or reopen answer is recorded verbatim and carried to the next milestone's opening. Phase 51 and v6.1 close honestly with that item open, and no gap plan is spawned.
- **D51-11 The gate asks outcomes only:** "Outcomes only (Recommended)". The gate rules carried-item outcomes and the Q11 picks, and nothing else. There is no next-steps item; that question belongs at `/gsd-new-milestone`. NEXT and NEXT_NONE are not re-opened.

**The Q11 picks (HGATE-03)**
- **D51-12 One question per pick:** "One question each (Recommended)".
  - The eight picks are asked as eight questions, in two calls of four, each with "Ratify", "Reopen" and "Not ruling now", plus Other.
  - Each question quotes the original question, its options and the orchestrator's selection verbatim, marked as an orchestrator pick under R44-95, with no assessment.
  - A Reopen answer follows D51-10.
- **D51-13 Only the eight named picks are covered:** "Only the eight named (Recommended)". The item covers QR44-01..04, R44-98, R44-101, R44-102 and R44-118, exactly as Q11's option named them. If research finds further agent-only picks, the packet lists them as a disclosure, not as a question.

**Carried forward, not re-asked**
- Packet discipline (D46-07, D46-10): every item is quoted from its source with commit and file:line, with no severity and no recommendation; every figure sits in a structured line that names its record or command, and a test re-reads it; the no-ruling sweeps (`AUTHORIZING_TERMS`, `AGENT_CONCLUSION_PATTERN`, `PREFERENCE_RE` and the bare-word sweep) are reused, each with an in-memory disarm leg.
- CLAUDE.md (D46-08, D46-09, and roadmap SC4): it is compared over committed trees only, never against the working tree; the packet quotes `git show HEAD:CLAUDE.md`; the developer's uncommitted swap and the `tests/demo3_run_request_draft.py` re-pin are disclosed, and no agent edits, stages, commits or reverts them.
- Run mode (D46-12, and the "run unattended" ruling of 2026-09-17): the phase runs unattended up to the gate; it stops at the EMS `!` records (D51-05), at a failed-id mismatch (D51-06), at any forced change to an existing assertion, at any edit to a pinned or certified file, at any Critical review finding (gap-closed before close), and at the checkpoint itself; before the developer is asked anything, the gate tests are rehearsed over in-memory answered records: all accept, all decline, partial, and an Other with free text.
- Q7 and Q8 (start rulings): every plan names its permitted paths, and the dispatch prompt carries that list; only the codes, counts and assertions an option above names are authorized.
- R50-30: any script that a `mitigate` row relies on is committed in the repository (as `.py.txt` in the phase directory). A session-scratchpad path does not count. Dispatch prompts say so.
- R48-08: checks that name the guarded sibling-tree literal run from committed script files.

### Claude's Discretion
- File names and layout of the packet, the checkpoint record, the measurement record and the gate tests. Follow the Phase 46 precedent (`46-REVIEW-PACKET.md`, `46-CHECKPOINT-CLOSING-GATE.md`, and their tests) unless research finds a reason not to.
- The exact wording of each gate question and option. It must pass the phase's own sweeps before it is pinned (gate-plan trap 1).
- The grouping boundaries under D51-08: which source list or phase each ratified item sits under.
- The plan breakdown and its waves. Plans run serially, one pytest process at a time.

### Deferred Ideas (OUT OF SCOPE)
- Extending the allowlist to every run_service_* module. Not chosen (D51-02); a later milestone may take it up.
- A next-steps item at the gate. Not chosen (D51-11); it belongs at `/gsd-new-milestone`.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| HGATE-01 | A v6.1 review packet quotes every carried item with its source record and its outcome (fixed, recorded, or developer-accepted), and every figure in it names its command. | Section 2 (inventory, with counts and classes), section 3 (Phase 46 packet machinery that can be imported), section 5 (sweeps the packet and its source constants must satisfy) |
| HGATE-02 | The governed six-shard full suite runs at a frozen commit, and its failed ids equal the expected-failure list as ruled under HXF-02. | Section 4 (exact commands, record shape, mismatch handling, EMS `!` command), section 5 (shard-6 margin of 61, manifest rows for new test files) |
| HGATE-03 | The acceptances that were only orchestrator selections under R44-95 (QR44-01..04, R44-98, R44-101, R44-102, R44-118) are put to the developer to ratify or reopen (Q11). | Section 2.4 (the eight picks with source lines), section 2.5 (ten further R44-95 picks to disclose under D51-13), Open Question 2 (the "(Recommended)" quote conflict) |
| HGATE-04 | A blocking developer checkpoint rules on each carried item's outcome. It is never auto-approved, its answers are recorded verbatim, and the record is committed alone. | Section 3 (how the Phase 46 gate test fails unperformed and passes only on a relayed answer; how "committed alone" is checked), section 6 (SC4 command exits 0) |
| HTST-04 (closure) | Remaining test-governance items fixed or recorded; open since R50-27/R50-29 on the self-key escape. | Section 1 (allowlist design, probes, wiring decision), D51-03 tick procedure in section 8 |
</phase_requirements>

## Summary

Phase 51 has one code change and four record/test artefacts. The code change is a rule-(c) allowlist for `src/hayes_verify/run_service_store.py`. I measured the module's exact namespace use: only `globals()` is ever used (never `vars()` or `locals()`), in exactly ten sites across seven functions: two `namespace = globals()` bindings (`_identity_reaches` :206, `_first_refusal` :325), four `namespace[...](...)` calls (:210, :217, :219 with literal keys; :327 with the loop variable `predicate_name`), and four `globals()["..."](...)` calls (:249, :251, :272, :334). A scope-free allowlist that permits only those node shapes and a pinned key set produced `[]` on the real module and a non-empty list for all 33 plants of the six escape families (probe in section 1). The decisive planning finding is about wiring: replacing the denylist call inside `record_mutation_problems` makes 7 existing direct tests fail (measured by an in-memory swap), so a literal "replace" is a forced change to existing assertions, which D46-12 makes a developer stop. The allowlist must be added as a new, separate gate on the real store module and the denylist left in place, unless the developer rules otherwise (Open Question 1).

The second finding is volume. Applying D51-08 literally gives about 71 single questions plus the group ratifications, at four questions per call. The third is a structural trap in D51-04: the suite at F will contain the gate and packet tests, and the checkpoint is performed after F, so no test in the suite may assert that the real checkpoint record is ruled; the Phase 46 design (state-tolerant on-disk check, pure `gate_problems` function that fails on the skeleton and passes on rehearsed answered forms) is the required pattern. The fourth is arithmetic: shard-6 has only 61 test functions of headroom under the partition test, so new Phase 51 test files must be assigned by the D5 "next lightest with room" rule and their manifest and estimate rows committed with them.

**Primary recommendation:** Plan nine serial plans (51-01 allowlist, 51-02..04 gate module, 51-05..06 packet, 51-07 ready-to-freeze, 51-08 governed suite, 51-09 blocking checkpoint), wire the allowlist additively and appended at the end of `tests/test_run_service_store_gates.py` (no line shifts), and resolve Open Questions 1-4 with the orchestrator before dispatching 51-01.

## Architectural Responsibility Map

This phase is not a multi-tier application. The "tiers" are the places a guarantee can live.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Namespace-use enforcement on the store module | AST gate in `tests/test_run_service_store_gates.py` | the store source itself (byte-unchanged) | D51-02: test-only change; src is the object under test, never edited |
| Item inventory and outcomes | committed `.py.txt` check script under the phase dir | packet quote blocks | R50-30: a check a `mitigate` row relies on must be in the repo |
| Gate wording, record grammar, state | `tests/v61_closing_gate.py` (helper) + test file | the committed checkpoint record | Phase 46 precedent; pure functions testable in memory |
| Developer ruling | the developer, via the orchestrator's own `AskUserQuestion` | the checkpoint record (written verbatim by the orchestrator) | CLAUDE.md Human checkpoints: never agent-authored, never auto-approved |
| Governed suite run | the orchestrator in session (D40-16), never an executor | `scripts/suite_shard_tools.py` (read-only helper) | the procedure forbids subagents running shards |
| EMS HEAD record | the developer's `!` command | the orchestrator writes it verbatim | agent must not touch the sibling tree (guard hook, Q7) |

## Standard Stack

No external package is installed or recommended. Everything is the standard library plus the existing test harness.

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python (venv) | 3.12.10 | the only interpreter; `./.venv/Scripts/python.exe` | `[VERIFIED: ./.venv/Scripts/python.exe --version]`; CLAUDE.md T-1-28 |
| pytest | 8.4.2 | test runner, `-p tests.aa4_suite_netblock` plugin | `[VERIFIED: ./.venv/Scripts/python.exe -m pytest --version]`; `pyproject.toml` pins `pytest>=8,<9` |
| `ast` (stdlib) | 3.12 | the allowlist rule | existing gate already uses it |
| `scripts/suite_shard_tools.py` | repo | `union-check`, `collect-check`, `measure-record` | the committed procedure's tool |

### Supporting
| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| `tests/v6_closing_gate.py`, `tests/v6_closing_packet.py` | repo (Phase 46) | gate grammar and packet quote/derive/sweep machinery | copy-adapt the gate grammar (its `ITEM_IDS` are module-level); import the packet primitives (path-parameterised) |
| `tests/demo3_run_request_builder.py` | repo | `AUTHORIZING_TERMS` (:123), `authorizing_text_problems` (:659) | import |
| `tests/demo3_design_gate.py` | repo | `PREFERENCE_RE` (:238), `AGENT_CONCLUSION_PATTERN` (:240) | import (re-exported by `demo3_run_request_gate.py:226-227` and `v6_closing_gate.py:53-54`) |
| `tests/test_demo2_layer_confinement.py` | repo | `BARE_WORD` (:62), `DISCOVERY_TOKENS` (:55) | import |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Allowlist added beside the denylist | Allowlist replaces the denylist at `record_mutation_problems` | Replacing makes 7 existing direct tests fail (section 1.5), a developer stop; also changes the file's line numbers cited by Phase 47 and 50 records |
| Copy-adapt the Phase 46 gate grammar | Import it | Its checkpoint functions read module-level `ITEM_IDS`, so they cannot serve a different item set without editing Phase 46's certified-by-test module |

**Installation:** none. **Version verification:** `git`-tracked repo code only. No `npm view`/`pip index` applies.

## Package Legitimacy Audit

No external package is installed by this phase. slopcheck was not run because there is nothing to check. Packages removed: none. Packages flagged: none.

## Architecture Patterns

### System Architecture Diagram

```
 plan 51-01: allowlist  --------------------------------------+
   store module (unchanged) --> ast.parse --> allowlist rule --+--> [] on real store
   33 plants (+ "import os") ------------------> non-empty list each
                                                                |
 plans 51-02..04: gate module + gate tests                      |
   QUESTIONS / OPTIONS pinned -> sweeps (PREFERENCE_RE,         |
   AGENT_CONCLUSION, AUTHORIZING_TERMS, BARE_WORD, tokens)      |
   skeleton record (unruled) <- write_skeleton                  |
   gate_problems(text): FAILS on skeleton, PASSES on rehearsed  |
   answered forms (all-accept, all-decline, partial, Other)     |
   CLAUDE.md pin: git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md |
                                                                v
 plans 51-05..06: packet  <-- quotes from sources (slice_quote at a commit)
   FIG lines (figure + source blob id + command) -- re-read by test
   suite figures: "pending" state accepted until records commit
                                                                |
 plan 51-07: review rounds -> 0 Critical; HTST-04 ticked by hand|
   ready-to-freeze record; targeted pass ----------------------+
                                                                v
 plan 51-08 (orchestrator, not an executor)
   STOP 1: developer `!` EMS record 1 -> committed alone  == F (HEAD at the run)
   collect-only (whole + 6) -> collect-check PROBLEMS 0
   shards 1..6 serial, background, junit + txt
   union-check -> PROBLEMS 0 ?
        |yes                                   |no (failed set != 13 V61 ids)
        v                                      v
   STOP 2: EMS record 2 (alone)          D51-06 STOP: record ids as measured
   records commit: measure-record        (measure-record REFUSES, writes nothing)
   JSON + packet suite figures
                                                                |
 plan 51-09 (autonomous: false): orchestrator's AskUserQuestion, ~4 per call
   verbatim answers -> record committed ALONE (R) -> then tracking by hand
```

### Recommended Project Structure
```
tests/
  test_run_service_store_gates.py        # 51-01: APPEND at end only (currently 2495 lines)
  v61_closing_gate.py                    # 51-02..04 helper (not a test file)
  test_v61_closing_gate.py               # 51-02..04
  v61_closing_packet.py                  # 51-05..06 helper (thin; imports v6_closing_packet)
  test_v61_closing_packet.py             # 51-05..06
  suite_shards.json, suite_estimates.json  # rows for each new test_*.py (same commit as the file)
.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/
  51-REVIEW-PACKET.md                    # agent-prepared, holds no ruling
  51-CHECKPOINT-CLOSING-GATE.md          # unruled skeleton until the orchestrator records answers
  51-EMS-RECORD.md                       # Record 1, Record 2 (50-EMS-RECORD.md shape)
  51-RED-OBSERVATIONS.md                 # ledger (F recorded here or in the ready-to-freeze plan)
  51-ITEMS-CHECK.py.txt                  # builds the inventory by code (R50-30)
  51-EMS-CHECK.py.txt, 51-SC4-CHECK.py.txt   # committed checks, run by hand
.planning/suite-runtime/SUITE-MEASURE-PHASE-51.json   # records commit
```

### Pattern 1: additive allowlist beside the denylist
**What:** new function `namespace_allowlist_problems(tree, parents)` returning `(problems, inventory)`; new constants appended at the end of the file; denylist `namespace_binding_problems` and `record_mutation_problems` untouched.
**When to use:** whenever replacing a gate would force changes to existing exact-list assertions.
**Example:** see Code Examples.

### Pattern 2: state-tolerant on-disk check, pure function that fails when unperformed
**What:** Phase 46's `test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it` (`tests/test_v6_closing_gate.py:1249`) passes on both states, while `gate_problems(text)` is a pure function that returns one `not asked` problem per required item on the skeleton and `[]` only on rehearsed answered forms (`test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer`, :953). SC4's "fails while unperformed" is therefore a property of the function over text, not an assertion about the real file.
**Why mandatory here:** the F-suite includes these tests and the checkpoint is performed after F. Any test that asserts the real record is ruled would make the F-suite red with a failed id outside the 13, which is a D51-06 stop.

### Anti-Patterns to Avoid
- **A denylist in the new rule.** Every one of the six families was a missing entry. The new rule lists what is permitted.
- **Scope resolution.** The prototype reads only a node, its parent, and the name of the nearest enclosing `def` (as a label). It never resolves a name to a binding.
- **Inserting code near `:665`/`:675`.** Phase 47's closed-by-record evidence (`47-DEBT-DISPOSITION.md`) and Phase 50 records cite `tests/test_run_service_store_gates.py:17`, `:665`, `:1400`, `:1915`; appending at the end keeps them true.
- **A new test asserting the real checkpoint record is ruled, or the real EMS records are equal.** Both happen after F. The EMS equality check is a committed `.py.txt` run by hand, as `50-EMS-CHECK.py.txt` is.
- **Scratchpad scripts as the enforcing check of a `mitigate` row** (R50-30). Commit as `.py.txt` under the phase dir and cite the committed path.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Quote a source slice at a commit, with exactly-once markers | a new slicer | `v6_closing_packet.slice_quote`, `quote_block`, `find_quote_blocks`, `scannable_text`, `block_problems` | nine review rounds went into them (46-REVIEW-R2..R9) |
| No-ruling and number sweeps | new regexes | `ruling_text_problems`, `assessment_problems`, `unmeasured_number_problems`, `opening_claude_text`; `PREFERENCE_RE`, `AGENT_CONCLUSION_PATTERN`, `builder.authorizing_text_problems`, `confinement.BARE_WORD/DISCOVERY_TOKENS` | the Phase 46 sweeps have load-bearing legs and enumerated escape routes |
| Suite union and failed-set check | a new comparer | `scripts/suite_shard_tools.py union-check`, `collect-check`, `measure-record` | `V61_EXPECTED_FAILED_IDS` is the default of `union_problems` (pinned by `test_the_v61_expected_ids_are_the_thirteen_kept_in_order`) |
| CLAUDE.md "unchanged" over committed trees | `git diff` on the working tree | `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` and blob pins via `demo1a_git_reader` | the working tree carries the developer's uncommitted swap |
| Reading `AskUserQuestion` answers into a record | free-form writing | `apply_answers` grammar (copy-adapt from `v6_closing_gate.py:1008`) | typed text round-trips exactly; free text never maps onto an option |

**Key insight:** every deceptively complex piece (quote slicing, claim sweeps, record grammar) already exists with its review history. The new risk is not building them but wiring them to different items without changing the Phase 46 modules, which are themselves pinned by Phase 46's tests.

## 1. Rule (c) allowlist (D51-01, D51-02)

### 1.1 Where the rule lives and what uses it `[VERIFIED: grep]`
`namespace_binding_problems` is defined at `tests/test_run_service_store_gates.py:675`, called by `record_mutation_problems` at :943, wrapped by the test helper `_namespace_rule_on` at :2258, and monkeypatched by name at :1864/:1870. Command: `grep -rn "namespace_binding_problems" --include=*.py .` (outside this file there is none; the other `test_run_service_*_gates.py` files import only `BANNED_CALLS` and `environment_reads` from it, e.g. `tests/test_run_service_entry_gates.py:52`). The file is not among the certified files of `tests/test_run_service_pins.py` (grep for `store_gates` there is empty). Baseline: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_store_gates.py` printed `109 passed in 2.17s` at HEAD `34ec28210a`.

### 1.2 The exact namespace shapes of the store module today `[VERIFIED: probe_allowlist.py inventory]`
Command that produced the inventory: `./.venv/Scripts/python.exe -B <scratch>/probe_allowlist.py` (scratch path in the Sources section). `git status --porcelain -- src/hayes_verify/run_service_store.py` is empty, so these are the committed bytes.

| Line | Enclosing def | AST shape | Key |
|------|---------------|-----------|-----|
| 206 | `_identity_reaches` | `Assign(targets=[Name namespace], value=Call(Name globals))`, direct child of the def body | n/a |
| 210 | `_identity_reaches` | `Name namespace` Load, `.value` of `Subscript(Constant str)`, that Subscript is `Call.func` | `'_identity_of'` |
| 217 | `_identity_reaches` | same | `'_identity_walk_forms'` |
| 219 | `_identity_reaches` | same | `'_identity_of'` |
| 249 | `_root_outside_named_trees` | `Call(Name globals)` is `.value` of `Subscript(Constant str)`, Subscript is `Call.func` | `'_resolved_location_is_not_local'` |
| 251 | `_root_outside_named_trees` | same | `'_identity_reaches'` |
| 272 | `_root_outside_protected_trees` | same | `'_is_repository_root'` |
| 325 | `_first_refusal` | `Assign` as at 206 | n/a |
| 327 | `_first_refusal` | `Name namespace` Load, `.value` of `Subscript(Name predicate_name)`, `Call.func` | variable `predicate_name` (loop target) |
| 334 | `store_root_refusal` | `Call(Name globals)` `.value` of `Subscript(Constant str)`, `Call.func` | `'_first_refusal'` |

Facts: only `globals` is called (never `vars`/`locals`); no namespace call has an argument; no attribute of a namespace is taken; the name `namespace` is bound exactly twice, both as the sole target of a body-level Assign. R50-27's "keys checked at :206-334" is confirmed. The one non-literal key (:327) is already policed by the existing dispatch-key checks (`_dispatch_problems`, reached from `literal_lookup_problems`), which is why `record_mutation_problems(STORE_MODULE) == []` holds today.

### 1.3 Proposed allowlist rule (scope-free)
Permit exactly two call shapes and one name shape, with a pinned key set; everything else is a problem.

1. **R1.** Any `Name` whose id is `globals`, `vars` or `locals` is the `func` of a `Call` (a bare callee), else a problem. (Closes aliasing `g = globals`.)
2. **R2.** Each such `Call` has no arguments and is exactly one of: (a) `globals()` as the `.value` of a `Subscript` with a `str` `Constant` slice in `LITERAL_KEYS`, the Subscript being the `func` of a `Call`; or (b) `globals()` as the value of an `Assign` with one target, a `Name` equal to `namespace`, the Assign being a direct statement of a `def` body in `BINDER_FUNCTIONS`. Anything else is a problem.
3. **R3.** Every occurrence of the identifier `namespace` is either that Assign's Store target or a Load that is the `.value` of a Subscript that is a `Call.func` in a binder function, whose key is in `LITERAL_KEYS` or is the pinned dynamic site `(_first_refusal, predicate_name)`. Any other binding form of `namespace` (parameter, loop or comprehension target, `with`/`except`/`match` name, `global`/`nonlocal`, def/class name, type parameter, import alias) is counted by the same `_bound_names` walk the existing rule already uses; the total must equal the number of allowlisted Assigns. Any `Attribute` whose `attr` is `namespace` is a problem (class attribute, `self.namespace`).
4. The rule also returns the inventory of allowlisted sites, and the real-module test asserts `inventory == STORE_NAMESPACE_SHAPES` (the ten rows above), so any new site, even a permitted shape, changes the pin and fails until a developer-authorised edit.

The only structural facts the rule reads are the parent of a node and the nearest enclosing `def` name, which is used as a label and to test membership in `BINDER_FUNCTIONS`. It never decides which binding a name refers to, which is what the six denylist rounds got wrong. `[ASSUMED]` that the developer reads "nearest enclosing def name" as not "scope-resolution logic" (A1).

### 1.4 Probe results `[VERIFIED: probe scripts, run in memory, nothing written to the repo]`
(a) **Real store module:** allowlist prototype `[]`; HEAD `namespace_binding_problems` `[]`; P0's `[]`; whole HEAD gate `record_mutation_problems(STORE_MODULE)` `[]`; `_CLEAN_STORE` `[]`.

(b) **What P0 checks** (`git show fa2be5a67d~1:...`, loaded as module `p0_gates`): the denylist of R4 (c), i.e. direct bind once, subscript-only use, no attribute, no argument. P0 has no `_bound_in_class_body` (that is the R50-26 delta at HEAD). Per-plant P0 vs HEAD differences are exactly the five class-attribute plants (P0 0, HEAD 1).

(c) **Plants, each with `import os` prepended** (`python probe_allowlist.py`, section "(c)"). Counts are problem-list lengths:

| Family | Plants (labels from the existing tables) | P0 | HEAD rule (c) | Allowlist | Runtime |
|--------|------------------------------------------|----|---------------|-----------|---------|
| 1 defaults/decorators | `c1_default`, `c1_lambda`, `c1_decorator`, `c1_global`, `c1_nonlocal` (5) | 2-3 | 2-3 | 3 each | none reach `os` as written (plants return the value, not bind `x`) |
| 2 lambdas and PEP 695 | `r2_lambda_default`, `r2_lambda_decorator`, `r2_lambda_kw_default`, `r2_lambda_beside_param`, `r2_lambda_own_default`, `r2_type_param_bound` (6) | 2-3 | 2-3 | 3 each | n/a |
| 3 comprehension targets | `comp_in_body`, `comp_in_nested_default`, `comp_in_type_param_bound`, `comp_reads_through_its_target` (4) | 3 | 3 | 3 each | n/a |
| 4 class bodies | `class_in_f_binds`, `class_in_f_method`, `class_in_f_for_loop`, `class_in_f_import`, `class_load_name`, `class_with_comp_in_f` (6) | 2 | 2 | 3 each | n/a |
| 5 class attributes | `class_attr_folded`, `class_attr_literal`, `class_attr_in_function`, `class_attr_via_self`, `class_attr_values` (5) | **0** | 1 | 3 each | `class_attr_folded`, `class_attr_literal` reach `os` |
| 6 self-key | `selfkey_globals`, `selfkey_globals_folded`, `selfkey_locals`, `selfkey_vars`, `selfkey_name`, `selfkey_in_binder`, `selfkey_in_binder_os_key` (7, new) | **0** | **0** | 2,2,2,2,3,1,1 | `selfkey_globals`, `selfkey_globals_folded`, `selfkey_vars`, `selfkey_name`, `selfkey_in_binder_os_key` reach `os` |

Result: 33 plants, **0 left empty by the allowlist**; the self-key family is the one that both P0 and HEAD give `[]` for, and 5 of its 7 plants reach the real `os` module when executed. Honest limit: for families 1-4 the existing plants return the namespace value rather than binding it to a name, so "reaches os" was only measured where the plant binds `x`; the rule does not depend on it. `selfkey_locals` is non-reaching as written (a function's `locals()` is not the module namespace) and is kept because it must fail.

(d) **Shapes beyond the six families** (allowlist rule alone / whole HEAD gate, problem counts): `g = globals; g()["os"]` 1/3; walrus bind 3/3; annotated bind 3/3; tuple target 3/3; bind inside `if` in a binder 3/2; a second `namespace = globals()` in a non-binder def 3/2; `*namespace` parameter 1/2; `for namespace in ()` 1/2; `with ... as namespace` 1/2. Two shapes are **not** caught by the allowlist alone: `builtins.globals()["os"]` (0/2) and `sys.modules[__name__].__dict__["os"]` (0/3). The whole gate catches both, which is why the allowlist must be added beside the other rules and not replace them. Recommendation: add rule R1b, any `Attribute` with `attr` in `NAMESPACE_CALLS` is a problem, with its own plant (not yet measured, A7).

(e) **Other plant tables:** all 16 `MUTATION_PLANTS` texts that name a namespace function are non-empty under the allowlist; none is empty. Both existing plant tables (`NAMESPACE_SCOPE_ESCAPE_PLANTS`, 21 rows; `NAMESPACE_CLASS_BODY_PLANTS`, 5 rows) are non-empty.

### 1.5 Wiring decision: replacing the denylist breaks existing assertions `[VERIFIED: probe_swap.py]`
Command: `./.venv/Scripts/python.exe -B <scratch>/probe_swap.py` calls every directly-callable test function of the module (23 without parametrization) before and after rebinding `namespace_binding_problems` to the allowlist (in memory). Baseline 0 failing; swapped **7 failing**: `test_a_namespace_bound_in_a_class_body_is_reported`, `test_a_namespace_name_is_resolved_in_its_binding_scope`, `test_every_scope_escape_found_in_review_is_reported_by_rule_c`, `test_the_module_allowlist_rules_are_load_bearing`, `test_the_namespace_scope_rule_is_load_bearing`, `test_the_round_five_rules_are_load_bearing`, `test_the_round_four_rules_are_load_bearing`. The parametrized `test_the_no_delete_gate_fires_on_planted_modules` uses membership (`expected in problems`) and was not part of the 23. Several of these names are selected by the Nyquist baseline evidence (50-15 orchestrator reading 2), so renaming them is not an option, and `test_suite_shard_completeness.py` reports any removed top-level `def test_*`.

Therefore: **wire the allowlist additively** (new function, new tests, call it from a new helper used by new tests only; do not add it to `record_mutation_problems`). The Critical is closed because the store module can no longer use any namespace shape outside the pinned inventory without a test going red. If the developer wants the denylist physically removed, that is a forced assertion change (7+ tests) and a D46-12 stop (Open Question 1). The accepted R5-IN42-02 false positive (R50-25) therefore stays as it is.

### 1.6 Disarm leg sketch (in memory, `monkeypatch` as a fixture parameter only)
Never `with ... as monkeypatch:` (consumption-record sweep, rule (u) at `tests/test_demo1b_consumption_record.py:925`).
```python
def test_the_namespace_allowlist_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    module = sys.modules[__name__]
    for label, source in NAMESPACE_ALLOWLIST_PLANTS:           # 33 rows, "import os\n" prepended
        assert _allowlist_on(source) != [], label
    assert _allowlist_on(_read_store_source()) == []           # real store
    monkeypatch.setattr(module, "NAMESPACE_ALLOWLIST_RULE_ARMED", False)
    for label, source in NAMESPACE_ALLOWLIST_PLANTS:
        assert _allowlist_on(source) == [], label              # disarmed: every plant passes
    monkeypatch.undo()
    # key pin: widening LITERAL_KEYS in memory lets the key-plant pass, narrowing fails the store
    monkeypatch.setattr(module, "STORE_LITERAL_KEYS", STORE_LITERAL_KEYS | {"os"})
    assert _allowlist_on(KEY_PIN_PLANT) == []                  # namespace["os"]() inside _first_refusal
    monkeypatch.undo()
    monkeypatch.setattr(module, "STORE_BINDER_FUNCTIONS", frozenset())
    assert _allowlist_on(_read_store_source()) != []           # binder pin has teeth on the real store
    monkeypatch.undo()
    assert _allowlist_on(KEY_PIN_PLANT) != []                  # restored
```
The probe confirmed: flag cleared gives `[]` for the self-key plant; emptying the binder set turns the real store non-empty; widening the key set to include `"namespace"` does **not** by itself disarm `namespace["namespace"].get(...)` (the shape rule R2/R3 also refuses it), so the key-pin leg must use a called subscript plant such as `namespace["os"]()` inside `_first_refusal`.

### 1.7 Everything else that must not break
- Appended code only; leaves lines 17, 665, 675, 943, 1400, 1864, 1915, 2258 unchanged. `.planning/phases/50-*/50-VERIFICATION.md:114` cites `:943`.
- E501: every line of the appended code is at most 100 columns; no tab and no wide character (`tests/test_lint_line_length_regression.py`, test names at :555, :953).
- The module-level test count grows; shard-6's recorded margin is 61 (section 5). Keep the number of new top-level `def test_*` in this file small (the prototype plan needs about four).
- `src/hayes_verify/run_service_store.py` must stay byte-identical: add `git diff --quiet HEAD -- src/hayes_verify/run_service_store.py` as a plan verify step. HTST-04 is a test-governance requirement; the store is not edited.

## 2. The carried-item inventory (D51-08, D51-13)

**Method.** Sources read at HEAD `34ec28210a`; classification is mine and stated as such. The inventory must be finished **by code**, as Phase 47 did (`47-DEBT-ALL-CHECK.py.txt`, which proves 107 ids), in a committed `51-ITEMS-CHECK.py.txt` that parses the source records and asserts every id appears in the packet. Counts below are what I could establish; an id-level table of 107 DEBT_ALL ids already exists in `47-DEBT-DISPOSITION.md` (Disposition by id) and its post-Phase-47 outcomes are in the Phase 48/49/50 records.

### 2.1 Items already fixed or recorded under a developer ruling (ratify by group, D51-08)

| Group | Items | Source (file:line / commit) | Outcome |
|-------|-------|-----------------------------|---------|
| Gate record, 9 items + ACCEPT + DEBT_ALL | CR45-W2, T-45-62, T-43-63, T-43-64, CR43-07, T-44-119, T-44-120, T-44-118, T-44-136 each "Fix in the next milestone"; ACCEPT "Accept as built"; DEBT_ALL "Fix in the next milestone" | `46-CHECKPOINT-CLOSING-GATE.md` (R `c89791251b`); `REQUIREMENTS.md` traceability | fixed in v6.1: HSEAL-01, HRET-01, HTRM-01, HSTO-01, HSEAL-03, HTST-02 (fixed in part, remainder accepted under D50-06 / T-50-20), HTST-03, HTST-01, HSEAL-05 |
| v6.0 C4 (7) and C5 | WR41-02, WR44-03, CR45R3-W1, W1, W2, W3, W4; Nyquist 7 partial | `.planning/v6.0-CLOSE-RULINGS.md` C4/C5 (`Close, carry them`, `Close, carry it`) | WR41-02 -> HCON-01 (49, `49-HARDENING-RECORD.md`); WR44-03 -> HSEAL-04 (48); CR45R3-W1 -> HRET-02 (49); W1 -> HSEAL-06 (48); W2 -> HSTO-02 (49); W3 -> HGOV-03 (47); **W4 is the developer's own CLAUDE.md swap, not agent work, outside HGATE** (disclose); Nyquist -> HNYQ-01: 41/42 compliant, 33 gaps developer-ruled residuals (`6e198f3740`, `50-CHECKPOINT-NYQ.md`, five "Accept as ruled residuals") |
| Phase 47 | B11 closed by record (T-43-12, T-43-14, T-43-52, R5-IN42-01), GC43-IN-08 fixed (D47-06), HGOV-01 dispatch rule | `47-DEBT-DISPOSITION.md`, `47-RULINGS-EXECUTE.md` (R47-01, R47-02), `.planning/v6.1-DISPATCH-RULE.md` | recorded / fixed |
| Phase 48 | R48-01..R48-13 and the fixes, R48-03 race residue (T-48-07 accept), R48-05 misnomer, R48-06 replay change | `48-RULINGS-PLAN.md`, `48-RULINGS-EXECUTE.md`, `48-VERIFICATION.md:118-170` | fixed / accepted under developer rulings |
| Phase 49 | WR41-02 .git rule, IN41 items, T-43-64, R2-IN42-02, T-43-63, T-45-62, CR45R3-W1, CR45-I1..I5 and the accept rows T-49-02/04/06/25/36/39; R49-03/R49-06 admissions; R50-13 (defect fixed in Phase 50, `eeb2c5a295`, appended at `a3c24ba30a`) | `49-HARDENING-RECORD.md`, `49-RULINGS-EXECUTE.md`, `49-REVIEW-DISPOSITION.md` | fixed or recorded |
| Phase 50 | HTST-04 id map (35 rows, `50-GOVERNANCE-RECORD.md:77-122`), UR44-07 addendum (five accept, two re-pointed), T-50-20/T-50-43 accept rows, XF: all 13 kept (`50-CHECKPOINT-XF.md`, `f36c7e50d6`), EMS records equal | `50-GOVERNANCE-RECORD.md`, `50-CHECKPOINT-XF.md`, `50-RULINGS-EXECUTE.md` | fixed / recorded / developer-kept |

The DEBT_ALL ids owned by 48 (2), 49 (26) and 50 (36) were assigned by `47-DEBT-DISPOSITION.md` (107 ids: 47 closed 4, 47 fixed 1, 48: 2, 49: 26, 50: 36, 51 gate: 35, 51 gate no-owner: 3); their post-phase outcomes are in the three records above. Command: `./.venv/Scripts/python.exe .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-ALL-CHECK.py.txt` printed `PROBLEMS 0` when 47 closed.

### 2.2 Items whose outcome is still open or agent-only (ask singly under D51-08)

| Id(s) | Count | Source (file:line, commit) | Current outcome |
|-------|------:|----------------------------|-----------------|
| R50-27 self-key (open Critical) | 1 | `50-RULINGS-EXECUTE.md` R50-27 (:337); `50-15-SUMMARY.md:249-254` | open until Phase 51 fixes it; then "fixed" (agent-made; recommend its own question) |
| IN48-01..05 | 5 | `48-RULINGS-EXECUTE.md:138-155` (R48-13, developer "Carry to the gate"); `48-VERIFICATION.md:149-154` | carried open by developer ruling; not accepted |
| Alias-reference residue of the WR48-04 pin | 1 | `48-VERIFICATION.md:155-158`; `48-04-SUMMARY.md` | open, agent-recorded |
| Agent readings awaiting the developer in `48-SEAL-PATH-RECORD.md` (D44-14 agreement note; "once" in `test_the_entry_catches_exception_once_and_never_base_exception`; main's outcomes split across two tests) | 3 | `48-VERIFICATION.md:11-12` (deferred item 3) | agent reading, unconfirmed |
| CR49-W1..W5, CR49-I1..I3 | 8 | `49-REVIEW-DISPOSITION.md` Carried debt; `49-VERIFICATION.md:339-372` | carried under the standing 2026-09-17 ruling; "rules on nothing" |
| CR50-I1..I5 | 5 | `50-14-SUMMARY.md:240-249` (R50-16) | carried by developer ruling, not fixed |
| R50-17 stale-entry detection for `CRLF_WORKING_TREE_ALLOWLIST` | 1 | `50-14-SUMMARY.md:248` | carried by developer ruling |
| R50-18 three debugger spellings (`from sys import breakpointhook`, `from builtins import breakpoint`, names held in variables) | 3 | `50-14-SUMMARY.md:250-252` | carried by developer ruling (T-50-106 accept) |
| R50-25-R5-IN42-02 (fail-closed false positive of rule (c)) | 1 | `50-15-SUMMARY.md:253` | accepted as debt by developer ruling R50-25; stays, since the denylist stays |
| CR50R2-W1, CR50R2-I2 (CR50R2-I1 is moot, kept as record) | 2 | `50-15-SUMMARY.md:255-257` (R50-20) | carried by developer ruling |
| CR50R3-W1, I1, I2, I3 | 4 | `50-16-SUMMARY.md:53-70` (R50-28) | carried by developer ruling |
| R50-30 scratch-script rows T-50-114, T-50-115, T-50-122 (50-13/50-14 used the pattern too) | 1 item / 3 rows | `50-16-SUMMARY.md` (R50-30-SCRATCH-ROWS); `50-VERIFICATION.md` human_verification | recorded as governance debt by developer ruling R50-30; scripts exist only in the old session scratchpad and cannot be committed now (they were not kept) |
| DEBT_ALL "51 gate" ids, group B6 (stale prose, superseded figures) | 10 | `47-DEBT-DISPOSITION.md`: CR40-21, CR40-22, CR40R5-07, CR40R5-08, CR40R5-10, CR40R8-01, CR40R8-03, CR40R8-04, "The slowest shard, shard-4, ran 3586.83 s", plus CR40R4-16 (B5) | OPEN, owner "51 gate" (D47-03); nothing was fixed |
| DEBT_ALL "51 gate", group B12 (accepted residuals with a ruling and a pinning test) | 15 | T-43-13/31/34/38/50/54/57/68/72/77/84/86/89, R44-99, R44-105 | T-43-xx: recorded under developer ruling with pin; **R44-99 and R44-105 are orchestrator picks** (full-suite timing) |
| DEBT_ALL "51 gate, no clear owner" (B21, B22) | 3 | CR45R2-I2; "45-07 amended its own commit before any other commit"; "The 45-07 judge waives three Phase 40 binding messages" | OPEN |
| Q11 picks | 8 | section 2.4 | orchestrator picks, to ratify or reopen |

**Question volume.** Singles if D51-08 is applied literally to every row above except B18 (section 2.5) and the 13 T-43-xx in B12 that carry a developer ruling: 1 + 9 + 8 + 17 + (10 + 2 + 3) + 8 = about 58-71 questions, depending on whether the 13 T-43-xx rows are grouped. At four per call that is 15-18 `AskUserQuestion` calls, plus the group ratifications. This is a planning decision, see Open Question 3.

### 2.3 R44-95 delegation text, verbatim, with location
`.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md:1716` (heading `## R44-95, developer message (verbatim)` at :1714; the file was last touched at `be19be222f`; source line 1707 `# Developer delegation for unattended continuation (R44-95)`):

> "go as far as you can, eg. gap phases, unattended using recommended options"

The same file :1722 states how the orchestrator applied it: each decision is recorded "as 'Orchestrator selection under R44-95 (the recommended option)', never as a developer selection."

### 2.4 The eight Q11 picks (D51-12), with source lines in `44-RULINGS-REVIEW.md` `[VERIFIED: sed -n]`
| Pick | What it is | Question at | Selection (verbatim) at |
|------|------------|------------|-------------------------|
| R44-98 (T-44-118, PR44-03) | CPython 3.13+ skips the label-set check | :1777 | :1788 `"Accept; correct the record (Recommended)"` |
| R44-101 (T-44-120, Z5) | CRLF-only change to an LF-committed src file | :1833 | :1846 `"Accept as residual (Recommended)"` |
| R44-102 (T-44-119) | frame and traceback introspection class | :1863 | :1883 `"Widen and narrow the claims (Recommended)"` |
| R44-104 (QR44-01..04) | four Info findings of review round 10 | :1923 | :1946 `"Accept all four; correct the record (Recommended)"` |
| R44-118 (T-44-136, U4) | RAISED residue reachable only through a planted fault | bullet at :2211-2214 (no separate question block) | the bullet itself ("Orchestrator selections under R44-95 (not developer rulings)") |

Notes. (1) QR44-01..04 are four items accepted by **one** selection (R44-104), so four questions quote the same selection four times. (2) R44-118 has no `**Question:**` block in the file, only the bullet; the question text quoted must be what the file holds (state it). (3) Four of the picks map to gate items that the developer later ruled individually "Fix in the next milestone" (T-44-118, T-44-119, T-44-120, T-44-136) and v6.1 then fixed or accepted them (HTST-01..03, HSEAL-05); `v6.0-MILESTONE-AUDIT.md:271-274` records exactly this and that QR44-01..04 "are not individually ruled".

### 2.5 Further agent-only picks (disclosure, not questions, D51-13)
Ten more R44-95 orchestrator selections are in DEBT_ALL, group B18/B12: R44-96 (:1744, selection :1760), R44-97 (:1762, :1775), R44-99 (:1790, :1800), R44-100 (:1819, :1831), R44-103 (:1898, :1910), R44-105 (:1948, :1959), R44-113, R44-114, R44-115 (bullets :2146-2160), R44-119 (bullet :2211-2216). Two more are orchestrator selections under the standing delegation rather than R44-95: CR45R2-W2 and CR45R2-W3 (`45-RULINGS-EXECUTE.md:128-133`, `45-VERIFICATION.md:68`). `47-DEBT-DISPOSITION.md` labels R44-96/97/100/103/113/114/115/119 and CR45R2-W2/W3 "ratify or reopen at the gate, HGATE-01/HGATE-04" (B18). That wording conflicts with D51-13 ("only the eight named"); I follow D51-13 and list these twelve as a disclosure (Open Question 4). The 46 gate already ruled DEBT_ALL "Fix in the next milestone" as a whole, which the packet quotes.

Also disclose (not asked): `R49-03`/`R49-06` admitted four known failures (`49-VERIFICATION.md:273-297`); the Phase 49 and 50 sections of the work were reviewed under the standing unattended ruling, so many Warning/Info dispositions are orchestrator-made.

## 3. Phase 46 precedent `[VERIFIED: file reads]`

- **Packet** `46-REVIEW-PACKET.md` (2162 lines): opening statements (`Prepared by an agent. It rules on nothing.`), a "FIG line" convention (figure + source blob id + reproducing command), quote and derived blocks (`**Quote ...**` / `**Derived from <path> at <commit> by <kind>:<locator>**`), per-item `## § <ITEM>` sections with the question as it will be asked (derived from the gate module), `## Questions as they will be asked` in four calls, and the debt lists.
- **Checkpoint record** `46-CHECKPOINT-CLOSING-GATE.md` (209 lines): header statements (agent-written, only the orchestrator writes a ruling field, committed alone before any tracking write, partial ruling closes only what it covers, never auto-approvable), then per item: `Presented in:`, `Question as asked:`, `Options offered, in order:`, `### Developer Ruling` with `Option selected (verbatim):`, `Free-text notes (verbatim):`, `Provenance:`.
- **Tests.** `tests/test_v6_closing_gate.py` (2037 lines, about 50 tests; helper `tests/v6_closing_gate.py`, 1596 lines) and `tests/test_v6_closing_packet.py` (50 tests, 2835 lines; helper `tests/v6_closing_packet.py`, 2651 lines). Pinned-text test: `test_questions_are_pinned_neutral_and_within_tool_limits` (:190): header at most 12 chars, 2 to 4 labels, last label `Not ruling now` (one pinned exception), **`"(Recommended)" not in text` for every pinned text**, five sweeps via `_text_problems`, two assessment sweeps, and a SHA-256 digest of all rows. Per-sweep load-bearing legs: `test_each_sweep_is_load_bearing_over_pinned_text` (:244).
- **Fails while unperformed, passes only on a relayed answer:** `test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer` (:953): `g.gate_problems(skeleton) == [f"{item}: not asked" ...]` (13 problems), `gate_problems(g.rehearse(name), rehearsal=True) == []` for each complete rehearsed form, and mutated copies (provenance line removed, replaced by agent text, extra line in a ruling body, bad date, missing trigger) each non-empty. The on-disk record is checked by the state-tolerant `test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it` (:1249) and `test_the_committed_record_check_holds_over_a_rehearsed_form` (parametrized, :1255). `checkpoint_state` reads NOT_PERFORMED until a ruling exists (`test_checkpoint_state_is_not_performed_until_a_ruling_exists`, :371).
- **Committed alone.** F-style commit K and ruling commit R: `_ruling_commit_problems` (:1530-1586) requires `_commit_files(R) == {record}` and `_parents(R) == [ledger commit that recorded K]`, returns `[]` while the record at HEAD is still the skeleton, and has a planted real case (`c635466962`). The freeze commit line is read by `g.freeze_commit` (:1328) from the ledger; `test_the_freeze_commit_holds_the_frozen_surface` (:1422) requires the packet and the unruled skeleton at K.
- **CLAUDE.md pin.** `test_claude_md_is_unchanged_over_committed_trees` (:1348): blob equality opening vs freeze, SHA-256 and byte count pins (`g.CLAUDE_COMMITTED_SHA256`, `g.CLAUDE_COMMITTED_BYTES`), with `test_the_claude_md_pin_is_load_bearing` (:1360) planting a real differing commit.
- **No run started:** `test_no_answer_value_starts_a_run` (:2003) + `test_the_no_action_rule_is_load_bearing` (:2030); `test_no_item_collects_run_particulars` (:283).
- **Where the sweep helpers live (CONTEXT said `demo3_run_request_gate.py`):** `AUTHORIZING_TERMS` is `tests/demo3_run_request_builder.py:123`; `PREFERENCE_RE` and `AGENT_CONCLUSION_PATTERN` are defined in `tests/demo3_design_gate.py:238-240` and re-exported at `tests/demo3_run_request_gate.py:226-227` and `tests/v6_closing_gate.py:53-54`; `BARE_WORD`/`DISCOVERY_TOKENS` are `tests/test_demo2_layer_confinement.py:55-62`.
- **Reuse by import vs copy:** import the path-parameterised packet primitives (`slice_quote`, `find_quote_blocks`, `block_problems`, `scannable_text`, `assessment_problems`, `ruling_text_problems`, `unmeasured_number_problems`, `opening_claude_text`, `blob_at`, `earliest_commit_holding`) and the sweep constants. Copy-adapt the checkpoint grammar (`render_checkpoint_skeleton`, `asked_item_problems`, `apply_answers`, `gate_problems`, `rehearse`), because `_item_blocks`, `_skeleton_header` and friends read the module-level `ITEM_IDS`; and Phase 46 hard-codes `TITLE`, `PACKET_OPENING`, `GATE_PATH = "tests/v6_closing_gate.py"` and the paths `46-*` in `v6_closing_packet.py:1500-1502, 630`. Do **not** edit the Phase 46 modules (they are pinned by Phase 46's own tests and by the F-suite). `[ASSUMED]` that a thin `v61_closing_packet.py` can import the primitives without touching Phase 46 code; the plan's first task must probe this by import before committing to the layout (A5).

## 4. Governed suite (HGATE-02, D51-04..07) `[VERIFIED: SUITE-SHARD-PROCEDURE.md, scripts/suite_shard_tools.py]`

**Baseline shape** (`SUITE-MEASURE-PHASE-45.json`, run commit `34b8330f96`, 2026-11-01): collected 8586; shard-1 1 file 46 tests 1653.48 s; shard-2 47 files 1494 / 1405.08 s (2 failed); shard-3 48 / 1151 / 1648.17 s (6 failed); shard-4 49 / 1497 / 1412.84 s (2 failed); shard-5 50 / 1305 / 1276.69 s (1 failed); shard-6 90 / 3093 / 1901.88 s (2 failed, 1 skipped); total 9298.14 s = 2.58 h; 13 failed ids equal to `V61_EXPECTED_FAILED_IDS`. Command that printed it: the `json` one-liner over the file (see Sources).

**Exact sequence** (the orchestrator, one process at a time, each run via `run_in_background`; `$SP` = a Phase 51 scratch directory outside the repo, `$P` = `$SP/pass-1`; never a bare `python`):
1. Preconditions before every collection and shard: `ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0; `git status --porcelain | wc -l` prints N0; `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?` prints 0; `ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"` prints 0; `.pytest-temp` holds no dangling link. N0 will not be 268 by then; record it at the start of 51-08.
2. STOP 1 (developer): the `!` record, section 4.1. The orchestrator writes it verbatim into `51-EMS-RECORD.md` Record 1 and commits it alone. **That commit is F** (HEAD must not move again until after shard 6).
3. Whole-tree collect: `./.venv/Scripts/python.exe -m pytest -q --collect-only -p tests.aa4_suite_netblock > "$P/collect-whole.txt" 2>&1`, then each shard's file list, e.g. `./.venv/Scripts/python.exe -c "import json; m=json.load(open('tests/suite_shards.json')); print(' '.join(m['shards'][0]['files']))"`, then `... collect-only -p tests.aa4_suite_netblock <FILES> > "$P/collect-shard-N.txt"`, then `./.venv/Scripts/python.exe scripts/suite_shard_tools.py collect-check --whole "$P/collect-whole.txt" --shard "$P/collect-shard-1.txt" ... --shard "$P/collect-shard-6.txt"` (needs `PROBLEMS 0`).
4. Six shards serially, order registered in writing before shard 1: `./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml="$P/shard-N.xml" -p tests.aa4_suite_netblock <FILES> > "$P/shard-N.txt" 2>&1`, timeout 7200000 ms, background. No selection flag, no `--basetemp` flag (the pinned `pyproject.toml` `addopts = "--basetemp=.pytest-temp"` applies and `.pytest-temp/` is git-ignored, `.gitignore:9`). Read each summary line from the file, never from an exit code (a shard exits non-zero by design: it contains failing known ids).
5. `./.venv/Scripts/python.exe scripts/suite_shard_tools.py union-check --whole "$P/collect-whole.txt" --run "$P/shard-1.txt" ... --run "$P/shard-6.txt"` (needs `PROBLEMS 0`).
6. STOP 2 (developer): the same `!` command; record 2, committed alone (a records commit after F, allowed by D51-04/D51-05).
7. Records commit (the measurement record and the packet's suite figures): `git show F:tests/suite_shards.json > "$SP/manifest-pass-1.json"`, then `./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest "$SP/manifest-pass-1.json" --whole "$P/collect-whole.txt" --run "$P/shard-1.txt" ... --run "$P/shard-6.txt" --run-commit <F 40 hex> --run-order "shard-1,shard-2,shard-3,shard-4,shard-5,shard-6" --measured-on <YYYY-MM-DD> --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json`. **Do not pass `--write-manifest`** (Phase 45 did not: `tests/suite_shards.json` still says 7227 collected; writing it would edit a pinned file after F, A4).

**Record shape** (`measurement_record`, `scripts/suite_shard_tools.py:550-601`): keys `record_kind`, `schema_version`, `phase`, `measured_on`, `procedure`, `ceiling_seconds` (3600), `known_failed_ids` (`sorted(V61_EXPECTED_FAILED_IDS)`), `under_counted_files` (hard-coded 3 `tests/test_demo3_debt_*.py` files), `runs[...]` (pass, run_commit, run_order, collect_only{source, collected, output_sha256}, shards[name, files, collected, passed, failed, skipped, seconds, summary_line, output_sha256], failed_ids, collected_total, shards_at_or_over_ceiling), `measured_pass`, `unsharded_collected`, `statements`. **`--phase` defaults to "40"; pass `--phase 51`.**

**How failed ids are compared.** `union_problems` (`:457-495`) requires: the union of the six runs equals the whole-tree id set, no overlap, `failed == set(V61_EXPECTED_FAILED_IDS)` (message `failed set differs: unexpected [...] absent [...]`), no error id, no skip outside the one known id, no xfail/xpass id. Both `union-check` and `measure-record` use it.

**Mismatch handling trap (D51-06).** `measure-record` prints `REFUSED union check: ...`, exits 1 and **writes nothing** when the failed set differs. D51-06's "the record shows the ids as measured" therefore cannot come from `measure-record`. Plan a hand-written `51-SUITE-MISMATCH.md` quoting the `union-check` output and `summarize --run <shard-N.txt>` for each shard, committed after the stop is raised and before the developer is asked. The orchestrator must not edit `V61_EXPECTED_FAILED_IDS` or the list in `tests/test_suite_shard_six_tools.py:494`.

**Ceiling trap (D51-07).** A shard at or over 3600 s makes `measure-record` print `CEILING shard-N`, exit 1, **write the record anyway**, and skip the manifest. That exit 1 is not a failure here; it is reported as measured. Read the printed lines (`RECORD pass 1 collected N`, `CEILING ...`), not the exit code. Current manifest ceiling: shard-4 recorded 3586.83 s in the manifest (Phase 40 numbers), which `test_every_measured_shard_is_under_the_sixty_minute_ceiling` reads; the Phase 45 live figures are lower.

**New test files and the manifest.** `measure-record` refuses unless the shards' files equal the manifest's file set, and `tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` fails for an unassigned `tests/test_*.py`. Every new `tests/test_v61_*.py` therefore needs a row in `tests/suite_shards.json` and an estimate row in `tests/suite_estimates.json` in the same commit (precedent: `34e1bef397` added `tests/test_v6_closing_packet.py` to shard-6 and an estimate row). The D5 rule: "the shard with the lowest recorded seconds among the shards that have room, the lowest index on a tie". Measured now (`probe_floor.py`; manifest recorded vs AST floor): shard-6 recorded 1735, floor 1674, **margin 61**, seconds 2923.06 (lightest); shard-1 margin 38, 2992.53; shard-3 margin 400, 3074.73; shard-5 margin 499, 3241.42; shard-2 margin 735, 3296.49; shard-4 margin 601, 3586.83. `tests/test_run_service_store_gates.py` is in shard-6. A file whose AST floor exceeds the margin of shard-6 (and shard-1) goes to shard-3. The gate test file (about 50-60 functions) will not fit in shard-6 after 51-01 consumes some margin. Recompute at 51-02 time with the committed floor script. Both JSON files are under `tests/`, so the plan must list them as permitted paths (Q7).

### 4.1 The EMS `!` record command (prepare text only; no agent runs it, none touches the tree)
Shape from `50-EMS-RECORD.md` (Record 2, which ran without the Git Bash start-up crash). Text for the developer to type after `!`, one line:
```
git --no-optional-locks -C 'C:\temp\standars\ems' rev-parse HEAD; git --no-optional-locks -C 'C:\temp\standars\ems' rev-parse --abbrev-ref HEAD; git --no-optional-locks -C 'C:\temp\standars\ems' status --porcelain | wc -l
```
It prints three lines: a 40-hex HEAD, a branch name, a decimal count of porcelain lines. Phase 50 printed `953901077f2a04fb3c7e335dfce392ca89950d3e`, `feature/ems-aa3-archive-applicability-authority`, `118` on both records. If the output is the Git Bash `add_item ... errno 1` crash, nothing ran: the orchestrator records that the attempt printed only the crash and asks for a second attempt (as 50-EMS-RECORD.md does). The orchestrator writes the command exactly as the developer ran it and the printed lines exactly as printed. The comparison script is a committed `.py.txt` shaped like `50-EMS-CHECK.py.txt` (reads the record file only, names no sibling path).

## 5. Trap inventory for the new files `[VERIFIED: grep and reads]`

| # | Trap | Evidence | What the plan must do |
|---|------|----------|-----------------------|
| 1 | **Crash-matrix `run_service_*` name lists (R45-04).** | Triggered by a new `src/hayes_verify/run_service_*.py` or similar module name. Phase 51 adds none; the allowlist goes into an existing test file. | Add a verify step `git diff --quiet HEAD -- src` and name no new file `test_run_service_*`. |
| 2 | **`.gitignore` is a pinned population path.** | Any edit fails the DEMO-1A reconciliation pin (memory; also template rule 4 and `v6.1-DISPATCH-RULE.md` "Always forbidden"). | Never list `.gitignore` as a permitted path. `.pytest-temp/` is already ignored at `.gitignore:9`. |
| 3 | **Consumption-record sweep.** | `tests/test_demo1b_consumption_record.py:1197` `test_no_test_writes_the_real_consumption_record` scans **every** `tests/**/*.py` string constant: `"CONSUMPTION" + ".json"` and `"AUDIT" + ".md"` anywhere (`:670-671, 691, 892, 1150`), and `"demo1b-" + "riskmvp-"` outside four homes (`:672-690`). Rule (u) at :925 bans `monkeypatch` bound by anything but a parameter, so no `with ... as monkeypatch:`. | The packet and gate modules cite `.planning/v6.0-MILESTONE-AUDIT.md` and `v4.1-MILESTONE-AUDIT.md`-style paths: build those strings by concatenation (`"AUDIT" + ".md"`) in any `tests/*.py`. Packet `.md` files are not swept by this test. Run this one test file after the new files exist (about 38 s). |
| 4 | **E501 / line-length regression gate.** | `tests/test_lint_line_length_regression.py:555, 628, 670, 953`: every tracked `.py` in `src/` and `tests/` at most 100 columns except the pinned single-token carve-out sets; no tab or wide character. Memory: ruff-clean long string literals go red only in the full suite. | All new Python lines at most 100 columns, ASCII only. Run that test file after lint. Lint only the files edited (`ruff check <file>`; never `--fix`, never repo-wide). |
| 5 | **Phase 15 discovery-token collision.** | `tests/test_demo2_layer_confinement.py:55-62` tokens (`applicability` + `_state`, `run_` + `evaluation`, ...) and the bare word `sup` + `ported`; applies to `src` modules and to pinned gate texts. | No new `src` module (HTST-04 is test-only), so only gate and question texts matter: sweep them before pinning (trap 1 of the gate plans). |
| 6 | **Credential sweep over every tracked and untracked path.** | `tests/test_aa4_suite_credential_sweep.py:351`; surface includes `.planning/`. Patterns are token prefixes with 36+ payload characters and PEM header/footer pairs. | Quoting the prefix `ghp_` in prose is safe; never quote a payload. Do not point an in-repo `--basetemp` elsewhere; check `.pytest-temp` for dangling junctions before bisecting a whole-repo walker failure. |
| 7 | **Partition test floor.** | `tests/test_suite_shard_partition.py:392` `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`; margins above. | New tests in `test_run_service_store_gates.py` (shard-6) must number fewer than 61 minus anything else added there; new files by the D5 rule with rows committed with the file. |
| 8 | **`test_suite_shard_completeness.py` standing check.** | `removed_tests` over every `.py` under `tests/` and `scripts/` from opening commit `409ceff8a2` to HEAD (`tests/test_suite_shard_completeness.py:661-720`). | Additive only; no removed or renamed `def test_*`. |
| 9 | **Names beginning `aa4_` / `test_aa4_`.** | `tests/test_aa4_suite_lint.py` and `test_aa4_suite_offline.py` derive an exact surface from those prefixes. | Name files `v61_*` / `test_v61_*`. |
| 10 | **DEMO-0 provenance reads the live EMS HEAD.** | Two of the 13 known failures (`tests/test_demo0_summary.py`) exist for this reason (memory; D51-05). | Take EMS records 1 and 2; disclose a difference; run `tests/test_demo0_summary.py` alone before the governed pass. |
| 11 | **CLAUDE.md citation pins.** | Memory: CLAUDE.md is line-number-cited from 03-RESEARCH.md; the working copy carries an uncommitted developer swap (porcelain shows ` M CLAUDE.md`). | Never edit, stage or revert it; compare committed trees only (section 6). |
| 12 | **Tracking helpers.** | Memory and guard hook: `state.*`, `roadmap.*`, `phase.complete`, `requirements.mark-complete` are unreliable and denied. | Hand-written tracking, each followed by a diff against `git show HEAD:`; STATE.md committed with plain `git commit --`. |
| 13 | **`"(Recommended)"` in pinned text.** | `tests/test_v6_closing_gate.py:217-218` asserts it appears in no pinned text; `PREFERENCE_RE = (?i)recommend|prefer(?!ence\.)|suggest|advis` also matches the word "Recommended". | D51-12 requires quoting the orchestrator selections verbatim, and several contain "(Recommended)" (R44-98, R44-101, R44-102, R44-104). See Open Question 2. |
| 14 | **A test in the F-suite that needs a post-F artefact.** | Section 3, Pattern 2. | State-tolerant checks only; the packet's suite figures accept a "pending" form before the records commit and must equal the committed record after it. |
| 15 | **Pinned file set.** | `tests/suite_shards.json`, `tests/suite_estimates.json` are pinned/signed (CR40R4-17, template rule 4). | List them as permitted paths in each plan that adds a test file; edits to existing rows are a developer stop. |
| 16 | **`scripts/` edit has no permitted-path route** (`v6.1-DISPATCH-RULE.md` agent reading). | Only committed `.py.txt` check scripts under the phase dir are planned. | Do not edit `scripts/suite_shard_tools.py`. |

Which existing tests a new gate/packet test file and packet `.md` must satisfy: `test_no_test_writes_the_real_consumption_record` and `test_the_real_record_sweep_fires_on_planted_sources`; `test_no_tracked_python_file_carries_an_over_length_line` and `test_the_swept_surfaces_contain_no_tab_or_wide_character`; `test_every_test_file_is_assigned_to_exactly_one_shard` and the recorded-count test; `test_no_real_credential_or_key_material_in_the_repository`; `test_the_opening_commit_is_in_history_and_holds_the_watched_trees`; the Phase 15 token sweep for any pinned text; the Phase 46 tests keep passing because nothing in Phase 46 is edited.

## 6. SC4 `[VERIFIED: command run]`
`git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md; echo SC4_EXIT=$?` printed `SC4_EXIT=0` at HEAD `34ec28210a`. `1e84ed5e89` resolves to `1e84ed5e898910dccc3bcb19511db861d0011ad7` ("docs: start milestone v6.1 DEMO-4 Hardening"). The committed blob at HEAD and at `1e84ed5e89` is identical: SHA-256 `615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`, 9477 bytes (`git show HEAD:CLAUDE.md | sha256sum`, `| wc -c`). Last touch of CLAUDE.md: `de26f2aedd`. The working tree copy differs (the developer's uncommitted swap); that command never reads it. Pin these two constants in the v6.1 gate module as Phase 46 pinned its own.

## Common Pitfalls

### Pitfall 1: "replace" forces assertion changes
**What goes wrong:** swapping the call at :943 breaks 7 tests; executors then edit assertions to turn them green. **Why:** exact-list assertions on denylist messages. **How to avoid:** additive wiring, plus a plan verify step that `git diff -U0 -- tests/test_run_service_store_gates.py | grep -c '^-[^-]'` prints 0 (the 50-15 Task 1 precedent). **Warning signs:** any diff line starting with `-`.

### Pitfall 2: executors substitute an ImportError for RED
**What goes wrong:** moving the function away "proves" nothing fires. **How to avoid:** name per-plant RED observation as a hard acceptance condition; the RED run is a stub returning `[]` against the committed plants, recorded in the ledger. In-memory disarm leg `test_<rule>_is_load_bearing` is the developer-confirmed substitute for on-disk disarm edits (the classifier denies those).

### Pitfall 3: the suite at F is red because of Phase 51's own tests
**What goes wrong:** a test asserting a ruled checkpoint, equal EMS records, or a filled packet figure fails at F. **How to avoid:** Pattern 2; rehearse every answered form in memory before the developer is asked (all accept, all decline, partial, Other with free text).

### Pitfall 4: pinned gate text trips the phase's own sweeps
**What goes wrong:** "Recommended", "approved", "may proceed", "supported" in a question. **How to avoid:** run `_text_problems` and `_assessing_problems` over each text before pinning; keep header at most 12 chars.

### Pitfall 5: ordering of the record steps
**What goes wrong:** verifying before committing the answers, or committing the record with another file. **How to avoid:** write the answers, commit the record alone (explicit path, never an argument-less `--files`; memory: that swept five other-phase files into history in Phase 16), then verify, then tracking.

### Pitfall 6: the guard denies `../ems`-shaped literals in a Bash command
**What goes wrong:** a check that names the sibling tree is denied (R47-01, R48-08). **How to avoid:** run those checks from committed script files.

### Pitfall 7: Windows Git Bash start-up crash
Exit 5 with `add_item` means nothing ran. Confirm the output file after each background launch; relaunch or use PowerShell. Memory: intermittent.

### Pitfall 8: porcelain count drift
N0 is 268 before this research file. Record it at the start of each plan and require the same number before every run and after every commit; executors leave untracked scratch files (compare the full porcelain after every executor).

## Code Examples

### Allowlist prototype (measured; ASCII, under 100 columns)
```python
# Source: probe_allowlist.py, this research; to be appended at the END of
# tests/test_run_service_store_gates.py (D51-01, D51-02). Pins below are the section 1.2 table.
NAMESPACE_ALLOWLIST_RULE_ARMED = True
STORE_BINDER_FUNCTIONS: Final[frozenset[str]] = frozenset({"_identity_reaches", "_first_refusal"})
STORE_LITERAL_KEYS: Final[frozenset[str]] = frozenset({
    "_identity_of", "_identity_walk_forms", "_resolved_location_is_not_local",
    "_identity_reaches", "_is_repository_root", "_first_refusal",
})
STORE_DYNAMIC_SITES: Final[frozenset[tuple[str, str]]] = frozenset({("_first_refusal", "predicate_name")})


def namespace_allowlist_problems(tree, parents):
    """Returns (problems, inventory). Reads a node, its parent and the nearest def's name only."""
    if not NAMESPACE_ALLOWLIST_RULE_ARMED:
        return [], []
    problems, inventory, binds = [], [], 0

    def enclosing_def(node):
        cur = parents.get(node)
        while cur is not None and not isinstance(cur, (ast.FunctionDef, ast.AsyncFunctionDef)):
            cur = parents.get(cur)
        return cur

    def called_subscript(sub):
        up = parents.get(sub)
        return isinstance(up, ast.Call) and up.func is sub and isinstance(sub.ctx, ast.Load)

    def key_ok(sub, fn_name):
        sl = sub.slice
        if isinstance(sl, ast.Constant) and isinstance(sl.value, str):
            return sl.value in STORE_LITERAL_KEYS
        return isinstance(sl, ast.Name) and (fn_name, sl.id) in STORE_DYNAMIC_SITES

    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id in NAMESPACE_CALLS:           # R1
            up = parents.get(node)
            if not (isinstance(up, ast.Call) and up.func is node):
                problems.append(f"namespace function used other than as a callee: {node.id}")
        if _is_namespace_call(node):                                             # R2
            fn = enclosing_def(node)
            name = fn.name if fn is not None else None
            up = parents.get(node)
            if node.args or node.keywords:
                problems.append(f"namespace call with an argument: {node.func.id}")
            elif (isinstance(up, ast.Subscript) and up.value is node and node.func.id == "globals"
                  and called_subscript(up) and isinstance(up.slice, ast.Constant)
                  and key_ok(up, name)):
                inventory.append((name, "call-subscript", repr(up.slice.value)))
            elif (isinstance(up, ast.Assign) and up.value is node and node.func.id == "globals"
                  and len(up.targets) == 1 and isinstance(up.targets[0], ast.Name)
                  and up.targets[0].id == "namespace" and fn is not None
                  and name in STORE_BINDER_FUNCTIONS and up in fn.body):
                binds += 1
                inventory.append((name, "bind", "namespace"))
            else:
                problems.append("namespace call outside the allowlisted shapes")
    bound = 0
    for node in ast.walk(tree):                                                  # R3
        bound += _bound_names(node).count("namespace")
        if isinstance(node, ast.Attribute) and node.attr == "namespace":
            problems.append("attribute named namespace")
        if isinstance(node, ast.Name) and node.id == "namespace" and isinstance(node.ctx, ast.Load):
            up, fn = parents.get(node), enclosing_def(node)
            name = fn.name if fn is not None else None
            if (isinstance(up, ast.Subscript) and up.value is node and called_subscript(up)
                    and name in STORE_BINDER_FUNCTIONS and key_ok(up, name)):
                key = up.slice.value if isinstance(up.slice, ast.Constant) else up.slice.id
                inventory.append((name, "name-subscript", repr(key)))
            else:
                problems.append("namespace name used outside the allowlisted shapes: namespace")
    if bound != binds:
        problems.append(f"namespace bound {bound} times, {binds} allowlisted")
    return sorted(set(problems)), sorted(inventory, key=lambda row: tuple(map(str, row)))
```
Notes: `_bound_names` here is the file's existing helper (:643); the probe's copy also counted def/class/type-parameter names (`FunctionDef`, `ClassDef`, `TypeVar`, `ParamSpec`, `TypeVarTuple`) which the existing helper does not, so the plan must either extend the walk locally or add those cases inside the new function (the `class namespace:`/`def namespace():` and PEP 695 `def f[namespace]()` bindings; measured only through the probe's copy). The prototype omits R1b (`Attribute` named `globals`/`vars`/`locals`), recommended in 1.4(d).

### In-memory plant run with `import os` prepended
```python
def _allowlist_on(source: str) -> list[str]:
    tree = ast.parse(source)
    return namespace_allowlist_problems(tree, _parents(tree))[0]

def test_every_namespace_escape_family_is_refused_by_the_allowlist() -> None:
    for label, source in NAMESPACE_ALLOWLIST_PLANTS:
        assert _allowlist_on("import os\n" + source) != [], label
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| Rule (c) denylist of shapes (Phase 42 `eac963013e` on) | P0 revert + class-body rule (R50-25/26), self-key open | 2026-11-07 | six escape families in six rounds; allowlist replaces whack-a-mole |
| Phase 46 one-gate-one-packet with nine review rounds | same machinery, reused by import | v6.0 | keep review rounds before F (gate-plan trap 4) |

**Deprecated/outdated:** `EXPECTED_FAILED_IDS` alias is kept equal to `V61_EXPECTED_FAILED_IDS` by `test_the_v61_expected_ids_are_the_thirteen_kept_in_order`; use `V61_EXPECTED_FAILED_IDS`.

## 7. Validation Architecture

(`.planning/config.json` has no `nyquist_validation` key, so the section is included; no `security_enforcement` key either.)

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2, Python 3.12.10 |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]`: `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_store_gates.py` (109 passed in 2.17 s at HEAD) |
| Full suite command | six serial shards per `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` (about 2.6 h), background only |

### Phase Requirements to Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|--------------|
| HTST-04 | store uses exactly the 10 pinned namespace sites; `[]` on the real module | unit | `... tests/test_run_service_store_gates.py -k allowlist` is **forbidden in shard runs** but fine for a task-level run: use node ids `tests/test_run_service_store_gates.py::test_the_store_uses_exactly_the_pinned_namespace_shapes` | Wave 0 (51-01) |
| HTST-04 | all 33 plants (six families, `import os` prepended) non-empty | unit | `...::test_every_namespace_escape_family_is_refused_by_the_allowlist` | Wave 0 (51-01) |
| HTST-04 | allowlist load-bearing in memory | unit | `...::test_the_namespace_allowlist_is_load_bearing` | Wave 0 (51-01) |
| HTST-04 | store source byte-unchanged | command | `git diff --quiet HEAD -- src/hayes_verify/run_service_store.py; echo EXIT=$?` -> 0 | n/a |
| HGATE-01 | packet exists, agent-prepared, every item quoted, every figure names a command, no ruling | unit | `tests/test_v61_closing_packet.py::test_the_committed_packet_passes_every_sweep` (+ items check) | Wave 0 (51-05/06) |
| HGATE-01 | inventory complete by code | script | `./.venv/Scripts/python.exe .planning/phases/51-.../51-ITEMS-CHECK.py.txt` -> `PROBLEMS 0`, `--self-test` | Wave 0 (51-06) |
| HGATE-02 | six shards at one frozen commit; failed ids equal 13 | script + record | `... suite_shard_tools.py union-check ...` -> `PROBLEMS 0`; `measure-record ... --phase 51` -> `RECORD pass 1 collected N` | run at 51-08 |
| HGATE-02 | record judged | unit | `tests/test_v61_closing_packet.py::test_the_suite_figures_equal_the_measurement_record` (state-tolerant: pending or equal) | Wave 0 |
| HGATE-02 | EMS records 1 and 2 | script | `./.venv/Scripts/python.exe .planning/phases/51-.../51-EMS-CHECK.py.txt` -> `RECORDS EQUAL` or a disclosed `RECORDS DIFFER` | 51-08 |
| HGATE-03 | each of the 8 picks is its own question, quoted verbatim, labelled R44-95 | unit | `tests/test_v61_closing_gate.py::test_the_q11_questions_quote_their_source_verbatim` | Wave 0 (51-02) |
| HGATE-04 | gate fails on skeleton, passes only on rehearsed relayed answers; partial closes only named items | unit | `tests/test_v61_closing_gate.py::test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer` | Wave 0 (51-03) |
| HGATE-04 | record committed alone | unit | `...::test_the_ruling_commit_follows_the_freeze_ledger_commit` (state-tolerant, returns `[]` on the skeleton) | Wave 0 (51-04) |
| SC4 | CLAUDE.md unchanged over committed trees | unit + command | `...::test_claude_md_is_unchanged_over_committed_trees`; `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md; echo $?` -> 0 | Wave 0 (51-04) |
| HGATE-04 | no answer starts a run | unit | `...::test_no_answer_value_starts_a_run` | Wave 0 (51-04) |

(The test names are proposals for the planner; the names are not yet in the tree.)

### Sampling Rate
- **Per task commit:** the named node ids of that task, plus `tests/test_run_service_store_gates.py` whole (2 s) for 51-01.
- **Per wave merge:** the new gate and packet test files whole, `tests/test_demo1b_consumption_record.py` (about 38 s), `tests/test_lint_line_length_regression.py`, `tests/test_suite_shard_partition.py`, `tests/test_suite_shard_completeness.py`; Phase 46 files `tests/test_v6_closing_gate.py`, `tests/test_v6_closing_packet.py` (they must stay green). Anything over a minute is backgrounded, one pytest process at a time.
- **Phase gate:** the governed six-shard suite at F, failed ids equal to the 13, before `/gsd-verify-work`.

### Wave 0 Gaps
- [ ] `tests/test_run_service_store_gates.py` additions (51-01): constants, `namespace_allowlist_problems`, plants table, three tests.
- [ ] `tests/v61_closing_gate.py`, `tests/test_v61_closing_gate.py` (51-02..04) with shard and estimate rows.
- [ ] `tests/v61_closing_packet.py`, `tests/test_v61_closing_packet.py` (51-05..06).
- [ ] `51-ITEMS-CHECK.py.txt`, `51-EMS-CHECK.py.txt`, `51-SC4-CHECK.py.txt` (committed checks; R50-30).
- [ ] Framework install: none.

## 8. Proposed plan breakdown (D51-04; permitted paths per Q7)

All plans serial; every `src/` path is forbidden except none (no plan edits `src/`). `.gitignore`, `pyproject.toml`, any `conftest.py`, `tests/__init__.py`, `generated/`, `contracts/`, `scripts/`, the EMS sibling tree, CLAUDE.md and `tests/demo3_run_request_draft.py` are never permitted.

| Plan | Wave | Content | Permitted paths (`## Permitted paths (v6.1 dispatch rule)`) | Autonomous |
|------|------|---------|-------|-----------|
| 51-01 | 1 | rule-(c) allowlist, 33 plants, RED stub observation, in-memory disarm legs; ledger | `tests/test_run_service_store_gates.py` (append at end); `.planning/phases/51-.../51-RED-OBSERVATIONS.md` | yes |
| 51-02 | 2 | gate module: item set (singles, groups, Q11 eight), questions/options, sweeps, pinned digest | `tests/v61_closing_gate.py`, `tests/test_v61_closing_gate.py`, `tests/suite_shards.json`, `tests/suite_estimates.json` | yes |
| 51-03 | 3 | record grammar, skeleton, `apply_answers`, `rehearse`, `gate_problems` and the in-memory rehearsal over all four answered forms | same four files | yes |
| 51-04 | 4 | CLAUDE.md pin (SHA-256 `615e609a...`, 9477 bytes, opening `1e84ed5e89`), no-run test, ruling-commit-alone test, write the unruled skeleton `51-CHECKPOINT-CLOSING-GATE.md` | same four files + the record path | yes |
| 51-05 | 5 | packet module (imports Phase 46 primitives), sweeps, FIG lines, suite-figure pending state | `tests/v61_closing_packet.py`, `tests/test_v61_closing_packet.py`, shard/estimate rows | yes |
| 51-06 | 6 | packet content (section 2 inventory by code, disclosures incl. W4/CLAUDE.md swap, ten further R44-95 picks), render and bind byte for byte | packet `.md`, `51-ITEMS-CHECK.py.txt`, the two test files | yes |
| 51-07 | 7 | review rounds close at 0 Critical (gap plans if a Critical), HTST-04 ticked by hand with derivation (D51-03), estimate rows current, targeted pass, run-order registration, rehearsal green | `.planning/REQUIREMENTS.md` (hand tick), phase docs; no `tests/` unless a gap plan lists it | yes |
| 51-08 | 8 | STOP 1 EMS record 1 (= F), collect-check, six shards, union-check, STOP 2 EMS record 2, records commit (`SUITE-MEASURE-PHASE-51.json` + packet suite figures); mismatch path D51-06 | `.planning/suite-runtime/SUITE-MEASURE-PHASE-51.json`, `51-EMS-RECORD.md`, the packet `.md`; orchestrator-run (D40-16) | **no** |
| 51-09 | 9 | blocking `checkpoint:human-verify`, `gate="blocking"`, never auto-approved; orchestrator asks in calls of four, writes answers verbatim, commits the record alone (R) | `51-CHECKPOINT-CLOSING-GATE.md` only | **no** |

After R: tracking by hand (ROADMAP Phase 51, STATE, REQUIREMENTS HGATE-01..04 with derivations), each followed by a diff against `git show HEAD:`; the roadmap/state helpers are not used. HGATE ticks cannot precede R.

Ordering constraints: F is the EMS-record-1 commit, which must come after 51-07; the HTST-04 tick commit (51-07) precedes the packet's final render so the packet can quote it; nothing is committed between the first and last shard; after F only EMS record 2 and the records commit land; the checkpoint is last.

## Open Questions

1. **Replace or add?** D51-01 says "replaces rule (c)'s shape denylist".
   - Known: replacing in place breaks 7 direct tests (section 1.5), a forced change to existing assertions and so a stop under D46-12; additive wiring closes the Critical with no assertion change.
   - Unclear: whether the developer wants the denylist physically removed.
   - Recommendation: the orchestrator asks one question before dispatching 51-01: "Add the allowlist beside the denylist (no existing assertion changes)" vs "Remove the denylist and re-point the 7+ tests". Plan the additive route if no answer.
2. **Quoting selections that contain "(Recommended)".** D51-12 requires each Q11 question to quote the selection verbatim; the Phase 46 gate bans the substring in all pinned text and `PREFERENCE_RE` matches "Recommend".
   - Recommendation: pin the quote as a delimited span checked byte-equal to the source slice by `slice_quote`, exempt that span from `PREFERENCE_RE` and the `(Recommended)` assertion only, and give the exemption an in-memory disarm leg. Alternative: the question names the packet section and the developer reads the quote there (weaker reading of D51-12). Needs the orchestrator's decision; it is a gate-plan trap 1 case.
3. **Question volume.** Literal D51-08 gives about 58-71 single questions (section 2.2), 15-18 calls.
   - Recommendation: the orchestrator confirms the budget, or rules that a question naming every id of one source family (for example CR50-I1..I5) still satisfies "its own question" (a ruling covers only what the question names). Otherwise plan 18 calls.
4. **B18 and CR45R2-W2/W3.** `47-DEBT-DISPOSITION.md` routes these twelve to "ratify or reopen at the gate", D51-13 says disclosure only.
   - Recommendation: disclosure in the packet and inclusion in the group ratify for Phase 44/45 DEBT_ALL; confirm with the orchestrator.
5. **R50-30 scripts.** T-50-114, T-50-115, T-50-122 name scratchpad scripts (`p50-15-p0-region.py`, `p50-15-asserts.py`, `p50-15-append.py`) that this research did not find in the repository. The packet can only quote the row and the open state; the question is "accept as recorded" or "fix later". Do not recreate the scripts: a new script cannot prove what the old one measured.
6. **Does the judge for the Phase 51 measurement record live in a test written before F?** Recommendation yes (pure function plus state-tolerant on-disk test in the packet test file), so the records commit adds no test file. If the developer prefers the Phase 45 shape (judge committed with the record), that is a new test file after F and breaks D51-04's "only a records commit".

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | Reading the nearest enclosing `def` name (as a label and for binder membership) is not "scope-resolution logic" under D51-01 | 1.3 | rule would be redesigned without the binder pin (key pin and shape rule alone still close all six families, per the probe) |
| A2 | Additive wiring satisfies D51-01's word "replaces" | 1.5 | developer wants removal: 7+ tests change (stop) |
| A3 | About 71 singles is acceptable gate volume | 2.2 | gate becomes unwieldy; regrouping needed |
| A4 | `measure-record` is run without `--write-manifest` (Phase 45 did not write the manifest: it still reads 7227 collected) | 4 | otherwise `tests/suite_shards.json` changes after F |
| A5 | A thin `v61_closing_packet.py` can import `v6_closing_packet` primitives without editing Phase 46 code | 3 | the packet module must be a copy (about 2600 lines) |
| A6 | F is the commit holding EMS record 1 | 8 | a separate ledger commit would break "HEAD does not move" |
| A7 | An `Attribute` named `globals`/`vars`/`locals` rule closes `builtins.globals()` (not measured) | 1.4(d) | one more plant/round |
| A8 | The D5 shard numbers (margins 61/38/400/...) still hold when 51-02 runs | 4 | recompute with the committed floor script |
| A9 | `_bound_names` extended to def, class and type-parameter names is needed for the allowlist's `bound` count | Code Examples | a plant such as `class namespace: ...` slips the count; the probe's local copy covered it |

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| venv Python | everything | yes | 3.12.10 | none (never bare `python`) |
| pytest | tests, suite | yes | 8.4.2 | none |
| git | SC4, packet quotes, F | yes | present | none |
| EMS sibling repo (developer `!`) | D51-05 | not probed (agents must not touch it) | n/a | developer supplies the output |
| A running pytest process | single-process rule | none running (`ps -W | grep -i venv | grep -ic "pytho[n]"` printed 0) | n/a | n/a |
| Network / GitHub | not used | n/a | n/a | none needed |

**Missing dependencies with no fallback:** none. **Note:** Git Bash start-up crash is intermittent (memory); use PowerShell or relaunch.

## Security Domain

`security_enforcement` is absent from `.planning/config.json`, so it is treated as enabled. This phase has no network, credential or crypto surface.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | none |
| V3 Session Management | no | none |
| V4 Access Control | partial | CLAUDE.md Scope: no run, no push, no dispatch; named tests `test_no_answer_value_starts_a_run`, and `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` |
| V5 Input Validation | yes | the record grammar (`apply_answers` refuses what it cannot store; `test_apply_answers_refuses_what_it_cannot_store` precedent); AST allowlist rejects unlisted shapes |
| V6 Cryptography | no | SHA-256 for pins only, via `hashlib`; never hand-rolled |

### Known Threat Patterns
| Pattern | STRIDE | Standard Mitigation (must name an executable check, CLAUDE.md) |
|---------|--------|-----------------------------------------------------------------|
| Agent-authored or inferred developer ruling | Spoofing/Repudiation | `gate_problems` rehearsed forms; `test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer`; the blocking checkpoint itself (a human-verify gate, never auto-approvable) |
| Record committed with other files | Tampering | `test_the_ruling_commit_follows_the_freeze_ledger_commit` |
| Namespace escape to `os` in the store | Tampering/Elevation | `test_every_namespace_escape_family_is_refused_by_the_allowlist`, `test_the_store_uses_exactly_the_pinned_namespace_shapes` |
| Mitigation row names a scratchpad script | Repudiation | R50-30: committed `.py.txt` only; the plan-checker verifies the path exists |
| Silent re-run or list edit on a failed-id mismatch | Tampering | `union-check` output committed as measured; `git diff --quiet HEAD -- scripts/suite_shard_tools.py` and the unchanged `test_the_v61_expected_ids_are_the_thirteen_kept_in_order` |
| Wrong-repository analysis | Tampering | `./.venv/Scripts/python.exe` only (T-1-28); `hayes_verify.__file__` check |

## Project Constraints (from CLAUDE.md)

Read from `git show HEAD:CLAUDE.md` (committed copy) and the loaded project instructions.
- Every `mitigate` threat row names the executable check (test function, schema constraint, command) or carries `accept` with a rationale; a gate a plan describes must be created by a task in that plan; the plan-checker must verify the named check exists.
- A `checkpoint:human-verify` is never satisfied by agent-authored text and never auto-approvable; if not performed, the record says it was not performed; a partial ruling closes only the part ruled on.
- Python is always `./.venv/Scripts/python.exe`; never `git clean`, `reset`, `stash`, `checkout --`; never `ruff check --fix` or repo-wide ruff; lint only the files a task edits.
- No live run, live evidence acquisition, result persistence, GitHub App use against the target, workflow dispatch, push, merge or binding activation. The v4.1 DEMO-1B amendment applies to v4.1 only and v6.1 is fixture-only (start ruling Q2).
- Anti-patterns: substitute `./.venv/Scripts/python.exe` when a workflow hands out bare `python`; scope code review explicitly (do not trust the git-diff fallback); use absolute paths in verification commands (bash cwd persists across calls).
- The working-tree CLAUDE.md differs from HEAD (developer's swap): never edit, stage or revert it.

## Sources

### Primary (HIGH confidence, files read and commands run in this session)
- `.planning/phases/51-.../51-CONTEXT.md`, `51-DISCUSSION-LOG.md`; `.planning/REQUIREMENTS.md` (HGATE-01..04, HTST-04, HXF-02, traceability); `.planning/ROADMAP.md` Phase 51 (:2252); `.planning/v6.1-MILESTONE-START-RULINGS.md` (Q1-Q13); `.planning/v6.1-DISPATCH-RULE.md`; `.planning/v6.0-CLOSE-RULINGS.md`.
- `tests/test_run_service_store_gates.py` (:119-151, :284-300, :410-430, :600-780, :900-960, :1120-1170, :1625-1850, :1870-2495); `src/hayes_verify/run_service_store.py` (:195-336); `git show fa2be5a67d~1:tests/test_run_service_store_gates.py` (saved as `p0_store_gates.py` in the scratch directory).
- `50-RULINGS-EXECUTE.md` R50-14, R50-25..R50-30; `50-VERIFICATION.md`; `50-14/15/16-SUMMARY.md` carry sections; `50-GOVERNANCE-RECORD.md`; `50-EMS-RECORD.md`, `50-EMS-CHECK.py.txt`; `50-CHECKPOINT-NYQ.md`.
- `47-DEBT-DISPOSITION.md`, `47-CONTEXT.md` D47-02..04, `47-RULINGS-EXECUTE.md`; `48-VERIFICATION.md`, `48-RULINGS-EXECUTE.md` R48-13; `49-REVIEW-DISPOSITION.md`, `49-VERIFICATION.md`, `49-HARDENING-RECORD.md`.
- `44-RULINGS-REVIEW.md` (:1707-1723, :1744-1960, :2146-2216); `45-RULINGS-EXECUTE.md:128-133`; `v6.0-MILESTONE-AUDIT.md:262-305, 340-352`; `46-CHECKPOINT-CLOSING-GATE.md`, `46-REVIEW-PACKET.md` (structure and § DEBT_ALL).
- `tests/v6_closing_gate.py`, `tests/test_v6_closing_gate.py`, `tests/v6_closing_packet.py`, `tests/test_v6_closing_packet.py`, `tests/demo3_run_request_builder.py:123`, `tests/demo3_design_gate.py:238-240`, `tests/test_demo2_layer_confinement.py:55-62`.
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, `SUITE-MEASURE-PHASE-45.json`, `scripts/suite_shard_tools.py` (:457-495, :550-601, :696-928), `tests/test_suite_shard_six_tools.py:494-562`, `tests/test_suite_shard_partition.py`, `tests/test_suite_shard_completeness*.py`, `tests/suite_shards.json`, `tests/suite_estimates.json`.
- `tests/test_demo1b_consumption_record.py`, `tests/test_lint_line_length_regression.py`, `tests/test_aa4_suite_credential_sweep.py`, `tests/test_aa4_suite_lint.py`; `pyproject.toml`; `.planning/config.json`.
- Commands run: `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` (exit 0); `git show HEAD:CLAUDE.md | sha256sum`; `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_store_gates.py` (109 passed in 2.17s).
- Probe scripts (scratch, **not committed; any script a `mitigate` row will rely on must be committed under the phase directory as `.py.txt`, R50-30**): `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/44309676-396b-4e3e-9cd1-4ceef9e60d2c/scratchpad/probe_allowlist.py`, `probe_swap.py`, `probe_plants_all.py`, `probe_floor.py`, `p0_store_gates.py`. A scratchpad path does not count as an enforcing check.

### Secondary (MEDIUM)
- Auto-memory notes for the traps (basetemp, consumption sweep, gate-plan traps 1-4, Git Bash crash, tracking helpers). Each trap above was re-confirmed against the file it names.

### Tertiary (LOW)
- None. No web source was used; no library documentation was needed.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH, nothing new is installed.
- Rule (c) design and probes: HIGH for the measured results; MEDIUM that the prototype's bound-name counting is complete (A9).
- Item inventory: HIGH at group and source level, MEDIUM on exact counts (58-71) until `51-ITEMS-CHECK.py.txt` computes them.
- Governed suite: HIGH (procedure, tool and record read from the files; Phase 45 figures measured).
- Plan breakdown: MEDIUM (a proposal; Open Questions 1-4 can change it).

**Research date:** 2026-11-07
**Valid until:** until the next commit that touches `tests/suite_shards.json`, `tests/test_run_service_store_gates.py` or the Phase 47-50 records (about 7 days; the shard margins in section 4 must be re-measured at 51-02).
