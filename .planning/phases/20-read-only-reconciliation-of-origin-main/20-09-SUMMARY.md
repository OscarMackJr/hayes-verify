---
phase: 20-read-only-reconciliation-of-origin-main
plan: 09
subsystem: testing
tags: [recon-01, judgements, collisions, contracts, scripts, wave2d, demo1a, charter]

requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "plan 20-01's four-verb demo1a_git_reader, the 289-row record and the slice shape; plan 20-02's schema, writer refusals, citation resolution and the authority-precedence predicate; plan 20-05's markdown renderer and fresh-render equality; plan 20-06's J1-J11 authoring rules; plan 20-07's divergent-row identifier check; plan 20-08's status-quote and named-group completeness checks"
  - phase: 18-aa4-reuse-runtime-gap-classification
    provides: "the accepted classification of this branch's AA4 modules, which this plan does not re-open (D20-08, J9)"
provides:
  - 63 individually authored judgements -- 34 contract, registry, runtime, fixture and repository-metadata rows and 29 origin scripts -- each judged from origin/main's committed blob, with no group-level template used anywhere
  - a mechanical guard that a collision row's prose never slides into describing the file on disk at its own path, with five non-vacuity legs and a skip leg observed firing uncaught
  - the phase's first use of charter_relation excluded-by, on the one artifact whose purpose the DEMO-1 charter itself excludes
  - the measured finding that reuse was mechanically available for seven pure modules in this wave and was declined on every one, each closed by a named fact in its own blob
  - the record at judged_count 164 with 125 generated-output rows left for plan 20-10
affects: [20-10, phase-21, phase-22]

actuals:
  tokens: 69244
  tasks: 2
  commits: 3
  plan_head_before: 6fad6ca2b7489514e0842874b05089c387035ac9

tech-stack:
  added: []
  patterns:
    - "Guard the opposite slip from the one already guarded: 20-07 tied a divergent rationale to identifiers the origin blob carries; this plan refuses the phrasing that would describe the working tree instead, because correct quotation and drifting prose can coexist in one rationale"
    - "Scope a collision check by presence class rather than by group, so it covers every row that has a same-path file and no row that does not"
    - "Assemble a slice with a generator that validates before it writes -- citations pulled from the record's own rows, every backticked identifier checked against the origin blob, every forbidden phrase swept -- so a defect is a non-zero exit rather than a red test later"
    - "Differentiate near-identical artifacts on what changed between them: the v1.8 and v1.9 staging scripts are judged apart because the later one stopped asserting that the staged set equals its allowlist"

key-files:
  created:
    - docs/demo1a/judgements/other.json
    - docs/demo1a/judgements/script.json
  modified:
    - docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json
    - docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md
    - tests/test_demo1a_reconciliation.py

key-decisions:
  - "Every one of the 63 rationales is individually authored. The plan permitted a group-level template with the row path substituted for up to 11 ABSENT rows in the other group and per-sub-family templates in the script group (J8); none was used, so the template-to-rows list below is empty rather than omitted"
  - "reuse stayed at 0, and this is the wave where that cost the most to hold. Seven of this wave's modules and scripts carry no first-party and no subprocess import, so the builder would have accepted reuse on every one; each was declined on a named fact in its own blob. The closest call is contract_hashing.py, whose 27 lines are the very normalisation D20-17 settled for this phase, declined because its algorithm-identifier constant is Wave 2D contract vocabulary an adopted copy would keep emitting"
  - "charter_relation was chosen per row and the reading is recorded rather than inherited. fails is used in J4's own stated sense -- an artifact that targets a clause but cannot serve DEMO-1A as it stands, whether because its own rule closes it or because it is bound to a candidate authority or a Wave 2D run output -- which covers both the narrow sense wave 8 used and the case wave 7 called a widening. 19 rows take it"
  - "excluded-by is used once, on promote_test_quality_v19_batch.py, and it is the first use in the phase. Waves 6 through 8 considered and declined it; here the artifact's whole purpose is evidence promotion, which the charter names among the things DEMO-1 does not do, so the exclusion rather than a shortcoming settles the row"
  - "J5 fires on 36 of 63 rows and is declined with a stated reason where a reader would expect it. build_wave2d_batch_runtime_artifacts.py and tests/test_aa4_run_orchestration.py each say in their own rationale why no authority dependency is recorded, the first because it hashes only the files it is handed and the second because every authority input in it is a literal the test writes"
  - "The three origin AA4 modules are 52, 60 and 36 lines and are judged only as that. No rationale in any group mentions the size, content or classification of any file on disk at those paths, and the new check proves it mechanically over all 43 collision rows in the record"

patterns-established:
  - "A detector scoped by presence class survives re-grouping, because the property it depends on is measured by the builder rather than assigned by a rules file"
  - "When two artifacts differ only in one removed assertion, that removal is the judgement: say which one lost the check and what the check had guaranteed"
  - "Validate a generated slice inside the generator, against the record and the origin blobs, so the authored content is proven before it is written rather than after it is committed"

requirements-completed: [RECON-01]

coverage:
  - id: D1
    description: "All 34 rows in group other carry an individually judged technical state, a rationale naming what in that origin blob decides it, a charter clause and relation, an authority-dependency declaration and role-typed citations; the six MODIFIED paths and the three AA4 modules with their tests are each individually authored from the origin blob"
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation -- EXIT=0"
        status: pass
      - kind: integration
        ref: "Task 1 one-liner printing ROWS 34 JUDGED 34 MODIFIED_JUDGED 6 DIVERGENT_JUDGED 14 TOTAL_JUDGED 135"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_judgement_cites_its_own_origin_blob"
        status: pass
    human_judgment: false
  - id: D2
    description: "No collision-row rationale in any group uses this branch's copy, this branch's version, our copy, local copy or the working copy, proven by a named check observed firing on each planted phrase and observed skipping ABSENT and TRACKED_SAME rows"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_no_collision_rationale_describes_this_branch_file"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_collision_phrasing_check_fires_on_a_planted_phrase"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_collision_phrasing_check_skips_absent_and_tracked_same_rows"
        status: pass
      - kind: integration
        ref: "Hand replay over the whole record printing COLLISION_ROWS_INSPECTED 43 PHRASE_HITS []"
        status: pass
    human_judgment: false
  - id: D3
    description: "All 29 script rows carry judged fields, and the 8 divergent script rows -- 3 TRACKED_DIFF and 5 UNTRACKED_DIFF -- each quote a backticked identifier that its own origin blob carries"
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "Task 2 one-liner printing ROWS 29 JUDGED 29 DIVERGENT_JUDGED 8 TOTAL_JUDGED 164 STATUS INCOMPLETE_JUDGEMENT"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_backticked_identifier_in_a_divergent_row_rationale_appears_in_its_origin_blob"
        status: pass
      - kind: integration
        ref: "Hand replay printing DIVERGENT_TOKENS_CHECKED 139 ABSENT []"
        status: pass
    human_judgment: false
  - id: D4
    description: "No protected tracked collision file and neither protected modified script was written to, and no untracked Wave 2D twin was disturbed"
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "git diff --quiet over the three AA4 modules, tests/test_contracts.py and .gitignore returning UNTOUCHED=0"
        status: pass
      - kind: integration
        ref: "git diff --quiet over the two modified scripts returning UNCHANGED_SINCE_START=1, the same value measured before Task 2"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_building_the_record_leaves_every_untracked_twin_byte_unchanged"
        status: pass
      - kind: integration
        ref: "git status --porcelain at close returning 265 lines / 258 untracked, identical to the session baseline"
        status: pass
    human_judgment: false
  - id: D5
    description: "After this plan judged_count is 164 with record_status INCOMPLETE_JUDGEMENT, judgement_review_state is unchanged, the committed markdown equals a fresh render, and all 164 rationales are unique"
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
      - kind: integration
        ref: "Hand replay printing ALL_JUDGED 164 ALL_UNIQUE 164 and MINE 63 UNIQUE 63 MIN_LEN 474"
        status: pass
    human_judgment: false
  - id: D6
    description: "No judgement text claims or implies a developer review, approval or ruling"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_no_judgement_text_claims_a_developer_ruling"
        status: pass
      - kind: integration
        ref: "Hand replay over both free-text fields of all 164 judged rows printing RULING_HITS []"
        status: pass
    human_judgment: false
  - id: D7
    description: "Whether charter_relation was pointed the right way on the 19 fails rows and the one excluded-by row -- whether an artifact bound to a candidate authority or a Wave 2D run output really fails the clause it targets rather than merely not serving it, and whether evidence promotion is the exclusion that settles promote_test_quality_v19_batch.py"
    verification: []
    human_judgment: true
    rationale: "The dispatch was explicit that this is a charter-semantics judgement no test settles, that wave 6 used fails narrowly, that wave 7 widened it once and wave 8 returned to the narrow sense, and that the choice must be deliberate and recorded rather than copied or silently diverged from. The reading taken here is J4's own stated text, which already covers both senses, and the deciding fact is named in every one of the 19 rationales. Whether that reading is right, and whether excluded-by belongs on exactly one row of 63, is for the developer at Phase 21's blocking contracts gate. The orchestrator did not rule on it and this plan does not."
  - id: D8
    description: "Whether the 63 judged technical states are substantively right -- above all whether contract_hashing.py is adapt rather than reuse, since declining it is what keeps the phase's reuse count at zero, and whether 18 of 29 scripts really are reference-only rather than not-relevant"
    verification: []
    human_judgment: true
    rationale: "Every check this plan ships constrains form and evidence: that a divergent rationale quotes something its blob carries, that no collision rationale describes the working tree, that a citation resolves, that no rationale claims a review. None can say whether a conclusion is correct. Two judgements deserve testing first. (1) contract_hashing.py is 27 pure lines that would run byte-for-byte at a demo1a_ path; reuse was declined on the single ground that its algorithm-identifier constant belongs to a contract vocabulary DEMO-1A has not frozen, so renaming it is a code edit. A reviewer who thinks that constant is not load-bearing should read this row as reuse, and it would be the phase's first. (2) Eighteen script rows are reference-only on the reading that a transferable habit -- a two-way closed allowlist, a verified interpreter, a recomputed claim -- is design value; a reviewer may hold that a wrapper bound to one candidate registry serves no clause at all and is not-relevant. D20-07 makes the technical state judged, not derived; judgement_review_state remains AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER."

duration: ~1h 20m
completed: 2026-09-16
status: complete
---

# Phase 20 Plan 09: Judging the Collision-Dense Core and origin/main's Scripts

**Sixty-three artifacts judged one at a time from origin's committed blobs -- including three AA4 modules whose paths collide with far larger files in this working tree -- with a new check proving mechanically that no rationale in the record describes the working tree in place of the commit, and the phase's first use of `excluded-by` on the one script the charter itself excludes.**

## Performance

- **Duration:** ~1h 20m. **An estimate, not an instrumented measurement** -- no start timestamp was captured. The measured components are the four test runs, 22.52s + 221.62s + 209.94s + 554.97s = 1009.05s (16m 49s), plus the reading of the 63 origin blobs before each task.
- **Tasks:** 2 of 2
- **Files created:** 2 - **modified:** 3
- **Longest single step:** the full `tests/test_demo1a_*.py` set, 554.97s (9:14), 298 tests
- **New tests:** 3 test functions, one of them parametrised over five phrases, plus a detector and a planting helper; the `demo1a` set went from 291 to 298 cases

## Accomplishments

- **The collision trap this wave owned was closed mechanically, not by care alone.** `src/hayes_verify/aa4_live_runtime.py` is 52 lines at `ee9aa25545`; five other rows in the `other` group are collisions of the same kind. Plan 20-07's identifier check catches a rationale that borrows a name from the twin, but it cannot catch prose that quotes origin correctly and then drifts into describing the file on disk. `collision_phrasing_problems` refuses five such phrasings on any row whose presence class means a file exists at that path, and it was replayed by hand over the whole record: **43 collision rows inspected, 0 phrase hits.**
- **`reuse` stayed at zero, and this is the wave where holding it cost the most.** Seven artifacts here -- `aa4_real_evidence.py`, `aa4_run_orchestration.py`, `contract_hashing.py`, `wave2d_targets.py`, `build_wave2d_batch_requests_scoped.py`, `create_wave2d_batch_run.py` and the organization test evaluator -- carry no first-party and no `subprocess` import, so the builder would have accepted `reuse` on every one. Each was declined on a fact named in its own rationale. The closest call, `contract_hashing.py`, is flagged in D8 as the judgement to test first: it is 27 pure lines implementing the same CRLF-to-LF normalisation D20-17 settled for this phase's own presence comparison, and only its Wave 2D algorithm-identifier constant closes it.
- **`excluded-by` is used for the first time in the phase, once, and deliberately.** Waves 6, 7 and 8 each considered the enum's third value and used it on no row. `promote_test_quality_v19_batch.py` exists to create promotion evidence, and the charter lists evidence promotion among the things DEMO-1 does not do -- so the exclusion, rather than any shortcoming of the artifact, settles the row. Its rationale says exactly that.
- **Two near-identical staging scripts were judged apart on what the later one stopped doing.** The v1.8 staging script reads its allowlist from a tracked file, asserts every allowlisted path exists, stages each explicitly, and then reads the staged set back and throws on any path the allowlist does not name -- a closed set checked in both directions. The v1.9 script carries its allowlist inline and prints the staged name-status instead of asserting equality. That single removed assertion is why one is `serves` and the other `fails`.
- **The preflight whose purpose is traceability carries the hazard CLAUDE.md records as measured.** The v1.9 publication preflight pins three artifacts by literal SHA-256, one more than its predecessor, and then gates publication on a test run whose interpreter comes from a parameter defaulting to an unqualified name. That is T-1-28 sitting inside the artifact meant to make a publication reproducible, and it is the fact that decides that row's relation.
- **Every one of the 63 rationales is individually authored.** The plan permitted a group-level template with the row path substituted for up to 11 `ABSENT` rows in `other`, and per-sub-family templates across the `script` group. None was used. The template-to-rows list required by both tasks' acceptance criteria is therefore empty, and it is empty because no template exists rather than because the disclosure was skipped.

## Template-rationale disclosure

**No row in either slice used a group-level template.** All 34 `other` rationales and all 29 `script` rationales are individually authored, unique across the whole record, and each names a fact read from its own origin blob. Minimum rationale length: **572** characters in `other`, **474** in `script`; 164 judged rationales in the record, 164 unique.

## The J11 record -- Task 1, the 34 `other` rows

`final` is derived, never typed. Five rows resolve to `blocked-pending-authority` because J5 is true and their technical state is `adapt`; `reference-only` and `not-relevant` are never overridden (D20-05), so the other four J5-true rows keep their technical state.

| Path | Presence | Technical | Final | Clause / relation | J5 | The fact that decided it |
|---|---|---|---|---|---|---|
| `.gitattributes` | TRACKED_DIFF | not-relevant | not-relevant | acceptance-traceability / **fails** | no | The whole file is one rule, `eol=lf` on contract JSON; the newline stability it buys is already carried in code by origin's own canonical hashing |
| `.gitignore` | TRACKED_DIFF | not-relevant | not-relevant | assessment-package / **fails** | no | Its own rule ignores `generated/` and `evidence/` wholesale -- exactly the class of output the clause requires persisted |
| `contracts/consumer_manifest.json` | TRACKED_DIFF | reference-only | reference-only | acceptance-traceability / serves | yes | Splits authority six ways and then restates two halves as machine-readable prohibitions, both false; `scaffold_state` says what it is not yet |
| `contracts/contract_bundle_history.json` | ABSENT | reference-only | reference-only | acceptance-traceability / serves | no | An append-only ledger recording each change as a `previous_sha256`/`new_sha256` transition beside a stated compatibility class |
| `contracts/contract_freeze.json` | TRACKED_DIFF | reference-only | reference-only | acceptance-traceability / serves | yes | `CONTRACT_FROZEN` with `evaluation_performed` and `promotion_performed` both false on the same artifact: froze a contract, ran nothing |
| `contracts/schemas/wave2d_evaluation_request.schema.json` | TRACKED_DIFF | reference-only | reference-only | classification-and-applicability / serves | no | `applicability_state` is a const, so a conforming request cannot express a non-applicable target; the matrix digest says which settled input produced it |
| `contracts/schemas/wave2d_evaluation_result.schema.json` | TRACKED_DIFF | reference-only | reference-only | fail-closed-handling / serves | no | `promotion_state` const `NOT_PROMOTED`, closed state enums, a required rationale, and `additionalProperties` false at the root |
| `docs/EXTERNAL_REVIEW_HAYES_ONBOARDING_GUIDE.md` | ABSENT | reference-only | reference-only | acceptance-traceability / serves | no | States its non-consequence -- not an authority publication, not an attestation -- before it describes what it shows |
| `docs/WAVE2D_IMMUTABLE_BATCH_RUNTIME.md` | ABSENT | reference-only | reference-only | fail-closed-handling / serves | no | The run-scoped registry is ephemeral and restored or removed even on failure; interpreter resolution fails closed after checking imports |
| `docs/WAVE2D_ORGANIZATION_TARGET_RUNTIME.md` | ABSENT | reference-only | reference-only | acceptance-traceability / serves | no | Writes the neutralisation rule in prose beside the code: a `PROJECTION` is neutralized if it would otherwise report a pass |
| `registry/wave2d_batch_run_identity_spec.json` | UNTRACKED_SAME | reference-only | reference-only | assessment-package / serves | no | A run's layout is data, so whatever creates a run identity does not also choose where its outputs land; two values carry platform separators |
| `registry/wave2d_organization_evidence_overrides.example.json` | ABSENT | reference-only | reference-only | read-only-acquisition / serves | no | Its `description` marks the file execution-local and instructs the copier to provide no secrets; the four fields force an evidence source to name its authority and time |
| `registry/wave2d_organization_runtime_applicability.json` | ABSENT | reference-only | reference-only | classification-and-applicability / serves | yes | Its own `purpose` states that it does not replace historical EMS applicability; counts authoritative targets rather than inferring them |
| `registry/wave2d_organization_targets.json` | ABSENT | reference-only | reference-only | immutable-target-contract / **fails** | no | An organization carries no revision, so the artifact's own shape cannot satisfy the exact-commit clause it targets |
| `registry/wave2d_repository_map.json` | UNTRACKED_DIFF | reference-only | reference-only | immutable-target-contract / **fails** | no | `CONTROLLED_REPOSITORY_IDENTITY_MAP` with `local_path_overrides_required` true -- identity deliberately without paths, but also without a revision |
| `registry/wave2d_repository_path_overrides.example.json` | ABSENT | not-relevant | not-relevant | read-only-acquisition / **fails** | no | 116 bytes of machine-local paths: an instance of what the ignore rules and identity map exist to keep out of authority |
| `registry/wave2d_runtime_bindings_v1_0.json` | ABSENT | reference-only | reference-only | deterministic-collectors / serves | yes | Names its input twice, by path and by digest, so a reader can confirm which registry the bindings came from instead of trusting a version string |
| `src/hayes_verify/aa4_live_runtime.py` | TRACKED_DIFF | adapt | **blocked** | read-only-acquisition / serves | yes | 52 lines: `collect_with_getter` takes the client as an argument, so the module holds no acquisition capability; the first-party import closes reuse |
| `src/hayes_verify/aa4_real_evidence.py` | TRACKED_DIFF | adapt | **blocked** | read-only-acquisition / serves | yes | Pure imports, so reuse was open; `AA4_TARGET` pins one repository and one revision and `load_published_contract` a fixed location -- both need parameterising |
| `src/hayes_verify/aa4_run_orchestration.py` | TRACKED_DIFF | adapt | **blocked** | assessment-package / serves | yes | Pure imports; `persist_authorized_run` enforces exactly one complete run under an active authorization, with one refusal exception |
| `src/hayes_verify/contract_hashing.py` | ABSENT | adapt | adapt | acceptance-traceability / serves | no | **The closest call in the group.** 27 pure lines implementing D20-17's own normalisation; declined from reuse only because its algorithm-identifier constant is Wave 2D contract vocabulary |
| `src/hayes_verify/wave2d_targets.py` | ABSENT | adapt | adapt | acceptance-traceability / serves | no | `normalize_result_authority` enforces the projection rule on the way out rather than trusting it on the way in; every field is Wave 2D vocabulary |
| `tests/conftest.py` | ABSENT | reference-only | reference-only | deterministic-collectors / serves | no | Five lines stating the T-1-28 rule; cannot be adopted as code, because pytest resolves a conftest by that exact filename and there is no `demo1a_` path for it |
| `tests/fixtures/wave2d/organization_evidence_example.json` | ABSENT | reference-only | reference-only | read-only-acquisition / serves | no | Separates `evidence_timestamp` from `reference_timestamp`, and an empty `findings` list as the positive fixture says an absence is itself evidence |
| `tests/fixtures/wave2d/organization_test_evaluator.py` | ABSENT | adapt | adapt | deterministic-collectors / serves | no | A deterministic double with no evidence of its own, so a runtime test exercises the seam and never the collector; its signature is Wave 2D's |
| `tests/test_aa4_live_runtime.py` | TRACKED_DIFF | adapt | **blocked** | read-only-acquisition / serves | yes | One case proving the collector holds no network capability, by supplying the capability from the test |
| `tests/test_aa4_real_evidence.py` | TRACKED_DIFF | adapt | **blocked** | fail-closed-handling / serves | yes | Changes the target, then the source, asserting the contract error both times -- proven to refuse, not merely proven to accept |
| `tests/test_aa4_run_orchestration.py` | TRACKED_DIFF | adapt | adapt | assessment-package / serves | **no** | Every authority input is a literal the test writes, which is why this row records no dependency where its two AA4 siblings do |
| `tests/test_archive_target_contract.py` | ABSENT | adapt | adapt | immutable-target-contract / serves | no | Refuses an archive id presented as a repository, and separately establishes that demanding commit metadata of a snapshot would itself be the error |
| `tests/test_contract_hashing.py` | ABSENT | adapt | adapt | acceptance-traceability / serves | no | Pins both halves of the BOM rule and keeps other whitespace significant, which is what stops the normalisation quietly widening into a general strip |
| `tests/test_contracts.py` | TRACKED_DIFF | adapt | adapt | acceptance-traceability / serves | no | Validates the published example against the frozen schema rather than a payload built in the test -- the example is the one a reader will copy |
| `tests/test_wave2d_batch_runtime.py` | ABSENT | adapt | adapt | fail-closed-handling / serves | no | `test_controlled_repository_map_has_no_local_paths` asserts a governance property of a controlled file rather than a behaviour; `subprocess` closes reuse |
| `tests/test_wave2d_organization_runtime_integration.py` | ABSENT | adapt | adapt | fail-closed-handling / serves | no | Parametrised malformed-provider cases each land on a contract-native warning, so a bad evidence file degrades inside the contract |
| `tests/test_wave2d_organization_targets.py` | ABSENT | adapt | adapt | acceptance-traceability / serves | no | Pins the neutralisation invariant at unit scope that the 117-line integration test proves through the launcher -- the same rule held at two levels |

**Group distribution.** Technical: `reference-only` 16, `adapt` 15, `not-relevant` 3, `reuse` 0. Final: `reference-only` 16, `adapt` 10, `blocked-pending-authority` 5, `not-relevant` 3. Relation: `serves` 29, `fails` 5. J5 true on 9 of 34. Citations: 52.

## The J11 record -- Task 2, the 29 origin scripts

| Path (under `scripts/`) | Presence | Technical | Final | Clause / relation | J5 | The fact that decided it |
|---|---|---|---|---|---|---|
| `Build-Wave2DPriority2CompletionArtifacts.ps1` | ABSENT | not-relevant | not-relevant | assessment-package / **fails** | yes | Six lines hardcoding an absolute interpreter path belonging to one machine; nothing adoptable |
| `Build-Wave2DPriority2RemainingBacklog.ps1` | TRACKED_DIFF | not-relevant | not-relevant | assessment-package / **fails** | yes | A five-flag invocation bound to one registry version and one machine; the explicit-paths habit belongs to the builder it calls |
| `Publish-Wave2DEvaluatorRegistryV18.ps1` | ABSENT | not-relevant | not-relevant | supported-control-profile / **fails** | yes | Eight lines whose entire content is a commit and a push, with no preflight of its own |
| `Publish-Wave2DEvaluatorRegistryV19.ps1` | ABSENT | not-relevant | not-relevant | supported-control-profile / **fails** | yes | Its increment over v1.8 is one line of ordering: the preflight throws before staging is reached |
| `Run-Wave2DImmutableBatch.ps1` | UNTRACKED_DIFF | reference-only | reference-only | fail-closed-handling / serves | yes | `Resolve-HayesPython` accepts a candidate only after confirming the required imports resolve under it; `Fail` gives every refusal one exit |
| `Stage-Wave2DEvaluatorRegistryV18ForPublish.ps1` | ABSENT | reference-only | reference-only | assessment-package / serves | yes | **The strongest idea in the group:** a closed publication set checked in both directions -- nothing missing and nothing extra |
| `Stage-Wave2DEvaluatorRegistryV19ForPublish.ps1` | ABSENT | reference-only | reference-only | assessment-package / **fails** | yes | Prints the staged name-status instead of asserting it equals the allowlist, so its predecessor's two-way closure is gone |
| `Test-Wave2DEvaluatorRegistryV18PublicationPreflight.ps1` | ABSENT | reference-only | reference-only | acceptance-traceability / serves | yes | Pins the exact bytes a publication may carry, by literal digest, inside the preflight rather than in prose beside it |
| `Test-Wave2DEvaluatorRegistryV19PublicationPreflight.ps1` | ABSENT | reference-only | reference-only | acceptance-traceability / **fails** | yes | Three digests pinned, but its interpreter parameter defaults to an unqualified name -- T-1-28 inside the artifact meant to make publication traceable |
| `audit_ar3f_publication.py` | ABSENT | reference-only | reference-only | assessment-package / serves | yes | A second gate behind the staging check: audits the content of what is published, not only its membership |
| `build_ar3f_publication_artifacts.py` | ABSENT | reference-only | reference-only | acceptance-traceability / **fails** | yes | Hash-binds every artifact, but to a candidate authority never issued -- so a conclusion traces to a proposal, which is what the clause forbids |
| `build_priority2_completion.py` | ABSENT | not-relevant | not-relevant | supported-control-profile / **fails** | yes | No entry point at all: the body is top-level statements and every path a literal, so there is nothing to call |
| `build_priority2_remaining_backlog.py` | TRACKED_DIFF | reference-only | reference-only | supported-control-profile / **fails** | yes | Refuses before it computes, which is the habit worth keeping; but `expected_implemented` is hardcoded per version for three versions, so it cannot read the two later registries origin shipped |
| `build_test_quality_batch_registry.py` | UNTRACKED_SAME | reference-only | reference-only | deterministic-collectors / **fails** | yes | Derives a scoped runtime set from a versioned registry -- a narrowing only as trustworthy as the registry narrowed |
| `build_test_quality_v19_artifacts.py` | ABSENT | reference-only | reference-only | supported-control-profile / **fails** | yes | Derives the matrix from the preflight's own output rather than from a hand-written claim; what it derives is a candidate increment |
| `build_test_quality_v19_authority_preflight.py` | ABSENT | reference-only | reference-only | classification-and-applicability / serves | yes | The largest script here, and read-only by its own docstring: pins every authority input by digest so the preflight can be replayed |
| `build_wave2d_active_runtime_registry.py` | ABSENT | reference-only | reference-only | deterministic-collectors / **fails** | yes | Hashes the run-scoped registry so what executed is recoverable from the run; anchored to bindings derived from a draft registry |
| `build_wave2d_batch_requests_scoped.py` | UNTRACKED_DIFF | adapt | **blocked** | classification-and-applicability / serves | yes | Pure, so reuse was open; declined because applicability is read as CSV in one fixed column layout and requests are emitted in Wave 2D's contract |
| `build_wave2d_batch_runtime_artifacts.py` | ABSENT | reference-only | reference-only | assessment-package / serves | **no** | Emits a recovery artifact beside the provenance one; records no authority dependency because it hashes only the files it is handed |
| `build_wave2d_v19_publication_artifacts.py` | ABSENT | reference-only | reference-only | assessment-package / **fails** | yes | Publishes the residue alongside the achievement in the same run -- an honest shape, over a candidate version's package |
| `create_wave2d_batch_run.py` | UNTRACKED_DIFF | adapt | adapt | assessment-package / serves | no | `exist_ok` false makes a colliding run identity fail rather than reuse a directory -- a guard enforced by the filesystem, not by a skippable check |
| `promote_test_quality_v19_batch.py` | ABSENT | not-relevant | not-relevant | excluded-evidence-promotion / **excluded-by** | yes | **The phase's only `excluded-by`.** Its purpose is to create promotion evidence, which the charter names among the things DEMO-1 does not do |
| `run_registry_evaluator.py` | UNTRACKED_DIFF | adapt | **blocked** | deterministic-collectors / serves | yes | The order is the design: validate, resolve, invoke, then `normalize_result_authority` on the way out before anything is persisted |
| `run_wave2d_batch_registry_scoped.py` | UNTRACKED_DIFF | adapt | **blocked** | deterministic-collectors / serves | yes | Pins the scoped registry by digest before anything runs; `subprocess` closes reuse outright |
| `update_contract_bundle.py` | ABSENT | reference-only | reference-only | acceptance-traceability / serves | yes | Writes the manifest from what it measured, so a record of record cannot drift from its subjects silently |
| `validate_ar3f_runtime_authority.py` | ABSENT | reference-only | reference-only | fail-closed-handling / serves | yes | Confirms each binding's named callable actually resolves -- a registry can be schema-valid and still name code that is not there |
| `validate_contract_bundle.py` | TRACKED_DIFF | adapt | **blocked** | acceptance-traceability / serves | yes | Checks digests and authority assignments in one pass, requires both prohibition flags to be exactly false, and accumulates every failure before exiting |
| `validate_priority2_completion.py` | ABSENT | reference-only | reference-only | supported-control-profile / **fails** | yes | Verifies a claim by recomputation rather than by reading its own summary -- the lesson wave 7 learned from four self-contradicting registries |
| `validate_test_quality_v19_prebatch.py` | ABSENT | reference-only | reference-only | fail-closed-handling / serves | yes | Refuses at the point where refusing is still cheap, in an artifact separate from the runtime it guards |

**Group distribution.** Technical: `reference-only` 18, `not-relevant` 6, `adapt` 5, `reuse` 0. Final: `reference-only` 18, `not-relevant` 6, `blocked-pending-authority` 4, `adapt` 1. Relation: `serves` 14, `fails` 14, `excluded-by` 1. J5 true on 27 of 29. Citations: 57.

## Task Commits

1. **Task 1 RED: the collision-rationale phrasing check, observed failing** - `a7e8b98f1b` (test)
2. **Task 1 GREEN: the 34 `other` rows judged; real detector** - `2d1115ecef` (feat)
3. **Task 2: the 29 origin scripts judged** - `8e8268520e` (feat)

`commits: 3` is **measured, not narrated**: `git rev-list --count 6fad6ca2b7..HEAD`, against the base written to disk before the first commit. The commit carrying this SUMMARY is the fourth.

## Files Created/Modified

- `docs/demo1a/judgements/other.json` (49,802 bytes, CR 0) - slice `other`, 34 judgements, sorted by path
- `docs/demo1a/judgements/script.json` (45,699 bytes, CR 0) - slice `script`, 29 judgements, sorted by path
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` (556,513 bytes, CR 0) - regenerated twice; `judged_count` 101 -> 135 -> 164
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md` (182,291 bytes, CR 0) - regenerated with the record by the same command
- `tests/test_demo1a_reconciliation.py` (73,792 bytes, CR 0) - `COLLISION_PRESENCE_CLASSES`, `BRANCH_FILE_PHRASES`, `WORST_COLLISION_PATHS`, `collision_phrasing_problems`, `_planted_collision_row` and the three named tests

## Decisions Made

- **No template was used anywhere, though two were permitted.** The plan allowed a group-level template for up to 11 `ABSENT` `other` rows and per-sub-family templates across `script`. Every row instead names a fact from its own blob, because the sub-families the template would have served -- publication, batch runtime, validation, build -- turned out to differ in exactly the ways that decide a judgement: two staging scripts differ by one removed assertion, two preflights by one parameter default. A template would have hidden precisely those differences.
- **`charter_relation` was decided per row against J4's own text, and the reading is stated rather than inherited.** J4 defines `fails` as targeting a clause but being unable to serve DEMO-1A as it stands, and names three cases: live-only, bound to a candidate authority, or a Wave 2D run output. That text already covers both wave 6's narrow reading (an artifact's own rule closing its use) and the case wave 7 described as a widening. Nineteen rows take `fails` on one of those grounds and each says which. This is recorded in D7 as a human-judgment item: whether the reading is right is charter semantics, and no agent may settle it.
- **`excluded-by` was used once and its absence elsewhere was checked rather than assumed.** I tested each of the five charter exclusions against every candidate row. The `Publish-*` scripts were the near miss -- they publish a registry, not evidence -- and they take `fails` against the profile clause instead, because publication is not one of the five exclusions. `promote_test_quality_v19_batch.py` is not a near miss: evidence promotion is named in the charter and is the script's whole purpose.
- **`contract_hashing.py` was weighed for `reuse` seriously and declined on one fact.** It is 27 lines, imports only hashlib and pathlib, and would run byte-for-byte at a `demo1a_` path. Declining it on a provenance-header argument was rejected, because that argument would close `reuse` for every code file in the phase and waves 6 and 7 did not read it that way. The ground taken instead is specific and checkable: `CANONICAL_CONTRACT_HASH_ALGORITHM` is a Wave 2D contract identifier an adopted copy would keep emitting against contracts DEMO-1A has not frozen, and renaming a constant is a code edit. D8 flags it as the row to test first, because declining it is what keeps the phase's `reuse` count at zero.
- **J5 was declined explicitly on the two rows a reader would expect it to fire on.** `tests/test_aa4_run_orchestration.py` sits between two AA4 tests that both flag, and `build_wave2d_batch_runtime_artifacts.py` between many scripts that do; each states in its own rationale why it does not -- literals written by the test in the first case, files handed in rather than resolved in the second.
- **No numeric or path literal from a collision blob was reproduced where describing it would do.** The AA4 target constant's repository identity and revision, and the absolute machine paths in two example override files, are named as fields and described, following wave 7's and wave 8's precedent.

## Deviations from Plan

### 1. [Disclosure] Task 1 is split RED/GREEN, so its commits union to its planned file set

The dispatch requires RED then GREEN for a `tdd="true"` task, while the task's `<acceptance_criteria>` says `git show --name-status --format= HEAD` lists exactly its four planned files, which assumes one commit per task. Plans 20-02 through 20-08 met the same tension the same way.

| Task | Planned files | Union of its commits | Result |
|---|---|---|---|
| 1 | 4 | 4 (1 in RED, 4 in GREEN) | exact |
| 2 | 3 | 3 | exact |

**No file outside `files_modified` was touched.** `git diff --name-only 6fad6ca2b7..HEAD` lists exactly the five declared paths.

### 2. [Disclosure - tooling, not a RED defect] `gsd_run check tdd-red-evidence` was not run

The gate parses its `output` field as `node --test` TAP, which the runner here never emits, so a valid pytest RED returns `INVALID_RED`. Plans 20-01 through 20-08 each recorded hitting this, and the dispatch for this plan directed the same treatment. **Its verdict for plan 20-09 is therefore not recorded, because the gate was not run -- not because it passed.** No TAP was synthesized: hand-writing a `not ok` line would fabricate exactly the artifact the gate exists to verify. The real RED evidence is quoted verbatim below.

### 3. [Disclosure] The RED commit contains a deliberately inert detector

`a7e8b98f1b` defines `collision_phrasing_problems` returning `[]` unconditionally, with a docstring saying so and saying it exists for one commit. That is the RED: a detector's failing state is its legs failing on their own assertions, which is stronger evidence than a collection error because it shows the legs are sensitive to the behaviour rather than to an import. The inert body is gone in `2d1115ecef`; no stub remains in the tree.

### 4. [Disclosure] `20-RED-OBSERVATIONS.md` was deliberately not touched

Plans 20-02 through 20-05 appended their RED observations to that file, but it is **not** in this plan's `files_modified`, and the dispatch directed that waves 6, 7 and 8's treatment be repeated: record the evidence in the SUMMARY instead. This is a deliberate orchestrator decision, not an oversight.

### 5. [Deliberate non-execution] No tracking helper was called and no phase-tracking file was touched

Hard constraint 8 and the plan's overrides forbid any `state.*`, `roadmap.*`, `requirements.*` or `phase.complete` helper, any `.planning/STATE.md` edit, and any REQUIREMENTS.md checkbox. `git diff --name-only 6fad6ca2b7..HEAD -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md` returns **0** paths. `requirements-completed: [RECON-01]` above is this plan's own frontmatter copied verbatim as the template requires; it does **not** mean the RECON-01 checkbox should be ticked -- RECON-01 spans waves 6 through 10 and is not satisfied here, which leaves **125 rows unjudged**. Phase tracking is the orchestrator's, by hand, at phase close.

`.planning/WINDOWS.md` exists and was deliberately left alone: this plan produced no stub, no skipped test and no unrun `<verify>`, so it has no entry to add. The mutation ledger was likewise untouched.

---

**Total deviations:** 0 bugs, 4 disclosures, 1 deliberate non-execution under a binding constraint.
**Impact on plan:** no scope creep; no pin was moved; no measured figure was adjusted; no judgement was retuned to satisfy a test; no detector, allowlist, killer or mutation-ledger row was weakened, removed or reworded; no governing record, DEMO-0 artifact, protected tracked file or untracked twin was written to; no file outside `files_modified` was touched; `origin/main` was never addressed by ref name in any read.

## Known Stubs

None. A scan of all five created or modified files for `TODO`, `FIXME`, `NotImplemented`, `placeholder`, `XXX` and `HACK` returned nothing, and the edited test file carries no `skip` or `xfail`. Every symbol in the plan's artifact table exists and is exercised by a named test. The one deliberately inert body lived in the RED commit alone and is absent from the tree.

Every `mitigate` row in the plan's threat register names a check that exists and ran:

| Threat | Enforcing check, as shipped |
|---|---|
| T-20-83 | `::test_every_backticked_identifier_in_a_divergent_row_rationale_appears_in_its_origin_blob` and `::test_the_identifier_check_requires_an_origin_identifier_on_divergent_rows` (plan 20-07), green in both task verify sets and in the full set; plus each task's `DIVERGENT_JUDGED` count (14 and 8) and a hand replay returning `DIVERGENT_TOKENS_CHECKED 139 ABSENT []` |
| T-20-84 | `::test_no_collision_rationale_describes_this_branch_file` with non-vacuity `::test_the_collision_phrasing_check_fires_on_a_planted_phrase` over all five phrases and `::test_the_collision_phrasing_check_skips_absent_and_tracked_same_rows`, all observed failing in `a7e8b98f1b`; replayed by hand over the whole record, `43` collision rows inspected, `0` hits |
| T-20-85 | Task 1's acceptance `git diff --quiet` over the three AA4 modules, `tests/test_contracts.py` and `.gitignore` printing `UNTOUCHED=0`; Task 2's over the two modified scripts printing the same `1` it printed before the task; `::test_building_the_record_leaves_every_untracked_twin_byte_unchanged` green; full porcelain comparison 265/258 at close |
| T-20-86 | The CLI's consistency refusals in each task's first verify command (`EXIT=0` four times), guarded by `::test_reuse_is_refused_for_code_with_a_first_party_import` and `::test_reuse_is_refused_for_code_that_imports_subprocess`, both green in the full set; `reuse` is 0 across the record |
| T-20-87 | Both tasks' acceptance criterion requiring a template-to-rows list, discharged by the **Template-rationale disclosure** section above: no template was used, and all 63 rationales are unique with a minimum of 474 characters |
| T-20-89 | `tests/test_demo1a_phase_governance.py::test_no_phase_twenty_document_or_test_invokes_a_bare_python`, run in Task 2's verify set, in the full set, and again against this SUMMARY before it was committed |

T-20-88 is an `accept` row and is unchanged: whether a technical state is substantively right is D7 and D8 above, for the developer at Phase 21.

## Threat Flags

None. This plan adds no network endpoint, no auth path and no new trust boundary. It ships no new shipped-module source at all -- the only `.py` file touched is a test file -- so the Phase 15 discovery-token hazard could not fire, and no `src/hayes_verify/demo1a_*` module was created or edited.

## Verification

| Check | Result |
|---|---|
| Task 1 RED, observed uncaught | **7 failed, 65 deselected in 22.52s** -- all seven on their own assertions |
| Task 1 CLI (`--summary-only`, then the write) | `EXIT=0` both times |
| Task 1 one-liner | `ROWS 34 JUDGED 34 MODIFIED_JUDGED 6 DIVERGENT_JUDGED 14 TOTAL_JUDGED 135`, `EXIT=0` |
| Task 1 verify set (3 files) | **105 passed in 221.62s**, 0 FAILED/ERROR |
| Task 1 acceptance | `UNTOUCHED=0`; `git show --name-status --format= HEAD` listing exactly the four files |
| Task 2 CLI (`--summary-only`, then the write) | `EXIT=0` both times |
| Task 2 one-liner | `ROWS 29 JUDGED 29 DIVERGENT_JUDGED 8 TOTAL_JUDGED 164 STATUS INCOMPLETE_JUDGEMENT`, `EXIT=0` |
| Task 2 verify set (4 files) | **111 passed in 209.94s**, 0 FAILED/ERROR |
| Task 2 acceptance | `UNCHANGED_SINCE_START=1` both before and after the task -- the two scripts were modified in this worktree before the plan began and this plan changed nothing about them; `git show --name-status --format= HEAD` listing exactly the three files |
| **Full `tests/test_demo1a_*.py`, by glob** | **298 passed in 554.97s (9:14)**, 0 FAILED/ERROR, no "no tests ran" -- the authoritative gate |
| Glob expansion, checked before the run | 10 files, including `test_demo1a_reconciliation_mutation_kills.py`, which is in neither task's verify list |
| Collision-phrasing sweep replayed by hand | 43 collision rows inspected across the whole record, **0** phrase hits |
| Identifier check replayed by hand | 22 divergent judged rows, **139** checkable tokens, **0** absent from their origin blobs |
| Ruling-claim sweep over the whole record | `RULING_HITS []` across both free-text fields of all 164 judged rows |
| Rationale individuality | `ALL_JUDGED 164 ALL_UNIQUE 164`; named-group rationales still `101 UNIQUE 101`; this plan's 63 unique with a minimum of 474 characters |
| Citations added by this plan | 109 across 63 rows; all resolve (`::test_every_citation_resolves_to_its_recorded_blob`) |
| `ruff check` on the edited test file | clean, `RUFF_EXIT=0`, at every staging |
| Line-length regression gate | **8 passed** at every staging, each `&&`-joined to its commit so no commit could run on a red gate |
| Record / markdown / both slices / test file, CR bytes | 0 / 0 / 0 / 0 / 0 |
| `judgement_review_state` | `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` - unchanged |
| Final state counts | `reference-only 101, adapt 41, blocked-pending-authority 12, not-relevant 10, reuse 0`; 164 judged + 125 unjudged = 289 |
| Mutation ledger and its killers | untouched by this plan (`git diff --name-only` over its range returns 0 for both paths); all green in the full set |
| Phase-tracking files | `.planning/STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md` all unchanged (0 paths in range) |
| `git status --porcelain -- generated/demo docs/demo` | **0 lines** - no DEMO-0 artifact touched |
| `refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` - unmoved, checked at start, mid-plan and at close |
| `git status --porcelain` at close | **265 lines / 258 untracked** - identical to the session baseline |

No pass or fail was judged from a piped exit code: every verdict above was read from the runner's own final summary line in a file captured outside this repository. Only one test process ran at a time -- the line-length gate was held back whenever a longer run was in flight. No `git clean`, `reset`, `stash`, `checkout --`, `restore`, `switch` or `--amend` was run at any point, and no fetch, merge, cherry-pick or push touched `origin/main`. Every origin blob was read as `ee9aa25545:<path>` through `cat-file`; no working-tree file at a population path was opened.

## TDD Gate Compliance

| Task | Gate | Commit | State |
|---|---|---|---|
| 1 | RED | `a7e8b98f1b` `test(20-09)` | present - **7 failed, 65 deselected in 22.52s** |
| 1 | GREEN | `2d1115ecef` `feat(20-09)` | present - verify set **105 passed** |
| 1 | REFACTOR | - | not needed; no cleanup pass left the suite red |
| 2 | - | `8e8268520e` `feat(20-09)` | not a `tdd="true"` task; judgements verified by the CLI's refusals and the Task 2 one-liner |

`check tdd-red-evidence` was not run for this plan; see deviation 2 for why, and for what is recorded in its place. The RED was verified the way the reference actually requires: the **target** tests failed, on assertions for the planned behaviour.

### RED evidence, verbatim

The clean leg failed because the six rows the check exists for carried no judgement, so the sweep would have said nothing about exactly them:

```
>       assert [path for path in WORST_COLLISION_PATHS if path not in judged] == [], (
            "the worst collision rows carry no judgement, so this sweep would say nothing about them"
        )
E       AssertionError: the worst collision rows carry no judgement, so this sweep would say nothing about them
E       assert ['src/hayes_v...estration.py'] == []
E         Left contains 6 more items, first extra item: 'src/hayes_verify/aa4_live_runtime.py'
```

The planted-phrase leg failed on every one of the five phrases, because the inert detector reported nothing:

```
E       AssertionError: assert [] == ['COLLISION_R...working copy']
E         Right contains one more item: 'COLLISION_RATIONALE_DESCRIBES_BRANCH_FILE: certifications/aa4/aa4_d2_release_approver_authority_publication_certification.json: the working copy'
```

And the skip leg, which plants the same wording on a collision row, an `ABSENT` row and a `TRACKED_SAME` row at once and expects exactly one report:

```
E       AssertionError: assert [] == ['COLLISION_R...on: our copy']
E         Right contains one more item: 'COLLISION_RATIONALE_DESCRIBES_BRANCH_FILE: certifications/aa4/aa4_d2_release_approver_authority_publication_certification.json: our copy'
```

Summary line: `7 failed, 65 deselected in 22.52s`.

## Issues Encountered

- **The clean leg needed a non-vacuity anchor that was not a schedule check.** With an inert detector, a sweep asserting only "no problems" passes, and wave 8 criticised legs that assert an absolute count of judged rows because a later wave arms or disarms them. The anchor chosen is a property of the artifact this task ships rather than of the phase's timetable: the six worst collision rows must be judged and must actually be collision rows, or the sweep is silent about precisely the population it exists for. That made the clean leg fail at RED for a stated reason and keeps it meaningful afterwards.
- **The planting helper was normalised before use, as waves 6 and 7 require.** `_planted_collision_row` sets every judged row to `ABSENT` before marking one, so which row is taken carries no property; the RED output above shows it landing on a wave-8 certification row, which is correct by construction. Adding 63 judgements did move which row sorts first, and the existing selectors were audited before the full set rather than after: `_planted_divergent_row` and `_planted_authority_row` both normalise, and the markdown test's positional pick mutates whatever row it takes and asserts on that mutation. The full set confirmed it, 298 passed.
- **Two staging scripts nearly received the same judgement.** Reading their headers alone, the v1.8 and v1.9 publication staging scripts look like the same script with a longer allowlist. The difference only appears at the last line: one asserts the staged set equals the allowlist and throws, the other prints it. Had a sub-family template been used, as the plan permitted, both would have carried the same text and the regression would have gone unrecorded. That is the concrete reason no template was used anywhere.
- **`contract_hashing.py` took the longest to judge and is the one I am least certain of.** It is the first artifact in the phase where nothing mechanical closed `reuse` and the design is directly, demonstrably useful to this very phase. The ground for declining it is narrow and named, and it is recorded in D8 rather than buried, because a reviewer who disagrees would change the record's headline figure.
- **The full `demo1a` set took 554.97s**, faster than wave 8's 580.90s despite seven more cases. Backgrounded, so the 600s watchdog was never at risk; a foreground run would have been close to it.

## Next Phase Readiness

Ready for plan 20-10 (wave 10), the final judging wave, which judges the 125 `generated-output` rows and must take `judged_count` from **164 to 289** with `record_status` reaching `COMPLETE`. It consumes, unchanged: `build_record`, `write_record`, the schema's `$defs`, the markdown renderer, and every check waves 6 through 9 added.

Standing conditions a later wave must respect, carried forward and extended:

- **Run the full `tests/test_demo1a_*.py` set by glob, never the plan's verify list, and never hand-typed filenames.** About nine to ten minutes, backgrounded, and never concurrent with any other pytest, including the line-length gate.
- **A collision row now owes clean phrasing as well as a real identifier.** Any wave judging a `TRACKED_DIFF`, `UNTRACKED_SAME` or `UNTRACKED_DIFF` row must not use the five refused phrases in either free-text field. Wave 10's `generated-output` group contains the largest block of untracked twins in the population, so this check will bind there hardest.
- **A divergent row still owes an origin identifier**, and every name it quotes is checked against its own blob.
- **Prefer an individually authored rationale even where a template is permitted.** Two near-identical artifacts in this wave differed by exactly the fact that decided them.
- **Select a row by the property a control depends on, never by position** -- and, where a control plants a state, normalise first so position carries no property at all.
- **`excluded-by` now has one precedent in the record.** It was used where a charter exclusion, not a shortcoming, settles the row. Wave 10 should reach for it on the same ground or not at all, and say which.
- **The mutation ledger stays append-only.** Untouched by this plan; all killers green.
- **The markdown is regenerated by the same command as the record.** Any wave adding judgements must re-run the CLI or the fresh-render test goes red.
- **`judgement_review_state` stays `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`.** All 63 judgements here are agent-authored and await the developer at Phase 21's blocking contracts review. Nothing in this plan records, infers or implies that a review took place, and D7 and D8 above are the items that gate must settle.

## Self-Check: PASSED

- Both created files exist on disk; all three modified files are tracked and committed.
- All three commit hashes resolve in `git log`, and `git rev-list --count 6fad6ca2b7..HEAD` reports **3** -- the same number recorded in `actuals.commits`, measured from the base written to disk before the first commit.
- The full `demo1a` set reports **298 passed, 0 failed**, read from the runner's own summary line in a file outside this repository; the glob expansion was captured alongside it and contains all 10 `test_demo1a_*.py` files.
- `judged_count` reads **164** and `record_status` `INCOMPLETE_JUDGEMENT` - exactly the pre-registered ladder rung for wave 9 (101 + 34 + 29).
- Both pre-registered gates hit their values exactly: `ROWS 34 ... DIVERGENT_JUDGED 14 TOTAL_JUDGED 135` and `ROWS 29 DIVERGENT_JUDGED 8 TOTAL_JUDGED 164`.
- 164 judged rationales, 164 unique; this plan's 63 are unique with a minimum length of 474 characters.
- All 43 collision rows in the record pass the phrasing check, and all 22 divergent judged rows pass the identifier check -- both replayed by hand as well as by their named tests.
- `git status --porcelain` is **265 lines / 258 untracked**, identical to the session baseline, so nothing of this plan's is uncommitted and no unrelated Wave 2D path was disturbed.
- `git status --porcelain -- generated/demo docs/demo` is **0 lines**.
- `refs/remotes/origin/main` still reads `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.
- Every command spelled in this document uses the bound interpreter at `./.venv/Scripts/python.exe`, checked before it was written and swept again by the phase-governance test before this file was committed.

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-16*
