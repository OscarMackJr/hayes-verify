---
phase: 20-read-only-reconciliation-of-origin-main
plan: 03
subsystem: testing
tags: [git, reflog, read-only-proof, provenance, pytest, demo1a, origin-main, governance]

requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "plan 20-01's four-verb demo1a_git_reader, the 289-row record and its schema; plan 20-02's writer refusals, citation resolution and ruling-claim sweep"
  - phase: 19-outputs-tooling-guarantees-the-terminal-gate
    provides: "assert_reach_only_sanctioned_subprocess_readers and its network-violator non-vacuity leg"
  - phase: 15-authority-resolution-discovery
    provides: "the two interpreter-binding detector functions this phase's sweep imports by basename"
provides:
  - three independent read-only evidence layers for RECON-02, each observed going red
  - the record's read_only_proof block: coverage codes, typed facts, enforcing tests, and the five unprovable cases
  - an authored limits statement that names every case the layers cannot prove, schema-required beside the layers
  - the Phase 20 interpreter-binding sweep (T-1-28), observed firing on an injected line
affects: [20-04, 20-05, 20-06, 20-07, 20-08, 20-09, 20-10, phase-21, phase-22, phase-27]

actuals:
  tokens: 23555
  tasks: 3
  commits: 4
  plan_head_before: 766623c09797c5d2c26c575a1e9af510a0ff4f67

tech-stack:
  added: []
  patterns:
    - "Read a reflog as a plain file rather than widening a proven verb allowlist to reach it"
    - "Absence of evidence is a red carrying a named reason, never a vacuous pass"
    - "Count only violations: a number that reflog expiry would move is not a finding"
    - "Import a shared detector by basename rather than writing a second regex, which can only drift toward passing"
    - "Measure a pre-registered scan surface with the real detector before trusting any report about it"

key-files:
  created:
    - src/hayes_verify/demo1a_readonly_proof.py
    - tests/test_demo1a_readonly_proof.py
    - tests/test_demo1a_phase_governance.py
    - docs/demo1a/DEMO_1A_RECONCILIATION_NARRATIVE.json
  modified:
    - src/hayes_verify/demo1a_reconciliation.py
    - schemas/demo1a_reconciliation_record.schema.json
    - docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-RED-OBSERVATIONS.md

key-decisions:
  - "The strong layer measures both facts independently rather than deriving reachability from merge-base equality: the implication holds, but a record stating only the implication would be one measurement wearing the clothes of two"
  - "An unresolvable movement target fails closed and counts as beyond the merge base: a commit lost to garbage collection is not evidence that the movement stayed in bounds"
  - "The reflog parser returns no identity field at all, and the schema's reflog_entry closes the object, so a name or email is unrepresentable rather than merely absent"
  - "The moderate layer records no count of conforming in-bounds movements, because reflog expiry would move it and turn a healthy record red for a reason that is not a finding"
  - "20-RESEARCH.md's nine offending lines are pinned by equality, not containment, so the one documented exclusion cannot widen into a blind spot"
  - "This plan's one test-name deviation was taken against the plan rather than against the repository's pinned lint exemption sets"

patterns-established:
  - "A layer's covers, facts and enforcing tests travel with its verdict, so a reader gets the scope of a claim beside the claim"
  - "A disclosure is schema-required next to the thing it qualifies: read_only_proof cannot validate without its statement"
  - "A byte-scan self-exclusion is proven non-load-bearing by scanning the excluded file anyway and asserting it is clean"

requirements-completed: [RECON-02]

coverage:
  - id: D1
    description: "Strong layer: the merge base of HEAD and ee9aa25545 is still c10105fd7f, no origin-only commit is reachable from HEAD, and the 83-commit walk agrees with git rev-list"
    requirement: "RECON-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_merge_base_with_origin_main_is_still_the_pinned_commit"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_no_origin_main_only_commit_is_reachable_from_head"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_origin_only_walk_agrees_with_git_rev_list"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_strong_layer_holds_on_a_throwaway_baseline_and_goes_red_on_an_origin_merge"
        status: pass
    human_judgment: false
  - id: D2
    description: "Ref layer: refs/remotes/origin/main still resolves to the pinned commit and its newest reflog entry is still the 2026-08-27 fast-forward fetch; a moved ref and a missing reflog each go red"
    requirement: "RECON-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_ref_layer_goes_red_when_the_ref_moves"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_ref_layer_goes_red_when_its_reflog_is_missing"
        status: pass
    human_judgment: false
  - id: D3
    description: "Moderate layer: no HEAD reflog entry names the origin commits by sha, abbreviation or subject, and no movement naming origin main ends beyond the merge base; four RED controls plus the adjacency edge that holds exactly at it"
    requirement: "RECON-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_no_head_reflog_entry_names_origin_main_or_an_origin_only_commit"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_every_head_reflog_movement_naming_origin_main_ends_at_or_before_the_merge_base"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_moderate_layer_goes_red_on_a_checkout_of_an_origin_only_commit"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_moderate_layer_goes_red_on_a_cherry_pick_with_an_unedited_subject"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_moderate_layer_goes_red_on_a_pull_of_origin_main_beyond_the_merge_base"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_a_pull_ending_exactly_at_the_merge_base_holds"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_moderate_layer_goes_red_when_the_head_reflog_is_missing"
        status: pass
    human_judgment: false
  - id: D4
    description: "The record carries read_only_proof with all three layers holding, 83 origin-only commits, the five unprovable cases, and a statement naming each; the strong layer never claims cherry-pick coverage and every cited enforcing test is defined"
    requirement: "RECON-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_committed_record_carries_a_holding_read_only_proof"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_strong_layer_never_claims_cherry_pick_coverage"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_every_layer_names_only_defined_enforcing_tests"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_record_discloses_every_unprovable_case"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_read_only_proof_limits_statement_names_each_unprovable_case"
        status: pass
    human_judgment: false
  - id: D5
    description: "The narrative loader refuses a missing file, unparseable JSON, an undeclared slug, an absent slug and a block under eighty characters; the schema rejects a read_only_proof missing unprovable, carrying an unknown layer, an extra key, or an identity field on a reflog entry"
    requirement: "RECON-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_narrative_loader_refuses_missing_unknown_and_empty_blocks"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_schema_rejects_a_malformed_read_only_proof"
        status: pass
    human_judgment: false
  - id: D6
    description: "No reflog identity enters the record, read at test time from the real reflog line; and the proof module reaches subprocess only through demo1a_git_reader, with a network-violator non-vacuity leg"
    requirement: "RECON-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_no_reflog_identity_enters_the_record"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_proof_module_reaches_subprocess_only_through_the_git_reader"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_readonly_proof.py#test_the_proof_reach_check_fires_on_a_network_violator"
        status: pass
    human_judgment: false
  - id: D7
    description: "T-1-28: every Phase 20 document and demo1a test module is swept for an unbound interpreter, the sweep is observed firing on an injected line, and 20-RESEARCH.md's nine offending lines are pinned by equality"
    requirement: "RECON-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_phase_governance.py#test_no_phase_twenty_document_or_test_invokes_a_bare_python"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase_governance.py#test_every_phase_twenty_plan_is_reached_by_the_scanner"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase_governance.py#test_the_excluded_research_document_offends_only_on_its_pinned_lines"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase_governance.py#test_the_bare_python_sweep_fires_on_an_injected_line"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase_governance.py#test_this_file_is_the_only_byte_scan_exclusion"
        status: pass
    human_judgment: false
  - id: D8
    description: "Whether three layers plus five disclosed unprovable cases is the RIGHT evidence set for RECON-02 -- that is, whether the disclosure is complete"
    verification: []
    human_judgment: true
    rationale: "Completeness of a disclosure is not a mechanical property. Every test here checks that the five declared cases are present, consistent between the structured list and the prose, and not silently dropped; none of them can tell whether a sixth unprovable case exists that nobody thought of. The layers were designed against D20-15 and the RESEARCH Pitfall 3 correction, and a reviewer who finds a sixth case should add it rather than assume the five are exhaustive. No agent may record that review."

duration: 40 min
completed: 2026-09-15
status: complete
---

# Phase 20 Plan 03: The Read-Only Proof and Its Written Limits Summary

**Three independent evidence layers -- merge-base reachability, the ref and its newest reflog entry, and the HEAD reflog -- each observed going red on a real violation before its green result was believed, with the five cases none of them can prove disclosed both as structured codes and as authored prose the schema refuses to omit.**

## Performance

- **Duration:** 40 min (first plan commit 2026-09-15T23:17:42-04:00 to SUMMARY write)
- **Tasks:** 3 of 3
- **Files created:** 4 - **modified:** 4
- **Longest single step:** the DEMO-0 regression, 1349.55s (22:29)

## Accomplishments

- `demo1a_readonly_proof` ships RECON-02's named check as three layers that each state what they cover, carry typed facts, and name the tests that enforce them. All three hold live: merge base `c10105fd7f`, 0 of 83 origin-only commits reachable from HEAD, the ref at `ee9aa25545` with its pinned 2026-08-27 fetch entry, and four zero-valued reflog violation counts.
- **Every layer was observed red.** Two uncaught runs outside pytest, both exiting 1: the moderate layer on a synthetic HEAD reflog naming an origin-only commit (`sha_field_hits` 1, the other three facts 0 -- it discriminates rather than failing wholesale), and the strong layer on a throwaway repository where an origin-only commit is genuinely merged (baseline holds, then 2 reachable and a different merge base). Seven more RED controls live in the test file.
- **Absence is a red, not a pass.** A missing HEAD reflog and a missing ref reflog each return `holds: false` with reason `REFLOG_UNAVAILABLE`. A deleted reflog is exactly what an operation-then-cleanup leaves behind, so treating it as innocence would invert the check.
- **The disclosure is structural, not decorative.** `read_only_proof` cannot validate without its `statement`, the statement is asserted to name all five unprovable cases, and `_semantic_contradictions` re-checks that the record's `unprovable` list and every layer's `covers` still equal the module's own.
- **RESEARCH Pitfall 3 corrected in shipped code.** A cherry-pick's reflog message carries the source commit's *subject*, not its object id, so cherry-pick coverage is attributed to the reflog layer alone and the strong layer is asserted never to claim it.
- T-1-28 closed for this phase by an executable sweep over 23 files, observed firing on injected lines, importing the two shipped detectors rather than writing a second regex.
- 35 new tests; the 1133-test DEMO-0 regression still green at exactly its prior count.

## Measured against the pre-registration

Every figure below was measured by the orchestrator or the planner **before** this plan ran. Nothing was tuned toward a prediction.

| Figure | Pre-registered | Measured | |
|---|---|---|---|
| Merge base of HEAD and origin | `c10105fd7f86c09882089fe1b98e28a910d6f544` | same | match |
| Origin-only commits | 83 | 83 | match |
| Origin-only walk vs `git rev-list` | equal as sets | equal | match |
| `refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` | same | match |
| Its newest reflog entry (old / new / timestamp / message) | `19e7188c12` / `ee9aa25545` / `1787850572 -0400` / `fetch origin main: fast-forward` | same | match |
| HEAD reflog entries naming an origin sha | 0 | 0 | match |
| HEAD reflog `cherry-pick` entries | 0 | 0 (`subject_hits` 0) | match |
| `origin main` movements beyond the merge base | 0 | 0 | match |
| `20-RESEARCH.md` offending lines | 336, 660-667 (nine) | `[336, 660, 661, 662, 663, 664, 665, 666, 667]` | match |
| Every other Phase 20 document and demo1a test | 0 | 0 | match |
| Record counts after regeneration | 289 / 282-7 / 219-19-3-38-10 / judged 2 | same | match |

The HEAD reflog line count was **deliberately not pinned**. The plan called it "a growing number, never pinned"; it read 1425 when the orchestrator measured it and 1431 when this plan started, because this plan's own commits grow it. The layer asserts properties, not the total.

## Task Commits

1. **Task 1 RED: the test file, before the module existed** - `af3ef8b06e` (test)
2. **Task 1 GREEN: the three evidence layers** - `46701f8406` (feat)
3. **Task 2: the proof and its limits enter the record** - `6bb7a473aa` (feat)
4. **Task 3: the Phase 20 interpreter-binding sweep** - `a9d3cf7289` (test)

`commits: 4` is measured, not narrated: `git rev-list --count 766623c097..HEAD` at SUMMARY-write time, against the base recorded on disk before the first commit.

## Files Created/Modified

- `src/hayes_verify/demo1a_readonly_proof.py` - the three layers, reflog parsing, the origin-only walk, and the proof block. Imports no `subprocess` and no network module; reaches a subprocess only through `demo1a_git_reader`
- `tests/test_demo1a_readonly_proof.py` - 29 tests: live pins, nine RED controls, the throwaway-repository builder and its refusal, and Task 2's eight record-level checks
- `tests/test_demo1a_phase_governance.py` - 6 tests: the T-1-28 sweep, its scope assertions, its non-vacuity leg, and its self-exclusion proof
- `docs/demo1a/DEMO_1A_RECONCILIATION_NARRATIVE.json` - the authored `read-only-proof-limits` block, 2019 characters
- `src/hayes_verify/demo1a_reconciliation.py` - `NARRATIVE_PATH`, `NARRATIVE_BLOCK_SLUGS`, `NARRATIVE_MINIMUM_LENGTH`, `load_narrative`; `build_record` gains the `read_only_proof` root key; `_semantic_contradictions` gains two checks
- `schemas/demo1a_reconciliation_record.schema.json` - nine new `$defs`, `additionalProperties: false` at every level, `read_only_proof` a required root key
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` - regenerated: +80 lines, 0 removed, every pinned count unchanged
- `20-RED-OBSERVATIONS.md` - the plan 20-03 section, append-only, `REMOVED 0`

## Decisions Made

- **Both strong-layer facts are measured, not one derived from the other.** Merge-base equality does logically imply the reachability count is zero. A record stating only the implication would be one measurement presented as two, so the 83 ancestry checks are run and recorded separately.
- **An unresolvable movement target fails closed.** If a reflog movement entry names a commit that no longer resolves, `_ends_at_or_before_merge_base` returns False and the entry counts as beyond the merge base. A commit lost to garbage collection is not evidence that the movement stayed in bounds, and the conservative direction is the only safe one for a governance check.
- **Identity is unrepresentable, not merely absent.** `parse_reflog_line` returns four keys and never an identity; the schema's `reflog_entry` closes the object to exactly those four. Two independent guarantees, because the parser could be changed and the schema could be changed, but not silently both.
- **No count of conforming movements.** The three historical `pull --ff-only origin main` entries are not counted anywhere. Counting them would produce a figure that drops when reflog entries expire, which is a false red rather than a finding.
- **The research document's exclusion is pinned by equality.** `test_the_excluded_research_document_offends_only_on_its_pinned_lines` asserts the offending line numbers **equal** the pinned tuple, so a new unbound instruction added to that file lands on an unpinned line and fails. The exclusion buys the historical table amnesty; it does not buy the file a blind spot.

## Deviations from Plan

### 1. [Rule 3 - Blocking] The plan's literal test name exceeds this repository's line-length contract

- **Found during:** Task 1, writing the test file.
- **Issue:** the plan names the throwaway strong-layer test
  `test_the_strong_layer_holds_on_the_throwaway_baseline_and_goes_red_when_an_origin_only_commit_is_merged`.
  That identifier is 103 characters, so its own `def` line is 108 columns -- an E501 violation. A `def` line cannot be wrapped: Python requires the name on the same physical line.
- **Why the obvious workarounds are wrong here:** `tests/test_lint_line_length_regression.py` pins its exemption classes by exact identity -- `_PINNED_SINGLE_TOKEN_CARVE_OUT_COUNT == 16` and three irreducible signatures pinned by exact form. Adding a carve-out to admit a test name would edit a set that exists precisely to stop the exemption list from growing quietly. A `# noqa` would satisfy ruff and still fail that gate, which computes over-length lines itself.
- **Fix:** shortened to `test_the_strong_layer_holds_on_a_throwaway_baseline_and_goes_red_on_an_origin_merge` (88-column `def` line). Both legs the plan's name describes are in the test, and `LAYER_ENFORCING_TESTS` cites the shortened form, so `test_every_layer_names_only_defined_enforcing_tests` still resolves.
- **Recorded in code:** a comment at the constant and a docstring on the test both name the plan's spelling and the reason.

### 2. [Disclosure - tooling, not a RED defect] `gsd_run check tdd-red-evidence` was not run

- **What the dispatch said:** the gate parses `node --test` TAP output, which pytest never emits, so it returns `INVALID_RED` / `zero_tests_discovered` on a valid pytest RED; plans 20-01 and 20-02 both hit this and correctly declined to fabricate TAP.
- **What I did:** followed that instruction and did not invoke the gate on this plan. I am stating that plainly rather than implying a verdict I did not obtain: the gate's result for plan 20-03 is **not recorded, because the gate was not run**, not because it passed.
- **What was recorded instead:** the real RED evidence, verbatim, in `20-RED-OBSERVATIONS.md` -- the pytest run (`1 error in 0.38s`, ImportError on the named module, captured outside the repository) and the two uncaught non-vacuity runs that both exited 1.
- **No TAP was synthesized.** Hand-writing `not ok 1 - <test name>` would forge exactly the artifact the gate exists to verify.

### 3. [Disclosure] The pytest RED for Task 1 is an absent-module RED, and is labelled as the weakest evidence

- Task 1's RED was obtained by holding the module file outside the repository while the test file was written and committed, so the failure is the genuine absence of the surface under test rather than a stub written to fail. That is honest, but it proves only that the tests name something that did not exist.
- The load-bearing evidence is the two uncaught runs against the *implemented* module, run before any green result was believed. `20-RED-OBSERVATIONS.md` says so in those words rather than leaving a reader to infer it.

### 4. [Disclosure] Task 1 was split into a RED and a GREEN commit

- The dispatch requires RED -> GREEN for a `tdd="true"` task; Task 1's `<acceptance_criteria>` says `git show --name-status --format= HEAD` lists exactly its three files, which assumes one commit. Plan 20-02 met the same tension the same way.
- The **union** of `af3ef8b06e` and `46701f8406` is exactly the three planned files and nothing else -- verified and recorded. Tasks 2 and 3 are single commits listing exactly their planned five and one files.

### 5. [Rule 3 - Blocking, minor] Four lint findings fixed by hand before staging

`FURB188` (a conditional suffix strip, replaced with `removesuffix`), `SIM102` (nested `if`, combined -- which also made the ancestry call short-circuit so only entries naming `origin main` cost a git invocation), and two `FLY002` (a joined string, replaced with an f-string that keeps the fragments split). Lint was scoped to the files each task edits (override 2); no repo-wide check and no `--fix` was run.

### 6. [Disclosure] Task 3's scan surface is larger than the plan's pre-registration, and was measured rather than assumed

- The plan pre-registered the surface on 2026-09-15, when only `20-RESEARCH.md` and `20-01-PLAN.md` existed. It now covers 23 files, including both SUMMARY documents, the RED-observations record, the mutation ledger and five demo1a test modules.
- The orchestrator flagged a possible finding in the SUMMARY documents, then retracted it as a false positive of a crude substring scan and explicitly declined to supply counts, because two attempted regexes both disagreed with the plan's own pre-registration.
- **I measured it with the shipped detectors**, imported by basename, before writing the sweep: `20-RESEARCH.md` offends on exactly `[336, 660, 661, 662, 663, 664, 665, 666, 667]` and **every other scanned file offends on zero lines**. That reproduces the plan's pre-registration exactly.
- **Nothing was narrowed.** No detector was weakened, no glob was tightened, no blanket exclusion was added. The single byte-scan exclusion is this sweep's own file, and `test_this_file_is_the_only_byte_scan_exclusion` scans that file anyway and asserts it is clean -- so the exclusion is provably not hiding anything today.
- For the record, line 336 is ordinary prose that places a slash-bearing token directly after the language's name; the shared detector reads that as a command-shaped argument. It is a false positive of a detector that is not this plan's to tune, so it is pinned as-is.

### 7. [Deliberate non-execution] No tracking helper was called and `.planning/STATE.md` was not touched

- The generic dispatch criteria ask for STATE.md and ROADMAP progress updates. Hard constraint 8 and plan override 10 forbid exactly that: no `state.*`, `roadmap.*` or `requirements.*` helper, no STATE.md edit, no REQUIREMENTS.md checkbox.
- I followed the plan. `.planning/STATE.md`, `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` are untouched by this plan. `requirements-completed: [RECON-02]` above is this plan's own frontmatter copied verbatim as the template requires, and it does **not** mean the RECON-02 checkbox should be ticked -- the orchestrator does phase tracking by hand at phase close.
- `.planning/WINDOWS.md` was also left alone: this plan produced no stub, no skipped test and no unrun verify, so it has no entry to add, and the file is a shared cross-phase register this plan does not authorize touching.

---

**Total deviations:** 1 plan-versus-repository conflict resolved in the repository's favour (Rule 3), 4 disclosures, 1 auto-fixed lint conformance (Rule 3), 1 deliberate non-execution of a generic dispatch criterion under a binding constraint.
**Impact on plan:** no scope creep; no pin was moved; no measured figure was adjusted; no detector, glob or exclusion was weakened.

## Known Stubs

None. Every symbol in the plan's artifact table exists and is exercised by a named test, and every `mitigate` row in the plan's threat register names a check that now exists:

| Threat | Enforcing check, as shipped |
|---|---|
| T-20-24 | the three strong-layer live tests plus `test_the_strong_layer_holds_on_a_throwaway_baseline_and_goes_red_on_an_origin_merge` |
| T-20-25 | `test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`, `test_the_ref_layer_goes_red_when_the_ref_moves`, `test_the_ref_layer_goes_red_when_its_reflog_is_missing` |
| T-20-26 | the two moderate-layer live tests plus four RED controls and the adjacency-edge test |
| T-20-27 | `test_the_strong_layer_never_claims_cherry_pick_coverage`, `test_the_record_discloses_every_unprovable_case`, `test_the_read_only_proof_limits_statement_names_each_unprovable_case`, `test_every_layer_names_only_defined_enforcing_tests` |
| T-20-28 | `test_the_throwaway_git_helper_refuses_this_repository_root` (raises before `subprocess.run`, proven by a monkeypatched failure hook) and the post-run ref check |
| T-20-29 | `test_the_proof_module_reaches_subprocess_only_through_the_git_reader` with `test_the_proof_reach_check_fires_on_a_network_violator`; the reader's allowlist still prints the four verbs |
| T-20-30 | `test_no_reflog_identity_enters_the_record`, plus the schema's closed `reflog_entry` and its negative control inside `test_the_schema_rejects_a_malformed_read_only_proof` |
| T-20-31 | the five tests in `tests/test_demo1a_phase_governance.py` |
| T-20-32 | `test_no_demo1a_module_carries_a_phase_fifteen_signature_token` and `test_the_demo1a_modules_do_not_perturb_phase_fifteen_component_discovery`, both green, plus the 1133-test DEMO-0 regression |
| T-20-35 | porcelain comparison and `git show --name-status` per commit, both recorded below |

T-20-33 and T-20-34 are `accept` rows (a sibling worktree's fetch, and reflog expiry). Both are disclosed in the record: expiry as `REFLOG_EXPIRY_OR_DELETION`, and a moved ref as the red the ref layer is designed to produce.

## Threat Flags

None. This plan adds no network endpoint, no auth path and no schema at a trust boundary. Its only new external interaction is reading two reflog **files**, which adds no git verb: `demo1a_git_reader`'s allowlist still prints exactly `['cat-file', 'for-each-ref', 'merge-base', 'rev-parse']`.

## Verification

| Check | Result |
|---|---|
| Task 1 RED (`tests/test_demo1a_readonly_proof.py`, module held outside the tree) | **1 error in 0.38s**, ImportError on the named module |
| Task 1 GREEN (same file) | **21 passed in 21.69s**, 0 FAILED/ERROR |
| Task 1 RED control - moderate layer, uncaught | `HOLDS False`, `sha_field_hits 1`, others 0, `EXIT=1` |
| Task 1 RED control - strong layer, uncaught | baseline holds, after merge `2` reachable, `EXIT=1` |
| Task 1 verify B (live proof one-liner) | `STRONG/REF/MODERATE all True`, `ALL True`, `ONLY 83`, `EXIT=0` |
| Task 2 (`_readonly_proof` + `_reconciliation` + `_reconciliation_schema`) | **105 passed in 167.70s**, 0 FAILED/ERROR |
| Task 2 acceptance one-liner | three `True` layers, `ALL True N 83`, `UNPROVABLE 5`, `STRONG_CP False` |
| DEMO-0 regression (`test_demo0_*.py` + portfolio gate, override 6) | **1133 passed in 1349.55s (22:29)**, 0 FAILED/ERROR - identical count to plans 20-01 and 20-02 |
| Task 3 sweep (`tests/test_demo1a_phase_governance.py`) | **6 passed in 0.20s** |
| Task 3 acceptance one-liner | `RESEARCH [336, 660, 661, 662, 663, 664, 665, 666, 667]`, `INJECTED 1` |
| Task 3 scan surface | 23 files reached; all ten plans present; both SUMMARYs present |
| Record regeneration | `BUILD_EXIT=0`, `--summary-only` `EXIT=0`, `git diff --numstat` `80 0` |
| Record / narrative CR bytes | 0 / 0 |
| `20-RED-OBSERVATIONS.md` append-only | `REMOVED 0`, CR 0 |
| `ruff check` on all four edited or created `.py` files | clean |
| Line-length regression gate (run after each staging) | 8 passed, three times |
| Reader allowlist | `['cat-file', 'for-each-ref', 'merge-base', 'rev-parse']` - unchanged |
| `git status --porcelain` | **265 lines / 258 untracked** - identical to the session baseline |
| `refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` - unmoved, checked after every test run |

No pass or fail was judged from a piped exit code: every pytest verdict above was read from pytest's own summary line in a file captured outside this repository. Only one pytest process ran at a time. No `git clean`, `reset`, `stash`, `checkout --`, `restore` or `switch` was run at any point, and no fetch, merge, cherry-pick or push touched `origin/main`. Every git write verb in this plan ran against a throwaway repository under `tmp_path` or the interpreter's own temporary directory, behind an assertion that refuses this repository's root before `subprocess.run`.

## TDD Gate Compliance

| Task | Gate | Commit | State |
|---|---|---|---|
| 1 | RED | `af3ef8b06e` `test(20-03)` | present - 1 error, ImportError on the absent module; labelled as the weakest evidence, with two uncaught behavioural REDs recorded beside it |
| 1 | GREEN | `46701f8406` `feat(20-03)` | present - 21 passed |
| 1 | REFACTOR | - | not needed; the two lint fixes were applied before the GREEN commit, so no separate cleanup commit was warranted |
| 2 | RED | - | **not a separate commit.** Task 2's eight tests were appended to the Task 1 file and are committed together with the module change in `6bb7a473aa`. Disclosed rather than presented as a RED/GREEN pair: the schema and record work has no meaningful absent-API RED distinct from Task 1's, and inventing one would have been theatre |
| 2 | GREEN | `6bb7a473aa` `feat(20-03)` | present - 105 passed |
| 3 | RED | `a9d3cf7289` `test(20-03)` | the deliverable IS a test; its RED is the non-vacuity leg, observed before the clean result was believed (`INJECTED 1`, and the sweep firing on both an injected interpreter and an injected bare runner) |
| 3 | GREEN | `a9d3cf7289` | same commit - 6 passed |

`check tdd-red-evidence` was not run for this plan; see Deviations 2 for why, and for what was recorded in its place.

## Issues Encountered

- **The DEMO-0 regression took 22m29s**, consistent with plan 20-01's 21m55s and 20-02's 22m05s, and again well above `20-VALIDATION.md`'s 10-15 minute estimate. It was backgrounded, so the 600s executor watchdog was never at risk. Later waves should keep budgeting pessimistically.
- **`build_record` is now roughly 15 seconds slower**, because it builds the proof block on every call and the origin-only walk plus the reachability checks cost about 250 read-only git invocations. This is paid by every test that rebuilds the record; `tests/test_demo1a_reconciliation_mutation_kills.py` rebuilds under sixteen mutants and will feel it most. It was not run in this plan's verify set and should be backgrounded when a later wave runs it.
- **`core.autocrlf=true` with no `.gitattributes`** continues to warn `LF will be replaced by CRLF` for every new file. All four new files are LF on disk and LF in their blobs, so the 0-CR pins hold today. Unchanged standing condition from plans 20-01 and 20-02.

## Next Phase Readiness

Ready for plan 20-04 (wave 4). It consumes, unchanged: `build_record`, `write_record`, the schema's `$defs`, and the 287 unjudged rows. Nothing in this plan touches the adoption manifest surface 20-04 creates.

Four standing conditions a later wave must respect:

- **The ref pin is a living measurement.** Any fetch from any sibling worktree moves `refs/remotes/origin/main` and turns the ref layer red. That red is correct. The response is a dated supersession record naming what moved and why it was authorised, never a silent re-pin of `PINNED_ORIGIN_MAIN_NEWEST_REFLOG`.
- **Reflog expiry will eventually turn the ref layer red.** The pinned entry is dated 2026-08-27 and `gc.reflogExpire` defaults to 90 days. This is disclosed in the record as `REFLOG_EXPIRY_OR_DELETION` and accepted as T-20-34; the response is again a dated record.
- **The interpreter sweep now covers every Phase 20 document**, including SUMMARY files written by later waves. A later plan that records an unbound command in its own SUMMARY will fail `test_no_phase_twenty_document_or_test_invokes_a_bare_python`, and the fix belongs to that document, never to the sweep.
- **`judgement_review_state` stays `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`** until the developer's Phase 21 contracts review, and the `read_only_proof.statement` likewise records that it carries no developer review. No agent may author, infer or record that ruling.

## Self-Check: PASSED

- All 4 created files exist on disk and all 8 created-or-modified files are tracked (`git ls-files --error-unmatch`: `ALL_TRACKED`).
- All 4 commit hashes resolve in `git log`, and `git rev-list --count 766623c097..HEAD` reports 4 -- the same number recorded in `actuals.commits`, measured from the base written to disk before the first commit.
- Each task commit lists exactly its planned files: Task 1's two commits union to the three planned files, Task 2 lists five, Task 3 lists one.
- `git status --porcelain` is 265 lines / 258 untracked, identical to the session baseline, so nothing of this plan's is uncommitted and no unrelated Wave 2D path was disturbed.
- `refs/remotes/origin/main` still reads `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.
- Every line shape used in this SUMMARY was checked against the two shipped detectors before it was written, so this document does not break the sweep Task 3 just installed.

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-15*
