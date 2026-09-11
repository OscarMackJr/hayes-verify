---
phase: 15-authority-resolution-discovery
verified: 2026-09-11T00:00:00Z
status: passed
score: 11/11 must-haves verified
covered_files:
  - .planning/REQUIREMENTS.md
  - .planning/phases/15-authority-resolution-discovery/15-01-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-01-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-02-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-02-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-03-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-03-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-04-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-04-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-05-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-05-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-06-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-06-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-07-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-07-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-08-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-08-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-09-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-09-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-10-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-10-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-11-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-11-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-12-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-12-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-13-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-13-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-14-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-14-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-15-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-15-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-16-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-16-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-17-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-17-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-18-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-18-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-19-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-19-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-20-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-20-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-21-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-21-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-22-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-22-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-23-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-23-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-24-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-24-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-25-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-25-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-26-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-26-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-27-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-27-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-28-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-28-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-29-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-29-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-30-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-30-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-31-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-31-SUMMARY.md
  - .planning/phases/15-authority-resolution-discovery/15-32-PLAN.md
  - .planning/phases/15-authority-resolution-discovery/15-32-SUMMARY.md
  - generated/demo/demo_0_authority_record.json
  - schemas/demo0_authority_record.schema.json
  - src/hayes_verify/demo0_authority_record.py
  - src/hayes_verify/demo0_component_discovery.py
  - src/hayes_verify/demo0_git_reader.py
  - src/hayes_verify/demo0_population_gate.py
  - src/hayes_verify/demo0_source_classifier.py
  - tests/test_demo0_authority_record.py
  - tests/test_demo0_authority_record_schema.py
  - tests/test_demo0_component_discovery.py
  - tests/test_demo0_git_reader.py
  - tests/test_demo0_phase_governance.py
  - tests/test_demo0_population_gate.py
  - tests/test_demo0_population_gate_mutation_kills.py
  - tests/test_demo0_review_dispositions.py
  - tests/test_demo0_source_classifier.py
covered_digest: "v1:sha256:9eea6abf8e1c7bd18a09740c2c94b583fb7db751d1c40b49be805ca4a95808f3"
behavior_unverified: 0
overrides_applied: 0
deferred:
  - truth: "AUTH-01 as written: demo_0_summary.json and the report carry both repository identities"
    addressed_in: "Phase 19"
    evidence: "Developer ruling 2026-09-10 (.planning/STATE.md Decisions, 'AUTH-01 stays unticked until Phase 19'): Phase 15's precursor record satisfies ROADMAP SC1 but not the requirement text, whose two artifacts are Phase 19 (OUT-*) outputs. Deferred to Phase 19 by developer ruling; not a gap; do not tick at Phase 15 close."
---

# Phase 15: Authority Resolution & Discovery -- Verification Report

**Phase goal:** Both repository identities are recorded exactly and resolved from Git rather than
transcribed from any document, published/candidate/activated authority is distinguishable
everywhere the reconciliation cites a source, the 80-control population gate fails closed on every
malformed shape, and current Hayes components are discovered by path rather than assumed from
historical structure.

**Verified:** 2026-09-11, at HEAD `f8f46bfa7d`.
**Status:** passed.
**Re-verification:** No. No earlier `15-VERIFICATION.md` exists in the phase directory. This is
the goal verification the round-3 ruling scheduled after plans 15-28..15-32.

**Method.** Every probe below was a pure function call made with `./.venv/Scripts/python.exe`,
after confirming that `hayes_verify` imported from this repository's own `src/`. The only
exceptions are the scratch git repositories, created under the session scratchpad. The EMS
repository was only read, never written. The phase's nine demo0 test files were each run on
their own, one process at a time. `tasklist` showed 0 interpreter processes before every run.
Every run used `--basetemp=.pytest-temp`. No full-suite run was made. No tracked file was edited.
The only file written in this repository is this report.

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|---|---|---|
| 1 | SC1: the precursor authority record carries the Hayes commit and the EMS commit, resolved from Git, plus the EMS branch, its latest tag, and the dirty-path count | VERIFIED (AUTH-01 itself deferred to Phase 19 by developer ruling) | `generated/demo/demo_0_authority_record.json` carries `hayes_verify.commit`, `ems.resolved_commit`, `ems.branch`, `ems.latest_tag` (plus `tag_command`), and both `dirty_path_count_raw` (116) and `dirty_path_count_filtered` (108), with `authoritative_dirty_path_count_field` naming which one governs. `build_authority_record` composes every field from `resolve_repository_identity` (`demo0_authority_record.py:484-522`); no field is a literal. The record validates against the current schema (probe E, 0 errors; `test_the_committed_record_validates_against_the_committed_schema` passed). `test_the_reader_resolves_both_repository_identities_live` passed. |
| 2 | SC2: every cited source path carries a classification, and a named test proves a CANDIDATE source cannot raise `demo_eligible`, observed RED before it was trusted | VERIFIED | All 11 `source_ledger` rows and every `discovered_path_classifications` entry carry a classification. `UNRESOLVED` is the deliberate fourth state (D15-11, `15-CONTEXT.md:166`). `test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` (`tests/test_demo0_source_classifier.py:1290`) passed, not skipped. The RED is recorded verbatim in `15-RED-OBSERVATIONS.md` (`1 failed, 10 deselected`, against a permissive stand-in, using the two real untracked EMS adversaries), followed by GREEN with the test byte-unchanged. Behavioural REDs for the CR-06 and GC-WR tests are in `15-GAP-RED-OBSERVATIONS.md` § Plan 15-11 onward. Probes C and D below. |
| 3 | SC3: the population gate blocks short, long, duplicate, missing-endpoint and malformed-catalog populations, each with its own exact reason, and every arm fires on absent and empty fields, not only wrong values | VERIFIED | Probe A: 42 malformed shapes, all BLOCKED. All nine distinct reason codes were observed. The clean 80-ID population is `READY_FOR_SPECIFICATION`. `test_demo0_population_gate.py` passed 17, and `test_demo0_population_gate_mutation_kills.py` passed 20, including `test_every_declared_mutant_is_killed_by_its_named_control` and `test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse`. |
| 4 | SC4: a written inventory records the current path of each section-4 component and marks absent components absent | VERIFIED | `15-COMPONENT-INVENTORY.md` § 4 has 17 rows, and § 2 reconciles the 17 components against AUTH-04's 14. Item 9 (AA4 live evaluator) is recorded `absent` against its historical path, found by three independent searches. The record's `component_inventory` agrees with the document (`test_the_record_agrees_with_the_written_component_inventory_document` passed). Items 4 and 5 are honestly recorded as untracked `CANDIDATE`. Item 15 is recorded as gitignored `UNRESOLVED`. `test_demo0_component_discovery.py` passed 13. |
| 5 | The git reader is read-only against the repositories it reads | VERIFIED | `test_no_reader_call_writes_the_index_of_the_repository_it_reads` (15-10's scratch-repo test) passed. 15-16's live before/after index triples (`15-16-SUMMARY.md:136-146`) are byte-identical for both repositories. This verification's own measurement: `../ems/.git/index` was sha256 `49f71b301fef23b9`, 94516 bytes, mtime_ns `1786980314260298200`, both before and after all probes and all nine test-file runs. The Hayes index was also unchanged (`4bde69c543e3890d`, 145568 bytes). |
| 6 | D15-19 option C: no CANDIDATE or UNRESOLVED row is ever ACTIVATED | VERIFIED | Probe C covered 7 row shapes at the pure layer, each with a valid bound record. Probe G covered the modified, untracked and draft-named cases through the reader-backed resolver. All stayed CANDIDATE or UNRESOLVED. `test_activation_precedence_matches_the_recorded_d15_19_ruling` and `test_the_reader_backed_resolver_never_raises_a_candidate_row_d15_19` both passed. |
| 7 | `evaluate_authoritative_population` refuses working-tree content under any label, and refuses any commit that is not a 40-hex object name | VERIFIED | Probe B: 12 malformed commits were BLOCKED with 0 loader calls. A `sources=` keyword raises `TypeError`. 12 loader-result shapes were BLOCKED without raising: `working_tree`, `BLOB`, `blob ` with a trailing space, `None`, empty string, absent `read_mode`, absent keys, `load_error` set, `None`, a list, and `{}`. A nonexistent 40-hex object in the real `../ems` is BLOCKED. The real `../ems` HEAD is READY with `read_mode: blob`, the non-vacuity leg. |
| 8 | An activation record naming its own source under any alternate spelling never activates, through both the pure predicate and the reader-backed resolver | VERIFIED | Probe C covered 15 spellings at the pure layer. Probe G covered 12 self-naming spellings, plus 4 non-canonical spellings of a genuine record, through the resolver in a scratch repository. None reached ACTIVATED. The same scratch repository reaches ACTIVATED for a canonical, committed, bound record, the non-vacuity leg. |
| 9 | An unreadable subdirectory never silently drops a CANDIDATE from `_discovered_path_classifications` | VERIFIED | Probe H: readable baseline `[('comp/a.py','PUBLISHED'), ('comp/locked/b.py','CANDIDATE')]`. With `comp/locked` denied: `[('comp','UNRESOLVED','SOURCE_READ_FAILED')]`, and a non-empty tracking note. `test_an_unreadable_subdirectory_leaves_a_discovered_directory_unresolved_not_narrowed` and `test_no_demo0_module_expands_a_directory_with_rglob` passed. |
| 10 | Every review finding is dispositioned, no row is `open`, and every `closed` row names tests that exist | VERIFIED | All 54 findings across the three reviews are dispositioned: 28 in `15-REVIEW.md`, 15 in `15-REVIEW-GAPCLOSURE.md`, and 11 in `15-REVIEW-GAPCLOSURE-2.md`. An independent AST check (not the phase's own checker) found every test name cited in all three records defined in `tests/test_demo0_*.py`. The only unresolved tokens were file stems, the RED-2/RED-3 node IDs in other test files, and one line-wrapped fragment. 0 `open` rows. GC2-IN-03 is `accept`, with a reason and the developer ruling cited. `test_demo0_review_dispositions.py` passed 17. |
| 11 | The historical-runner pin exempts only its own exact (file, line, hash) triple; an unpinned runner line anywhere still fails | VERIFIED | Probe F: each of the 6 pinned lines is exempt at its own coordinates and still offends. None is exempt with the same text in another file, at line+1, or with one character altered. Unpinned offending lines are flagged and are not exempt at any pinned coordinate. The one detector neighbour found is listed under Anti-Patterns (INFO). `test_demo0_phase_governance.py` passed 12. |

**Score:** 11/11 truths verified (0 present-but-behaviour-unverified).

### Deferred Items

| # | Item | Addressed in | Evidence |
|---|---|---|---|
| 1 | AUTH-01 as written (the summary and report carry both identities) | Phase 19 | Developer ruling 2026-09-10, `.planning/STATE.md` § Decisions. **Deferred to Phase 19 by developer ruling -- not a gap. AUTH-01 must stay unticked.** |

### Required Artifacts

| Artifact | Status | Details |
|---|---|---|
| `src/hayes_verify/demo0_git_reader.py` | VERIFIED | 628 lines. Six-verb allowlist; `--no-optional-locks` and `GIT_OPTIONAL_LOCKS=0`. Imported by the authority record and population gate modules. |
| `src/hayes_verify/demo0_source_classifier.py` | VERIFIED | 609 lines. Four-state classifier with row 0 bool-strict and activation consulted only at row 7. Shared `activation_record_path_is_admissible`; admission gate. |
| `src/hayes_verify/demo0_population_gate.py` | VERIFIED | 712 lines. Nine arms in tuple-driven precedence. `evaluate_authoritative_population` does its own blob read and takes no caller content. |
| `src/hayes_verify/demo0_component_discovery.py` | VERIFIED | 957 lines. 17 declared components; raising `_walk_files`. |
| `src/hayes_verify/demo0_authority_record.py` | VERIFIED | 683 lines. Composes all four modules; schema-validated atomic writer; `main()` entry point. |
| `schemas/demo0_authority_record.schema.json` | VERIFIED | `additionalProperties: false`; READY/BLOCKED and admission `allOf` invariants; population `read_mode` const `blob`. |
| `generated/demo/demo_0_authority_record.json` | VERIFIED | Committed at `2037743c8c` (15-16). Validates against the current schema with 0 errors (probe E). Volatile by design: its commits are historical measurements, as the module docstring states. |
| `15-COMPONENT-INVENTORY.md` | VERIFIED | 17-row measured inventory, 17-vs-14 reconciliation, the `UNRESOLVED` disclosure. |

### Key Link Verification

| From | To | Via | Status |
|---|---|---|---|
| `build_authority_record` | `resolve_repository_identity` (both roots) | direct call, `demo0_authority_record.py:484-487` | WIRED |
| `build_authority_record` | `evaluate_authoritative_population` | `commit=ems_identity["commit"]`, `:495-497` | WIRED |
| `evaluate_authoritative_population` | `read_blob_bytes_at` | `load_population_sources(commit=...)`, `demo0_population_gate.py:575,662` | WIRED |
| `_source_ledger` | `classify_from_git_state` then `eligibility_authority_admission` | `:331-335` | WIRED |
| `classify_source_with_activation_record` and `published_activation_record` | `activation_record_path_is_admissible` | one shared predicate, `demo0_authority_record.py:295`, `demo0_source_classifier.py:283` | WIRED |
| `_discovered_path_classifications` | `_walk_files` (raising walker) | `:392` | WIRED |
| `write_authority_record` | schema, then `_semantic_contradictions`, then atomic replace | `:617-641` | WIRED |

### Data-Flow Trace (Level 4)

| Artifact | Data | Source | Real data | Status |
|---|---|---|---|---|
| authority record `hayes_verify` / `ems` | commits, branch, tag, dirty counts | git reader, `rev-parse` / `describe` / `status` | yes; live reads, measured unchanged indexes | FLOWING |
| authority record `population_gate_result` | 80 validated IDs, `read_mode: blob` | blob at the resolved EMS commit | yes; probe B reproduced READY at the current `../ems` HEAD | FLOWING |
| authority record `source_ledger` | classification, admission | `path_git_state`, classifier, admission gate | yes | FLOWING |
| authority record `component_inventory` | paths and per-file classifications | `discover_all_components` plus the reader | yes | FLOWING |

### Behavioral Spot-Checks and Probes

The probe scripts ran as pure calls or against scratch repositories. Totals: 266 probes in all.
The pure script ran 240, of which 239 passed and 1 is the INFO detector finding. The scratch
script ran 26, of which 25 passed and 1 was a harness miss, re-probed and characterised below.

| Probe group | Count | Result |
|---|---|---|
| A. Population gate, pure. Clean 80 is READY. Blocked: short, long, duplicate, missing 001, missing 080; malformed catalog as list, None, str, controls as dict or None; substitution 050 to 081 at count 80; spellings `ems-ctrl-050`, `EMS-CTRL-050 ` (trailing space), `EMS_CTRL_050`, `EMS-CTRL-50`; entry `control_id` absent, None, empty, whitespace, int, key spelled `controlId`, entry None; `controls` key absent; key spelled `Controls`; `controls` empty; corroborator `scope_count` absent, None, `"80"`, empty string, 80.0, True, key spelled `scopeCount`, 79; corroborator None, `{}`, controls absent, controls empty, unusable entry, duplicate, ID-set differs | 43 | all PASS; each BLOCKED with its expected code; 9 distinct codes observed |
| B. Authoritative gate. Commits `None`, empty, `deadbeef`, 39 zeros, 40 uppercase `A`, 40 hex plus newline, leading space, int, bytes, `g`x40, `HEAD`, a ref name: BLOCKED, loader never called. `sources=` keyword: `TypeError`. 12 loader-result shapes: BLOCKED, none raised. Non-vacuity: a blob-shaped loader result is READY. Real `../ems`: nonexistent 40-hex object BLOCKED; HEAD `62a8955dc2...` READY with `read_mode` `blob` | 28 | all PASS |
| C. Classifier. Each of 5 git facts absent, and set to None, empty string, 0, 1, `"False"`, `"True"`, `[]`, `"false"`: all UNRESOLVED, never PUBLISHED. `{}` is UNRESOLVED. `classify_source` with any fact None is UNRESOLVED. Record for another path; 7 `activated_source_path` spellings; record path absent, empty, None, int; 6 record-state defects; 15 self-naming spellings: none ACTIVATED. D15-19: 7 CANDIDATE/UNRESOLVED shapes with a valid record stayed put. Non-vacuity: a valid bound record is ACTIVATED | 94 | all PASS |
| D. Admission. CANDIDATE and UNRESOLVED refused. Source path empty, whitespace, None, int refused. Classification lowercase, trailing space, empty, None, list, set refused, none raised. PUBLISHED and ACTIVATED with a named path admitted | 16 | all PASS |
| E. Schema. Committed record valid. Rejected: READY with a blocking reason (including an empty-string one); empty ledger; 10-row ledger; ledger absent; admitted CANDIDATE; admitted UNRESOLVED; refusal reason empty or null; PUBLISHED with a CANDIDATE reason; population `read_mode` of `working_tree`, null, `BLOB` or absent; ledger `read_mode` `Blob`; READY with 081 substituted, with 79 IDs, with null corroborator count, or with `load_error` set; BLOCKED with validated IDs or an empty reason; Hayes commit absent, empty or uppercase; EMS commit absent; branch empty; `latest_tag` empty or absent; dirty count absent or -1; `provider_error` set; 16 components; a classification missing its reason; an extra field. Accepted: `latest_tag` null (tagless) | 37 | all PASS |
| F. Pin mechanism: 6 pins exact, still offending, and not transferable to another file, line or text; 9 unpinned forms, each checked for flagging and for exemption; the bound form is not flagged | 22 | 21 PASS, 1 INFO (see Anti-Patterns) |
| G. Reader-backed resolver in a scratch repository: non-vacuity ACTIVATED; 12 self-naming spellings; 4 non-canonical spellings of a good record; D15-19 for modified, untracked and draft-named; a working-tree-only record | 21 | all PASS |
| H. Unreadable subdirectory: readable baseline; denied subdirectory gives one UNRESOLVED entry and no silent drop; the note is non-empty | 3 | all PASS |
| I. Parent stat denied (the item left open) | 2 + 5 re-probes | see "Parent-stat residual" below |

**Per-file test runs (targeted, each file run on its own, 0 interpreter processes before each):**
`test_demo0_git_reader` 26 passed; `test_demo0_source_classifier` 30 passed;
`test_demo0_population_gate` 17 passed; `test_demo0_population_gate_mutation_kills` 20 passed;
`test_demo0_component_discovery` 13 passed; `test_demo0_authority_record_schema` 43 passed;
`test_demo0_authority_record` 30 passed; `test_demo0_review_dispositions` 17 passed;
`test_demo0_phase_governance` 12 passed. **208 passed, 0 failed, 0 skipped.** That is 190 at
15-27 plus 18 from round 3.

### Probe Execution

No `scripts/*/tests/probe-*.sh` probe is declared by any Phase 15 plan, and none exists for this
phase. The probe scripts above are this verifier's own, kept in the session scratchpad and never
committed.

### Requirements Coverage

| Requirement | Source plans | Status | Evidence |
|---|---|---|---|
| AUTH-01 | 15-01, 15-07/08, 15-10, 15-16 and others (16 plan declarations) | **Deferred to Phase 19 by developer ruling** (not a gap) | ROADMAP SC1 is met by the precursor record, truth 1. The requirement text needs Phase 19 artifacts. Must stay unticked. |
| AUTH-02 | 21 plan declarations | SATISFIED | Truths 2, 6 and 8; probes C, D and G. |
| AUTH-03 | 20 plan declarations | SATISFIED | Truths 3 and 7; probes A, B and E. |
| AUTH-04 | 15 plan declarations | SATISFIED | Truths 4 and 9; probe H. |

No orphaned requirement. REQUIREMENTS.md maps exactly AUTH-01..04 to Phase 15, and every one is
claimed by at least one plan.

### Full-Suite Evidence (recorded verbatim; no new run was made)

1. **15-09, the phase's one budgeted run** (`15-09-SUMMARY.md:106-111`):
   `3 failed, 1446 passed in 179.19s (0:02:59)`. Failed:
   `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`,
   `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`
   (these two are RED-2/RED-3, the D2 accepted residual), and
   `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`
   (new; fixed in `22ce68cf26`, re-verified only by targeted runs at the time).
2. **15-17, the developer-authorised second run** ("authorize the second full-suite run when
   15-17 asks"): collect `1511 tests collected in 0.77s`; final line
   `2 failed, 1509 passed in 229.55s (0:03:49)`. Failed set exactly RED-2 and RED-3.
   `1511 - 2 = 1509`; `1362 + 147 = 1509`.
3. **15-27, the developer-authorised round-2 run** ("authorise round-2 full-suite run"): collect
   `1554 tests collected in 1.36s`; final line `2 failed, 1552 passed in 322.35s (0:05:22)`.
   Failed set exactly RED-2 and RED-3. `1554 - 2 = 1552`; `1362 + 190 = 1552`. Budget spent.

RED-2 and RED-3 are the D2 accepted residual and are not a gap. Round 3 (15-28..15-32) ran no
full suite, and none was authorised. Its surface is covered here by the 208-test targeted runs
above.

**`15-VALIDATION.md` `nyquist_compliant`:** `false`, set by 15-09 because the qualifying run
observed a new failure. Neither 15-17 nor 15-27 changed it. The file's content dates from 15-09;
no later SUMMARY edits or claims to edit `15-VALIDATION.md`; its sign-off reads "Approval:
pending". Both later runs would have met the Step D condition (failures limited to the accepted
residual), but no plan flipped the flag on that evidence. This is a process item (INFO), not a
phase-goal gap.

### Parent-stat residual (round-3 observation 1, left open for goal verification)

**Measured.** Denying the current user only read-attributes, or read, list and traverse, on the
parent directory, without inheritance, does **not** trigger the failure. Windows' bypass-traverse
privilege lets `is_dir()` succeed. The path then either walks normally, or is recorded as
`UNRESOLVED / SOURCE_READ_FAILED`, or its file is recorded `CANDIDATE` (git sees it as modified or
untracked). Only a full, inherited deny (`(OI)(CI)(F)`) on the parent reproduces 15-30's finding:
`_discovered_path_classifications` raises an uncaught `PermissionError` from the `is_dir()`
pre-check, and returns nothing.

**Assessment: an acceptable residual, not a gap.** This is the verifier's assessment, not a
developer ruling. The reasons:

- The direction is fail-loud. `build_authority_record` raises before `write_authority_record` is
  reached, so no record, and no false authority, reaches disk. The previously committed record
  is untouched, because the writer is never entered.
- None of the four goal clauses is falsified. No component is recorded `found` or `PUBLISHED`
  when it is not.
- It is unreachable at HEAD: no component directory is unreadable.
- Its only cost is presentation. `main()` exits with a traceback rather than the named
  `EXIT_AUTHORITY_RECORD_INVALID`, the same "no named outcome" class GC-IN-06 closed for
  legitimate refusals. That is INFO.

It needs no human decision to pass this phase. If the developer wants the acceptance on record,
it belongs in the next review-disposition document as an `accept` row. Neither the orchestrator's
delegation decision nor this report is a developer ruling on it.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|---|---|---|---|---|
| `src/hayes_verify/demo0_*.py`, `tests/test_demo0_*.py`, schema | -- | No unreferenced debt marker. The one hit is a test's placeholder-rejection vocabulary set (`tests/test_demo0_authority_record.py:56`), not a marker. | -- | none |
| `tests/test_demo0_phase_governance.py` | 299-302 | A neighbour of the interpreter-binding detector. A bare runner word followed by no argument is exempt by design, as prose. That also exempts genuine argument-less commands after a command separator or a directory change inside a subshell. The forms measured are quoted in the fence below. With any argument (a path or `-q`), each form is flagged. | INFO | Governance-document hygiene (T-1-28 surface), not a phase-goal truth. No current phase document contains the form, and the gate passed. It belongs in the next review document with a distinct prefix. |
| `generated/demo/demo_0_authority_record.json` | ledger rows | Admitted `PUBLISHED` rows carry `read_mode: working_tree`. That field records where `content_declared_status` was read, not where authority came from. Admission rests on the git fact (tracked and clean). | INFO | Informational field only. Phase 16 decides what `content_declared_status` means for eligibility (D15-06). |
| `.planning/phases/15-authority-resolution-discovery/.continue-here.md` | 16 | Stale handoff: it still says "NEXT: 15-20". | INFO | Process only. It must not be acted on as written. |

The detector neighbour forms, quoted (fenced, because this file is scanned by the gate):

```text
(cd ../other && pytest)
x && pytest
cd ../other && pytest
```

Scratch probe observation (INFO): with a full inherited deny, a committed and clean file under a
denied parent classified `CANDIDATE / SOURCE_TRACKED_BUT_MODIFIED`. That is the fail-closed
direction.

### Rulings applied, not re-decided

- D15-19 = option C (developer, 2026-09-10): applied. Probes C and G, truth 6.
- AUTH-01 stays unticked until Phase 19 (developer, 2026-09-10): applied. Deferred, not a gap.
- 15-RESEARCH.md's ten commands, corrected in place (developer, 2026-09-10): applied. Not a gap.
- Six historical SUMMARY runner lines pinned by exact hash, not edited (developer, 2026-09-10):
  applied. Probe F confirms the pin is exact.
- Round-2 full-suite run authorised and spent (`2 failed, 1552 passed`). RED-2 and RED-3 are the
  D2 residual: applied.
- Round 3 ruled; round-3 planner choices confirmed (GC2-IN-03 accept; refuse, not normalise):
  applied. Probe G confirms refusal without normalisation.
- Developer delegation for 15-30..15-32: the parent-stat item's non-fix is an **orchestrator
  decision under delegation**, not a developer ruling, and is recorded as such above.

### Human Verification Required

None. The three manual-only rows in `15-VALIDATION.md` are settled by written record:

- the 17-vs-14 reconciliation is `15-COMPONENT-INVENTORY.md` § 2;
- the `UNRESOLVED` fourth state is disclosed in § 3 and in D15-11;
- both dirty counts and the authoritative field are in the record.

### Worktree

Measured after all probes and test runs: 7 modified / 255 untracked, unchanged from the phase
baseline. The Wave 2D fingerprint is `e3f9c8934335cc865d929552b411ff96fc5b343e`, unchanged. No
phase path is modified. The only new path is this report.

### Gaps Summary

No gaps. Every must-have truth is VERIFIED by code inspection, passing named tests, and
verifier-run probes that cover absent and empty fields and alternate spellings, not only wrong
values. No disposition row in any of the three records is `open`. Every WARNING-or-above finding
in all three reviews is `closed`, `corrected`, or `accept` with a reason. AUTH-01 is deferred to
Phase 19 by developer ruling. The parent-stat item is an acceptable fail-loud residual. The four
INFO items above do not bear on the goal.

---

_Verified: 2026-09-11_
_Verifier: Claude (gsd-verifier)_
