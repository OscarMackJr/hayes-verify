---
phase: 20-read-only-reconciliation-of-origin-main
plan: 04
subsystem: testing
tags: [provenance, adoption-gate, git-blob-id, capability-figures, jsonschema, pytest, demo1a]

requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "plan 20-01's four-verb demo1a_git_reader and the 289-row record; plan 20-02's writer refusals and citation resolution; plan 20-03's narrative loader, read_only_proof block and the Phase 20 interpreter sweep"
  - phase: 19-outputs-tooling-guarantees-the-terminal-gate
    provides: "assert_reach_only_sanctioned_subprocess_readers and its network-violator non-vacuity leg"
  - phase: 15-authority-resolution-discovery
    provides: "D15-09's empty-partition treatment, copied here for the empty adoption set"
provides:
  - a tracked, empty adoption manifest and its schema, with every destination confined to the demo1a_ namespace
  - a provenance check covering all three forms -- manifest, header, and the on-disk demo1a_ file set -- with a control for every refusal code
  - a subprocess-free git blob-id function, implemented per the developer's D20-18 ruling and pinned by its named test
  - origin/main's 46/34 recorded non-authoritatively beside DEMO-0's 0 of 80, under different definitions of support
  - a correction-wording guard whose negation lives in structure, with a per-stem non-vacuity leg
  - the record's adoption_gate block: entry count, verdict, and the twelve tests that enforce it
affects: [20-05, 20-06, 20-07, 20-08, 20-09, 20-10, phase-21, phase-22, phase-27]

actuals:
  tokens: 24322
  tasks: 2
  commits: 4
  plan_head_before: f047bf51de194f56fdecc0a1f95186c6b52c3896

tech-stack:
  added: []
  patterns:
    - "Compute a content address in-process rather than widening a proven verb allowlist to reach one"
    - "Separate repository_root from workspace_root so a gate can be driven against a planted tree without writing into the real one"
    - "Put the negation of a relation in a structural const, and forbid the wording entirely -- even in negation"
    - "Derive a dependent path from the version its own source names, so the citation follows the baseline"
    - "A refusal names both the value it recomputed and the value the record claimed, side by side"

key-files:
  created:
    - src/hayes_verify/demo1a_adoption_manifest.py
    - schemas/demo1a_adoption_manifest.schema.json
    - docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json
    - tests/test_demo1a_adoption_manifest.py
    - tests/test_demo1a_capability_figures.py
  modified:
    - src/hayes_verify/demo1a_reconciliation.py
    - schemas/demo1a_reconciliation_record.schema.json
    - docs/demo1a/DEMO_1A_RECONCILIATION_NARRATIVE.json
    - docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-RED-OBSERVATIONS.md

key-decisions:
  - "git_blob_id was implemented as the plan specifies, on the developer's D20-18 ruling; the plan-checker's single blocker is a settled false positive and was not re-opened"
  - "The adoption module owns ADOPTION_ENFORCING_TESTS, following demo1a_readonly_proof's LAYER_ENFORCING_TESTS precedent, because Task 2's file list excludes that module"
  - "build_capability_figures receives the population's own path-to-blob map rather than a second full origin tree walk: both figure sources are population paths"
  - "An unreadable manifest raises rather than reading as an empty adoption set, which would make the gate pass while enforcing nothing"
  - "A code destination's header is compared field by field against its entry; a JSON destination is manifest-only and is kept honest by the byte scan instead"

patterns-established:
  - "An empty partition is proven empty by the same check that would refuse a populated one, not by a separate emptiness assertion"
  - "A wording guard is two-sided: forbidden stems plus required phrases, so a statement cannot pass by saying nothing"
  - "Every problem code ships with a control that fires it and a leg that proves the check still passes cleanly"

requirements-completed: [RECON-03]

coverage:
  - id: D1
    description: "The adoption set is empty and enforced: the tracked manifest holds zero entries and the provenance check over this repository returns no problem"
    requirement: "RECON-03"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_adoption_manifest.py#test_the_adoption_set_is_empty_and_stays_empty"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_adoption_manifest.py#test_the_committed_manifest_validates_against_its_schema"
        status: pass
    human_judgment: false
  - id: D2
    description: "A mismatched or unregistered adoption is refused in every provenance form, each refusal code driven by its own planted control, with a non-vacuity leg proving a correct adoption still passes"
    requirement: "RECON-03"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_adoption_manifest.py#test_a_planted_adoption_with_a_wrong_blob_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_adoption_manifest.py#test_a_planted_adoption_with_the_correct_blob_passes"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_adoption_manifest.py#test_an_unregistered_byte_copy_of_an_origin_blob_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_adoption_manifest.py#test_an_adoption_of_a_source_not_classified_reusable_is_refused"
        status: pass
    human_judgment: false
  - id: D3
    description: "git_blob_id agrees with git's own hash-object over five payload shapes including the empty blob, runs no subprocess, and adds no git verb"
    requirement: "RECON-03"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_adoption_manifest.py#test_the_git_blob_id_function_agrees_with_git_hash_object"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_adoption_manifest.py#test_the_adoption_module_reaches_subprocess_only_through_the_git_reader"
        status: pass
    human_judgment: false
  - id: D4
    description: "46/34/1.10 read from the pinned origin inventory blob and labelled NON_AUTHORITATIVE beside the v1.10 registry's own DRAFT / CANDIDATE_FROZEN status; DEMO-0's 80/0 read from its committed summary"
    requirement: "RECON-03"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_capability_figures.py#test_the_onboarding_figures_are_read_from_the_pinned_origin_blob"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_capability_figures.py#test_the_onboarding_registry_is_candidate_state_and_the_figures_are_non_authoritative"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_capability_figures.py#test_the_demo0_figures_are_read_from_the_committed_summary"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_capability_figures.py#test_no_capability_figure_is_typed_into_the_builder"
        status: pass
    human_judgment: false
  - id: D5
    description: "The statement never reads as a correction: no correction-worded stem appears even in negation, the guard fires on each of the thirteen stems, and the writer refuses a correction-worded record"
    requirement: "RECON-03"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_capability_figures.py#test_the_capability_figures_statement_never_reads_as_a_correction"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_capability_figures.py#test_the_correction_guard_fires_on_an_injected_correction"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_capability_figures.py#test_the_writer_refuses_a_correction_worded_statement"
        status: pass
    human_judgment: false
  - id: D6
    description: "The record carries adoption_gate with entry_count 0, no problems, EMPTY_ENFORCED, and twelve enforcing tests each resolved against the test file by ast"
    requirement: "RECON-03"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_capability_figures.py#test_the_adoption_gate_block_records_an_enforced_empty_set"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_adoption_manifest.py#test_every_named_enforcing_test_is_defined_in_this_file"
        status: pass
    human_judgment: false
  - id: D7
    description: "The new demo1a_adoption_manifest module does not perturb Phase 15 component discovery or any DEMO-0 artifact"
    requirement: "RECON-03"
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_demo1a_modules_do_not_perturb_phase_fifteen_component_discovery"
        status: pass
    human_judgment: false
  - id: D8
    description: "Whether recording 46/34 beside 0 of 80 is, for a human reader, adequate disclosure of non-authority -- that is, whether the placement and wording actually prevent the misreading they are designed to prevent"
    verification: []
    human_judgment: true
    rationale: "Every check here constrains form: the stems that may not appear, the phrases that must, the structural const, and the citations that must resolve. None of them can tell whether a reader finishes the paragraph with the right impression. That is the judgement the developer makes at Phase 21's contracts review, and no agent may record it. judgement_review_state remains AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER."

duration: 54 min
completed: 2026-09-16
status: complete
---

# Phase 20 Plan 04: The Adoption Gate and the Capability Figures Summary

**Phase 20 adopts nothing, and now proves it: a tracked empty manifest, a provenance check covering the manifest, the header and the on-disk file set with a planted control for every one of its eleven refusal codes, and origin/main's 46 supported / 34 unsupported recorded beside DEMO-0's 0 of 80 as non-authoritative figures under a different definition of support, guarded by a wording check that forbids correction language even in negation.**

## Performance

- **Duration:** 54 min (first plan commit 2026-09-16T00:22:24-04:00 to SUMMARY write)
- **Tasks:** 2 of 2
- **Files created:** 5 - **modified:** 5
- **Longest single step:** the DEMO-0 regression, 1334.20s (22:14)
- **New tests:** 51 (27 adoption cases from 22 functions, 24 capability cases from 12 functions)

## Accomplishments

- **The adoption set is empty and enforced.** `docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json` holds zero entries, and `check_adoption_provenance` over this repository returns `[]` against a non-empty scan surface, so the clean result is not a vacuous pass over nothing.
- **Every refusal code has its own control.** Eleven codes, each driven by a planted adoption under `tmp_path`: a wrong source blob, a source path absent at the origin commit, a duplicate destination, a missing header, a header disagreeing with its entry, an unregistered header, an unregistered byte copy, an undefined adoption test, a non-reusable source row, a schema-invalid manifest, and a missing destination.
- **The gate was observed red before its green result was believed.** The uncaught control reports `SOURCE_BLOB_MISMATCH` naming both the recomputed blob and the entry's claim, and `[]` for the same adoption with the correct blob, in one process. `GATE_DISCRIMINATES True`, `EXIT=1`.
- **`git_blob_id` ships as the plan specifies, on the developer's D20-18 ruling.** It agrees with `git hash-object --no-filters` over five payload shapes including the empty blob's well-known id. It runs no subprocess, and `demo1a_git_reader`'s allowlist still prints exactly the four verbs.
- **46/34 are recorded beside 0 of 80, never as a correction.** Both counts and the baseline version are read from origin's inventory blob `e9bf58f04b`; the registry path is derived from the version that inventory names; its `DRAFT` / `CANDIDATE_FROZEN` status is carried verbatim beside an explicit `NON_AUTHORITATIVE` label. DEMO-0's figures come from blob `6c4c263200`, unchanged and unre-derived.
- **The negation is structural, not prose.** The statement uses no correction-worded stem at all, and the relation is stated by the const `RECORDED_SIDE_BY_SIDE_NEVER_A_CORRECTION`. The guard fires on each of the thirteen stems, and the writer refuses a record whose statement carries one.
- **No figure is typed into the builder**, proven by an `ast` walk asserting the module carries no integer constant 46 or 34 and no string constant `1.10`, with a non-vacuity leg showing the same extractors do see constants the module genuinely carries.

## Measured against the pre-registration

Every figure below was measured by the orchestrator or the planner **before** this plan ran. Nothing was tuned toward a prediction.

| Figure | Pre-registered | Measured | |
|---|---|---|---|
| Onboarding inventory blob | `e9bf58f04bdfc64e849fb57a5d00fc207264970c` | same | match |
| `supported_control_count` | 46 | 46 | match |
| `unsupported_control_count` | 34 | 34 | match |
| `baseline_registry_version` | `1.10` | `1.10` | match |
| Origin v1.10 registry status | `DRAFT` / `CANDIDATE_FROZEN` | same | match |
| DEMO-0 summary blob | `6c4c2632006453179efa759059e4c3ffc5946275` | same | match |
| `control_population` / `demo_eligible_count` | 80 / 0 | 80 / 0 | match |
| Record counts after regeneration | 289 / 282-7 / 219-19-3-38-10 | same | match |
| Group counts | 11/22/30/2/36/125/29/34 | same | match |
| Authority basis counts | 14/5/2/11/10/247 | same | match |
| Judged rows / status | 2 / `INCOMPLETE_JUDGEMENT` | same | match |
| `refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` | same | match |
| `git status --porcelain` at close | 265 lines / 258 untracked | same | match |

The origin registry path was **not** pre-registered as a literal: it is derived at build time from the baseline version the inventory itself names, and the derived value `registry/wave2d_evaluator_registry_v1_10.json` is what the test pins.

## Task Commits

1. **Task 1 RED: the adoption gate's checks, before the module** - `1ef78e3fa1` (test)
2. **Task 1 GREEN: the manifest, its schema and the provenance check** - `e74619d760` (feat)
3. **Task 2 RED: the capability-figures guards, before the builder** - `13b193cf78` (test)
4. **Task 2 GREEN: the figures and the adoption gate in the record** - `2c54358f48` (feat)

`commits: 4` is measured, not narrated: `git rev-list --count f047bf51de..HEAD` at SUMMARY-write time, against the base recorded on disk before the first commit. The SUMMARY commit itself is the fifth.

## Files Created/Modified

- `src/hayes_verify/demo1a_adoption_manifest.py` (412 lines) - the manifest loader, the header format and parser, `git_blob_id`, and the three-legged provenance check. Imports no `subprocess` and no network module; does not import `demo1a_reconciliation`
- `schemas/demo1a_adoption_manifest.schema.json` (100 lines) - `additionalProperties: false` at every level; `source_commit` a const at both levels; the `destination_path` pattern that makes an origin population path structurally unrepresentable
- `docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json` (5 lines) - the empty tracked manifest
- `tests/test_demo1a_adoption_manifest.py` (672 lines) - 22 test functions, 27 cases
- `tests/test_demo1a_capability_figures.py` (353 lines) - 12 test functions, 24 cases
- `src/hayes_verify/demo1a_reconciliation.py` - the capability constants, `capability_statement_problems`, `capability_premise_problems`, `build_capability_figures`, `build_adoption_gate`; two new root keys; two new writer refusals
- `schemas/demo1a_reconciliation_record.schema.json` - `$defs.capability_figures`, `$defs.onboarding_figures`, `$defs.demo0_figures`, `$defs.adoption_gate`; both root keys required; the narrative gains its second block
- `docs/demo1a/DEMO_1A_RECONCILIATION_NARRATIVE.json` - the authored `capability-figures` block, 764 characters, in sorted key order
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` - regenerated: +59 lines, 0 removed
- `20-RED-OBSERVATIONS.md` - the plan 20-04 sections, append-only, `REMOVED 0`

## Decisions Made

- **`git_blob_id` was implemented exactly as the plan specifies.** D20-18 records the developer's ruling that D20-17's prohibition is scoped to the presence-class computation and to the reader's verb allowlist. The function adds no git verb, runs no subprocess, is applied only to `demo1a_`-namespace files, and never touches an untracked origin twin. The plan-checker's single blocker is a settled false positive; it was neither re-raised nor re-adjudicated here, and the module's docstring records the ruling rather than re-arguing it.
- **`repository_root` and `workspace_root` are separate parameters.** This is what lets every planted control recompute its source blob from this repository's real committed objects while writing nothing into this repository (T-1-11). Both point at the repository only when the gate runs for real.
- **An unreadable manifest raises rather than returning nothing.** A deleted or truncated manifest would otherwise read as an empty adoption set -- precisely the state that makes the gate pass while enforcing nothing.
- **JSON destinations are manifest-only, and the byte scan is what keeps them honest.** A schema or fixture file cannot carry a comment header, so the check refuses any `demo1a_` file whose CRLF-normalised bytes equal an origin population blob without an entry. Normalising before hashing matters here for the same reason it matters for the presence class: `core.autocrlf=true` with no `.gitattributes`.
- **The correction guard forbids the wording even in negation.** "This does not correct DEMO-0" still places the two records in that relation for a reader skimming the sentence, so the negation lives in the `relationship` const instead and the prose never uses a stem.
- **The registry path is derived, not typed.** It is built from the baseline version the inventory itself names, so a record built against a different baseline would cite the registry that baseline actually used.

## Deviations from Plan

### 1. [Rule 3 - Blocking] My own test file carried a wide character and broke a repository-wide pin

- **Found during:** Task 1, first run of the line-length gate after staging.
- **Issue:** the multi-byte payload in `test_the_git_blob_id_function_agrees_with_git_hash_object` was written with a literal CJK character. `tests/test_lint_line_length_regression.py::test_the_swept_surfaces_contain_no_tab_or_wide_character` pins every swept `.py` file as tab-free and single-width, because a code-point count and ruff's display-column count diverge on a wide character. The gate reported `1 failed, 7 passed`.
- **Fix:** the non-ASCII characters are now built with `chr()`, so the file's own source text never joins the population it is swept by. The payload still exercises multi-byte UTF-8. This follows the same precedent the pinning file itself uses for its fullwidth control.
- **The fix belongs to my file, not the gate.** No pin was widened and no exemption was added.

### 2. [Rule 3 - Blocking, minor] Two over-length lines of my own, fixed by rewrapping

A 104-column line in the capability test's docstring and a 103-column comment in `demo1a_reconciliation.py` (a test citation). Both rewrapped. No `# noqa`, no carve-out: the repository's line-length gate pins its exemption classes by exact identity, and widening one to admit my own prose would edit a set that exists to stop exactly that.

### 3. [Rule 2 - Missing critical] `AdoptionManifestRefusedError` added beyond the plan's export list

The plan's export list does not name an exception class, and `load_manifest` would otherwise surface a missing or malformed manifest as a bare `OSError` or `JSONDecodeError` from inside `build_record`. Failing closed with a named reason is the house style here (`ReconciliationRefusedError`), and the failure mode it closes is the one that matters: a manifest that cannot be read must not be mistaken for an empty adoption set.

### 4. [Discretion recorded] Two constants added to the adoption module beyond the plan's export list

`ADOPTION_ENFORCING_TESTS` and `MANIFEST_RELATIVE_PATH`. Task 2's declared file list does not include `demo1a_adoption_manifest.py`, so a constant naming that module's own enforcing tests had to be created in Task 1 or else live in the reconciliation module. It lives beside the checks it names, following `demo1a_readonly_proof.LAYER_ENFORCING_TESTS` exactly, and `::test_every_named_enforcing_test_is_defined_in_this_file` resolves every entry with `ast`.

### 5. [Discretion recorded] `origin_blobs` is the population's own map, not a second origin tree walk

`build_capability_figures` takes the path-to-blob mapping the rows were built from rather than a fresh `walk_blobs` of the origin commit. Both figure sources -- the onboarding inventory and the v1.10 registry -- are population paths, verified before the choice was made. This keeps the figures addressed by exactly the blobs the record already classifies and avoids roughly 250 further read-only git invocations on every build, which every test that rebuilds the record would pay. A source absent from the map raises `CAPABILITY_SOURCE_ABSENT` rather than passing silently.

### 6. [Disclosure] Each task was split into a RED and a GREEN commit

The dispatch requires RED then GREEN for a `tdd="true"` task; each task's `<acceptance_criteria>` says `git show --name-status --format= HEAD` lists exactly its five files, which assumes one commit. Plans 20-02 and 20-03 met the same tension the same way. The **union** of each task's two commits is exactly its five planned files and nothing else, verified and recorded above.

### 7. [Disclosure] Four tests beyond the plan's eighteen for Task 1

`test_the_schema_rejects_a_malformed_entry`, `test_a_schema_invalid_manifest_is_refused_by_the_check`, `test_the_header_round_trips_and_is_read_from_the_first_lines_only`, and `test_every_named_enforcing_test_is_defined_in_this_file`. The first two are the negative controls CLAUDE.md requires beside a structural constraint; the third pins a cross-phase format contract Phase 22 must write against; the fourth is what stops a renamed test from leaving a dangling citation in the tracked record. Task 2 shipped exactly the twelve tests named.

### 8. [Disclosure - tooling, not a RED defect] `gsd_run check tdd-red-evidence` was not run

The gate parses `node --test` TAP, which pytest never emits, so it returns `INVALID_RED` / `zero_tests_discovered` on a valid pytest RED; plans 20-01, 20-02 and 20-03 all hit this. Following that precedent and the dispatch's explicit instruction, the gate was not invoked. Its verdict for plan 20-04 is **not recorded, because the gate was not run** -- not because it passed. No TAP was synthesized: hand-writing a `not ok` line would fabricate exactly the artifact the gate exists to verify. The real RED evidence is in `20-RED-OBSERVATIONS.md`.

### 9. [Deliberate non-execution] No tracking helper was called and no phase-tracking file was touched

Hard constraint 8 and plan override 10 forbid any `state.*`, `roadmap.*` or `requirements.*` helper, any `.planning/STATE.md` edit, and any REQUIREMENTS.md checkbox. `.planning/STATE.md`, `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` are untouched by this plan. `requirements-completed: [RECON-03]` above is this plan's own frontmatter copied verbatim as the template requires; it does **not** mean the RECON-03 checkbox should be ticked. Phase tracking is the orchestrator's, by hand, at phase close.

`.planning/WINDOWS.md` was also left alone: this plan produced no stub, no skipped test and no unrun `<verify>`, so it has no entry to add.

---

**Total deviations:** 2 auto-fixed lint/pin conformance issues in my own new files (Rule 3), 1 missing-critical addition (Rule 2), 2 recorded discretion decisions, 3 disclosures, 1 deliberate non-execution under a binding constraint.
**Impact on plan:** no scope creep; no pin was moved; no measured figure was adjusted; no detector, glob, exemption or allowlist was weakened.

## Known Stubs

None. Every symbol in the plan's artifact table exists and is exercised by a named test, and every `mitigate` row in the plan's threat register names a check that now exists:

| Threat | Enforcing check, as shipped |
|---|---|
| T-20-36 | `::test_the_adoption_set_is_empty_and_stays_empty`, `::test_a_planted_adoption_with_a_wrong_blob_is_refused` (RED recorded), non-vacuity `::test_a_planted_adoption_with_the_correct_blob_passes` |
| T-20-37 | `::test_an_unregistered_adoption_header_is_refused`, `::test_a_header_that_disagrees_with_its_entry_is_refused`, `::test_a_code_adoption_without_a_header_is_refused` |
| T-20-38 | `::test_an_unregistered_byte_copy_of_an_origin_blob_is_refused`, with its own clean-bytes leg |
| T-20-39 | `::test_a_destination_outside_the_demo1a_namespace_is_rejected_by_the_schema` (three rejected paths, three accepted), `::test_two_entries_with_one_destination_are_refused` |
| T-20-40 | `::test_an_adoption_whose_named_test_is_not_defined_is_refused` |
| T-20-41 | `::test_an_adoption_of_a_source_not_classified_reusable_is_refused`, parametrized over three non-adoptable states and the unjudged case |
| T-20-42 | `::test_the_capability_figures_statement_never_reads_as_a_correction`, `::test_the_correction_guard_fires_on_an_injected_correction`, `::test_the_writer_refuses_a_correction_worded_statement` |
| T-20-43 | `::test_the_onboarding_registry_is_candidate_state_and_the_figures_are_non_authoritative`, `::test_the_schema_rejects_an_authoritative_or_correcting_figures_block`, `::test_a_changed_premise_is_refused` |
| T-20-44 | `::test_no_capability_figure_is_typed_into_the_builder`, `::test_the_onboarding_figures_are_read_from_the_pinned_origin_blob`, `::test_the_demo0_figures_are_read_from_the_committed_summary` |
| T-20-45 | `::test_the_adoption_module_reaches_subprocess_only_through_the_git_reader` with `::test_the_adoption_reach_check_fires_on_a_network_violator` |
| T-20-46 | `test_demo1a_reconciliation.py::test_no_demo1a_module_carries_a_phase_fifteen_signature_token`, `::test_the_demo1a_modules_do_not_perturb_phase_fifteen_component_discovery`, and the 1133-test DEMO-0 regression |
| T-20-47 | `test_demo1a_phase_governance.py::test_no_phase_twenty_document_or_test_invokes_a_bare_python`, run in this plan's verify set and covering this SUMMARY |
| T-20-48 | `::test_the_adoption_check_writes_nothing`, the `git ls-files` acceptance listing only the four `demo1a_` modules, and the porcelain comparison after every commit |

## Threat Flags

None. This plan adds no network endpoint, no auth path and no new trust boundary. `git_blob_id` is pure arithmetic over bytes already in memory; the only new external interaction is reading files under a caller-supplied workspace root, and the only git access is through the unchanged four-verb reader.

## Verification

| Check | Result |
|---|---|
| Task 1 RED (`tests/test_demo1a_adoption_manifest.py`, module absent) | **1 error in 0.27s**, ImportError on the named module |
| Task 1 GREEN (same file) | **27 passed in 39.17s**, 0 FAILED/ERROR |
| Task 1 RED control, uncaught, implemented module | `SOURCE_BLOB_MISMATCH` / `[]` / `GATE_DISCRIMINATES True` / `EXIT=1` |
| Task 1 acceptance one-liner | `ENTRIES [] ID_OK True` |
| Task 2 RED (`tests/test_demo1a_capability_figures.py`) | **1 error in 0.66s**, AttributeError on `CORRECTION_TERMS` |
| Task 2 verify set (capability + reconciliation + schema + governance) | **106 passed in 184.94s**, 0 FAILED/ERROR |
| Task 2 acceptance one-liner | `ONB 46 34 1.10 NON_AUTHORITATIVE` / `D0 80 0` / `REL RECORDED_SIDE_BY_SIDE_NEVER_A_CORRECTION` / `GATE 0 EMPTY_ENFORCED` |
| DEMO-0 regression (override 6) | **1133 passed in 1334.20s (22:14)**, 0 FAILED/ERROR - identical count to plans 20-01, 20-02 and 20-03 |
| Plan-level verification, all `tests/test_demo1a_*.py` | **214 passed in 474.38s (07:54)**, 0 FAILED/ERROR - includes the mutation kills and the read-only proof |
| Record regeneration | `write_exit=0`, `--summary-only` exit 0, `git diff --numstat` `59 0` |
| Record / narrative / manifest CR bytes | 0 / 0 / 0 |
| `20-RED-OBSERVATIONS.md` append-only | `REMOVED 0`, old bytes a prefix of new, CR 0 |
| `ruff check` on all four created or edited `.py` files | clean |
| Line-length regression gate (after each staging) | 8 passed, four times (one earlier run caught deviation 1) |
| Discovery-token grep on both shipped modules | no match |
| Reader allowlist | `['cat-file', 'for-each-ref', 'merge-base', 'rev-parse']` - unchanged |
| `git ls-files -- src/hayes_verify/demo1a_*.py tests/fixtures/demo1a` | the four modules only - nothing was adopted |
| `git status --porcelain` | **265 lines / 258 untracked** - identical to the session baseline |
| `refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` - unmoved, checked after every run |

No pass or fail was judged from a piped exit code: every pytest verdict above was read from pytest's own final summary line in a file captured outside this repository. Only one pytest process ran at a time. No `git clean`, `reset`, `stash`, `checkout --`, `restore` or `switch` was run at any point, and no fetch, merge, cherry-pick or push touched `origin/main`. The one run that invokes a git write-capable verb, `git hash-object`, is test code operating on files under `tmp_path`, which is the latitude D20-17 and D20-18 both grant explicitly.

## TDD Gate Compliance

| Task | Gate | Commit | State |
|---|---|---|---|
| 1 | RED | `1ef78e3fa1` `test(20-04)` | present - 1 error, ImportError on the absent module; labelled the weakest evidence, with the uncaught behavioural RED recorded beside it |
| 1 | GREEN | `e74619d760` `feat(20-04)` | present - 27 passed |
| 1 | REFACTOR | - | not needed; the wide-character and rewrap fixes were applied before their commits, so no separate cleanup commit was warranted |
| 2 | RED | `13b193cf78` `test(20-04)` | present - 1 error, AttributeError naming the first absent symbol |
| 2 | GREEN | `2c54358f48` `feat(20-04)` | present - 106 passed, then 214 passed across the full set |
| 2 | REFACTOR | - | not needed |

`check tdd-red-evidence` was not run for this plan; see deviation 8 for why, and for what was recorded in its place.

## Issues Encountered

- **The DEMO-0 regression took 22m14s**, consistent with plans 20-01 (21:55), 20-02 (22:05) and 20-03 (22:29), and again well above `20-VALIDATION.md`'s 10-15 minute estimate. It was backgrounded, so the 600s executor watchdog was never at risk. Later waves should keep budgeting pessimistically.
- **`build_record` is slower again**, now also building the capability figures and running the adoption gate on every call. The gate walks the four scan globs and computes a blob id per matched file, which is cheap; the figures cost two extra blob reads and no tree walk, because the population's own map is reused. The full `demo1a` set still came in at 7m54s for 214 tests, against wave 3's 7m05s for 163.
- **`core.autocrlf=true` with no `.gitattributes`** continues to warn `LF will be replaced by CRLF` for every new file. All five new files are LF on disk and LF in their blobs, so the 0-CR pins hold. Unchanged standing condition from plans 20-01 through 20-03.

## Next Phase Readiness

Ready for plan 20-05 (wave 5). It consumes, unchanged: `build_record`, `write_record`, the schema's `$defs`, and the 287 unjudged rows. Nothing in this plan touches the DEMO-0 byte-unchanged surface 20-05 pins.

Standing conditions a later wave must respect, carried forward and extended:

- **The adoption gate now runs on every `build_record` call.** A `demo1a_` file added by a later plan whose normalised bytes happen to equal an origin population blob, or which carries an adoption header with no manifest entry, will turn `adoption_gate.problems` non-empty and the writer will refuse the record. That refusal is correct; the fix is a manifest entry, never a weakened scan.
- **The interpreter sweep covers this SUMMARY**, and every command in it is spelled `./.venv/Scripts/python.exe`.
- **`judgement_review_state` stays `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`**, and the capability statement likewise records that it carries no developer review. Whether the side-by-side presentation reads correctly to a human is D8 above, for the developer at Phase 21.
- **The ref pin and the reflog expiry conditions from plan 20-03 are unchanged** and still living measurements.

## Self-Check: PASSED

- All 5 created files exist on disk and all 10 created-or-modified files are tracked.
- All 4 commit hashes resolve in `git log`, and `git rev-list --count f047bf51de..HEAD` reports 4 -- the same number recorded in `actuals.commits`, measured from the base written to disk before the first commit.
- Each task's two commits union to exactly its five planned files and nothing else.
- `git status --porcelain` is 265 lines / 258 untracked, identical to the session baseline, so nothing of this plan's is uncommitted and no unrelated Wave 2D path was disturbed.
- `refs/remotes/origin/main` still reads `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.
- Every line shape in this document was checked against the two shipped interpreter detectors before it was written.

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-16*
