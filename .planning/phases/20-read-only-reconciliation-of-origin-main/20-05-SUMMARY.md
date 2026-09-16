---
phase: 20-read-only-reconciliation-of-origin-main
plan: 05
subsystem: testing
tags: [recon-04, demo0, byte-unchanged, blob-pins, line-endings, disclosure, markdown, demo1a]

requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "plan 20-01's four-verb demo1a_git_reader, the 289-row record and BRANCH_MEASUREMENT_COMMIT; plan 20-02's writer refusals and citation resolution; plan 20-03's narrative loader and the Phase 20 interpreter sweep; plan 20-04's git_blob_id, the adoption gate and the capability figures"
  - phase: 19-outputs-tooling-guarantees-the-terminal-gate
    provides: "the byte-unchanged-against-a-commit test pattern, and demo0_report.write_report's atomic LF writer shape"
  - phase: 15-authority-resolution-discovery
    provides: "generated/demo/demo_0_authority_record.json's component_inventory, the source of the two disclosed statuses"
provides:
  - RECON-04's byte-unchanged proof over all ten DEMO-0 artifacts against the v3.0 tag AND a literal blob id each, so a moved tag cannot pass silently
  - per-file raw carriage-return pins, the leg a normalised blob-identity comparison structurally cannot have under core.autocrlf=true
  - observed RED controls for a one-byte change and for a line-ending-only change, both driven on tmp_path copies
  - the record's demo0_scope_limitation block, read from DEMO-0's own committed authority record and placed beside the origin/main counterparts this record classifies
  - a two-sided disclosure guard (eleven re-opening stems forbidden, three phrases required) with a writer refusal and a per-stem non-vacuity leg
  - the markdown rendering Phase 21's contracts review will read, equal to a fresh render of the committed record, carrying every population path exactly once
affects: [20-06, 20-07, 20-08, 20-09, 20-10, phase-21, phase-22, phase-27]

actuals:
  tokens: 33677
  tasks: 3
  commits: 8
  plan_head_before: b9c5ab64d48974c880e91f42bf0a507219085736

tech-stack:
  added: []
  patterns:
    - "Pin a baseline twice -- against a tag and against a literal id -- so neither check depends on the other being sound"
    - "Where a content address is line-ending blind, pin the raw byte shape beside it rather than trusting the address alone"
    - "Read a disclosed status out of the record that owns it; never type the value being disclosed"
    - "Locate a counterpart by group and path shape, so the module never names the answer it claims to have discovered"
    - "Render the human-readable document from the machine-readable one, and test the equality, rather than authoring a companion that may drift"

key-files:
  created:
    - tests/test_demo1a_demo0_byte_unchanged.py
    - tests/test_demo1a_reconciliation_markdown.py
    - docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md
  modified:
    - src/hayes_verify/demo1a_reconciliation.py
    - schemas/demo1a_reconciliation_record.schema.json
    - docs/demo1a/DEMO_1A_RECONCILIATION_NARRATIVE.json
    - docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-RED-OBSERVATIONS.md

key-decisions:
  - "The carriage-return pin is written out per file rather than derived from a single special case: a comprehension computing nine zeroes would assert the rule instead of recording the measurement"
  - "The disclosure guard forbids the unhyphenated stem `reopen` while requiring the hyphenated phrase `not re-opened`, so the guard can forbid the act and require the sentence denying it"
  - "component_statuses carries open strings in the schema; an enum would be this phase typing the very value it claims to have read from DEMO-0"
  - "Counterparts are located by (group, prefix, suffix) rules, never by a path literal, and exactly one row must match or the builder refuses"
  - "The markdown renders unjudged rows as `unjudged` rather than omitting them, so a reader counting rows sees the whole population and not only the judged part"
  - "render_record_markdown raises on a row whose group GROUP_RENDER_ORDER omits, because a silently dropped row is exactly what D20-02's one-row-per-path rule forbids"

patterns-established:
  - "Resolve a row's identity by a fact of the artifact (its path in the origin tree), never by a field this module derives -- a derived field is exactly what a mutation test collapses"
  - "A new refusal inside build_record can pre-empt an existing killer's assertion; adding one means re-running the mutation ledger, not a hand-picked subset"
  - "When a text sweep guards a semantic boundary, satisfy it by choosing a different literal, never by fragmenting the token past the sweep"
  - "A RED control that also runs its clean leg in the same process, so the control is shown to discriminate rather than merely to refuse"
  - "Prove a cosmetic edit inert by comparing the module's AST with docstrings stripped, rather than by re-running a 22-minute regression"
  - "When a lint gate pins an exemption class by identity, fix the line rather than joining the class"

requirements-completed: [RECON-04, RECON-01]

coverage:
  - id: D1
    description: "All ten tracked DEMO-0 artifacts are byte-unchanged: the HEAD blob, the v3.0 blob and git hash-object of the working file each equal a literal blob id written in the test"
    requirement: "RECON-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_the_v3_0_tag_still_names_the_pinned_commit"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_the_demo0_artifacts_last_commit_is_contained_in_v3_0"
        status: pass
    human_judgment: false
  - id: D2
    description: "The tracked DEMO-0 set is exactly the ten pinned paths, asserted non-empty and order-independently, and no commit since the branch measurement commit touches that tree"
    requirement: "RECON-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_the_tracked_demo0_artifact_set_is_exactly_the_ten_pinned_paths"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_no_commit_since_the_measurement_commit_touches_a_demo0_artifact"
        status: pass
    human_judgment: false
  - id: D3
    description: "A one-byte change and a line-ending-only change are each detected, both observed RED, the second passing the blob-identity leg and failing only the carriage-return pin"
    requirement: "RECON-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_a_one_byte_change_to_a_demo0_artifact_is_detected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_a_line_ending_only_change_is_detected_by_the_carriage_return_pin"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_every_demo0_artifact_keeps_its_pinned_raw_carriage_return_count"
        status: pass
    human_judgment: false
  - id: D4
    description: "The scope-limitation block reads DEMO-0's statuses for spec items 3 and 9 from its committed authority record blob, with no status, spec phrase or counterpart path typed into the builder"
    requirement: "RECON-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_the_scope_limitation_block_reads_demo0_statuses_from_the_committed_record"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_no_scope_status_is_typed_into_the_builder"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_the_scope_limitation_names_origin_main_counterparts_for_both_components"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_an_unresolvable_counterpart_is_refused"
        status: pass
    human_judgment: false
  - id: D5
    description: "describes is THIS_BRANCH_TREE_ONLY and acceptance_reopened is false as schema consts, both negative controls observed rejecting; the named byte-unchanged check resolves to a defined test"
    requirement: "RECON-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_the_scope_limitation_describes_this_branch_only_and_reopens_nothing"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_the_named_byte_check_is_defined"
        status: pass
    human_judgment: false
  - id: D6
    description: "The authored disclosure carries the three required phrases and none of the eleven re-opening stems; the guard fires on each stem injected, and the writer refuses a record whose statement carries one"
    requirement: "RECON-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_the_scope_limitation_statement_discloses_without_reopening"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_the_disclosure_guard_fires_on_an_injected_reopening"
        status: pass
    human_judgment: false
  - id: D7
    description: "The committed markdown equals a fresh render of the committed record byte for byte, carries every one of the 289 population paths exactly once in section 7, states the review state verbatim, and survives a pipe and a newline in a rationale"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_markdown.py#test_the_committed_markdown_equals_a_fresh_render"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_markdown.py#test_every_population_path_appears_exactly_once_in_the_rows_section"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_markdown.py#test_a_pipe_and_newline_in_a_rationale_stay_in_one_row"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_markdown.py#test_the_markdown_states_the_record_is_not_reviewed_by_the_developer"
        status: pass
    human_judgment: false
  - id: D8
    description: "One command writes both the record and its rendering, and --summary-only writes neither"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_markdown.py#test_the_cli_writes_both_the_record_and_the_markdown"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_markdown.py#test_summary_only_writes_neither_file"
        status: pass
    human_judgment: false
  - id: D9
    description: "No DEMO-0 artifact was modified and no protected worktree path was disturbed by this plan"
    requirement: "RECON-04"
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -c \"...git status --porcelain -- generated/demo docs/demo...\" printing LINES 0"
        status: pass
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py"
        status: pass
    human_judgment: false
  - id: D11
    description: "The scope-limitation block does not disarm plan 20-02's mutation ledger: counterparts resolve by path shape rather than by the derived group, so a collapsed group column still builds the record and M20-12 is killed by its own named control"
    requirement: "RECON-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_demo0_byte_unchanged.py#test_the_scope_limitation_does_not_depend_on_the_derived_group"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_mutation_kills.py#test_every_declared_mutant_is_killed_by_its_named_control[M20-12]"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_no_demo1a_module_carries_a_phase_fifteen_signature_token"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_demo1a_modules_do_not_perturb_phase_fifteen_component_discovery"
        status: pass
    human_judgment: false
  - id: D10
    description: "Whether the authored disclosure actually reads, to a human, as a statement about DEMO-0's coverage rather than as a verdict on DEMO-0's findings"
    verification: []
    human_judgment: true
    rationale: "Every check here constrains form: eleven stems that may not appear, three phrases that must, two structural consts, and citations that must resolve to the blobs the rows already classify. None of them can tell whether a reader finishes the paragraph understanding that DEMO-0 remains accepted and correct about the tree it measured. That is the judgement the developer makes at Phase 21's contracts review, and no agent may record it. judgement_review_state remains AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER."

duration: 2h 9m
completed: 2026-09-16
status: complete
---

# Phase 20 Plan 05: RECON-04's Byte-Unchanged Proof, the Scope Disclosure, and the Markdown Summary

**All ten DEMO-0 artifacts proven unchanged against both the `v3.0` tag and a literal blob id each, with per-file carriage-return pins catching the line-ending change a content address cannot see; DEMO-0's single-branch scope disclosed from its own committed record beside the origin/main counterparts, guarded so it cannot read as a verdict; and the whole record rendered as the markdown Phase 21 will actually read, one row per population path.**

## Performance

- **Duration:** 2h 9m (first plan commit 2026-09-16T01:37:35-04:00 through the post-gate regression fix; the plan first reported complete at 85 min and was reopened by the orchestrator's gate)
- **Tasks:** 3 of 3
- **Files created:** 3 - **modified:** 5
- **Longest single step:** the DEMO-0 regression, 1329.77s (22:09), run twice
- **New tests:** 26 test functions (18 + 8); the two post-gate controls took the full `demo1a` set from 283 to 285 cases

## Accomplishments

- **The baseline is doubled, so neither half depends on the other.** Each of the ten paths is compared against `v3.0:<path>` *and* against a full literal blob id written in the test. A comparison against the tag alone would agree with itself if the tag were re-pointed; the tag is separately pinned to `c197a6f3f2`, and `8d6d4aa104` is asserted contained in it.
- **The line-ending leg exists because the content address is blind to it.** `git hash-object` applies the autocrlf clean filter, so it returns the committed blob id whatever the on-disk line endings are. The raw carriage-return count is pinned per file — 137 for `demo_0_external_target_criteria.json`, 0 for the other nine — and every counted CR is additionally asserted to be part of a CRLF pair.
- **Both RED controls were observed before the green result was believed.** The one-byte control ran uncaught: `CLEAN_FILE_PASSES True` from the same helper moments earlier, then `AssertionError` naming the recomputed blob `d571bdc547` beside the pin `6c4c263200`, exit 1. The line-ending control asserts the normalised blob id *still matches* before observing the pin fail — that assertion pair is the entire argument for the pin existing.
- **The disclosure is read, not written.** Both statuses come from `generated/demo/demo_0_authority_record.json` blob `10ee4327ec` at the branch measurement commit, through the git reader, never from the working-tree copy at that path. An `ast` walk asserts the builder carries neither status, neither spec phrase and neither counterpart path as a constant.
- **The counterparts are discovered, not named.** `(group, prefix, suffix)` rules locate exactly one row each — `src/hayes_verify/onboarding_applicability.py` and `src/hayes_verify/aa4_live_evaluator.py` — and each citation carries the same origin blob the row already classifies. Anything other than exactly one match raises `DEMO0_SCOPE_COUNTERPART_UNRESOLVED`.
- **The guard forbids the act while requiring the sentence that denies it.** Eleven stems are refused at a word start; the hyphenated `not re-opened` the statement must carry does not match the unhyphenated `reopen` stem. Each stem was observed firing individually, and the writer refuses a record whose statement carries one.
- **The markdown is a rendering, not a companion document.** 55048 bytes, 0 carriage returns, the seven declared headings in order, and all 289 population paths appearing exactly once in section 7 — with the committed bytes asserted equal to a fresh render of the committed record.

## Measured against the pre-registration

Every figure below was measured by the planner or the orchestrator **before** this plan ran. Nothing was tuned toward a prediction.

| Figure | Pre-registered | Measured | |
|---|---|---|---|
| DEMO-0 tracked set | the 10 pinned paths | same, set-equal | match |
| All ten blob ids at HEAD | RESEARCH section 5 | same | match |
| All ten blob ids at `v3.0` | same as HEAD | same | match |
| `v3.0^{commit}` | `c197a6f3f288d17aa81dc7649fb1790e396f25f1` | same | match |
| `8d6d4aa104` ancestor of `v3.0` | yes | exit 0 | match |
| `demo_0_external_target_criteria.json` raw CR | 137 | 137 | match |
| Other nine files raw CR | 0 | 0 | match |
| Authority record spec item 3 | `folded-into-sibling` | same | match |
| Authority record spec item 9 | `absent` | same | match |
| Counterpart for item 3 | onboarding-module ending `_applicability.py` | `onboarding_applicability.py`, blob `bd1fdc6662` | match |
| Counterpart for item 9 | aa4-live-evaluator under `src/` | `aa4_live_evaluator.py`, blob `42c61638c8` | match |
| Record counts after regeneration | 289 / 282-7 / 219-19-3-38-10 | same | match |
| Group counts | 11/22/30/2/36/125/29/34 | same | match |
| Authority basis counts | 14/5/2/11/10/247 | same | match |
| Judged rows / status | 2 / `INCOMPLETE_JUDGEMENT` | same | match |
| DEMO-0 regression | 1133 passed | 1133 passed, twice | match |
| `refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` | same | match |
| `git status --porcelain` at close | 265 lines / 258 untracked | same | match |

**The raw-versus-filtered subtlety was reproduced rather than assumed.** Nine files hash identically whether or not the clean filter is applied; the tenth does not, because its working copy carries 137 CRLF pairs from a checkout conversion. That file was **not** rewritten. It is a checkout artefact, not a finding, and the per-file pin is what turns it from an invisible difference into a recorded one.

## Task Commits

1. **Task 1: the byte-unchanged pin, with its one-byte RED** - `d2989be76e` (test)
2. **Task 2 RED: the scope limitation's checks, before the block** - `dccb7ffa81` (test)
3. **Task 2 GREEN: the scope limitation, disclosed without re-opening** - `a63d1a8ea3` (feat)
4. **Task 3 RED: the markdown rendering's checks, before the renderer** - `162fa6d967` (test)
5. **Task 3 GREEN: the record rendered as markdown** - `a373d9ea09` (feat)
6. **Lint conformance: rewrap a docstring the line-length gate refused** - `ce9115ca4b` (fix)
7. **Plan metadata: the first SUMMARY** - `fbfd0e5c1e` (docs)
8. **Regression fix: resolve DEMO-0 counterparts by path, not by the derived group** - `52db33905f` (fix)

`commits: 8` is **measured, not narrated**: `git rev-list --count b9c5ab64d4..HEAD`, against the base written to disk before the first commit. It counts six task commits, the first SUMMARY commit, and the regression fix the orchestrator's gate required. The commit carrying this amendment is the ninth.

## Files Created/Modified

- `tests/test_demo1a_demo0_byte_unchanged.py` (605 lines) - the ten blob pins, the per-file CR pins, `assert_demo0_file_matches_pin`, both RED controls, and Task 2's seven scope-limitation checks
- `tests/test_demo1a_reconciliation_markdown.py` (224 lines) - the eight rendering checks, including the fresh-render byte equality and the pipe/newline case
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md` (528 lines, 55048 bytes) - the rendering Phase 21 will read
- `src/hayes_verify/demo1a_reconciliation.py` - `DEMO0_AUTHORITY_RECORD_PATH`, `DEMO0_SCOPE_SPEC_ITEMS`, `DEMO0_SCOPE_COUNTERPART_RULES`, `DEMO0_BYTE_UNCHANGED_CHECK`, `DISCLOSURE_REQUIRED_PHRASES`, `DISCLOSURE_FORBIDDEN_TERMS`, `disclosure_statement_problems`, `build_demo0_scope_limitation`, `MARKDOWN_PATH`, `MARKDOWN_SECTION_TITLES`, `GROUP_RENDER_ORDER`, `render_record_markdown`, `write_markdown`; the `--markdown-output` flag; one new root key and one new writer refusal
- `schemas/demo1a_reconciliation_record.schema.json` - `$defs.demo0_scope_limitation`, `$defs.demo0_component_status`, `$defs.demo0_origin_counterpart`; the new root key required; the narrative gains its third block
- `docs/demo1a/DEMO_1A_RECONCILIATION_NARRATIVE.json` - the authored `demo0-scope-limitation` block, 861 characters
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` - regenerated: +48 lines, 0 removed, then byte-unchanged across Task 3
- `20-RED-OBSERVATIONS.md` - the plan 20-05 section, append-only, `REMOVED 0`, CR 0

## Decisions Made

- **The carriage-return pins are written out in full.** Nine of the ten are zero, and a comprehension producing them would be asserting the rule rather than recording the measurement. A pin is a measurement or it is nothing.
- **`component_statuses` is schema-open on `status` and `spec_phrase`.** Adding an enum would have this phase typing the very values it claims to have read out of DEMO-0's record; a status that changed upstream must surface as a changed record, not as a schema rejection.
- **The disclosure's negation lives partly in structure.** `describes` and `acceptance_reopened` are consts, following the precedent plan 20-04 set for the capability figures, so the two facts a reader must not take on trust are unrepresentable rather than merely unwritten.
- **`reopen` is forbidden unhyphenated while `not re-opened` is required hyphenated.** This is deliberate and is what lets one guard both forbid the act and require the sentence denying it; it is recorded in the constant's own comment so a later reader does not "tidy" the two into agreement.
- **Counterparts are located structurally.** No module literal names either origin path, and the `ast` test asserts it. Exactly one row must match each rule.
- **The markdown renders unjudged rows explicitly.** 287 of the 289 rows are unjudged at this wave; omitting them would let a reader mistake the judged slice for the population.
- **The DEMO-0 regression was not re-run for the final lint fix.** Justified by proof rather than by assertion: see deviation 3.

## Deviations from Plan

### 1. [Rule 3 - Blocking] An over-length docstring line in my own new test file

- **Found during:** Task 3, first ruff run on `tests/test_demo1a_reconciliation_markdown.py`.
- **Issue:** a 102-column docstring line naming the rendered document's path.
- **Fix:** rewrapped. No `# noqa`, no exemption.
- **Commit:** folded into `162fa6d967` before it was made.

### 2. [Rule 3 - Blocking] Three ISC004 implicit string concatenations in list literals

- **Found during:** Task 3, ruff on `src/hayes_verify/demo1a_reconciliation.py`.
- **Issue:** ruff refuses unparenthesized implicit concatenation inside a collection, because a missing comma and an intended concatenation are indistinguishable there — a genuine defect class, not a style preference.
- **Fix:** each wrapped in parentheses. The rendered markdown stayed byte-identical at 55048 bytes across the change, which is what proves the fix was cosmetic.
- **Commit:** folded into `a373d9ea09` before it was made.

### 3. [Rule 3 - Blocking, and a process failure of mine] I committed Task 3 GREEN without reading its line-length gate

- **Found during:** Task 3 GREEN.
- **What happened:** I ran the staging, the line-length gate and the commit in a single call **without an `&&` guard**. The gate returned `1 failed, 7 passed` and the commit ran anyway, so `a373d9ea09` landed carrying a 101-column line. Tasks 1 and 2 had been guarded; this call was not.
- **The gate's actual complaint was subtler than length.** The line was *exempt* as a single unsplittable token — but that carve-out class is pinned **by identity**, and the gate reported my line as having *arrived* in it: `arrived: [('src/hayes_verify/demo1a_reconciliation.py', '`tests/test_demo1a_reconciliation_markdown.py::test_the_committed_markdown_equals_a_fresh_render`')]`.
- **Fix:** the reference was split across two lines so the line is not over-length at all. **No entry was added to `_SINGLE_TOKEN_CARVE_OUT_LINES`** — joining the pinned class would have widened the exact exemption set that exists to stop this drift, which CLAUDE.md forbids.
- **Not repaired by rewriting history.** `git commit --amend` was available and was deliberately not used: this is a protected worktree, and a follow-up commit leaves the miss visible in the record rather than erasing it.
- **Commit:** `ce9115ca4b`, made under an `&&` guard.

### 4. [Disclosure] Each of Tasks 2 and 3 was split into a RED and a GREEN commit

The dispatch requires RED then GREEN for a `tdd="true"` task, while each task's `<acceptance_criteria>` says `git show --name-status --format= HEAD` lists exactly its planned files, which assumes one commit. Plans 20-02 through 20-04 met the same tension the same way. The **union** of each task's commits is exactly its planned file set and nothing else, verified and recorded:

| Task | Planned files | Union of its commits |
|---|---|---|
| 1 | 2 | 2 - exact |
| 2 | 5 | 5 - exact |
| 3 | 3 | 3 - exact |

Task 1 produced a single commit: its deliverable *is* the check, so there was no separate implementation to make green. Its RED is the behavioural control recorded in `20-RED-OBSERVATIONS.md`, not an import error.

### 5. [Disclosure - tooling, not a RED defect] `gsd_run check tdd-red-evidence` was not run

The gate parses its `output` field as `node --test` TAP, which the test runner here never emits, so a valid RED returns `INVALID_RED` / `zero_tests_discovered`; plans 20-01 through 20-04 each recorded hitting this, and the dispatch for this plan instructed the same. Its verdict for plan 20-05 is therefore **not recorded, because the gate was not run** — not because it passed. No TAP was synthesized: hand-writing a `not ok` line would fabricate exactly the artifact the gate exists to verify. The real RED evidence is in `20-RED-OBSERVATIONS.md` and in the two recorded collection errors.

### 6. [Disclosure] The DEMO-0 regression was not re-run after the final lint fix

It was run twice on this plan's code (Task 2 and Task 3), 1133 passed each time. The only change after the second run was the docstring rewrap in `ce9115ca4b`. That change is **provably inert**, not presumed so:

- the module's AST with docstrings stripped is **identical** before and after (`AST_IDENTICAL_IGNORING_DOCSTRINGS True`), so no executable code changed;
- both generated artifacts are byte-unchanged (`RECORD_UNCHANGED=0`, `MARKDOWN_UNCHANGED=0`, still 55048 bytes);
- the four `demo1a` test files that read the module with `ast` were re-run after the fix: **118 passed**.

A 22-minute regression over a change proven to alter no executable node would have measured the proof, not the code.

### 7. [Deliberate non-execution] No tracking helper was called and no phase-tracking file was touched

Hard constraint 8 and the plan's overrides forbid any `state.*`, `roadmap.*` or `requirements.*` helper, any `.planning/STATE.md` edit, and any REQUIREMENTS.md checkbox. All three files are untouched by this plan. `requirements-completed: [RECON-04, RECON-01]` above is this plan's own frontmatter copied verbatim as the template requires; it does **not** mean either checkbox should be ticked. Phase tracking is the orchestrator's, by hand, at phase close.

`.planning/WINDOWS.md` exists and was deliberately left alone: this plan produced no stub, no skipped test and no unrun `<verify>`, so it has no entry to add.

### 8. [Rule 1 - Bug, caught by the orchestrator after this plan first reported complete] My scope block disarmed mutant M20-12

- **Found during:** the orchestrator's gate over the full `demo1a` set plus the line-length gate, which returned `1 failed, 282 passed`. **My own verification did not catch it.**
- **Issue:** `build_demo0_scope_limitation` located each DEMO-0 counterpart by `row["group"]` **and** a path prefix/suffix. `group` is a *derived* label, and D20-02 is explicit that a group is descriptive metadata that never replaces a row. Plan 20-02's mutant `M20-12` collapses `derive_group` to the default group for every path; under it the rule matched zero rows, the builder raised `DEMO0_SCOPE_COUNTERPART_UNRESOLVED` inside `build_record`, and `killer_group_counts` never reached its assertion. `pytest.raises(AssertionError)` therefore saw no `AssertionError`, and **M20-12 stopped being killed by its named control** — one entry of wave 2's mutation ledger silently disarmed.
- **Fix:** counterparts are now located by **path shape alone**. A path is the artifact's own identity in the origin tree, which no mutation of this module's derivations can move. The group is still recorded on each counterpart; it is simply no longer what finds it.
- **The refusal is unchanged.** It fires on exactly the same condition — not exactly one matching row — and now has its own named control on both the zero-match and two-match sides.
- **Options I rejected, and why:** relaxing the killer to accept `ReconciliationRefusedError` or to catch `Exception` (it would then pass for a reason unrelated to what it proves); removing, renaming or narrowing M20-12 (the ledger is append-only and 20-02 pinned `REMOVED 0`); making the counterpart resolution tolerant — partial disclosure, skipping a counterpart, or downgrading the refusal to a warning (that refusal exists so the record never names a counterpart that may not be the one meant); and rebuilding the killer through a path that skips the scope block (that would edit wave 2's test to accommodate my code).
- **Both properties now hold at once, each with a named control:** `::test_the_scope_limitation_does_not_depend_on_the_derived_group` and `::test_an_unresolvable_counterpart_is_refused`.
- **Commit:** `52db33905f`.

### 9. [Rule 1 - Bug] My first attempt at that fix embedded a Phase 15 discovery signature and reclassified a DEMO-0 component

- **Found during:** the re-run of the full set after deviation 8's fix — `2 failed, 283 passed`.
- **Issue:** the first replacement rule used the suffix `_live_evaluator.py`. `_PHASE_FIFTEEN_TOKENS` is a raw **text** substring sweep over `src/hayes_verify/demo1a_*.py`, and it contains `live_evaluat`. The consequence was not cosmetic: `demo0_component_discovery` reads module source text, so live discovery reclassified **DEMO-0 component 9 from `absent` to `moved`** — `AssertionError: (9, 'moved', 'absent')`. My own module's source text was changing DEMO-0's component inventory.
- **Fix:** the suffix is now `_evaluator.py`, the **shortest** suffix that still matches exactly one of the 289 rows, measured before the change. It contains none of the five signature tokens. The constant now carries a comment recording that neither literal may be lengthened and why.
- **The evasion I deliberately rejected:** splitting the token across fragments (`"_live" + "_evaluat" + "or.py"`) would have passed the text sweep while leaving the module semantically identical. This repository's `chr()` and fragment precedents live in *test* files that must contain the pattern to do their job; obfuscating a token in a *shipped* module to slip past a discovery gate would be exactly the success-shaped failure this project keeps recording. The right answer was a discriminator that genuinely does not carry the token.
- **Commit:** `52db33905f` (same commit; the two were fixed in one coherent change).

---

**Total deviations:** 3 auto-fixed lint/conformance issues in my own new files (Rule 3, one of them compounded by my own missing commit guard), **2 real bugs of mine caught after this plan first reported complete (Rule 1)**, 3 disclosures, 1 deliberate non-execution under a binding constraint.
**Impact on plan:** no scope creep; no pin was moved; no measured figure was adjusted; no detector, glob, exemption, allowlist, killer or mutation-ledger row was weakened or touched; no DEMO-0 artifact was written to. The record and the rendered markdown are byte-identical across both fixes, so neither changed any published figure.

## Known Stubs

None. Every symbol in the plan's artifact table exists and is exercised by a named test. A scan of all eight created or modified files found no `TODO`, `FIXME`, `placeholder` or `NotImplemented` marker, and neither new test file carries a `skip` or `xfail`. Every `mitigate` row in the plan's threat register names a check that now exists:

| Threat | Enforcing check, as shipped |
|---|---|
| T-20-49 | `::test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob`, `::test_the_tracked_demo0_artifact_set_is_exactly_the_ten_pinned_paths`, `::test_no_commit_since_the_measurement_commit_touches_a_demo0_artifact`, RED `::test_a_one_byte_change_to_a_demo0_artifact_is_detected`, and the porcelain check printing `LINES 0` |
| T-20-50 | the literal blob pins in the per-file test, plus `::test_the_v3_0_tag_still_names_the_pinned_commit` and `::test_the_demo0_artifacts_last_commit_is_contained_in_v3_0` |
| T-20-51 | `::test_every_demo0_artifact_keeps_its_pinned_raw_carriage_return_count` and RED `::test_a_line_ending_only_change_is_detected_by_the_carriage_return_pin` |
| T-20-52 | `::test_the_scope_limitation_statement_discloses_without_reopening`, non-vacuity `::test_the_disclosure_guard_fires_on_an_injected_reopening` (one case per stem), `::test_the_scope_limitation_describes_this_branch_only_and_reopens_nothing` with both schema negative controls |
| T-20-53 | `::test_the_scope_limitation_block_reads_demo0_statuses_from_the_committed_record`, `::test_no_scope_status_is_typed_into_the_builder`, `::test_an_unresolvable_counterpart_is_refused` (both the zero-match and two-match sides, with a clean leg) and `::test_the_scope_limitation_does_not_depend_on_the_derived_group` |
| T-20-54 | `test_demo1a_reconciliation.py::test_no_demo1a_module_carries_a_phase_fifteen_signature_token`, `::test_the_demo1a_modules_do_not_perturb_phase_fifteen_component_discovery`, and the 1133-test DEMO-0 regression run twice |
| T-20-55 | `test_demo1a_reconciliation_markdown.py::test_the_committed_markdown_equals_a_fresh_render` and `::test_every_population_path_appears_exactly_once_in_the_rows_section` |
| T-20-56 | `test_demo1a_phase_governance.py::test_no_phase_twenty_document_or_test_invokes_a_bare_python`, run three times in this plan and covering this SUMMARY |
| T-20-57 | each task's porcelain comparison and `git show --name-status --format= HEAD`, with the union table under deviation 4 |

## Threat Flags

None. This plan adds no network endpoint, no auth path and no new trust boundary. The only new external interaction is reading files the caller names; all git access is either the unchanged four-verb reader or read-only calls from test code, which D20-17 and D20-18 both grant explicitly.

## Verification

| Check | Result |
|---|---|
| Task 1 RED control, uncaught | `CLEAN_FILE_PASSES True`, then `AssertionError` naming `d571bdc547` against the pin `6c4c263200`, `EXIT=1` |
| Task 1 (`tests/test_demo1a_demo0_byte_unchanged.py`) | **36 passed in 3.14s**, 0 FAILED/ERROR |
| Task 1 acceptance one-liner | `PINS 10 CR {'generated/demo/demo_0_external_target_criteria.json': 137}` |
| Task 2 RED | **1 error in 0.22s**, `AttributeError: DISCLOSURE_FORBIDDEN_TERMS` at collection |
| Task 2 verify set (5 files) | **159 passed in 212.56s**, 0 FAILED/ERROR |
| Task 2 acceptance one-liner | `STATUSES [(3, 'folded-into-sibling'), (9, 'absent')]` / `DESCRIBES THIS_BRANCH_TREE_ONLY REOPENED False` / the named check |
| Task 3 RED | **4 failed, 4 errors in 1.51s** — absent renderer, and `unrecognized arguments: --markdown-output` |
| Plan-level verification set (6 files) | **167 passed in 267.36s (04:27)**, 0 FAILED/ERROR |
| Task 3 acceptance one-liner | the seven titles in order, `CR 0`; `RECORD_UNCHANGED=0` after the CLI run |
| Rows rendered | `ROWS_RENDERED 289 POPULATION 289`, `SET_EQUAL True`, `NO_DUPES True`, `FRESH_RENDER_MATCHES True` |
| DEMO-0 regression (override 6) | **1133 passed in 1329.77s (22:09)** and **1327.39s (22:07)** — identical count to plans 20-01 through 20-04 |
| Post-lint-fix `demo1a` set (4 files) | **118 passed in 234.16s**, 0 FAILED/ERROR |
| Lint-fix inertness | `AST_IDENTICAL_IGNORING_DOCSTRINGS True`; record and markdown both byte-unchanged |
| `ruff check` on all three created or edited `.py` files | clean |
| Line-length regression gate | 8 passed at every staging except the one recorded in deviation 3 |
| Record / narrative / schema / markdown CR bytes | 0 / 0 / 0 / 0 |
| `20-RED-OBSERVATIONS.md` append-only | `REMOVED 0`, old bytes a prefix of new, CR 0 |
| All ten DEMO-0 blobs at close | `PINS 10 MISMATCHED []`; `v3.0` still `c197a6f3f2` |
| `git status --porcelain -- generated/demo docs/demo` | **0 lines**, checked after every commit |
| `git status --porcelain` | **265 lines / 258 untracked** - identical to the session baseline |
| `refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` - unmoved, checked after every run |
| **Orchestrator's gate (full `demo1a` set + line-length), first run** | **1 failed, 282 passed** - `M20-12` disarmed (deviation 8) |
| **Full set after the counterpart fix** | **2 failed, 283 passed** - the Phase 15 token collision (deviation 9) |
| **Full set after both fixes** | **285 passed in 539.81s (08:59)**, 0 FAILED/ERROR - the authoritative gate |
| `M20-12` via wave 2's own `observe_red` | `AssertionError`, `group_counts` in the message - killed by its named control again |
| The two Phase 15 discovery tests | **2 passed** - component 9 reads `absent` again |
| Phase 15 token scan of the shipped module | all five tokens absent |
| Counterpart refusal control, uncaught | `DEMO0_SCOPE_COUNTERPART_UNRESOLVED: spec item 3 matched 0 rows`, exit 1 |
| Record / markdown across both fixes | byte-unchanged (`RECORD_UNCHANGED=0`, `MARKDOWN_UNCHANGED=0`) |

No pass or fail was judged from a piped exit code: every verdict above was read from the test runner's own final summary line in a file captured outside this repository. Only one test process ran at a time. No `git clean`, `reset`, `stash`, `checkout --`, `restore`, `switch` or `--amend` was run at any point, and no fetch, merge, cherry-pick or push touched `origin/main`. The only write-capable git verb invoked anywhere is `hash-object`, from test code, against files under `tmp_path`.

## TDD Gate Compliance

| Task | Gate | Commit | State |
|---|---|---|---|
| 1 | RED | - | behavioural, not a commit: the task's deliverable *is* the check, so there was no absent implementation to fail against. The uncaught one-byte control is recorded verbatim in `20-RED-OBSERVATIONS.md` |
| 1 | GREEN | `d2989be76e` `test(20-05)` | present - 36 passed |
| 1 | REFACTOR | - | not needed |
| 2 | RED | `dccb7ffa81` `test(20-05)` | present - 1 error, AttributeError naming the first absent symbol |
| 2 | GREEN | `a63d1a8ea3` `feat(20-05)` | present - 159 passed |
| 2 | REFACTOR | - | not needed |
| 3 | RED | `162fa6d967` `test(20-05)` | present - 4 failed, 4 errors, on the absent renderer and the absent CLI flag |
| 3 | GREEN | `a373d9ea09` `feat(20-05)` | present - 167 passed |
| 3 | REFACTOR | `ce9115ca4b` `fix(20-05)` | a lint conformance fix, proven to change no executable AST node; tests still green at 118 passed |
| post-plan | FIX | `52db33905f` `fix(20-05)` | the two Rule 1 bugs of deviations 8 and 9, each with a new named control; full set 285 passed |

`check tdd-red-evidence` was not run for this plan; see deviation 5 for why, and for what was recorded in its place.

**The two post-plan controls were observed before they were believed**, in the same discipline as the RED controls above: the counterpart refusal was driven uncaught (`matched 0 rows`, exit 1) and `M20-12`'s restoration was observed through wave 2's own `observe_red` helper rather than through a hand-written reproduction. Both are recorded verbatim in `20-RED-OBSERVATIONS.md` under the Task 2 addendum.

## Issues Encountered

- **My verification scope was too narrow, and that is the root cause of deviation 8.** I ran a 167-test plan-level set and a 118-test post-fix set. The full `demo1a` set is 283 tests, and `tests/test_demo1a_reconciliation_mutation_kills.py` — the file that rebuilds the record under sixteen mutants, and therefore the only file that would exercise my new code against a mutated `derive_group` — was in neither. Plan 20-04's executor had already widened its verification to the whole `demo1a` set for exactly this reason; I did not, and a real regression reached the orchestrator's gate as a result. **Any wave that touches `build_record` must run `tests/test_demo1a_*.py` in full, not a hand-picked subset.**
- **A shipped module's source text is an input to DEMO-0 discovery, not just to the linter.** Deviation 9 is the sharpest lesson of this plan: a single string literal chosen as a path discriminator silently moved a DEMO-0 component from `absent` to `moved`. The token sweep is not a style rule; it guards a semantic boundary.
- **The line-length gate is not the same contract as ruff, and I learned it the expensive way.** Ruff passed the module cleanly while the repository's own gate failed it — not on length, but because the single-unsplittable-token exemption class is pinned by identity and my line had joined it. Compounded by my own missing `&&` guard, this put a defective line into `a373d9ea09`. Both the cause and the repair are recorded in deviation 3. The lesson for later waves: run the line-length gate after staging **and read its result before committing**, and when it reports class drift, fix the line rather than the pin.
- **The DEMO-0 regression took 22:09 and 22:07**, consistent with plans 20-01 through 20-04 and again well above `20-VALIDATION.md`'s 10-15 minute estimate. Both runs were backgrounded, so the 600s watchdog was never at risk.
- **`build_record` is slower again** — it now also builds the scope-limitation block, which costs one extra blob read and a linear scan of the rows. The six-file `demo1a` verification set came in at 4:27 against wave 4's 7:54 for the full eight-file set.
- **`core.autocrlf=true` with no `.gitattributes`** continues to warn `LF will be replaced by CRLF` for every new file. All three new files are LF on disk and LF in their blobs, and every CR pin in this plan holds. Unchanged standing condition.

## Next Phase Readiness

Ready for plan 20-06 (wave 6), which begins authoring the named-group judgements. It consumes, unchanged: `build_record`, `write_record`, the schema's `$defs`, and the 287 unjudged rows.

Standing conditions a later wave must respect, carried forward and extended:

- **Any wave that touches `build_record` must run `tests/test_demo1a_*.py` in full, not a hand-picked subset.** This plan's own narrower verification missed a real regression (deviation 8): a new refusal inside `build_record` can pre-empt an existing mutation killer's assertion, and only `tests/test_demo1a_reconciliation_mutation_kills.py` exercises that. The full set plus the line-length gate takes about nine minutes and must be backgrounded.
- **A new string literal in a `demo1a_` module is an input to DEMO-0 discovery.** Deviation 9 moved component 9 from `absent` to `moved` with one path suffix. Before adding any literal that resembles a module stem, check it against `_PHASE_FIFTEEN_TOKENS`, and never fragment a token to get past the sweep.
- **The markdown is now a tracked artifact and is regenerated by the same command as the record.** Any wave that adds judgements must re-run the CLI; `::test_the_committed_markdown_equals_a_fresh_render` turns a stale markdown red. Judged rows will begin replacing `unjudged` in section 7's technical and final columns.
- **A rationale carrying a pipe or a newline is safe** — cells escape and flatten — but a rationale is still free-text a human reads in a table cell, so later waves should keep them to one line for legibility rather than for correctness.
- **The adoption gate and the disclosure guard both run on every `build_record` call.** A statement edited to carry a re-opening stem makes `write_record` refuse the record. That refusal is correct; the fix is the wording, never a weakened guard.
- **DEMO-0's ten artifacts are now pinned by literal blob id.** Any wave that needs them to change must obtain a fresh developer ruling and supersede D20-16 by a dated record — never by editing a pin.
- **`judgement_review_state` stays `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`**, and the scope-limitation statement likewise records that it carries no developer review. Whether the disclosure reads correctly to a human is D10 above, for the developer at Phase 21.

## Self-Check: PASSED

- All 3 created files exist on disk; all 5 modified files are tracked.
- All 8 commit hashes resolve in `git log`, and `git rev-list --count b9c5ab64d4..HEAD` reports **8** — the same number recorded in `actuals.commits`, measured from the base written to disk before the first commit.
- The full `demo1a` set plus the line-length gate reports **285 passed, 0 failed**, read from the runner's own summary line in a file outside this repository. That set includes the mutation ledger my earlier verification omitted.
- Each task's commits union to exactly its planned file set and nothing else (table under deviation 4).
- `git status --porcelain` is **265 lines / 258 untracked**, identical to the session baseline, so nothing of this plan's is uncommitted and no unrelated Wave 2D path was disturbed.
- `git status --porcelain -- generated/demo docs/demo` is **0 lines**, and all ten DEMO-0 blobs still equal their literal pins (`MISMATCHED []`).
- `refs/remotes/origin/main` still reads `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.
- Every command spelled in this document uses the bound interpreter, checked against the two shipped detectors before it was written.

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-16*
