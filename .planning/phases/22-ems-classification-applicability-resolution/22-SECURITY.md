---
phase: "22"
slug: "ems-classification-applicability-resolution"
status: verified
# threats_open = count of OPEN threats at or above workflow.security_block_on severity (the blocking gate)
threats_open: 0
asvs_level: 1
block_on: high
created: "2026-09-19"
updated: "2026-09-19"
---

# Phase 22 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail. Created by
> `/gsd-secure-phase 22` (State B) on 2026-09-19. The register is generated from the twelve plans'
> committed `<threat_model>` blocks (the last such block in each file: 22-12-PLAN.md also carries the
> literal string inside a verify command, and a first-match parse silently returns 108 rows).

**PHASE 22 THREAT-SECURE — `threats_open: 0` of 116 registered threats** (114 mitigate, 2 accept;
41 critical, 45 high, 27 medium, 3 low).

The first audit on 2026-09-19 did **not** pass. It found `threats_open: 1`: T-22-100 (high) was open
because the authority-ref clause's declared contract — a non-empty, stripped, *printable* string —
was enforced for only three of its four conjuncts. A mutant deleting `isprintable()` passed every
test (review finding GC2-WR-02, reproduced independently by the auditor). T-22-40 (medium,
non-blocking) was open because the governance sweep declared 4 of 11 plans and its withheld-plan leg
subtracted a name instead of observing the scanner (round-1 IN-06). T-22-25 and T-22-42 closed but
their cells named no executable check, contrary to the CLAUDE.md rule. The orchestrator neither
accepted nor narrowed T-22-100 — accepting a high risk is the developer's call — and closed all four
through gap plan 22-12 (tests and planning records only) with superseding rows T-22-109..T-22-116.
Both audits are recorded below; the first is not retro-edited.

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| `../ems` pinned commit → resolver | EMS authority read only from the developer-confirmed commit's committed objects through the read-only four-verb git reader (D22-01) | registry JSON blob; never the working tree |
| EMS document → applicability decision | every semantics block, entry, rule and authority is verified before interpretation; any unrecognised shape refuses, never resolves | untrusted structured data |
| Hayes-hypothetical fixture → resolving branches | the only path to `RESOLVED_*` is a Hayes-declared hypothetical shape (D22-08), named in `resolution_basis`, absent from the pinned blob | synthetic test data |
| Phase planning documents → whoever runs their commands | interpreter binding (T-1-28) enforced by the phase-22 governance sweep | commands |

---

## Threat Register

Every row was verified CLOSED by `gsd-security-auditor` with evidence at file:line and a passing
run. A superseded row closes through its superseding row. Mitigation text is abbreviated; the full
cell is in the named plan.

| Threat ID | Category | Component | Severity | Disposition | Plan | Mitigation (abbreviated) | Status |
|-----------|----------|-----------|----------|-------------|------|--------------------------|--------|
| T-22-01 | Spoofing | A candidate or working-tree EMS file admitted as authority (the exact failure D22-01 exis… | critical | mitigate | 22-01 | Task 1 creates `tests/test_demo1a_applicability_resolution.py::test_a_source_absent_from_the_pinned_tree_is_refused_with_no_citation`; Task 2 creates… | closed |
| T-22-02 | Tampering | Applicability silently defaulting to `NOT_APPLICABLE` or to a supported-shaped token on m… | critical | mitigate | 22-01 | Task 1 creates `::test_an_unknown_or_absent_classification_fact_never_reaches_not_applicable`, parametrized over the explicit unknown state and over… | closed |
| T-22-03 | Repudiation | A vacuous resolver -- one returning `APPLICABILITY_UNRESOLVED` without reading anything -… | critical | mitigate | 22-01 | Task 1 creates `::test_a_synthetic_rule_reaches_not_applicable` and `::test_a_synthetic_rule_reaches_applicable` against a throwaway repository built… | closed |
| T-22-04 | Repudiation | A resolution asserting rule provenance it cannot back with a real, resolvable citation | high | mitigate | 22-01 | Task 1 creates `::test_the_citation_validates_against_the_shipped_applicability_rule_citation_definition`, validating through `demo1a_contracts.defin… | closed |
| T-22-05 | Tampering | A second classifier growing inside the new module, so criterion 1's "rather than a reimpl… | high | mitigate | 22-01 | Task 1's second acceptance criterion is an `ast` gate asserting the module holds no string literal equal to any of the four classification tokens, th… | closed |
| T-22-06 | Tampering | The phase silently trusting a Phase 15 constant that happens to equal the developer-confi… | high | mitigate | 22-01 | Task 2 creates `::test_the_confirmed_pin_equals_the_developer_ruling_record`, which reads the pin from `21-DECISION-RECORD.md`'s own committed text,… | closed via T-22-78 |
| T-22-07 | Elevation of privilege | A fifth git verb, or a subprocess call of the module's own, widening the read-only capabi… | high | mitigate | 22-01 | Task 2 creates `::test_the_module_reaches_git_only_through_the_four_verb_reader`, which asserts `demo1a_git_reader.ALLOWED_GIT_VERBS` still equals it… | closed |
| T-22-08 | Tampering | A write, fetch or other mutation reaching `../ems`, which this milestone has no authority… | critical | mitigate | 22-01 | Both tasks' acceptance criteria redirect `git -C ../ems status --porcelain` to a scratchpad file, require git's own `EXIT=0`, and require the file's… | closed |
| T-22-09 | Tampering | The new module or test silently reclassifying a DEMO-0 discovery component through a toke… | high | mitigate | 22-01 | Existing `tests/test_demo1a_reconciliation.py::test_no_demo1a_module_carries_a_phase_fifteen_signature_token` and `::test_the_demo1a_modules_do_not_p… | closed |
| T-22-10 | Tampering | Wrong interpreter (T-1-28) in a new module, test or Phase 22 document | medium | mitigate | 22-01 | Existing `tests/test_demo1a_phase_governance.py::test_no_phase_twenty_document_or_test_invokes_a_bare_python` reaches every `tests/test_demo1a_*.py`… | closed |
| T-22-11 | Tampering | Damage to the protected worktree, a forbidden git undo, or a stray scratch file (T-1-11) | high | mitigate | 22-01 | Each task's acceptance criteria require `git show --name-status --format= HEAD` to list exactly that task's files and the full `git status --porcelai… | closed |
| T-22-12 | Tampering | A dependency added or changed | low | mitigate | 22-01 | `git diff --quiet -- pyproject.toml; echo "EXIT=$?"` printing `EXIT=0` in Task 1's acceptance criteria. No task runs a package install, so no package… | closed |
| T-22-13 | Repudiation | An agent authoring, inferring or re-ruling a developer decision -- D22-07, D22-08, Q1-Q15… | critical | mitigate | 22-01 | Enforcing checks, all created by Task 2 of this plan: `tests/test_demo1a_applicability_resolution.py::test_the_confirmed_pin_equals_the_developer_rul… | closed |
| T-22-14 | Information disclosure | A real target repository, credential or live endpoint named in a fixture or test | medium | accept | 22-01 | No target is named anywhere in this plan; every synthetic commit is built inside `tmp_path` by `_throwaway_git`, and the only real repository read is… | closed (accepted) |
| T-22-15 | Tampering | A future EMS commit silently changing `applicability_vocabulary`, `not_applicable_semanti… | high | mitigate | 22-02 | Task 2 creates `::test_the_real_pinned_document_passes_every_declared_semantics_check` plus one named leg and one load-bearing leg per semantics code… | closed |
| T-22-16 | Tampering | A document declaring `default_applicability_result` as `NOT_APPLICABLE` or an applicable… | critical | mitigate | 22-02 | Task 2 creates the default-unrecognised refusal and its named leg, parametrized over the not-applicable token, an applicable-shaped token and absence… | closed via T-22-53, T-22-66 |
| T-22-17 | Repudiation | A speculative rule engine invented for a shape EMS has never published (the research's ow… | high | mitigate | 22-02 | Task 1's rule recognition admits exactly one mapping shape and refuses everything else, with `::test_an_unrecognised_rule_shape_refuses_rather_than_g… | closed via T-22-63 |
| T-22-18 | Repudiation | A declared refusal code that no path can reach -- a control that exists only in a docstri… | high | mitigate | 22-02 | Task 3 creates `::test_every_declared_resolution_code_is_observed_by_a_named_leg` (set equality against `RESOLUTION_CODES`, with a non-empty assertio… | closed |
| T-22-19 | Tampering | The reported refusal being the most specific rather than the most fundamental, so a reade… | medium | mitigate | 22-02 | Task 3 creates `::test_the_refusal_precedence_is_first_match_wins`, which drives one document tripping four causes and walks the chain one cause at a… | closed |
| T-22-20 | Elevation of privilege | Editing the C1-approved target contract to add classification fields so applicability can… | critical | mitigate | 22-02 | Task 1 creates `::test_no_classification_field_is_added_to_the_target_contract_schema`, asserting the schema's five top-level properties, its `additi… | closed |
| T-22-21 | Repudiation | The expansion turning the resolver constant again, so D22-08's reachability no longer hol… | high | mitigate | 22-02 | Task 3 creates `::test_the_expanded_tuple_still_reaches_both_resolving_branches`, driving the 22-01 synthetic fixture to not-applicable and to applic… | closed |
| T-22-22 | Tampering | A RED record reflowed or rewritten, destroying the evidence the orchestrator audits | medium | mitigate | 22-02 | Task 3's second acceptance criterion pipes `git show --format= HEAD` for that file through a count of removed lines and requires `0`; override 21 sta… | closed |
| T-22-23 | Tampering | A write reaching `../ems`, or damage to the protected worktree | critical | mitigate | 22-02 | Every task's acceptance criteria redirect `git -C ../ems status --porcelain` to a scratchpad file, require git's own `EXIT=0`, require the file's lin… | closed |
| T-22-24 | Tampering | A new schema, a banned discovery token, or a dependency change slipping in | medium | mitigate | 22-02 | Task 1 and Task 2 acceptance criteria run `git diff --quiet -- schemas/` (exit 0) and grep the module for override 7's five tokens (prints nothing);… | closed |
| T-22-25 | Repudiation | An agent re-opening or paraphrasing a developer ruling, including D22-07 and D22-08 | critical | mitigate | 22-02 | Override 11 binds every task; no task in this plan is a checkpoint, none edits a ruling record, and Task 1's target-contract guard is the executable… | closed via T-22-111 |
| T-22-26 | Repudiation | The whole-population sweep passing while returning a constant it never derived -- the pha… | critical | mitigate | 22-03 | Task 1 creates `::test_the_eighty_resolutions_carry_the_measured_authority_distribution` (a six-way split a constant cannot produce, with a more-than… | closed |
| T-22-27 | Tampering | A resolution falling through to `NOT_APPLICABLE` or to a supported-shaped token somewhere… | critical | mitigate | 22-03 | Task 1 creates `::test_every_one_of_the_eighty_controls_resolves_unresolved_and_never_not_applicable`, which reads the supported-shaped token set fro… | closed |
| T-22-28 | Repudiation | A citation asserting provenance it cannot back -- the wrong blob, a missing citation, or… | high | mitigate | 22-03 | Task 2 creates `::test_every_citation_validates_against_the_shipped_definition` (through `demo1a_contracts.definition_errors`, with an eighty-citatio… | closed |
| T-22-29 | Tampering | The cited/uncited partition drifting from `RESOLUTION_CODES` as later members are added,… | medium | mitigate | 22-03 | Task 2 creates `::test_the_uncited_partition_is_derived_from_the_declared_code_tuple`, asserting the two partitions' union equals `set(RESOLUTION_COD… | closed |
| T-22-30 | Spoofing | The control catalog admitted as applicability authority despite EMS declaring it not requ… | high | mitigate | 22-03 | Task 3 creates `::test_the_control_catalog_is_never_read_as_applicability_authority` (an `ast` check and a behavioural citation check, both asserted,… | closed |
| T-22-31 | Denial of service | Eighty tree walks and eighty blob reads against an external repository instead of one of… | low | mitigate | 22-03 | Task 1 creates `::test_the_sweep_walks_the_tree_once_and_reads_the_blob_once`, counting calls through monkeypatched spies on the reader's own functio… | closed |
| T-22-32 | Tampering | A write reaching `../ems`, or damage to the protected worktree | critical | mitigate | 22-03 | Every task's acceptance criteria redirect `git -C ../ems status --porcelain` to a scratchpad file, require git's own `EXIT=0`, require the file's lin… | closed |
| T-22-33 | Tampering | The `role`-carrying citation literal from `demo1a_reconciliation.py` copied by eye into a… | medium | mitigate | 22-03 | Task 2's first acceptance criterion greps the module for the `role` key in both quotings and prints nothing; `::test_every_citation_validates_against… | closed |
| T-22-34 | Tampering | A RED record reflowed or rewritten | medium | mitigate | 22-03 | Task 3's second acceptance criterion counts removed lines in that file's own diff and requires `0`; override 21 states sections are appended and neve… | closed |
| T-22-35 | Repudiation | The measured lineage mismatch being quietly "fixed", tuned away, or re-logged as a Hayes… | high | mitigate | 22-03 | Task 3 creates `::test_the_declared_catalog_lineage_is_recorded_as_measured`, whose assertions pin both digests as measured and whose docstring state… | closed |
| T-22-36 | Tampering | A new schema, a banned discovery token, or a dependency change slipping in | medium | mitigate | 22-03 | Tasks 1 and 2 acceptance criteria run `git diff --quiet -- schemas/` (exit 0) and grep the module for override 7's five tokens (prints nothing); Task… | closed |
| T-22-37 | Tampering | An unbound interpreter or test-runner invocation in a Phase 22 planning document (T-1-28) | high | mitigate | 22-04 | Task 1 creates `tests/test_demo1a_phase22_governance.py::test_no_phase_twenty_two_document_invokes_a_bare_python`, using the detectors imported from… | closed |
| T-22-38 | Repudiation | A second copy of the detectors drifting from the shared ones, always in the direction of… | high | mitigate | 22-04 | Task 1's first acceptance criterion greps the new file for a local detector definition and prints nothing; the module docstring states the import-not… | closed |
| T-22-39 | Tampering | An exemption quietly added to the Phase 22 sweep, turning it into a blind spot | medium | mitigate | 22-04 | Task 1 creates `::test_the_phase_twenty_two_sweep_carries_no_exclusion`, asserting the exclusion set's length is zero and that the scanned set equals… | closed |
| T-22-40 | Tampering | A plan document escaping the scanner, so its content is never swept | medium | mitigate | 22-04 | Task 1 creates `::test_every_phase_twenty_two_plan_is_reached_by_the_scanner` against an independently declared expected tuple, with `::test_the_scan… | closed via T-22-110 |
| T-22-41 | Repudiation | The D22-05 record naming a convenient subset of the rows considered, so "drew on no row"… | high | mitigate | 22-04 | Task 2 creates `::test_the_origin_main_record_names_every_classification_and_applicability_row`, parsing the family from `20-06-SUMMARY.md` and asser… | closed |
| T-22-42 | Spoofing | A row's technical state recorded as its disposition, silently converting a blocked row in… | high | mitigate | 22-04 | Task 2's record header states the disposition is the final state and never the technical state, and the record table carries both columns so a reader… | closed via T-22-112 |
| T-22-43 | Elevation of privilege | Shipped code drawing on an `origin/main` row without a recorded decision (D22-05) | high | mitigate | 22-04 | Task 2 creates `::test_no_shipped_demo1a_module_draws_on_an_origin_main_row`, asserting none of the six recorded paths or their module basenames appe… | closed |
| T-22-44 | Repudiation | The phase ending with a resolver that became constant somewhere after 22-01's fixture was… | critical | mitigate | 22-04 | Task 2 creates `::test_the_phase_closes_with_both_resolving_branches_still_reachable`, the D22-08 re-exercise, and Task 2's second verify runs the wh… | closed |
| T-22-45 | Tampering | A tracking file edited, a checkbox ticked, or a tracking helper called by a plan that wri… | high | mitigate | 22-04 | Task 1 and Task 2 acceptance criteria run `git diff --quiet -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md` and require exit 0… | closed |
| T-22-46 | Tampering | A CR byte entering a planning document, invisible to line-oriented tools | medium | mitigate | 22-04 | Task 2's first acceptance criterion counts raw `\r` bytes in every `22-*.md` through the bound interpreter and requires zero for each (override 12; t… | closed |
| T-22-47 | Tampering | A RED record reflowed or rewritten at phase close | medium | mitigate | 22-04 | Task 2's second acceptance criterion counts removed lines in that file's own diff and requires `0`, and asserts the final section count is ten | closed |
| T-22-48 | Tampering | A write reaching `../ems` from the last plan of the phase | critical | mitigate | 22-04 | Task 2's third acceptance criterion requires `git diff --quiet -- ../ems` to exit 0, and redirects `git -C ../ems status --porcelain` to a scratchpad… | closed |
| T-22-49 | Spoofing | A later entry sharing a `control_id` reported with the first entry's `NOT_APPLICABLE`, an… | critical | mitigate | 22-05 | Task 1 creates `tests/test_demo1a_applicability_resolution.py::test_duplicate_control_ids_refuse_as_ambiguous_in_both_entry_points`, parametrized ove… | closed |
| T-22-50 | Tampering | A non-mapping, id-less, null-id or non-string-id element of `controls` inheriting another… | critical | mitigate | 22-05 | Task 1 creates `::test_the_review_malformed_entries_reproduction_refuses_as_malformed` (the orchestrator's four elements) and `::test_every_malformed… | closed |
| T-22-51 | Spoofing | A requested `control_id` of `None`, `1`, `True` or `1.0` matching an id-less or numerical… | high | mitigate | 22-05 | Task 1 creates `::test_a_requested_control_id_that_is_not_a_non_empty_string_raises`, parametrized over seven values; Task 2 creates `::test_the_requ… | closed |
| T-22-52 | Repudiation | A sweep over a read-but-refused source returning `()`, discarding the refusal code and it… | critical | mitigate | 22-05 | Task 1 creates `::test_a_sweep_with_no_enumerable_population_returns_one_cited_refusal`, parametrized over the twenty admitted shapes (the orchestrat… | closed |
| T-22-53 | Repudiation | A new code declared that no leg observes, or the refusal/resolving partition silently dri… | high | mitigate | 22-05 | Existing `::test_every_declared_resolution_code_is_observed_by_a_named_leg`, with Task 1's two new scenarios in `_sweep_every_resolution_scenario`, a… | closed |
| T-22-54 | Repudiation | T-22-26's load-bearing leg silently disarmed because the sweep no longer calls the lookup… | critical | mitigate | 22-05 | Task 1 re-targets `::test_the_authority_distribution_witness_is_load_bearing` to `_resolve_entry` with `raising=True`, so a renamed target fails the… | closed |
| T-22-55 | Repudiation | The identity fixes turning the resolver constant, breaking D22-08's reachability or D22-0… | critical | mitigate | 22-05 | Existing `::test_a_synthetic_rule_reaches_not_applicable`, `::test_a_synthetic_rule_reaches_applicable`, `::test_the_phase_closes_with_both_resolving… | closed |
| T-22-56 | Tampering | A write reaching `../ems`, damage to the protected worktree, or a stray scratch plugin le… | critical | mitigate | 22-05 | Each task's acceptance criteria: `git -C ../ems status --porcelain` redirected, `EXIT=0`, `wc -l` printing `116` (override 23); `git show --name-stat… | closed |
| T-22-57 | Tampering | An earlier RED section reflowed or removed | medium | mitigate | 22-05 | Task 2's second acceptance criterion: `git show --format= --numstat HEAD -- <RED file>` redirected, deleted-lines column `0` (override 22), and a raw… | closed |
| T-22-58 | Repudiation | An agent re-opening D22-07 or D22-08, or editing a ruling record, CONTEXT or REVIEW | critical | mitigate | 22-05 | Task 2's third acceptance criterion: one `git diff --quiet` over `STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md`, `22-CONTEXT.md`, `22-REVIEW.md`, `21-DE… | closed |
| T-22-59 | Elevation of privilege | Any non-null `not_applicable_authority` -- `""`, `false`, `0`, `[]`, `{}`, `"null"` -- ap… | critical | mitigate | 22-06 | Task 1 creates `tests/test_demo1a_applicability_resolution.py::test_an_unrecognised_not_applicable_authority_refuses`, sweeping all twenty-six enumer… | closed via T-22-101 |
| T-22-60 | Tampering | A correctly-kinded rule's `unless`, `match` or other extra key silently dropped (CR-02) | high | mitigate | 22-06 | Task 1 adds seven extra-key cases to `_UNRECOGNISED_RULE_SHAPES`, consumed by the existing `::test_an_unrecognised_rule_shape_refuses_rather_than_gue… | closed |
| T-22-61 | Tampering | A rule keyed on `UNKNOWN`, or on a field the document never declared, resolving determini… | high | mitigate | 22-06 | Task 1 creates `::test_a_rule_naming_an_unknown_state_or_an_undeclared_field_is_unrecognised` over four cases; Task 2 creates `::test_the_known_state… | closed |
| T-22-62 | Tampering | A new flag or a changed `fields` list inside `classification_vocabulary` passing unnotice… | high | mitigate | 22-06 | Task 1 adds seven cases to the existing `::test_an_unrecognised_classification_vocabulary_refuses`; Task 2 creates `::test_the_classification_vocabul… | closed |
| T-22-63 | Repudiation | T-22-17's Mitigation Plan cell (22-02-PLAN.md) stated that rule recognition "admits exact… | high | mitigate | 22-06 | The enforcing checks are now the seven extra-key cases of `::test_an_unrecognised_rule_shape_refuses_rather_than_guessing` (Task 1) and `::test_the_r… | closed |
| T-22-64 | Spoofing | A Hayes-declared hypothetical authority or rule kind read as an EMS-published shape | high | mitigate | 22-06 | Task 2 creates `::test_the_recognised_kinds_are_labelled_hypothetical_and_absent_from_the_pinned_document`, asserting the `HAYES_HYPOTHETICAL_` prefi… | closed |
| T-22-65 | Repudiation | The fixture's authority move, or a tightened recogniser, turning the resolver constant or… | critical | mitigate | 22-06 | Existing `::test_a_synthetic_rule_reaches_not_applicable`, `::test_a_synthetic_rule_reaches_applicable`, `::test_the_phase_closes_with_both_resolving… | closed |
| T-22-66 | Repudiation | The new code declared but never observed, or the partition drifting | high | mitigate | 22-06 | Existing `::test_every_declared_resolution_code_is_observed_by_a_named_leg` with Task 1's `authority_unrecognised` scenario, and `::test_every_refusa… | closed |
| T-22-67 | Tampering | A write reaching `../ems`, worktree damage, a stray scratch plugin, or an earlier RED sec… | critical | mitigate | 22-06 | Each task's acceptance criteria: `git -C ../ems status --porcelain` redirected, `EXIT=0`, `wc -l` printing `116` (override 23); `git show --name-stat… | closed |
| T-22-68 | Denial of service | An unhashable target fact raising a bare `TypeError` and aborting an eighty-control sweep… | high | mitigate | 22-07 | Task 1 creates `tests/test_demo1a_applicability_resolution.py::test_a_malformed_target_classification_raises_the_precondition_error` over eight shape… | closed |
| T-22-69 | Denial of service | A deeply nested registry blob raising `RecursionError` out of both entry points (WR-03) | medium | mitigate | 22-07 | Task 1 creates `::test_a_deeply_nested_registry_document_refuses_as_unreadable` at depths 5000 and 100000; Task 2 creates `::test_the_document_parse_… | closed |
| T-22-70 | Repudiation | A git read failure after the precondition reported as the same refusal as an absent path,… | high | mitigate | 22-07 | Task 1 creates `::test_a_git_read_failure_after_the_precondition_raises_rather_than_refusing` over a missing blob and a missing subtree, asserting `A… | closed |
| T-22-71 | Spoofing | A symlink at the authority path admitted and resolved from link-target bytes a checkout w… | high | mitigate | 22-07 | Task 1 creates `::test_a_non_regular_tree_entry_at_the_authority_path_is_refused_as_authority` over `120000` and `160000`, asserting the source-refus… | closed |
| T-22-72 | Elevation of privilege | A fifth git verb, or an edit to the closed reader or classifier, to reach modes or read f… | high | mitigate | 22-07 | Task 1's second verify prints `sorted(ALLOWED_GIT_VERBS)` and exits 1 unless it is the four; Task 1's second acceptance criterion `git diff --quiet -… | closed |
| T-22-73 | Tampering | A classifier token restated as a literal while the read-failure raise is added (criterion… | high | mitigate | 22-07 | Task 1's third acceptance criterion re-runs 22-01's `ast` literal check verbatim and requires `[]` with `EXIT=0`; the existing `::test_the_resolver_d… | closed |
| T-22-74 | Repudiation | The mode check or the raises changing the real-data answer or D22-08's reachability | critical | mitigate | 22-07 | Existing `::test_the_real_pinned_commit_resolves_every_leg_unresolved_for_the_first_control`, `::test_every_one_of_the_eighty_controls_resolves_unres… | closed |
| T-22-75 | Tampering | A write reaching `../ems` or this repository's history while building missing objects, sy… | critical | mitigate | 22-07 | Every such object is built through `_throwaway_git`, whose refusal of this repository's root is proven by the existing `tests/test_demo1a_readonly_pr… | closed |
| T-22-76 | Repudiation | `uncited_resolutions` accepting `[{}]`, `[null]`, `["x"]`, a catalog-path citation or any… | high | mitigate | 22-08 | Task 1 creates `tests/test_demo1a_applicability_resolution.py::test_a_citation_that_is_not_the_authority_shape_is_reported_uncited` over the fifteen… | closed |
| T-22-77 | Repudiation | Six legs computing their wrong answer with code the module never runs, so they pass again… | high | mitigate | 22-08 | Task 1 reproduces the finding with six stub-mode plugin runs, each `1 passed`; Task 2 rewrites `::test_the_document_unreadable_check_is_load_bearing`… | closed |
| T-22-78 | Repudiation | T-22-06's Mitigation Plan cell (22-01-PLAN.md) names `::test_the_pin_equality_check_is_lo… | high | mitigate | 22-08 | The enforcing check is now the rewritten `::test_the_pin_equality_check_is_load_bearing`, which feeds a one-character-perturbed copy of `21-DECISION-… | closed |
| T-22-79 | Repudiation | A future plan adding a leg that defines a stand-in it never installs -- the shape found f… | medium | mitigate | 22-08 | Task 2 creates `::test_no_load_bearing_leg_defines_a_stand_in_it_never_installs` (an `ast` check over every `_is_load_bearing` function in the file,… | closed |
| T-22-80 | Tampering | The predicate factoring behind the rewrites changing a refusal | high | mitigate | 22-08 | Existing direct legs `::test_an_unreadable_registry_document_refuses_with_one_citation`, `::test_a_control_entry_absent_from_the_document_refuses_wit… | closed |
| T-22-81 | Repudiation | The tightened gate or the factoring turning the resolver constant or changing the real-da… | critical | mitigate | 22-08 | Existing `::test_a_synthetic_rule_reaches_not_applicable`, `::test_a_synthetic_rule_reaches_applicable`, `::test_the_phase_closes_with_both_resolving… | closed |
| T-22-82 | Tampering | A write reaching `../ems`, worktree damage, a stray plugin, or an earlier RED section rew… | critical | mitigate | 22-08 | Each task's acceptance criteria: `git -C ../ems status --porcelain` redirected with `EXIT=0` and `116` (override 23); porcelain 265 with no new `??`… | closed |
| T-22-83 | Tampering | Two co-occurring adjacent refusal members reordered, so a document is reported for a more… | medium | mitigate | 22-09 | Task 1 creates `tests/test_demo1a_applicability_resolution.py::test_every_adjacent_precedence_stage_is_observed_in_order` over all nineteen adjacent-… | closed |
| T-22-84 | Repudiation | A convenient pair declared "mutually exclusive" to escape the chain | medium | mitigate | 22-09 | Task 1 creates `::test_the_precedence_stage_table_matches_the_declared_code_tuple`, asserting the multi-member stages equal exactly the three declare… | closed |
| T-22-85 | Repudiation | A code added to `RESOLUTION_CODES` later with no peel input, so the chain silently stops… | medium | mitigate | 22-09 | `::test_the_precedence_stage_table_matches_the_declared_code_tuple` asserts the flattened table equals `RESOLUTION_CODES[:-1]` and that `set(_PEEL_IN… | closed |
| T-22-86 | Repudiation | A gap-closure finding reported closed with no named test behind it | high | mitigate | 22-09 | Task 2's first verify, the closure audit, reads every `test_...` name from 22-05..22-09's artifacts tables and exits 1 if any is not a top-level func… | closed |
| T-22-87 | Tampering | A production change slipping into a tests-only plan, or the old precedence test weakened | medium | mitigate | 22-09 | Task 1's second acceptance criterion: `git diff --quiet -- src/ schemas/ pyproject.toml` prints `EXIT=0`, and the committed diff shows no hunk inside… | closed |
| T-22-88 | Repudiation | The gap closure ending with the resolver constant, breaking D22-08 or D22-07 | critical | mitigate | 22-09 | Existing `::test_a_synthetic_rule_reaches_not_applicable`, `::test_a_synthetic_rule_reaches_applicable`, `::test_the_phase_closes_with_both_resolving… | closed |
| T-22-89 | Tampering | A write reaching `../ems`, worktree damage, a stray plugin, or an earlier RED section rew… | critical | mitigate | 22-09 | Each task's acceptance criteria: `git -C ../ems status --porcelain` redirected with `EXIT=0` and `116` (override 23); porcelain 265 with no new `??`… | closed |
| T-22-90 | Elevation of privilege | A repeated JSON member name, at any depth, read last-wins. A document declaring `null` au… | critical | mitigate | 22-10 | Task 1 creates `tests/test_demo1a_applicability_resolution.py::test_a_repeated_member_name_at_any_depth_refuses_as_unreadable`, parametrized over the… | closed |
| T-22-91 | Tampering | A `NaN`, `Infinity` or `-Infinity` token accepted, so a document a strict JSON reader rej… | medium | mitigate | 22-10 | Task 1 creates `::test_a_non_standard_json_constant_refuses_as_unreadable` over the three tokens. Task 2 creates `::test_the_non_standard_constant_re… | closed |
| T-22-92 | Repudiation | The strict reader refusing the real pinned blob, which would turn D22-07's eighty unresol… | critical | mitigate | 22-10 | Task 1 creates `::test_the_real_pinned_blob_has_no_repeated_member_or_non_standard_constant` (an independent strict parse of the blob read through th… | closed |
| T-22-93 | Repudiation | A valid JSON `null` registry blob reported `EMS_SOURCE_DOCUMENT_UNREADABLE`, because the… | low | mitigate | 22-10 | Task 1 creates `::test_a_json_null_registry_document_is_read_rather_than_unreadable` and re-points the existing `::test_the_document_unreadable_check… | closed |
| T-22-94 | Denial of service | `uncited_resolutions` raising `TypeError` on a record whose `code` is a list or a mapping… | medium | mitigate | 22-10 | Task 1 creates `::test_an_unhashable_record_code_is_reported_rather_than_raising` (three affected codes and the measured-unaffected set). Each case i… | closed |
| T-22-95 | Repudiation | `uncited_resolutions` exempting a zero-citation record that claims `NOT_APPLICABLE`, `APP… | high | mitigate | 22-10 | Task 1 creates `::test_an_unread_code_record_that_is_not_unresolved_is_reported` over the five values, each with the unresolved control not reported.… | closed |
| T-22-96 | Tampering | The stricter reader silently adding a code, reordering the precedence, or moving the part… | medium | mitigate | 22-10 | Task 1's second verify prints `len(RESOLUTION_CODES)` as 16, or exits 1. The existing `::test_the_precedence_stage_table_matches_the_declared_code_tu… | closed |
| T-22-97 | Repudiation | The fixes turning the resolver constant, or changing D22-08's reachability | critical | mitigate | 22-10 | The existing `::test_a_synthetic_rule_reaches_not_applicable`, `::test_a_synthetic_rule_reaches_applicable` and `::test_the_phase_closes_with_both_re… | closed |
| T-22-98 | Tampering | A write reaching `../ems`, damage to the protected worktree, a stray scratch plugin left… | critical | mitigate | 22-10 | Each task's acceptance criteria. `git -C ../ems status --porcelain` is redirected, with `EXIT=0` and `wc -l` printing `116` (override 23). `git show… | closed |
| T-22-99 | Repudiation | An agent re-opening D22-07 or D22-08, or editing a committed plan, a ruling record, CONTE… | critical | mitigate | 22-10 | Task 2's fourth acceptance criterion: one `git diff --quiet` over `STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md`, `22-CONTEXT.md`, `22-REVIEW.md`, `22-R… | closed |
| T-22-100 | Elevation of privilege | The recogniser's kind, ref or key-set clause deleted with every test green. An authority… | high | mitigate | 22-11 | Task 1 creates `tests/test_demo1a_applicability_resolution.py::test_a_mapping_authority_outside_the_recognised_shape_refuses` over the reviewer's sev… | closed via T-22-109 (printable conjunct) |
| T-22-101 | Repudiation | T-22-59's Mitigation Plan cell (22-06-PLAN.md) and `CAPABILITY_CONTROL_GATES` named `::te… | high | mitigate | 22-11 | Task 1 re-points the `CAPABILITY_CONTROL_GATES` pair to `::test_the_authority_kind_clause_is_load_bearing`. It also creates `::test_the_authority_kin… | closed |
| T-22-102 | Spoofing | A not-applicable or applicable answer granted by the Hayes-declared hypothetical rule and… | high | mitigate | 22-11 | Task 1 adds `resolution_basis` and creates `::test_a_resolved_record_names_the_hayes_hypothetical_shapes_it_applied` (both branches, both entry point… | closed |
| T-22-103 | Tampering | The provenance fix widening the D22-06 citation, or reaching a shipped schema | high | mitigate | 22-11 | Task 1's third acceptance criterion: `git diff --quiet -- schemas/` prints `EXIT=0`. The existing `::test_every_real_resolution_carries_exactly_one_c… | closed |
| T-22-104 | Repudiation | Passthrough attributed to a shared-id or id-less element under a document-level refusal,… | medium | mitigate | 22-11 | Task 1 creates `::test_a_document_refusal_attributes_no_passthrough_to_a_shared_or_id_less_element` over the three semantics codes, asserting `None`… | closed |
| T-22-105 | Repudiation | The factoring, the seventh key or the attribution rule turning the resolver constant, cha… | critical | mitigate | 22-11 | The existing `::test_a_synthetic_rule_reaches_not_applicable`, `::test_a_synthetic_rule_reaches_applicable`, `::test_every_one_of_the_eighty_controls… | closed |
| T-22-106 | Repudiation | A round-2 finding reported closed with no named test behind it, or a new leg that could n… | high | mitigate | 22-11 | Task 2's second verify (the closure audit) reads every `test_...` name from 22-10's and 22-11's artifacts tables and exits 1 unless all twenty-four a… | closed |
| T-22-107 | Tampering | A write reaching `../ems`, worktree damage, a stray plugin or a copied mutant left in the… | critical | mitigate | 22-11 | Each task's acceptance criteria. `git -C ../ems status --porcelain` is redirected, with `EXIT=0` and `116` (override 23). Porcelain is 265 with no ne… | closed |
| T-22-108 | Repudiation | An agent re-opening D22-07 or D22-08, or editing a committed plan, CONTEXT, REVIEW or REV… | critical | mitigate | 22-11 | Task 2's third acceptance criterion: one `git diff --quiet` over `STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md`, `22-CONTEXT.md`, `22-REVIEW.md`, `22-RE… | closed |
| T-22-109 | Elevation of privilege | The `isprintable()` conjunct of the authority-ref clause, as reached through `_authority_… | high | mitigate | 22-12 | Task 1 appends `newline_in_ref`, `nul_in_ref` and `line_separator_in_ref` to `_MAPPING_SHAPED_AUTHORITY_VALUES`. That creates `tests/test_demo1a_appl… | closed |
| T-22-110 | Tampering | A phase-22 plan or record escaping the interpreter sweep. `_EXPECTED_PLAN_FILES` declares… | medium | mitigate | 22-12 | Task 2 widens `_EXPECTED_PLAN_FILES` to twelve and pins `12` in `tests/test_demo1a_phase22_governance.py::test_every_phase_twenty_two_plan_is_reached… | closed |
| T-22-111 | Repudiation | T-22-25's Mitigation Plan cell (22-02-PLAN.md), for an agent re-opening or paraphrasing a… | critical | mitigate | 22-12 | The existing `tests/test_demo1a_applicability_resolution.py::test_no_classification_field_is_added_to_the_target_contract_schema` (D22-07: the target… | closed |
| T-22-112 | Spoofing | T-22-42's Mitigation Plan cell (22-04-PLAN.md), for a row's technical state recorded as i… | high | mitigate | 22-12 | `_origin_main_record_problems` in `tests/test_demo1a_applicability_resolution.py` compares each recorded row's `(technical, final)` pair with Phase 2… | closed |
| T-22-113 | Tampering | This plan's edits narrowing an existing gate: the interpreter sweep scanning fewer docume… | medium | mitigate | 22-12 | The existing `tests/test_demo1a_phase22_governance.py::test_no_phase_twenty_two_document_invokes_a_bare_python`, `::test_the_phase_twenty_two_sweep_c… | closed |
| T-22-114 | Tampering | A write reaching `../ems`, worktree damage, a stray plugin in the repository, or an earli… | critical | mitigate | 22-12 | Each task's acceptance criteria. `git -C ../ems status --porcelain` is redirected, with `EXIT=0` and `116` (override 23). Full porcelain is 265 with… | closed |
| T-22-115 | Repudiation | An agent re-opening D22-07 or D22-08, or editing a committed plan (22-02, 22-04, 22-11),… | critical | mitigate | 22-12 | Task 2's fourth acceptance criterion runs one `git diff --quiet` over `.planning/STATE.md`, `.planning/ROADMAP.md`, `.planning/REQUIREMENTS.md`, `22-… | closed |
| T-22-116 | Repudiation | A carried-debt item (GC2-WR-01, GC2-IN-01, GC-IN-02, round-1 IN-03..IN-05, the cited-unre… | medium | accept | 22-12 | No test can prove that prose does not over-claim. The risk is accepted because this plan edits no `src/` file, so no carried item's code can change:… | closed (accepted) |

*Status: open · closed · open — below high threshold (non-blocking)*
*Severity: critical > high > medium > low — only open threats at or above `high` count toward threats_open*

---

## Accepted Risks Log

Both are plan-time `accept` dispositions written by the planner and verified by the auditor as
having a genuine rationale. Neither is a developer ruling.

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-22-01 | T-22-14 | Information disclosure through phase documents: no URL, credential or key material in the phase's files; fixtures use `example.invalid`; the repository credential sweep passes | plan-time accept (22-01 planner), auditor-verified | 2026-09-19 |
| AR-22-02 | T-22-116 | A SUMMARY over-claiming the closure of carried debt: 22-12 makes no `src/` or `schemas/` edit, and 22-12-SUMMARY lists the carried items as open without claiming any closed | plan-time accept (22-12 planner), auditor-verified | 2026-09-19 |

---

## Residuals on closed rows

Carried as disclosed debt, not open threats:

- **T-22-109 / T-22-100:** the whole-file mutant run was re-measured for `ref_without_printable` only
  (3 failed, 292 passed, exactly the three new items); the kind, ref and key-set clause mutants rest on
  22-12's subset runs and the round-3 reviewer's whole-file runs.
- **T-22-110:** documents created after 22-12 Task 2 (22-12-SUMMARY.md, this file) are swept by the
  glob but not reach-asserted; the legs observe the scanner over a `tmp_path` directory; Phase 21's
  governance file keeps the old subtract-from-scan leg.
- **T-22-111:** the CONTEXT numstat is a one-shot command, not a standing test.
- **T-22-19:** its own test covers four codes; the full order is held by T-22-83's 19-pair chain.
- **T-22-22 and T-22-48:** named commands broken as written (`grep -c "^-"` counts the diff header;
  `git diff -- ../ems` exits 128); both disclosed by the executors, and the invariants held under the
  working forms.
- **Count-based `../ems` rows** (T-22-08/23/32/48/56/67/75/82/89/98/107/114): a count of 116 cannot see a
  content change inside an already-dirty path; the read-only four-verb reader and the module's lack of
  any write call are what prevent one.
- **T-22-76:** GC-IN-02 (a citation's shape is checked, not its provenance) and the cited-unread-record
  observation remain open.
- **T-22-91:** GC2-IN-01 (`1e400` parses to infinity in a passthrough field) is outside the row's scope.
- **T-22-104:** round-1 IN-03 is deliberately open, pinned by a test.
- **Unregistered:** GC2-WR-01 (lone-surrogate escapes pass the strict reader; `control_id` only) maps
  to no row. It is not blocking — it needs a lossy downstream reader, and resolving outcomes are
  reachable only with synthetic data — and a future plan should register it.
- **Process:** six of twelve SUMMARYs (22-01, 02, 03, 04, 07, 12) have no `## Threat Flags` section.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-09-19 | 108 | 106 (1 accepted) | 2 (T-22-100 high, blocking; T-22-40 medium, non-blocking); `threats_open: 1` | gsd-security-auditor, orchestrator-dispatched |
| 2026-09-19 (re-audit after 22-12) | 116 | 116 (2 accepted) | 0; `threats_open: 0` | gsd-security-auditor, orchestrator-dispatched |

**First audit evidence.** The whole applicability file was run in two selections covering all 292
items (268 and 24 passed), plus 17 cross-file tests (17 passed) and the credential sweep (1 passed).
The `isprintable`-deleted mutant passed its 74-item selection, which is the defect.

**Re-audit evidence.** The auditor's own `isprintable`-deleted mutant over the whole file:
`3 failed, 292 passed`, exactly `[newline_in_ref]`, `[nul_in_ref]`, `[line_separator_in_ref]`; real
`295 passed`. Its own input-ignoring scanner stub over the governance file: `2 failed, 6 passed`, the
two rewritten reach legs; real `8 passed`. Declared set `(12, 19, [])`. `git diff --quiet` over
STATE, ROADMAP, REQUIREMENTS, CONTEXT, the three REVIEW records, the 22-02/04/11 plans, `src/` and
`schemas/`: EXIT=0. `../ems` 116; porcelain 265 with an unchanged path set; 0 CR across all
`22-*.md`.

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed
- [x] `status: verified` set in frontmatter

**Approval:** verified 2026-09-19 by agent audit (gsd-security-auditor, re-audit after gap plan
22-12). No developer ruling is recorded or implied here.
