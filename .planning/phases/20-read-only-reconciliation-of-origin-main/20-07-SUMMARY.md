---
phase: 20-read-only-reconciliation-of-origin-main
plan: 07
subsystem: testing
tags: [recon-01, judgements, evaluator-registry, evaluator-families, wave2d, demo1a, charter, collisions]

requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "plan 20-01's four-verb demo1a_git_reader, the 289-row record and the example slice shape; plan 20-02's schema, writer refusals, citation resolution and consistency refusals; plan 20-05's markdown renderer and fresh-render equality; plan 20-06's J1-J11 authoring rules and the named-group individuality check"
  - phase: 18-aa4-reuse-runtime-gap-classification
    provides: "D18-06's strict reuse test, adopted as D20-04, and D18-07's derived precedence with mutation kills"
provides:
  - 30 individually authored judgements -- 14 evaluator code rows and 16 registry, publication, allowlist and rules rows -- each judged from origin/main's committed blob against a named DEMO-1 charter clause
  - a mechanical tie between a divergent row's rationale and its origin blob: every backticked identifier must be findable in the blob, with three non-vacuity legs observed firing uncaught
  - the first wave of this phase in which reuse was mechanically available for six modules and was still refused on every one, each closed by a named fact in its own blob
  - the measured finding that registries v1_5 through v1_8 each declare a top-level implementation-state block describing none of them, corrected from v1_9 onward
  - six rows declaring a dependency on authority this branch does not hold, each naming a specific EMS artifact absent from all 82 refs of this repository
affects: [20-08, 20-09, 20-10, phase-21, phase-22]

actuals:
  tokens: 38341
  tasks: 2
  commits: 3
  plan_head_before: 4895ef256a0efe7e1af70be716c30377e43fcd7d

tech-stack:
  added: []
  patterns:
    - "Tie a divergent row's prose to its origin bytes: require a backticked identifier and check every one against the blob, so a judgement written from a same-path twin becomes machine-visible"
    - "Normalise every judged row to one presence class before planting, so a control cannot be armed or disarmed by which rows a later wave happens to judge"
    - "Recompute a data file's own summary block from its own rows before citing either; a candidate artifact can contradict itself"
    - "Record a J5 dependency once, at the artifact that actually carries it, rather than propagating it to every consumer"

key-files:
  created:
    - docs/demo1a/judgements/evaluator-registry-or-family-code.json
    - docs/demo1a/judgements/evaluator-registry-or-family-registries.json
  modified:
    - docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json
    - docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md
    - tests/test_demo1a_reconciliation.py

key-decisions:
  - "Zero of 30 rows reached reuse. All six origin code modules carry no first-party and no subprocess import, so reuse was mechanically available for every one of them and the builder would have accepted it; each was closed by a named fact in its own blob rather than by analogy with wave 6"
  - "evaluator_registry.py is adapt because _build_bindings reads a families key that none of the seven origin registries carries -- the loader cannot read one registry it ships beside"
  - "All 16 registry, spec, allowlist and rules rows are reference-only: none is code that could enter an assessment path, and each one's value is its shape, its wording or its disclosure"
  - "Six of those 16 take charter_relation fails, four of them because v1_5 through v1_8 declare a count block that contradicts their own rows, and two because the artifact's own rule contradicts its clause"
  - "J5 fires on six rows and on none of the 14 code rows; the dependency is recorded at the rules file or allowlist that carries it, never propagated to the module that consumes it"
  - "The two v1.9/v1.10 test files record J5 as not firing: every authority input is a literal fixture dict, so running them needs no authority this branch lacks"

patterns-established:
  - "A divergent-row rationale must name something checkable in the origin blob; paraphrase is indistinguishable from a judgement written off the twin"
  - "Skip a record's own vocabulary when checking quoted identifiers, or the check fires on correct prose"
  - "A candidate artifact's self-description is evidence about the artifact, not about the world: recompute before citing"

requirements-completed: [RECON-01]

coverage:
  - id: D1
    description: "All 14 evaluator code rows -- evaluator_registry.py, the five evaluator_families modules and their eight tests -- carry individually judged technical states with deciding evidence, charter clauses, authority-dependency declarations and role-typed citations, judged from origin/main's committed blobs"
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation -- EXIT=0"
        status: pass
      - kind: integration
        ref: "Task 1 one-liner printing CODE_ROWS 14 JUDGED 14 TOTAL_JUDGED 49 TEST_REUSE []"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_judgement_cites_its_own_origin_blob"
        status: pass
    human_judgment: false
  - id: D2
    description: "All 16 evaluator registry, publication-spec, allowlist and rules rows carry the same judged fields; the ten CANDIDATE_OR_DRAFT_REGISTRY rows never resolve to a final reuse or adapt, and v1_5 cites its branch counterpart without treating this branch's identical tracked copy as authority"
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "Task 2 one-liner printing REG_ROWS 16 JUDGED 16 BLOCKED_RULE_ROWS 10 FINAL_REUSE_OR_ADAPT [] V15_COUNTERPART True TOTAL_JUDGED 65"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_origin_main_authority_record_is_blocked_whatever_its_status_text"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_citation_resolves_to_its_recorded_blob"
        status: pass
    human_judgment: false
  - id: D3
    description: "Every backticked identifier in a TRACKED_DIFF or UNTRACKED_DIFF row's rationale appears in that row's origin blob, proven by a check observed firing on a planted absent identifier and on a rationale quoting nothing"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_backticked_identifier_in_a_divergent_row_rationale_appears_in_its_origin_blob"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_identifier_check_fires_on_a_planted_absent_identifier"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_identifier_check_requires_an_origin_identifier_on_divergent_rows"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_identifier_check_skips_vocabulary_paths_and_non_divergent_rows"
        status: pass
    human_judgment: false
  - id: D4
    description: "No evaluator test is judged reuse; all eight carry a first-party import, and no code row is judged reuse either"
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "Task 1 one-liner printing TEST_REUSE []"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_reuse_is_refused_for_code_with_a_first_party_import"
        status: pass
    human_judgment: false
  - id: D5
    description: "Every named-group rationale in the record remains unique and at least 80 characters after this wave adds 30 more"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_named_group_rationale_is_individual"
        status: pass
      - kind: integration
        ref: "Cross-record sweep printing NAMED_GROUP_RATIONALES 65 UNIQUE 65"
        status: pass
    human_judgment: false
  - id: D6
    description: "After this plan the record carries judged_count 65 and record_status INCOMPLETE_JUDGEMENT, the committed markdown equals a fresh render, and judgement_review_state is unchanged"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_markdown.py#test_the_committed_markdown_equals_a_fresh_render"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_committed_record_equals_a_fresh_build"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_schema.py#test_the_record_cannot_claim_developer_review"
        status: pass
    human_judgment: false
  - id: D7
    description: "No judgement text claims or implies a developer ruling, and no protected untracked twin or DEMO-0 artifact was read, modified or hashed into the record"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_no_judgement_text_claims_a_developer_ruling"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_building_the_record_leaves_every_untracked_twin_byte_unchanged"
        status: pass
      - kind: integration
        ref: "git status --porcelain -- generated/demo docs/demo returning 0 lines"
        status: pass
    human_judgment: false
  - id: D8
    description: "Whether each of the 30 judged technical states is substantively RIGHT against the DEMO-1 charter -- whether evaluator_registry.py really is adapt rather than reference-only, and whether all sixteen registry rows really are reference-only rather than some being not-relevant"
    verification: []
    human_judgment: true
    rationale: "Every check in this plan constrains form and evidence. The new identifier check is the strongest addition and it still only proves that a quoted name exists in the blob -- never that the name is the one that matters, nor that the conclusion drawn from it is correct. D20-07 says the technical state is judged and not derived, and this wave's uniform reference-only verdict across all sixteen registry rows is exactly the kind of result a reviewer should test rather than accept. The developer reviews these findings at Phase 21's blocking contracts gate; judgement_review_state remains AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER, and no agent may record that ruling."

duration: ~1h 15m
completed: 2026-09-16
status: complete
---

# Phase 20 Plan 07: Judging the Evaluator Registry, Families and Registries

**Thirty origin/main artifacts judged one at a time -- reuse was mechanically available for all six code modules and refused on every one; all sixteen registry rows are reference-only; and a new check ties every divergent row's prose to identifiers that actually exist in its origin blob.**

## Performance

- **Duration:** ~1h 15m. Not separately instrumented: the three task commits span `05:40:49` to `06:03:13`, the full `demo1a` set added 9m 51s after them, and the origin-blob reading preceded the first commit.
- **Tasks:** 2 of 2
- **Files created:** 2 - **modified:** 3
- **Longest single step:** the full `tests/test_demo1a_*.py` set, 590.64s (9:50), 285 tests
- **New tests:** 4 test functions plus one test-local helper and two helpers; the `demo1a` set went from 281 to 285 cases

## Accomplishments

- **This group's `reuse` refusals are substantive, not mechanical.** The dispatch pre-registered, and I re-read from the blobs, that all six origin code modules carry zero first-party and zero `subprocess` imports -- so unlike four of wave 6's modules, nothing barred `reuse` for any of them and the builder would have accepted it. Every one was still judged down, each on a fact named in its own rationale. The eight tests are a different case: each carries exactly one first-party import, so `reuse` was mechanically unavailable there, and `TEST_REUSE` is `[]`.
- **The registry module cannot read a single registry it ships beside.** `EvaluatorRegistry._build_bindings` iterates `self.document["families"]` and reads each family's `implementation` and `controls`. None of the seven origin registries has a `families` key at all: v1_5 through v1_11 key `controls` at the top level with `control_count` 80 and a separate `family_counts` block. That mismatch, not the imports, is what makes the module `adapt`.
- **Four consecutive registries carry a summary block that describes none of them.** I recomputed each file's implementation states from its own 80 control rows. v1_5 through v1_8 all declare `IMPLEMENTED` 3 and `PLANNED_AUTOMATED` 44, while their rows recompute to 24, 28, 34 and 41 `IMPLEMENTED`. v1_9, v1_10 and v1_11 all agree with themselves. This was found by recomputation, not by reading the header, and it is the ground for four of the six `fails` relations.
- **v1_11 reaches DEMO-0's own conclusion from the Wave 2D side.** It introduces a fifth state, `NOT_CURRENTLY_PUBLISHED`, moves exactly 20 controls into it from `IMPLEMENTED` with the reason `IMPLEMENTATION_AUTHORITY_RECONCILIATION`, adds a per-control runtime binding state whose `UNPROVEN` set is precisely those same 20 (verified by set equality), and states the rule as a top-level flag: current runtime support requires a tracked, proven implementation.
- **Six rows name an EMS artifact that exists nowhere in this repository.** The four rules files and two allowlists take `depends_on_unheld_authority` true. `registry/hs_document_control_spec.json`, `registry/wave2c1a_document_generation_spec.json` and the two `registry/wave2d/*_effective_applicability.yaml` paths that those rules resolve against are absent at `ee9aa25545`, on this branch, and on **all 82 refs** of this repository, and none is on disk. Checked across refs rather than against HEAD alone, exactly as 20-CONTEXT § Specific Ideas requires.
- **The new check was observed failing before it was believed**, and it caught nothing afterwards because the rationales were written from the blobs -- which is the outcome a working control produces, not evidence that it is inert. Its three planted legs all fire.

## The J11 record -- Task 1, the 14 evaluator code rows

`final` is derived, never typed. All 14 rows are `NONE_BY_RULE`, so every final state equals its technical state. No row here sets J5.

| Path | Presence | Technical | Final | Clause / relation | The fact that decided it |
|---|---|---|---|---|---|
| `src/hayes_verify/evaluator_registry.py` | UNTRACKED_SAME | adapt | adapt | deterministic-collectors-and-evaluators / serves | Pure, so reuse was open; `_build_bindings` reads a `families` key no origin registry carries, and `load_callable` imports a first-party module named by the data |
| `evaluator_families/__init__.py` | UNTRACKED_SAME | **not-relevant** | not-relevant | deterministic-collectors-and-evaluators / **fails** | Zero bytes: no function, constant, docstring or design. Trivially reusable and worth nothing; a package marker is created, not adopted |
| `evaluator_families/dependency_supply_chain.py` | **UNTRACKED_DIFF** | adapt | adapt | deterministic-collectors-and-evaluators / serves | Defines `evaluate_rule` twice -- `_base_evaluate_rule` holds the first, the public name short-circuits on `EMS-CTRL-023`; `_v110_outcome` bakes in a 24-hour window and a 90-day exception cap |
| `evaluator_families/documentation_governance.py` | UNTRACKED_SAME | **reference-only** | reference-only | fail-closed-handling / serves | `evaluate_rule` never inspects the repository: it returns literal INSUFFICIENT/WARNING for every control. A correct refusal, but an adopted copy is a constant function |
| `evaluator_families/release_integrity.py` | UNTRACKED_SAME | adapt | adapt | deterministic-collectors-and-evaluators / serves | Real fixture work via `MANIFEST_FIELDS`, `SEMVER` and `SHA256SUMS`; but `_release_manifests` globs one fixed layout and `_checksum_assertions` derives `invalid` from a second read's line count, so a blank line makes a release FAIL |
| `evaluator_families/test_quality.py` | **UNTRACKED_DIFF** | adapt | adapt | deterministic-collectors-and-evaluators / serves | `_v19_evidence` reads a CI evidence file from inside the assessed repository, so `_v19_check`'s regression and contract arms trust the target about itself; `ZERO_TRUST_TEST_PATTERNS` decides coverage by filename |
| `tests/test_dependency_supply_chain_family.py` | UNTRACKED_SAME | adapt | adapt | deterministic-collectors-and-evaluators / serves | Four positive/negative cases over a synthetic rule; no case uses the `ANY` pass policy and none reaches the EMS-CTRL-023 arm |
| `tests/test_dependency_supply_chain_v110.py` | ABSENT | adapt | adapt | acceptance-traceability / serves | Eleven cases; asserts a `REPO-` target yields WARNING with projection-only true even when the authoritative evidence would pass -- the strongest self-certification refusal here |
| `tests/test_documentation_governance_family.py` | UNTRACKED_SAME | **reference-only** | reference-only | fail-closed-handling / serves | Its one test asserts two values that are unconditional literals in the module, so it cannot fail for any input -- 20-06's onboarding-bundle shape again |
| `tests/test_evaluator_registry.py` | UNTRACKED_SAME | adapt | adapt | deterministic-collectors-and-evaluators / serves | Two of three cases are refusals, which is the valuable half; its fixture writes the `families` shape no origin registry has and names a `repository_filesystem` module absent from origin's five-file package |
| `tests/test_release_integrity_family.py` | UNTRACKED_SAME | adapt | adapt | deterministic-collectors-and-evaluators / serves | The only family test exercising FAIL: missing approval record, checksum inventory gap, non-semver version, plus two review routes; its helper writes one release only |
| `tests/test_test_quality_ctrl026_ctrl032_ctrl060.py` | UNTRACKED_SAME | adapt | adapt | deterministic-collectors-and-evaluators / serves | The one file written as PASS/FAIL pairs; but a filename and an `assert True` body satisfy the zero-trust positive |
| `tests/test_test_quality_family.py` | UNTRACKED_SAME | adapt | adapt | deterministic-collectors-and-evaluators / serves | Pins the glob vocabulary, which is worth carrying; all four cases assert PASS, so no FAIL branch is exercised at all |
| `tests/test_test_quality_v19.py` | ABSENT | adapt | adapt | acceptance-traceability / serves | Two cases refuse repository-side evidence for retention and performance; the regression and contract cases reach PASS from a file the target supplies about itself -- the rule is stated for two check types and waived for two |

## The J11 record -- Task 2, the 16 registry, publication, allowlist and rules rows

All 16 are `reference-only`, so no candidate or draft registry resolves to a usable state. The ten `CANDIDATE_OR_DRAFT_REGISTRY` rows are additionally blocked by derivation; because `reference-only` is never overridden (D20-05), their final state stays `reference-only` and `FINAL_REUSE_OR_ADAPT` is `[]`.

| Path | Presence | Basis | Final | Clause / relation | J5 | The fact that decided it |
|---|---|---|---|---|---|---|
| `registry/dependency_supply_chain_rules.json` | **UNTRACKED_DIFF** | NONE_BY_RULE | reference-only | supported-control-profile / **fails** | yes | Four controls share one byte-identical `workflow_regex_any` check, differing only in `derived_control_id`; the declared `v110_vulnerability_remediation` type is never dispatched |
| `registry/documentation_governance_rules.json` | UNTRACKED_SAME | NONE_BY_RULE | reference-only | fail-closed-handling / serves | yes | Seven rules, none with a checks list -- data and code agree this family's evidence is not repository-derivable |
| `registry/release_integrity_rules.json` | UNTRACKED_SAME | NONE_BY_RULE | reference-only | supported-control-profile / serves | yes | Per-control `automation_boundary` of HYBRID or HUMAN_EVIDENCE_REQUIRED is the useful axis; no rule carries checks, so the module's literals decide what runs |
| `registry/test_quality_rules.json` | **UNTRACKED_DIFF** | NONE_BY_RULE | reference-only | acceptance-traceability / **fails** | yes | `repository_only_pass_permitted` is true for exactly the two rules whose evidence is read from inside the assessed repository |
| `registry/wave2d_evaluator_registry_v1_5.json` | **TRACKED_SAME** | CANDIDATE_OR_DRAFT_REGISTRY | reference-only | supported-control-profile / **fails** | no | Six fields per control, no collector or evaluator anywhere; declares 3 IMPLEMENTED against 24 recomputed. Branch twin cited, not trusted |
| `registry/wave2d_evaluator_registry_v1_6.json` | UNTRACKED_SAME | CANDIDATE_OR_DRAFT_REGISTRY | reference-only | supported-control-profile / **fails** | no | First batch verification; 28 supported, but the count block is byte-identical to v1_5's while rows recompute to 28 IMPLEMENTED |
| `registry/wave2d_evaluator_registry_v1_7.json` | UNTRACKED_SAME | CANDIDATE_OR_DRAFT_REGISTRY | reference-only | supported-control-profile / **fails** | no | release_integrity expansion, 34 supported; the frozen timestamp has outlived three revisions and the stale block persists |
| `registry/wave2d_evaluator_registry_v1_8.json` | UNTRACKED_SAME | CANDIDATE_OR_DRAFT_REGISTRY | reference-only | supported-control-profile / **fails** | no | documentation_governance expansion, 41 supported against a declared 3 -- the widest gap of the four |
| `registry/wave2d_evaluator_registry_v1_9.json` | ABSENT | CANDIDATE_OR_DRAFT_REGISTRY | reference-only | supported-control-profile / serves | no | First version whose block matches its rows (45); adds `registry_state`; but its derived-from-version reads 1.7 while its derived-from-registry names v1_8 |
| `registry/wave2d_evaluator_registry_v1_10.json` | ABSENT | CANDIDATE_OR_DRAFT_REGISTRY | reference-only | supported-control-profile / serves | no | status DRAFT, registry_state CANDIDATE_FROZEN, 46 supported -- the figure D20-10 places beside DEMO-0's 0 of 80, never as a correction |
| `registry/wave2d_evaluator_registry_v1_11.json` | ABSENT | CANDIDATE_OR_DRAFT_REGISTRY | reference-only | supported-control-profile / serves | no | CANDIDATE_RECONCILED; 20 controls moved to NOT_CURRENTLY_PUBLISHED, runtime binding UNPROVEN for exactly those 20 |
| `registry/wave2d_evaluator_registry_v1_8_publication_spec.json` | ABSENT | CANDIDATE_OR_DRAFT_REGISTRY | reference-only | assessment-package / serves | no | The only spec writing its preconditions as prose beside a registry sha256 and an allowlist pointer |
| `registry/wave2d_evaluator_registry_v1_9_publication_spec.json` | ABSENT | CANDIDATE_OR_DRAFT_REGISTRY | reference-only | supported-control-profile / serves | no | The only one carrying its allowlist inline and recording which controls the version promoted, by id |
| `registry/wave2d_evaluator_registry_v1_10_publication_spec.json` | ABSENT | CANDIDATE_OR_DRAFT_REGISTRY | reference-only | acceptance-traceability / serves | no | Alone pins EMS authorities by digest -- requirements, publication certification and historical freeze -- the most transferable idea in the group |
| `registry/wave2d_evaluator_registry_v1_8_publication_allowlist.txt` | ABSENT | NONE_BY_RULE | reference-only | assessment-package / serves | yes | Effectively origin's own manifest of this population group; omits exactly the two tests that did not yet exist |
| `registry/wave2d_evaluator_registry_v1_10_publication_allowlist.txt` | ABSENT | NONE_BY_RULE | reference-only | assessment-package / serves | yes | The same explicit-inventory discipline scoped to one family |

### Registry structural summaries (Task 2 acceptance)

Produced by a session-scratchpad script reading `git cat-file -p ee9aa25545:<path>`; no working-tree registry file was opened. The declared block is the file's own `implementation_state_counts`; the recomputed block is counted from its own 80 control rows.

| Registry | status | registry_state | controls | supported | Declared IMPLEMENTED | Recomputed IMPLEMENTED | Agrees? |
|---|---|---|---|---|---|---|---|
| v1_5 | CANDIDATE_FROZEN | — | 80 | 24 | 3 | 24 | **no** |
| v1_6 | CANDIDATE_FROZEN | — | 80 | 28 | 3 | 28 | **no** |
| v1_7 | CANDIDATE_FROZEN | — | 80 | 34 | 3 | 34 | **no** |
| v1_8 | CANDIDATE_FROZEN | — | 80 | 41 | 3 | 41 | **no** |
| v1_9 | CANDIDATE_FROZEN | CANDIDATE_FROZEN | 80 | 45 | 45 | 45 | yes |
| v1_10 | DRAFT | CANDIDATE_FROZEN | 80 | 46 | 46 | 46 | yes |
| v1_11 | DRAFT | CANDIDATE_RECONCILED | 80 | 26 | 26 | 26 | yes |

The three publication specs each read `candidate_state` `CANDIDATE_FROZEN`. **The control-id set is identical across all seven registries** -- 80 ids, with 0 added and 0 removed at every step -- so the entire difference between versions lives in per-control state, not in population. v1_11 alone adds a fifth state, `NOT_CURRENTLY_PUBLISHED` (20 controls), and a `runtime_binding_state` of PROVEN 26 / UNPROVEN 20 / absent 34.

## Task Commits

1. **Task 1 RED: the divergent-row origin-identifier check, observed failing** - `55dc503dd0` (test)
2. **Task 1 GREEN: the 14 evaluator code rows judged, real helper** - `b7907b7764` (feat)
3. **Task 2: the 16 registry, publication, allowlist and rules rows judged** - `67fce5669d` (feat)

`commits: 3` is **measured, not narrated**: `git rev-list --count 4895ef256a..HEAD` against the base written to disk before the first commit. The commit carrying this SUMMARY is the fourth.

## Files Created/Modified

- `docs/demo1a/judgements/evaluator-registry-or-family-code.json` (25,394 bytes, CR 0) - slice `evaluator-registry-or-family-code`, 14 judgements, sorted by path
- `docs/demo1a/judgements/evaluator-registry-or-family-registries.json` (28,025 bytes, CR 0) - slice `evaluator-registry-or-family-registries`, 16 judgements, sorted by path
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` (378,659 bytes, CR 0) - regenerated twice; `judged_count` 35 → 49 → 65
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md` (107,652 bytes, CR 0) - regenerated with the record by the same command
- `tests/test_demo1a_reconciliation.py` (55,128 bytes, CR 0) - `DIVERGENT_PRESENCE_CLASSES`, `_origin_blob_text`, `_record_vocabulary`, `rationale_identifier_problems`, `_planted_divergent_row` and the four named tests

## Decisions Made

- **Wave 6's distribution was not inherited.** The dispatch was explicit that four of wave 6's modules were barred from `reuse` mechanically and that none of mine is. I re-read the import facts from the blobs rather than taking them on trust, confirmed all six modules are clean, and then judged each on content. The result is still 0 reuse, but for six different named reasons rather than by analogy.
- **All sixteen registry rows are `reference-only`, and that uniformity is reported rather than disguised.** I considered `not-relevant` for the two allowlists, since Wave 2D registry work is explicitly out of scope in PROJECT.md. I rejected it because `not-relevant` means *serves no charter clause*, and an explicit staging inventory does serve the assessment-package clause: a declared artifact set rather than whatever happened to be present. Flagged in D8 for the Phase 21 reviewer as the judgement most worth testing.
- **`fails` is used in J4's wider sense for the zero-byte `__init__.py`.** 20-06 reserved `fails` for an artifact whose own rule contradicts its clause. A zero-byte file has no rule. J4's own text is broader -- "targets that clause but cannot serve DEMO-1A as it stands" -- and that is the sense used here. Saying so rather than drifting, as 20-06's standing condition requires.
- **The `families` mismatch was verified, not assumed.** Before writing that `EvaluatorRegistry` cannot load any shipped registry, I dumped the top-level keys of all seven origin registries and confirmed none carries `families`.
- **J5 is recorded once, where the dependency lives.** The family modules read rules files whose EMS authority this branch does not hold, but the modules themselves name no authority. Setting J5 on both would double-count one dependency, so the six flags sit on the four rules files and two allowlists, and each of the 14 code rows records false. Two code rows state explicitly why J5 does not fire on them.
- **No absolute machine path was reproduced in a rationale.** `release_integrity_rules.json` carries an absolute path into the sibling EMS checkout; the rationale names the field and describes it rather than copying the literal, following 20-06's precedent.

## Deviations from Plan

### 1. [Disclosure] Task 1 is split RED/GREEN, so its commits union to its planned file set

The dispatch requires RED then GREEN for a `tdd="true"` task, while the task's `<acceptance_criteria>` says `git show --name-status --format= HEAD` lists exactly its four planned files, which assumes one commit. Plans 20-02 through 20-06 met the same tension the same way.

| Task | Planned files | Union of its commits | Result |
|---|---|---|---|
| 1 | 4 | 4 (1 in RED, 4 in GREEN) | exact |
| 2 | 3 | 3 | exact |

**No file outside `files_modified` was touched by this plan.** Unlike 20-06, I did not need to step outside the declared surface: `git diff --name-only 4895ef256a..HEAD` lists exactly the five declared paths.

### 2. [Disclosure - tooling, not a RED defect] `gsd_run check tdd-red-evidence` was not run

The gate parses its `output` field as `node --test` TAP, which the runner here never emits, so a valid pytest RED returns `INVALID_RED`. Plans 20-01 through 20-06 each recorded hitting this, and the dispatch for this plan instructed the same. **Its verdict for plan 20-07 is therefore not recorded, because the gate was not run -- not because it passed.** No TAP was synthesized: hand-writing a `not ok` line would fabricate exactly the artifact the gate exists to verify. The real RED evidence is quoted verbatim below.

### 3. [Disclosure] The RED commit contains a deliberately inert helper

`55dc503dd0` defines `rationale_identifier_problems` returning `[]` unconditionally, with a docstring saying so and saying it exists for one commit. That is the RED: a detector's failing state is its non-vacuity legs failing on their own assertions, which is stronger evidence than a collection error because it shows the legs are sensitive to the behaviour rather than to an import. The inert body is gone in `b7907b7764`; no stub remains in the tree.

### 4. [Disclosure] `20-RED-OBSERVATIONS.md` was deliberately not touched

Plans 20-02 through 20-05 appended their RED observations to that file, but it is **not** in this plan's `files_modified`, and the dispatch directed that plan 20-06's treatment be repeated: record the evidence in the SUMMARY instead. This is a deliberate orchestrator decision, not an oversight, and it is why the verbatim RED output appears under TDD Gate Compliance below.

### 5. [Deliberate non-execution] No tracking helper was called and no phase-tracking file was touched

Hard constraint 8 and the plan's overrides forbid any `state.*`, `roadmap.*` or `requirements.*` helper, any `.planning/STATE.md` edit, and any REQUIREMENTS.md checkbox. `git diff --name-only` over this plan's range confirms **0** of those three files changed. `requirements-completed: [RECON-01]` in the frontmatter above is this plan's own frontmatter copied verbatim as the template requires; it does **not** mean the RECON-01 checkbox should be ticked -- RECON-01 spans waves 6 through 10 and is not satisfied by this plan, which leaves 224 rows unjudged. Phase tracking is the orchestrator's, by hand, at phase close.

`.planning/WINDOWS.md` exists and was deliberately left alone: this plan produced no stub, no skipped test and no unrun `<verify>`, so it has no entry to add.

---

**Total deviations:** 0 bugs, 4 disclosures, 1 deliberate non-execution under a binding constraint.
**Impact on plan:** no scope creep; no pin was moved; no measured figure was adjusted; no judgement was retuned to satisfy a test; no detector, allowlist, killer or mutation-ledger row was weakened, removed or reworded; no DEMO-0 artifact was written to; no file outside `files_modified` was touched; `origin/main` was never addressed by ref name.

## Known Stubs

None. A scan of all five created or modified files for `TODO`, `FIXME`, `NotImplemented`, `placeholder`, `XXX` and `HACK` returned nothing, and the edited test file carries no `skip` or `xfail`. Every symbol in the plan's artifact table exists and is exercised by a named test. The one deliberately inert body lived in the RED commit alone and is absent from the tree.

Every `mitigate` row in the plan's threat register names a check that exists and ran:

| Threat | Enforcing check, as shipped |
|---|---|
| T-20-66 | `::test_every_backticked_identifier_in_a_divergent_row_rationale_appears_in_its_origin_blob` with non-vacuity `::test_the_identifier_check_fires_on_a_planted_absent_identifier`, `::test_the_identifier_check_requires_an_origin_identifier_on_divergent_rows` and `::test_the_identifier_check_skips_vocabulary_paths_and_non_divergent_rows`, all four observed failing in `55dc503dd0`; plus `::test_every_judgement_cites_its_own_origin_blob` |
| T-20-67 | Task 2's verify one-liner returning `BLOCKED_RULE_ROWS 10`, `FINAL_REUSE_OR_ADAPT []`, `V15_COUNTERPART True`, guarded by `::test_every_origin_main_authority_record_is_blocked_whatever_its_status_text` and mutation kills M20-08..M20-10, all green in the full set |
| T-20-68 | The CLI's consistency refusals in each task's first verify command (`EXIT=0` four times), guarded by `::test_reuse_is_refused_for_code_with_a_first_party_import`, plus Task 1's one-liner returning `TEST_REUSE []` |
| T-20-69 | `::test_building_the_record_leaves_every_untracked_twin_byte_unchanged` green in both task runs and in the full set, plus each task's porcelain comparison and `git show --name-status --format= HEAD` |
| T-20-70 | `::test_every_named_group_rationale_is_individual` and `::test_no_judgement_text_claims_a_developer_ruling`; additionally swept the whole record directly, returning `RULING_HITS []` and `NAMED_GROUP_RATIONALES 65 UNIQUE 65` |
| T-20-72 | `tests/test_demo1a_phase_governance.py::test_no_phase_twenty_document_or_test_invokes_a_bare_python`, run in Task 2's verify set, in the full set, and again against this SUMMARY before it was committed |

T-20-71 is an `accept` row and is unchanged: whether a technical state is substantively right is D8 above, for the developer at Phase 21.

## Threat Flags

None. This plan adds no network endpoint, no auth path and no new trust boundary. It ships no new shipped-module source at all -- the only `.py` file touched is a test file -- so the Phase 15 discovery-token hazard could not fire, and no `src/hayes_verify/demo1a_*` module was created or edited.

## Verification

| Check | Result |
|---|---|
| Task 1 RED, observed uncaught | **4 failed, 55 deselected in 20.94s** -- all four on their own assertions |
| Task 1 CLI (`--summary-only`, then the write) | `EXIT=0` both times |
| Task 1 one-liner | `CODE_ROWS 14 JUDGED 14 TOTAL_JUDGED 49 TEST_REUSE []`, `EXIT=0` |
| Task 1 verify set (3 files) | **92 passed in 230.95s**, 0 FAILED/ERROR |
| Task 2 CLI (`--summary-only`, then the write) | `EXIT=0` both times |
| Task 2 one-liner | `REG_ROWS 16 JUDGED 16 BLOCKED_RULE_ROWS 10 FINAL_REUSE_OR_ADAPT [] V15_COUNTERPART True TOTAL_JUDGED 65`, `EXIT=0` |
| Task 2 verify set (4 files) | **98 passed in 223.04s**, 0 FAILED/ERROR |
| **Full `tests/test_demo1a_*.py`, by glob** | **285 passed in 590.64s (9:50)**, 0 FAILED/ERROR, no "no tests ran" -- the authoritative gate |
| Glob expansion, checked before the run | 10 files, including `test_demo1a_reconciliation_mutation_kills.py`, which is in neither task's verify list |
| Identifier check replayed by hand over both slices | 4 divergent rows, 38 checkable tokens, **0 absent** |
| `ruff check` on the edited test file | clean, `RUFF_EXIT=0`, max line length 100 |
| Line-length regression gate | **8 passed** at every staging, each `&&`-joined to its commit so no commit could run on a red gate |
| Ruling-claim sweep over the whole record | `RULING_HITS []` |
| Named-group rationale individuality | `NAMED_GROUP_RATIONALES 65 UNIQUE 65`; this plan's own minimum is 768 characters |
| Cross-slice uniqueness (this plan's 30) | `TOTAL 30 UNIQUE 30` |
| Record / markdown / both slices / test file, CR bytes | 0 / 0 / 0 / 0 / 0 |
| `judgement_review_state` | `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` - unchanged |
| Final state counts | `reference-only 31, adapt 30, blocked-pending-authority 3, not-relevant 1, reuse 0`; 65 judged + 224 unjudged = 289 |
| Mutation ledger and its killers | untouched by this plan (`git diff --name-only` over its range returns 0 for both paths); all green in the full set |
| Phase-tracking files | `.planning/STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md` all unchanged (0 paths in range) |
| `git status --porcelain -- generated/demo docs/demo` | **0 lines** - no DEMO-0 artifact touched |
| `refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` - unmoved, checked at start, mid-plan and at close |
| `git status --porcelain` at close | **265 lines / 258 untracked** - identical to the session baseline |

No pass or fail was judged from a piped exit code: every verdict above was read from the runner's own final summary line in a file captured outside this repository. Only one test process ran at a time. No `git clean`, `reset`, `stash`, `checkout --`, `restore`, `switch` or `--amend` was run at any point, and no fetch, merge, cherry-pick or push touched `origin/main`. Every origin blob was read as `ee9aa25545:<path>` through `cat-file`; no working-tree file at a population path was opened.

## TDD Gate Compliance

| Task | Gate | Commit | State |
|---|---|---|---|
| 1 | RED | `55dc503dd0` `test(20-07)` | present - **4 failed, 55 deselected in 20.94s** |
| 1 | GREEN | `b7907b7764` `feat(20-07)` | present - verify set **92 passed** |
| 1 | REFACTOR | - | not needed; no cleanup pass left the suite red |
| 2 | - | `67fce5669d` `feat(20-07)` | not a `tdd="true"` task; judgements verified by the CLI's refusals and the Task 2 one-liner |

`check tdd-red-evidence` was not run for this plan; see deviation 2 for why, and for what is recorded in its place. The RED was verified the way the reference actually requires: the **target** tests failed, on assertions for the planned behaviour.

### RED evidence, verbatim

The clean leg failed because the record carried no divergent judged row at all -- it would have passed vacuously:

```
>       assert divergent, "no judged row is divergent, so this sweep would pass vacuously"
E       AssertionError: no judged row is divergent, so this sweep would pass vacuously
E       assert []
```

The planted-identifier leg failed because the inert helper reported nothing:

```
E       AssertionError: []
E       assert [] == ['IDENTIFIER_..._from_origin']
E         Right contains one more item: 'IDENTIFIER_NOT_IN_ORIGIN: schemas/assessment_plan.schema.json: zz_identifier_absent_from_origin'
```

The missing-identifier leg, likewise:

```
E       AssertionError: []
E       assert [] == ['MISSING_ORI....schema.json']
E         Right contains one more item: 'MISSING_ORIGIN_IDENTIFIER: schemas/assessment_plan.schema.json'
```

And the vocabulary-skip leg:

```
E       AssertionError: assert [] == ['MISSING_ORI....schema.json']
E         Right contains one more item: 'MISSING_ORIGIN_IDENTIFIER: schemas/assessment_plan.schema.json'
```

Summary line: `4 failed, 55 deselected in 20.94s`.

## Issues Encountered

- **`ruff` rejected the import I added, and the fix was made by hand.** Adding `from hayes_verify import demo1a_git_reader` as its own line triggered `I001`; ruff offered `--fix`, which CLAUDE.md forbids in this worktree. I applied the suggested combination manually, re-ran ruff to `RUFF_EXIT=0`, and re-ran the four tests to confirm the RED verdict was unchanged before committing it.
- **Four consecutive registries disagree with themselves, and only recomputation showed it.** Reading v1_5 through v1_8's headers would have produced four rationales asserting 3 IMPLEMENTED, which is false for all four. The general lesson for waves 8 to 10: a candidate artifact's self-description is evidence about the artifact, not about the world.
- **The v1_8 allowlist is 59 paths, not 60.** I had drafted "sixty paths" from eyeballing the blob, then machine-counted before writing and found 59. I removed the numeral rather than correcting it, because the count carries no weight in the judgement while a wrong one would have been a fabricated measurement in a governance record. Its membership claims were then verified individually.
- **The 20-06 positional-selector hazard did not recur, and I checked rather than assumed.** My 30 rows do change which row sorts first -- `registry/...` now precedes `schemas/assessment_plan.schema.json` -- so I audited every row selector in the `demo1a` tests before running the full set. `test_demo1a_reconciliation_markdown.py:152` picks `judged[0]` positionally but then overwrites that row's rationale and asserts only that a pipe and a newline are escaped, so it mutates whatever row it picks and catches the mutation. The full set confirmed it: 285 passed.
- **My own new legs were deliberately made wave-proof.** `_planted_divergent_row` first normalises every judged row to one presence class and only then marks one divergent, so no later wave can arm or disarm those legs by judging more rows. That is 20-06's lesson applied in advance rather than after a red.
- **The full `demo1a` set took 590.64s**, longer than 20-06's 546.78s and consistent with the growth in judged rows. Backgrounded, so the 600s watchdog was never at risk; a foreground run would have exceeded it.

## Next Phase Readiness

Ready for plan 20-08 (wave 8), which judges the AA4 authority records and must take `judged_count` from 65 to **101**. It consumes, unchanged: `build_record`, `write_record`, the schema's `$defs`, the markdown renderer, the identifier check this plan added, and the 224 still-unjudged rows.

Standing conditions a later wave must respect, carried forward and extended:

- **Run the full `tests/test_demo1a_*.py` set by glob, never the plan's verify list, and never hand-typed filenames.** About ten minutes, backgrounded. This wave's set was clean, which is the first time in three waves; that is not a reason to narrow the next one.
- **A divergent row now owes an origin identifier.** Any wave judging a `TRACKED_DIFF` or `UNTRACKED_DIFF` row must quote at least one backticked name from its origin blob, and every name it quotes is checked. Wave 9 has 8 divergent scripts and will meet this directly.
- **Recompute a data file's own summary before citing it.** Four of seven registries in this group contradict themselves.
- **Select a row by the property a control depends on, never by position** -- and, where a control plants a state, normalise first so position carries no property at all.
- **The mutation ledger stays append-only.** Untouched by this plan; all killers green.
- **The markdown is regenerated by the same command as the record.** Any wave adding judgements must re-run the CLI or the fresh-render test goes red.
- **Apply the `fails` / `serves` line, and say so when widening it.** This plan used J4's wider sense once, for a zero-byte file, and recorded that rather than drifting.
- **`judgement_review_state` stays `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`.** All 30 judgements here are agent-authored and await the developer at Phase 21's blocking contracts review. Nothing in this plan records, infers or implies that a review took place, and D8 above is the item that gate must settle.

## Self-Check: PASSED

- Both created files exist on disk; all three modified files are tracked and committed.
- All three commit hashes resolve in `git log`, and `git rev-list --count 4895ef256a..HEAD` reports **3** -- the same number recorded in `actuals.commits`, measured from the base written to disk before the first commit.
- The full `demo1a` set reports **285 passed, 0 failed**, read from the runner's own summary line in a file outside this repository; the run's file list was captured alongside it and contains all 10 `test_demo1a_*.py` files.
- `judged_count` reads **65** and `record_status` `INCOMPLETE_JUDGEMENT` - exactly the pre-registered ladder rung for wave 7.
- 65 named-group rationales, 65 unique; this plan's 30 are unique among themselves and have a minimum length of 768 characters.
- All four divergent judged rows pass the identifier check, replayed by hand as well as by the named test: 38 checkable tokens, 0 absent from their origin blobs.
- `git status --porcelain` is **265 lines / 258 untracked**, identical to the session baseline, so nothing of this plan's is uncommitted and no unrelated Wave 2D path was disturbed.
- `git status --porcelain -- generated/demo docs/demo` is **0 lines**.
- `refs/remotes/origin/main` still reads `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.
- Every command spelled in this document uses the bound interpreter at `./.venv/Scripts/python.exe`, checked before it was written and swept again by the phase-governance test before this file was committed.

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-16*
