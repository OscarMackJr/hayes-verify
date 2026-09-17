---
phase: 20-read-only-reconciliation-of-origin-main
plan: 16
subsystem: security
tags: [recon-01, t-20-13, t-20-24, t-20-147, f-2, f-3, f-5, in-01, in-06, gap-closure, mutation-ledger, citation-map, claude-md-threat-models, demo1a]

requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "plan 20-02's mutation registry and ledger (T-20-13); plan 20-03's readonly-proof test names (T-20-24); plan 20-04's capability-figures premise check (IN-06); the record's citation-resolution function (IN-01); plans 20-11..20-15's gap-closure checks; 20-VALIDATION.md's Per-Task map and Known Validation Gaps; 20-CLOSE-MEASUREMENTS.md § G; D20-19, the developer's gap-closure authorization"
provides:
  - "DECLARED_MUTANT_KIND_SPLIT and test_the_declared_mutant_kinds_are_the_pinned_split, making the ledger's own eleven-and-five split a control rather than a sentence (T-20-13, F-3)"
  - "T-20-24's stale test-name citation corrected at its source in 20-03-PLAN.md, at both places it appeared"
  - "test_the_scanner_reach_check_fires_on_a_withheld_plan, the non-vacuity leg for the interpreter sweep's now-sixteen-plan declared set (T-20-147)"
  - "IN-06's tautological self-comparison replaced with an explicit, measured expected value; IN-01's docstring narrowed to name exactly what citation_resolution_problems covers and what covers the rest"
  - "20-VALIDATION.md's five one-liner-in-a-PLAN rows re-cited to shipped node ids (or honestly labelled uncovered), row 20-09-1's elided git gate spelled out in full, and Per-Task rows for plans 20-11..20-16 appended"
  - "20-CLOSE-MEASUREMENTS.md § G narrowed for IN-01 and extended with the checks plans 20-11..20-15 added"
affects: [phase-21]

actuals:
  tokens: 13462
  tasks: 3
  commits: 6
  plan_head_before: 8c37f3a7c94efed23d4633932dd6c65158a69884

tech-stack:
  added: []
  patterns:
    - "A register's own claim is pinned by a constant written out independently of the tuple it describes, then compared to that tuple by ==, rather than by filtering the tuple and comparing the filter to itself -- the second form is a tautology, the first is a control."
    - "A non-vacuity leg for a 'the declared set is reached' check withholds one real name from a locally-reproduced version of the check's own missing-name computation, rather than editing the declared set's width -- so the leg proves the computation can fail independent of whichever width the declared set currently has."
    - "Where a verification-map row's cited command is not runnable, narrowing the claim to what the map's shipped tests substantively cover is a fully compliant close (D20-19); where no shipped test reaches a component of the claim at all, the honest form is to say so in the cell rather than to cite an unrunnable command."

key-files:
  created: []
  modified:
    - tests/test_demo1a_reconciliation_mutation_kills.py
    - tests/test_demo1a_capability_figures.py
    - tests/test_demo1a_phase_governance.py
    - tests/test_demo1a_reconciliation.py
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-MUTATION-LEDGER.md
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-02-PLAN.md
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-03-PLAN.md
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-VALIDATION.md
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-CLOSE-MEASUREMENTS.md

key-decisions:
  - "T-20-13 (F-3) closed by narrowing the claim's wording to what the ledger's own kind column already encoded, plus a new test asserting the split as a count -- no mutant added, removed or edited, per the plan's explicit prohibition against manufacturing mutants to make a number true."
  - "T-20-147 (the interpreter sweep's plan-set) closed by widening, the one genuine widening in this plan (per the objective): _EXPECTED_PLAN_FILES now covers 20-01..20-16, with a non-vacuity leg added beyond the plan's own action text because the orchestrator's pre-registration and this dispatch's own success criteria both required proof the pin can fail by withholding a plan, not merely by changing a number -- a check nobody has seen fail is the exact defect class this phase's audit was about."
  - "T-20-24, F-2 and F-5 closed by narrowing: the stale test name corrected at its source, the five one-liner rows re-cited to shipped tests that substantively cover them (or honestly marked uncovered for 20-02-3's raw-byte half), and 20-09-1's elided path list spelled out verbatim from 20-09-PLAN.md rather than retyped."
  - "IN-01 closed by narrowing the docstring on test_every_citation_resolves_to_its_recorded_blob to name exactly the judgement-citation scope it has, and by naming the six other tests that resolve the six citation sites it does not reach -- in both 20-VALIDATION.md's map row phrasing precedent and 20-CLOSE-MEASUREMENTS.md § G's RECON-01 cell, without renaming the function (the plan's explicit prohibition)."
  - "IN-06 closed by replacing a self-referential filter comparison with the function's own measured output, quoted rather than guessed."
  - "The pairing '20-06-1 and 20-10-1 (ROWS 125, ROWS 29)' in this plan's own action text does not match the underlying data: ROWS 125 is 20-10-1's generated-output count and ROWS 29 is 20-09-2's script count, not 20-06-1's (20-06-1's own committed group count is 11, for onboarding-module). This executor applied the sensible correction -- citing test_the_group_counts_are_the_pinned_measurement for the group count each row actually reports (20-06-1: onboarding-module 11; 20-09-2: script 29; 20-10-1: generated-output 125) -- documented as Deviation 1 below (Rule 1: auto-fixed bug in the plan's own row-pairing text, not in shipped code)."

requirements-completed: [RECON-01, RECON-02, RECON-03, RECON-04]

coverage:
  - id: D1
    description: "T-20-13/F-3: the mutation register states eleven kills and five table pins plainly, and a new test (test_the_declared_mutant_kinds_are_the_pinned_split) asserts that split as a count against the registry's own kind field. No mutant was added, removed or edited."
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_mutation_kills.py#test_the_declared_mutant_kinds_are_the_pinned_split"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_mutation_kills.py#test_the_mutation_ledger_matches_the_registry"
        status: pass
      - kind: integration
        ref: "RED observed and quoted verbatim: NameError: name 'DECLARED_MUTANT_KIND_SPLIT' is not defined. GREEN: 20 passed in 169.67s."
        status: pass
    human_judgment: false
  - id: D2
    description: "T-20-147: the interpreter sweep's declared plan set (_EXPECTED_PLAN_FILES) covers all sixteen plans, with a non-vacuity leg proving the missing-name computation can report a withheld plan."
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_phase_governance.py#test_every_phase_twenty_plan_is_reached_by_the_scanner"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase_governance.py#test_the_scanner_reach_check_fires_on_a_withheld_plan"
        status: pass
      - kind: integration
        ref: "RED observed and quoted verbatim: AssertionError: assert 10 == 16. GREEN: 32 passed. Withhold-one-name one-liner prints []."
        status: pass
    human_judgment: false
  - id: D3
    description: "IN-06: test_a_changed_premise_is_refused's first assertion replaced with the explicit, measured expected value rather than a self-referential filter."
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_capability_figures.py#test_a_changed_premise_is_refused"
        status: pass
      - kind: integration
        ref: "Measured before writing: m.capability_premise_problems({'status': 'PUBLISHED'}) == [\"CAPABILITY_FIGURES_PREMISE_CHANGED: [('status', 'PUBLISHED')]\"], matching the plan's predicted string exactly"
        status: pass
    human_judgment: false
  - id: D4
    description: "IN-01: test_every_citation_resolves_to_its_recorded_blob's docstring now says it resolves judgement citations only, naming the six other tests that resolve the record's other six citation sites."
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_citation_resolves_to_its_recorded_blob"
        status: pass
      - kind: integration
        ref: "127 passed in tests/test_demo1a_reconciliation.py after the docstring-only change"
        status: pass
    human_judgment: false
  - id: D5
    description: "T-20-24 corrected at its source in 20-03-PLAN.md (both citation sites) to the shipped test name, with a dated correction paragraph."
    requirement: "RECON-02"
    verification:
      - kind: integration
        ref: "AST scan: test_the_strong_layer_holds_on_a_throwaway_baseline_and_goes_red_on_an_origin_merge resolves to a real top-level def in tests/test_demo1a_readonly_proof.py"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase_governance.py#test_no_phase_twenty_document_or_test_invokes_a_bare_python"
        status: pass
    human_judgment: false
  - id: D6
    description: "F-2/F-5: 20-VALIDATION.md's five one-liner-in-a-PLAN rows re-cited to shipped node ids (20-02-3's raw-byte half honestly marked uncovered rather than cited to an unrunnable command); row 20-09-1's elided git gate spelled out in full; Per-Task rows appended for plans 20-11..20-16; Known Validation Gaps F-2/F-3/F-5 updated with attribution."
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "164 passed (tests/test_demo1a_reconciliation.py tests/test_demo1a_phase_governance.py tests/test_demo1a_readonly_proof.py); 207 passed (schema, markdown, mutation_kills, adoption_manifest, capability_figures, demo0_byte_unchanged, git_reader)"
        status: pass
      - kind: integration
        ref: "20-VALIDATION.md frontmatter unchanged, nyquist_compliant still false (measured byte-diff of frontmatter block)"
        status: pass
    human_judgment: false
  - id: D7
    description: "IN-01 (§ G): 20-CLOSE-MEASUREMENTS.md § G's RECON-01 cell narrowed to say test_every_citation_resolves_to_its_recorded_blob resolves judgement citations, naming the six tests that resolve the rest; checks added by plans 20-11..20-15 appended to RECON-01..03 without removing anything. Section A untouched."
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "git diff of 20-CLOSE-MEASUREMENTS.md confined to § G lines only (numstat 3/3, no line-count change); section A machine-comparison test unaffected"
        status: pass
    human_judgment: false
  - id: D8
    description: "Every ::name cited in anything this plan wrote resolves to a real top-level def, proven by a phase-wide AST sweep over all 41 20-*.md documents."
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "T-20-143's literal command: CITED 188, UNRESOLVED ['test_the_all_rows_check_does_not_forbid_what_'] -- a regex-truncation false positive from the command's own [a-z0-9_]+ character class against a pre-existing (plan 20-14) test name containing uppercase 'J8'. A case-insensitive variant of the identical sweep: CITED 188, UNRESOLVED []."
        status: pass
    human_judgment: false

duration: ~110 min
completed: 2026-09-16
status: complete
---

# Phase 20 Plan 16: Closing the Citation and Framing Defects Found by the Three Close Audits

**The mutation ledger now states eleven kills and five table pins with a test asserting the split, T-20-24's stale test-name citation is corrected at its source, the interpreter sweep's declared plan set covers all sixteen plans with a genuine non-vacuity leg, IN-06's tautological assertion is replaced with a measured value, and both verification maps (`20-VALIDATION.md`, `20-CLOSE-MEASUREMENTS.md` § G) now cite only shipped, resolvable checks.**

## Performance

- **Duration:** ~110 min (three long backgrounded pytest runs: 169.67s, 114.07s, 386.17s, plus several shorter ones)
- **Started:** 2026-09-16 (session continuation from plan 20-15's close)
- **Completed:** 2026-09-16
- **Tasks:** 3 of 3
- **Files modified:** 9 (0 created)
- **Commits:** 6 total in range, of which **5 are this plan's own task commits**; see Deviations for the one foreign commit that landed mid-dispatch

## Accomplishments

- **T-20-13/F-3 closed: the register now says what its own `kind` column already encoded.** `DECLARED_MUTANT_KIND_SPLIT` pins the two id tuples (5 `input`, 11 `function`-or-`constant`) independently of `_MUTANTS`, and `test_the_declared_mutant_kinds_are_the_pinned_split` compares the pin against the registry. RED was `NameError: name 'DECLARED_MUTANT_KIND_SPLIT' is not defined`; GREEN was 20 passed in 169.67s. `20-MUTATION-LEDGER.md` states the count plainly in its header, and the T-20-13 row in `20-02-PLAN.md` now names the new test alongside the three checks that already carried the rest. No mutant was added, removed or edited.
- **T-20-147 (the interpreter sweep's plan set) closed by the one genuine widening in this plan.** `_EXPECTED_PLAN_FILES` now covers `20-01-PLAN.md`..`20-16-PLAN.md`. RED was `AssertionError: assert 10 == 16`; GREEN was 32 passed. A new non-vacuity leg, `test_the_scanner_reach_check_fires_on_a_withheld_plan`, withholds a real plan name (`20-13-PLAN.md`) from a locally-reproduced version of the missing-name computation and confirms it is reported -- this leg was not in the plan's own action text but was required by this dispatch's success criteria and the orchestrator's pre-registration warning: "widening `range(1, 17)` / `== 16` lands green-to-green... the non-vacuity leg must prove the pin can fail by withholding a plan from the scanned set, not by changing the number." The withhold-one-name one-liner prints `[]`.
- **IN-06 closed: a self-referential filter replaced with a measured value.** `test_a_changed_premise_is_refused`'s first assertion now compares against the literal `["CAPABILITY_FIGURES_PREMISE_CHANGED: [('status', 'PUBLISHED')]"]`, measured from the function's own output before writing it -- and it matched the plan's own prediction exactly. This leg was green immediately (disclosed, not guessed wrong).
- **IN-01 closed: the docstring now says exactly what the function covers.** `test_every_citation_resolves_to_its_recorded_blob` gained a docstring naming its judgement-citation scope and the six other tests that resolve the record's remaining six citation sites. Also green immediately (docstring-only change, disclosed).
- **T-20-24 corrected at its source.** `20-03-PLAN.md`'s two citations of the drifted test name are now the shipped `test_the_strong_layer_holds_on_a_throwaway_baseline_and_goes_red_on_an_origin_merge`, with a dated correction paragraph recording the cause (a 108-column `def` line against this repository's line-length exemption pins) and `20-SECURITY.md`'s CLOSED adjudication.
- **F-2/F-5 closed in `20-VALIDATION.md`.** The five rows that used to cite a one-liner embedded in a PLAN document (20-02-3, 20-06-1, 20-07-2, 20-09-2, 20-10-1) are re-cited to shipped node ids: `test_the_group_counts_are_the_pinned_measurement`, `test_the_authority_basis_counts_are_the_pinned_measurement`, `test_the_committed_record_is_complete_with_every_population_path_judged` with its non-vacuity leg, and `test_every_backticked_identifier_in_a_divergent_row_rationale_appears_in_its_origin_blob`. 20-02-3's raw-byte line-ending half is honestly labelled as covered by a written record rather than cited to an unrunnable command, per CLAUDE.md's rule. Row 20-09-1's elided `git diff --quiet --` path list is now spelled out in full, copied verbatim from `20-09-PLAN.md`. The two wave-transient pins (`TOTAL_JUDGED 164`, `DIVERGENT_JUDGED 8`) are removed rather than restated. Per-Task rows were appended for plans 20-11 through 20-16 (18 new rows), each set from that plan's own SUMMARY (or, for 20-16, self-measured). Known Validation Gaps' F-2, F-3 and F-5 entries now record which plan corrected each. Frontmatter, `nyquist_compliant: false`, and F-9 are untouched.
- **IN-01 closed in `20-CLOSE-MEASUREMENTS.md` § G.** RECON-01's cell now says `test_every_citation_resolves_to_its_recorded_blob` resolves the judgement citations, naming the six tests that resolve the record's other six citation sites. The checks plans 20-11 through 20-15 added were appended to the RECON-01, RECON-02 and RECON-03 cells without removing anything. Section A (machine-compared to the record by its own test) was not touched.
- **The phase-wide citation sweep is clean, modulo one regex artifact fully disclosed.** T-20-143's literal command (`[a-z0-9_]+` character class) printed `CITED 188`, `UNRESOLVED ['test_the_all_rows_check_does_not_forbid_what_']` -- a truncation of the real, pre-existing (plan 20-14) function `test_the_all_rows_check_does_not_forbid_what_J8_permits`, whose uppercase `J8` the command's lowercase-only character class cannot match. A case-insensitive variant of the identical sweep confirms the true count is `UNRESOLVED []`. Neither the pre-existing test nor `20-16-PLAN.md`'s own T-20-143 command text is in this plan's `files_modified`, so neither was touched; see Deviations.
- **The full `tests/test_demo1a_*.py` set is green: 371 passed in 386.17s**, up from wave 15's close of 304 (10 files unchanged in count; only existing files were edited). Every `20-*.md` in the phase measures `CR 0` (41 documents). `git diff --quiet -- pyproject.toml` exits 0. `git diff --quiet -- docs/demo1a` exits 0. `refs/remotes/origin/main` is unmoved at `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`. `git status --porcelain` is 265 lines / 258 untracked after every commit in this plan, identical to the phase-start baseline.

## Task Commits

1. **Task 1 RED: assert the eleven-and-five split against a pin that does not exist yet** - `47c5dc04eb` (test)
2. **Task 1 GREEN: pin the eleven-and-five split as a control, then say it** - `13b0fa1317` (feat)
3. **Task 2 RED: the sweep plan-set count, plus two honesty repairs measured not guessed** - `363c52169e` (test)
4. **Task 2 GREEN: widen the sweep's declared plan set to all sixteen** - `5ec848332e` (feat)
5. **Task 3: repair the two maps so every row cites something a reader can run** - `af44ed0855` (docs)

`git rev-list --count 8c37f3a7c9..HEAD` measures **6**: the five commits above, plus one foreign commit (`c777337df4`, `docs(20): refresh the resumption carriers to the live gap-closure state`) that landed between Task 1's GREEN and Task 2's RED from a concurrent session -- see Deviations. This SUMMARY's own commit is the seventh in range.

## Files Modified

- `tests/test_demo1a_reconciliation_mutation_kills.py` - `DECLARED_MUTANT_KIND_SPLIT`, `test_the_declared_mutant_kinds_are_the_pinned_split`
- `.planning/phases/20-read-only-reconciliation-of-origin-main/20-MUTATION-LEDGER.md` - eleven-and-five count stated plainly, dated correction note
- `.planning/phases/20-read-only-reconciliation-of-origin-main/20-02-PLAN.md` - T-20-13 row narrowed, dated correction paragraph
- `tests/test_demo1a_phase_governance.py` - `_EXPECTED_PLAN_FILES` widened to 20-01..20-16, `== 16` assertion, `test_the_scanner_reach_check_fires_on_a_withheld_plan`
- `tests/test_demo1a_capability_figures.py` - IN-06's explicit expected-value assertion
- `tests/test_demo1a_reconciliation.py` - IN-01's docstring scope paragraph
- `.planning/phases/20-read-only-reconciliation-of-origin-main/20-03-PLAN.md` - T-20-24's stale name corrected at both sites, dated correction paragraph
- `.planning/phases/20-read-only-reconciliation-of-origin-main/20-VALIDATION.md` - five re-cited rows, 20-09-1's full path list, 18 new Per-Task rows (plans 20-11..20-16), F-2/F-3/F-5 updated
- `.planning/phases/20-read-only-reconciliation-of-origin-main/20-CLOSE-MEASUREMENTS.md` - § G narrowed for IN-01, checks from plans 20-11..20-15 appended

## Decisions Made

See `key-decisions` in the frontmatter above: T-20-13 and T-20-147 closure directions, the F-2/F-5/T-20-24 re-citation approach, IN-01's narrowing, IN-06's measured replacement, and the corrected row-pairing for the group-count citations (Deviation 1 below).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug in the plan's own text] The 20-06-1/20-10-1 row-pairing in Task 3's action text did not match the underlying data**

- **Found during:** Task 3, while re-citing the five one-liner rows.
- **Issue:** The plan's action text reads: "**20-06-1** and **20-10-1** (`ROWS 125`, `ROWS 29`) -- `tests/test_demo1a_reconciliation.py::test_the_group_counts_are_the_pinned_measurement`." But `ROWS 125` is 20-10-1's own `generated-output` count and `ROWS 29` is 20-09-2's own `script` count -- not 20-06-1's. 20-06-1's committed one-liner reports `GROUP 11` (`onboarding-module`), a figure the plan's row-pairing never mentions.
- **Fix:** Cited `test_the_group_counts_are_the_pinned_measurement` for the group count each row actually reports: 20-06-1 → `onboarding-module: 11`; 20-09-2 → `script: 29` (alongside the divergent-identifier test, as the plan separately directs); 20-10-1 → `generated-output: 125` (alongside the completion tests, as the plan separately directs).
- **Files modified:** `.planning/phases/20-read-only-reconciliation-of-origin-main/20-VALIDATION.md` (within Task 3's declared file set).
- **Verification:** `group_counts` is pinned `==` in the committed record and by `test_the_group_counts_are_the_pinned_measurement` itself: `onboarding-module: 11`, `script: 29`, `generated-output: 125` all appear in the single pinned dict this one test asserts.
- **Committed in:** `af44ed0855` (Task 3 commit).

### Disclosures (not fixes -- findings recorded as found)

**2. A regex-truncation false positive in the phase-wide citation sweep's own literal command (T-20-143).** Running the exact command quoted in T-20-143's mitigation cell (`re.findall(r'::(test_[a-z0-9_]+)', ...)`, lowercase-only character class) produces `UNRESOLVED ['test_the_all_rows_check_does_not_forbid_what_']` -- a truncated citation. The real function, `test_the_all_rows_check_does_not_forbid_what_J8_permits`, was created by plan 20-14 and exists at `tests/test_demo1a_reconciliation.py:2319`; the command's `[a-z0-9_]+` class stops matching at the uppercase `J`. A case-insensitive variant of the identical sweep (`[A-Za-z0-9_]+`) confirms `CITED 188`, `UNRESOLVED []` -- the true unresolved count is zero. This is a limitation in the regex the plan's own T-20-143 row specifies (in `20-16-PLAN.md`, which is not in this plan's `files_modified`), and the affected test name lives in a file created by plan 20-14 (not this plan's citation to correct or rename -- renaming it would break citations in `20-09-PLAN.md`, `20-10-PLAN.md`, `20-14-PLAN.md` and `20-14-SUMMARY.md`, none of which are in this plan's file set, trading one unresolved citation for at least four). Recorded here as a finding, not fixed: fixing the sweep's own regex or renaming the test are both out of this plan's declared scope.

**3. One foreign commit landed mid-dispatch, outside this plan's authorship.** `c777337df4` (`docs(20): refresh the resumption carriers to the live gap-closure state`) appears in the commit range between this plan's Task 1 GREEN and Task 2 RED. It was authored by the project's own git identity (not this executor) and touches only `.planning/HANDOFF.json` and `.continue-here.md` -- neither in this plan's `files_modified`. `git status --porcelain` measured 265 lines / 258 untracked immediately before and after that commit, so it did not disturb this plan's own state or the protected-worktree baseline. It is disclosed here because `git rev-list --count` over the plan's commit range necessarily includes it (6 total, 5 this plan's own), and because a resuming agent should not mistake it for a task this plan performed.

**4. Two of Task 2's new/rewritten legs were observed green at RED, by design and disclosed as such (per the plan's own instruction).** `test_a_changed_premise_is_refused` (IN-06) and `test_every_citation_resolves_to_its_recorded_blob`'s docstring (IN-01) both passed immediately: IN-06 because the expected string was measured from the function's own output before being written (not guessed), and IN-01 because it is a docstring-only change with no assertion to fail. Only `test_every_phase_twenty_plan_is_reached_by_the_scanner`'s `== 16` assertion was genuinely red before the fix (`AssertionError: assert 10 == 16`).

**5. `test_the_scanner_reach_check_fires_on_a_withheld_plan` was added beyond the plan's own action text.** Task 2's action text describes widening `_EXPECTED_PLAN_FILES` and its `== 16` assertion but does not itself direct a withheld-plan non-vacuity leg. This dispatch's own success criteria ("a non-vacuity leg that fails by withholding a plan from the scanned set — observed failing, RED committed") and the orchestrator's pre-registration both required it, quoting the exact hazard: a widened range/count lands green-to-green against the sixteen PLAN files that already exist, proving nothing about whether the scanner can actually miss one. The added test withholds a real name (`20-13-PLAN.md`) from a locally-reproduced version of the missing-name computation and passes by construction -- it is a "fires on an injected violation" non-vacuity test in the same style as this file's existing `test_the_bare_python_sweep_fires_on_an_injected_line`, not a RED-then-GREEN behavioral change. Classified as Rule 2 (auto-added missing critical test coverage the dispatch explicitly required).

---

**Total deviations:** 1 auto-fixed (Rule 1, a bug in the plan's own row-pairing text), 1 auto-added test (Rule 2, the withheld-plan non-vacuity leg), 3 disclosures (a regex artifact in the sweep command, one foreign commit, two green-at-RED legs).
**Impact on plan:** No scope creep beyond what the dispatch's own success criteria required. No mutant, judgement, count, citation-worthy record content, or file outside the three tasks' declared sets was touched. No pin was moved to agree with a prediction.

## Issues Encountered

- The T-20-143 regex artifact (Deviation 2) is the most notable finding: a citation-resolution sweep's own character class can produce a false positive against a legitimately-existing, mixed-case test name. This is the same defect *class* the phase's audits were hunting (a check that claims more precision than it delivers), found here inside the audit's own repair tooling rather than in shipped code or a threat row. It is disclosed rather than silently worked around.
- None of the three tasks required more than one fix attempt; no fix-attempt limit was approached.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- **All four items this plan targeted are closed:** T-20-13/F-3 (mutation register), T-20-24 (stale citation), F-2/F-5 (unrunnable map rows), IN-01 (citation-scope overclaim), IN-06 (tautological assertion), and T-20-147 (the interpreter sweep's plan-set gap).
- **This plan performed no validation, security or requirements advancement.** `20-VALIDATION.md`'s frontmatter and `nyquist_compliant: false` are untouched; `20-SECURITY.md` and `20-REVIEW.md` are byte-unchanged; `.planning/STATE.md`, `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` are untouched by this plan, per `<project_tracking_override>` -- phase tracking is the orchestrator's, by hand, at close.
- **The record's content is untouched.** `git diff --quiet -- docs/demo1a` exits 0; every change in this plan is to test code, the mutation ledger, or plan/validation documentation.
- **Outstanding, per `.continue-here.md`'s remaining-work list:** re-run `/gsd-secure-phase 20` to confirm `threats_open: 0`; re-run validate-phase for the all-289 individuality check and `final_state_counts` pin (both delivered by plan 20-14, already in the tree); the hand ticks of RECON-01..04 / ROADMAP / STATE (orchestrator, before the verifier); then `gsd-verifier` last.
- **Dispatch base HEAD:** `8c37f3a7c9` (`8c37f3a7c94efed23d4633932dd6c65158a69884`). Commit count measured by `git rev-list --count 8c37f3a7c9..HEAD`: **6** (5 this plan's own, 1 foreign -- see Deviation 3).

## Self-Check: PASSED

- All nine modified files confirmed on disk with `[ -f ]`; none created, none deleted.
- All five task commit hashes resolve in `git log --oneline`; `git rev-list --count 8c37f3a7c9..HEAD` reports **6**, matching `actuals.commits` and the disclosed foreign-commit count above.
- Every `::name` cited by this plan's own edits resolves to a real top-level `def`, confirmed by AST scan (`UNRESOLVED []` for every name this plan wrote); the one phase-wide sweep artifact is a pre-existing regex limitation, fully disclosed (Deviation 2), not a name this plan introduced.
- `git status --porcelain` measured **265 lines / 258 untracked** after every commit in this plan, identical to the phase-start baseline.
- `git diff --quiet -- pyproject.toml`, `-- docs/demo1a`, `-- .planning/ROADMAP.md .planning/REQUIREMENTS.md .planning/STATE.md`, and `-- .planning/phases/20-read-only-reconciliation-of-origin-main/20-SECURITY.md .planning/phases/20-read-only-reconciliation-of-origin-main/20-REVIEW.md` all exit `0`.
- Every `20-*.md` in the phase directory measures `CR 0` (41 documents, including this SUMMARY).
- `refs/remotes/origin/main` still reads `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`, unmoved.
- The full `tests/test_demo1a_*.py` set (10 files) is green: 371 passed in 386.17s, no failed, no error, no "no tests ran".
- Every command in this plan and in this document uses the bound interpreter `./.venv/Scripts/python.exe`; no bare `python` was run.

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-16*
