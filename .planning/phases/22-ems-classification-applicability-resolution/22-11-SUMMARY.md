---
phase: 22-ems-classification-applicability-resolution
plan: 11
subsystem: applicability-resolution
tags: [gap-closure, round-2, gc-wr-01, gc-wr-04, gc-wr-05, wr-06, t-22-59, d22-06, d22-07, d22-08, tdd, mutant-matrix]
status: complete

# Dependency graph
requires:
  - phase: 22-ems-classification-applicability-resolution
    provides: "22-10's module and test file as committed (strict reader, sentinel, unread exemption, 34 legs, the stand-in guard); 22-REVIEW-GAPCLOSURE.md GC-WR-01, GC-WR-04, GC-WR-05; the reviewer's gc_mutant_plugin.py"
provides:
  - "_not_applicable_authority_recognised as exactly the conjunction of _authority_keys_recognised, _authority_kind_recognised and _authority_ref_recognised, each looked up at call time"
  - "CAPABILITY_CONTROL_GATES binds RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND to test_the_authority_kind_clause_is_load_bearing (T-22-101 supersedes T-22-59's enforcement claim)"
  - "A seventh record key, resolution_basis: {rule_kind, authority_kind, authority_ref} on RESOLVED_NOT_APPLICABLE / RESOLVED_APPLICABLE, None on every refusal; _resolution_record's basis keyword is required"
  - "_entry_attributable(entry, document): passthrough decided by the element and the document, never the code; _UNATTRIBUTABLE_ENTRY_CODES deleted; _entry_resolution_record's document keyword is required"
  - "Eight new tests (17 items) in Task 1 and two legs in Task 2; five new load-bearing legs (39 in all)"
affects: [23-supported-control-profile]

# Actuals (#2632)
actuals:
  tokens: 9850     # chars/4 over the added lines of the two task commits (39388 chars); excludes this SUMMARY
  tasks: 2
  commits: 2       # measured: git rev-list --count 1b872b326c..HEAD before this SUMMARY's commit
  plan_head_before: 1b872b326cc5f378d5094412ef61cf6ef4ba4c1d

tech-stack:
  added: []
  patterns:
    - "A recogniser with N clauses is factored into N named predicates, so each clause has a leg that neutralises exactly it in place; the factored form is proven equal to the old one by the whole file passing and by the reviewer's mutants failing only the items derived"
    - "Provenance of an answer is carried beside a closed-schema citation, never inside it"
    - "Attribution of an element's declarations is a property of the element and the document, never of the walked code"

key-files:
  created:
    - .planning/phases/22-ems-classification-applicability-resolution/22-11-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_applicability_resolution.py
    - tests/test_demo1a_applicability_resolution.py
    - .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md

key-decisions:
  - "The resolution_basis record key, its shape and its presence on every record (None on refusals) are the PLANNER's design decision 3, made under the orchestrator's ruling that these findings need no developer ruling. They are not a developer ruling, and this executor made no ruling of its own."
  - "Element-based attribution (design decision 4) removes only the shared and id-less part of the document-refusal passthrough; round-1 IN-03's unique-element residue is left open by the orchestrator's scope."
  - "T-22-59's enforcement claim is superseded by T-22-101 and a new RED paragraph; 22-06-PLAN.md is not edited."

patterns-established:
  - "_authority_walk / _authority_clause_pair: a clause leg computes the recognised control unpatched first, then the real/neutralised pair through _load_bearing_pair"
  - "_passthrough_projection: a module-level sweep projection, so a leg needing the same call twice defines no nested function"

requirements-completed: [APPLIC-01, APPLIC-02, APPLIC-03]  # the plan's own list; REQUIREMENTS.md not ticked (override 10)

duration: about 115 min
completed: 2026-09-19
---

# Phase 22 Plan 11: GC-WR-01 Clause Legs, GC-WR-04 resolution_basis, GC-WR-05 Element Attribution Summary

**What changed.** The not-applicable-authority recogniser is now exactly the conjunction of three
clause predicates, and each clause is held by a named leg and by reproduction values that fail
when that clause alone is deleted. Under the reviewer's three mutants, the whole file went from
`273 passed` to `5`, `6` and `4` failed items. The authority kind's capability gate now names the
leg that reads the kind. Every record carries a seventh key, `resolution_basis`. On a resolving
record it names the two `HAYES_HYPOTHETICAL_` kinds and the authority ref that granted the answer.
On every refusal it is `None`. Under a document-level refusal, a shared or id-less element passes
nothing through, and the single call equals every sweep record for a shared id. `RESOLUTION_CODES`
stays sixteen, the D22-06 citation and `schemas/` are unchanged, and the eighty real records
differ only by `resolution_basis: None`.

## Performance

- **Duration:** about 115 min. This includes six whole-file mutant runs (about 3.4 min each), a
  24.8-min DEMO-0 regression and a 13.3-min glob.
- **Started:** 2026-09-19T06:20Z (UTC), approximately.
- **Completed:** 2026-09-19T08:30Z (UTC), approximately.
- **Tasks:** 2
- **Files modified:** 3 (plus this SUMMARY)

## Task Commits

| Task | Commit | Files (exactly, from `git show --name-status --format= HEAD`) |
|------|--------|------|
| 1 -- recogniser factored, gate re-pointed, `resolution_basis`, element attribution; 17 reproduction items; 3 deliberate edits | `fd1c085eec` | `M src/hayes_verify/demo1a_applicability_resolution.py`, `M tests/test_demo1a_applicability_resolution.py` |
| 2 -- two legs; five legs observed; mutant matrix; RED sections 22-11 Task 1 and Task 2 | `a2c6771c63` | `M .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md`, `M tests/test_demo1a_applicability_resolution.py` |

## Preconditions (Task 1), as measured

- HEAD `1b872b326c`. Both files clean: `EXIT=0`.
- The module check (`_refuse_duplicate_members`, `_UNREADABLE_DOCUMENT`,
  `_UNATTRIBUTABLE_ENTRY_CODES`, sixteen codes): `EXIT=0`.
- Porcelain saved: `EXIT=0`, 265 lines. `../ems` porcelain: `EXIT=0`, 116 lines.
- Collect-only of the applicability file: `273 tests collected in 0.25s`.

## GC-WR-01 reproduced first: the reviewer's three mutants over the committed file

The reviewer's `gc_mutant_plugin.py` was used unchanged from the session scratchpad. The three
runs were backgrounded and ran one at a time, before any test was written:

| Mutant | Install line, verbatim | Summary line, verbatim |
|--------|------------------------|------------------------|
| `no_kind_check` | `[gc-mutant] installed no_kind_check over r._not_applicable_authority_recognised` | `273 passed in 200.57s (0:03:20)` |
| `no_ref_check` | `[gc-mutant] installed no_ref_check over r._not_applicable_authority_recognised` | `273 passed in 199.01s (0:03:19)` |
| `no_keyset_check` | `[gc-mutant] installed no_keyset_check over r._not_applicable_authority_recognised` | `273 passed in 196.74s (0:03:16)` |

Pre-registered: `273 passed` each, with the install line. It matched.

## RED evidence (Task 1, against the committed module at `1b872b326c`)

- **First attempt, disclosed and not counted:** `17 failed, 273 deselected in 23.12s`. My own
  reproduction test compared the sweep's three-tuple `_outcome_summary` with a four-tuple, so all
  seven reproduction items failed on the test's shape. The module's answer in that diff was the
  correct one. I rewrote that one assertion to compare `(control_id, _outcome_summary(record))`.
  No expected value and no module line changed. See Deviation 1.
- **The RED:** **`10 failed, 7 passed, 273 deselected in 22.27s`**. Pre-registered:
  `10 failed, 7 passed`. It matched.
  - **7 passed:** the seven reproduction values. The committed recogniser is correct.
  - **GC-WR-04 (3 items):**
    - both provenance items: `assert 'HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1' in '{"control_id": "SYN-CTRL-001", ... "ems_required_non_repository_authority": null}'`;
    - the seven-key test:
      `Left contains 96 more items, first extra item: ('EMS_SOURCE_REFUSED_AS_AUTHORITY', ['resolution_basis'])`.
  - **GC-WR-05 (3 items):** each reads `At index 0 diff: ('SYN-FIRST', 'EMS') != (None, None)`.
  - **Binding test (1 item):**
    `- test_the_authority_kind_clause_is_load_bearing` / `+ test_an_unrecognised_not_applicable_authority_refuses`.
    This is the binding check observed firing on the committed old gate.
  - **Three clause legs:** `AttributeError: ... has no attribute '_authority_kind_recognised'`,
    and the same for `'_authority_ref_recognised'` and `'_authority_keys_recognised'`. They
    failed only because the factored predicates did not exist yet.
- **Reproduction values under each mutant** (`-k test_a_mapping_authority_outside_the_recognised_shape_refuses`):

  | Mutant | Summary line, verbatim | Failing ids |
  |--------|------------------------|-------------|
  | `no_kind_check` | `2 failed, 5 passed, 283 deselected in 4.60s` | `wrong_kind`, `rule_kind_as_authority_kind` |
  | `no_ref_check` | `3 failed, 4 passed, 283 deselected in 5.36s` | `empty_ref`, `unstripped_ref`, `integer_ref` |
  | `no_keyset_check` | `1 failed, 6 passed, 283 deselected in 5.12s` | `extra_scope_key` |

  Pre-registered 2/3/1 with those ids. It matched. `kind_only` failed under none of the three,
  because no single-clause mutant kills it. It stays as a refusal regression value.

The verbatim quotes are in `22-RED-OBSERVATIONS.md` § `22-11 Task 1`.

## GREEN and verify

- **Task 1, applicability file (backgrounded):** **`290 passed in 199.82s (0:03:19)`**
  (273 + 17), as pre-registered. Every existing test named in the second acceptance criterion
  passed unchanged in that run:
  - `test_an_unrecognised_not_applicable_authority_refuses`, with its 26 values and `26` assertions
    untouched;
  - `test_the_not_applicable_authority_recognition_check_is_load_bearing`;
  - `test_every_declared_capability_control_names_a_gate_that_exists`;
  - `test_duplicate_control_ids_refuse_as_ambiguous_in_both_entry_points`;
  - `test_the_sweep_and_the_single_control_entry_point_agree`;
  - `test_every_adjacent_precedence_stage_is_observed_in_order`;
  - `test_the_stage_chain_fires_on_an_installed_reorder`;
  - `test_the_eighty_resolutions_carry_the_measured_authority_distribution`;
  - `test_the_authority_distribution_witness_is_load_bearing`;
  - and D22-08's two synthetic reachability legs.
- **Task 1, second verify:**
  `(16, True, False, False, False, True, False, 'test_the_authority_kind_clause_is_load_bearing')`
  and `EXIT=0`.
- **Closed surfaces, after Task 1:** `git diff --quiet` over `schemas/`, `pyproject.toml`,
  `src/hayes_verify/demo1a_git_reader.py`, `src/hayes_verify/demo0_source_classifier.py` and
  `22-06-PLAN.md` gave `EXIT=0`.
- **DEMO-0 regression (override 6, backgrounded, after Task 1's commit):** 31
  `tests/test_demo0_*.py` files plus `tests/test_portfolio_enforced_claim_gate.py`. Result:
  **`1133 passed in 1490.36s (0:24:50)`**.
- **Task 2, first verify** (the applicability and governance files, backgrounded):
  **`298 passed in 208.85s (0:03:28)`** (292 + 6), as pre-registered.
- **Task 2, second verify (closure audit):** **`(24, [], 39, [])`** and `EXIT=0`. That is
  twenty-four promised names, none missing, thirty-nine legs and no uninstalled stand-in. The
  file has 122 top-level `test_` functions, as pre-registered.
- **Plan-end glob** (all 22 `tests/test_demo1a_*.py` files, backgrounded):
  **`965 passed in 798.26s (0:13:18)`**, as pre-registered (946 + 19).
- **Lint:** ruff printed `All checks passed!` on both edited `.py` files after each task, and no
  line exceeds 100 columns. `tests/test_lint_line_length_regression.py` read
  `1 failed, 7 passed in 1.35s` after Task 2 (and `1.57s` after Task 1). In both runs `arrived:`
  names only `src/hayes_verify/demo1a_reconciliation.py` and `left: []`, which is the carried
  baseline.

## Task 2: the five legs, observed

- Without a plugin, the five legs gave `5 passed, 287 deselected in 2.34s`.
- Ten scratch-plugin runs, all in the session scratchpad, gave `1 failed, 291 deselected` every
  time:
  - The **stub** runs failed at the neutralised assertion. The three clause legs failed at
    `assert neutralised is None`, the basis leg at `assert neutralised["resolution_basis"] is None`,
    and the attribution leg at its neutralised projection.
  - The **neutralise** runs failed at the real assertion. The three clause legs failed at
    `assert real == r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED`, the basis leg at
    `assert real["resolution_basis"] == _expected_resolution_basis()`, and the attribution leg at
    `At index 0 diff: ('SYN-1', 'SYN-FIRST', 'EMS') != ('SYN-1', None, None)`.
- Pre-registered: `1 failed` in all ten runs. It matched. The full table is in
  `22-RED-OBSERVATIONS.md` § `22-11 Task 2`.

## The final mutant matrix (whole file, 292 items, backgrounded, one run at a time)

| Mutant | Summary line, verbatim | Failing items (the assertion each fails at) |
|--------|------------------------|---------------------------------------------|
| `no_kind_check` | `5 failed, 287 passed in 208.67s (0:03:28)` | `[wrong_kind]`, `[rule_kind_as_authority_kind]`; kind leg (real); ref and key-set legs (neutralised) |
| `no_ref_check` | `6 failed, 286 passed in 206.65s (0:03:26)` | `[empty_ref]`, `[unstripped_ref]`, `[integer_ref]`; ref leg (real); kind and key-set legs (neutralised) |
| `no_keyset_check` | `4 failed, 288 passed in 211.95s (0:03:31)` | `[extra_scope_key]`; key-set leg (real); kind and ref legs (neutralised) |

Each output carried its `[gc-mutant] installed ...` line. Pre-registered: `5 failed, 287 passed`,
`6 failed, 286 passed` and `4 failed, 288 passed`, with the derived ids and assertions. It matched.

## The three deliberate test changes (each is the fix, not collateral)

1. **`_walked_code` passes `document=document`** to `r._entry_resolution_record`. The builder's new
   `document` keyword is required, so the 22-09 stage-chain helper could not build a record
   without it. A one-line comment names 22-11.
2. **`test_the_phase_closes_with_both_resolving_branches_still_reachable` gains one assertion:**
   `single["resolution_basis"] == _expected_resolution_basis()`. This is the reviewer's own
   GC-WR-04 suggestion, and D22-08's phase-close witness now also witnesses provenance.
3. **`test_every_declared_capability_control_names_a_gate_that_exists` gains one docstring
   sentence**, saying plan 22-11 re-pointed the authority-kind gate. Its assertions are unchanged.

## The T-22-59 correction

T-22-59's Mitigation Plan cell in `22-06-PLAN.md`, and the `CAPABILITY_CONTROL_GATES` binding,
named `test_an_unrecognised_not_applicable_authority_refuses` as the enforcing check for
`RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND`. That test never compared the kind: its twenty-six bare
values all fail the mapping or key-set test first, and the three `273 passed` mutant runs are the
measurement. Under CLAUDE.md § Threat models, that is a named gate that does not enforce what it
claims. T-22-101 in `22-11-PLAN.md` supersedes the claim for the kind, ref and key-set clauses. The
binding now names `test_the_authority_kind_clause_is_load_bearing`, and
`test_the_authority_kind_control_is_gated_by_the_leg_that_reads_the_kind` asserts that binding and
that the old gate reads neither the constant nor the predicate. `22-06-PLAN.md` is not edited. The
correction is recorded in `22-RED-OBSERVATIONS.md` § `22-11 Task 1`.

## Round-2 closure audit: finding to tests

| Finding | Plan | Reproduction test | Load-bearing leg |
|---------|------|-------------------|------------------|
| GC-CR-01 (Critical) | 22-10 | `test_a_repeated_member_name_at_any_depth_refuses_as_unreadable` | `test_the_repeated_member_refusal_is_load_bearing` |
| Round-1 IN-02 (both halves) | 22-10 | `test_a_non_standard_json_constant_refuses_as_unreadable` | `test_the_non_standard_constant_refusal_is_load_bearing` |
| GC-IN-01 | 22-10 | `test_a_json_null_registry_document_is_read_rather_than_unreadable` | `test_the_parse_failure_sentinel_is_load_bearing` (and `test_the_document_unreadable_check_is_load_bearing`, re-pointed) |
| GC-WR-01 | 22-11 | `test_a_mapping_authority_outside_the_recognised_shape_refuses` | `test_the_authority_kind_clause_is_load_bearing`, `test_the_authority_ref_clause_is_load_bearing`, `test_the_authority_key_set_clause_is_load_bearing`; binding: `test_the_authority_kind_control_is_gated_by_the_leg_that_reads_the_kind` |
| GC-WR-02 | 22-10 | `test_an_unhashable_record_code_is_reported_rather_than_raising` | `test_the_unread_code_type_check_is_load_bearing` |
| GC-WR-03 | 22-10 | `test_an_unread_code_record_that_is_not_unresolved_is_reported` | `test_the_unread_record_applicability_check_is_load_bearing` |
| GC-WR-04 | 22-11 | `test_a_resolved_record_names_the_hayes_hypothetical_shapes_it_applied`, `test_every_record_carries_exactly_the_seven_record_keys` | `test_the_resolution_basis_is_load_bearing` |
| GC-WR-05 | 22-11 | `test_a_document_refusal_attributes_no_passthrough_to_a_shared_or_id_less_element` | `test_the_entry_attributability_check_is_load_bearing` |

- **Round-1 residues closed through round 2.** GC-CR-01 (22-10) closed the residues of CR-02 (a
  repeated `when` or `rule_kind`), CR-03 (a repeated `control_id`) and WR-07 (a repeated flag).
  GC-WR-01 (this plan) closes WR-06's residue.
- **Open, as information, and not claimed closed:**
  - **GC-IN-02:** the citation gate accepts any 40-hex commit and blob. It checks shape, not
    provenance.
  - **Round-1 IN-03:** passthrough for a *unique* well-formed element under a semantics refusal,
    and passthrough types that are unvalidated. GC-WR-05 removed only the shared and id-less part.
    `_UNIQUE_OTHER_ID` still carries `SYN-OTHER`/`PLATFORM`, and the GC-WR-05 test asserts that
    residue deliberately.
  - **IN-04:** `_with` shadows `copy`.
  - **IN-05:** blank lines before the 22-04 RED section.
  - **IN-06:** the governance reach check declares four plans. 22-10 and 22-11 are scanned by the
    glob but not reach-asserted.
  - **The cited-unread-record observation (22-08):** still open.

## Environment and tracking invariants

- **Porcelain:** 265 after each commit, and no new `??` path (the start and final `??` lists are
  identical).
- **`../ems`:** `git -C ../ems status --porcelain` gave `EXIT=0` and 116 lines at start and end.
- **Protected files:** `git diff --quiet` over `STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md`,
  `22-CONTEXT.md`, `22-REVIEW.md`, `22-REVIEW-GAPCLOSURE.md`, `22-06-PLAN.md`, `22-09-PLAN.md` and
  `schemas/` gave `EXIT=0`.
- **`22-RED-OBSERVATIONS.md`:** `git show --format= --numstat HEAD` gave `213	0`, so no line was
  removed. It now has 24 `## 22-` sections and 0 CR bytes.
- **Not used:** no gsd state, roadmap or requirements helper, and no ruling authored. D22-07 and
  D22-08 were not re-opened. Both still hold, witnessed by the eighty-control test and the two
  reachability legs.
- **Discovery tokens (override 7):** none of the new names contains a listed token.

## Deviations from Plan

None changes behaviour or a pre-registered figure. Every one is disclosed.

1. **[Rule 1 - Bug in my own new test] Task 1 RED had a first, invalid attempt.** Its figure was
   `17 failed` where `10 failed, 7 passed` was pre-registered. The seven extra failures were all
   `test_a_mapping_authority_outside_the_recognised_shape_refuses`, at the sweep assertion. The
   test compared `_outcome_summary(swept)`, which yields `(control_id, code, count)` for a sweep,
   with `(control_id, code, applicability, count)`. Such a test would fail against any module,
   correct or not. I did not treat this as an override-13 measurement of the module, because the
   module's answer in the diff was the correct one. I fixed the assertion's shape only, then
   re-ran the RED, which matched. The orchestrator may judge that override 13 required a stop
   here instead. The first attempt's output is disclosed in both this SUMMARY and the RED
   section.
2. **Order of the Task 1 DEMO-0 run.** Step D lists the DEMO-0 regression before the commit. Hard
   rule 3 requires committing a finished, green task before any long regression, so Task 1 was
   committed at `fd1c085eec` and DEMO-0 ran on the committed module. While it ran, I appended the
   two Task 2 legs to `tests/test_demo1a_applicability_resolution.py`. No `test_demo0_*` file or
   module was edited. DEMO-0 read `1133 passed`.
3. **Task 2's collect-only precondition** (`290 tests collected`) was not run as a separate
   collect-only. The Task 1 verify, `290 passed`, ran on exactly the committed content, and the
   Task 2 legs were appended afterwards.
4. **Extra test-local helpers.** Beyond `_MAPPING_SHAPED_AUTHORITY_VALUES` and
   `_EXPECTED_RECORD_KEYS`, the file adds:
   - `_K`, `_PASSTHROUGH_KEYS`, `_APPLICABLE_TARGET`;
   - `_expected_resolution_basis`, `_authority_walk`, `_authority_clause_pair`;
   - `_top_level_function`, `_reads_the_authority_kind`, `_gc_wr05_controls`, `_passthrough`;
   - Task 2's `_passthrough_projection`, which exists so the attribution leg defines no nested
     function.

   None of these is a test function or a leg.
5. **Assertion order.** The provenance test asserts `single["code"] == code` before the
   rule-kind-in-JSON assertion (override 26: compare first against something the committed module
   declares). The GC-WR-05 test asserts `len(swept) == 5` first. Every other assertion is in the
   plan's order.
6. **`_resolution_basis` tolerates a non-mapping rule or authority** by reading from `{}`. It is
   only called after the walk has recognised both, so this never changes an answer. It keeps the
   plan's "each through `.get`" safe if a leg neutralises a recogniser.
7. **No plan-commit ledger file** (protocol 0c) was written. `plan_head_before` is the dispatch's
   HEAD, `1b872b326c`, and `commits: 2` is `git rev-list --count 1b872b326c..HEAD`, measured
   before this SUMMARY's commit.

## Known Stubs

None.

## Threat Flags

None. The change adds no endpoint, file access, git verb or schema surface. `resolution_basis` is
record shape inside the existing module. T-22-102 and T-22-103 cover it.

## Self-Check: PASSED

- The three modified files and this SUMMARY exist.
- Commits `fd1c085eec` and `a2c6771c63` are in `git log`.
- Every figure above is quoted from a redirected output file in the session scratchpad (`r11_*`).
