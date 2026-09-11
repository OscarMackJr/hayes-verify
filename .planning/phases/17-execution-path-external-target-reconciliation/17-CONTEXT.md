# Phase 17: Execution Path & External Target Reconciliation - Context

**Gathered:** 2026-09-11
**Status:** Ready for planning

<domain>
## Phase Boundary

Three deliverables, and none of them changes a line of the execution path:

- **EXEC-01** — the `hayes-verify evaluate` path is reconciled against spec § 8's six questions,
  each answered from cited evidence.
- **EXEC-02** — a single explicit conclusion on whether the generic CLI is currently suitable for an
  external-codebase demo, the minimum integration gap where it is not, and a check proving the CLI,
  the evaluator registry module, and every evaluator family module are unchanged.
- **TGT-01** — the eight § 11 external-target eligibility criteria written down **as criteria**; a
  check proving nothing external was contacted; Telerik, PBCONNECT, Hometown, and Bluto recorded as
  not authorized by having appeared in roadmap material.

Outputs: `generated/demo/demo_0_execution_path_reconciliation.json` and
`generated/demo/demo_0_external_target_criteria.json`, each with a schema, both beside Phase 15's
authority record and Phase 16's matrix. Phase 19 reads both.

**Not this phase.** No CLI rewrite and no correction of any gap (§ 8: "Do not rewrite the CLI during
DEMO-0"). No target named as a candidate, evaluated, approved, or accessed. No AA4 reuse
classification or runtime-gap status (Phase 18). No `demo_0_summary.json`, no report, no terminal
state (Phase 19). Nothing is published, nothing in `registry/` is committed, nothing in `../ems` is
touched.

**Expected outcome, stated so it is not mistaken for a target.** Under the decisions below the
reconciliation very likely concludes `generic_cli_demo_ready = false` and
`external_target_class = BLOCKED`. Both must be **computed or cited by the tooling**, never asserted,
and no decision here may be tuned to move them.

</domain>

<decisions>
## Implementation Decisions

### Byte-identity baseline (EXEC-02)

- **D17-01: Tracked files are compared to their `v2.1` blobs; the untracked registry and families get
  a snapshot plus an explicit `UNRESOLVED`.** Tracked files: bytes compared against
  `git show v2.1:<path>` (`v2.1` → `85ddb92825`, 2026-09-09, the pre-milestone tag).
  `src/hayes_verify/evaluator_registry.py` and `src/hayes_verify/evaluator_families/` are untracked
  on this branch, so **no pre-milestone committed state exists for them**. For those, a SHA-256
  manifest of the on-disk bytes is committed at Phase 17 start and guards from then on. The record
  states plainly that "byte-identical to pre-milestone state" is **`UNRESOLVED`** for them. Their
  file mtimes (Aug 13–14, before the milestone opened) are not git evidence and must not be cited as
  if they were. Same shape as D15-11's `UNRESOLVED` state: an honest unknown, never rounded up.
  — **Reversibility:** costly — the manifest's commit point is the only baseline the Phase 19
  re-check can use; moving it later means the guard no longer covers Phases 17–18.

- **D17-02: The check covers the whole `evaluate` import closure, not just the three named files.**
  Tracked: `cli.py`, `orchestration.py`, `collectors.py`, `evaluators.py`, `contracts.py`,
  `provenance.py` (and anything else the closure reaches). Untracked: `evaluator_registry.py` and
  every `evaluator_families/*.py`. The covered set must be **derived mechanically**: an AST walk from
  `cli.main`, pinned `==` against a declared list, so a new import can't slip in unnoticed. It must
  not be a hand-maintained list alone. All tracked members were measured unchanged since `v2.1`
  (`git diff --stat v2.1` on them is empty; `cli.py`'s only commit is `ac63778db8`).

- **D17-03: Durability splits by tracked status.**
  - A **permanent named test** pins the tracked closure to the `v2.1` blobs.
  - The **untracked manifest** is checked by a **named command with its assertion**, run at Phase 17
    close and again at Phase 19 close, with each result recorded.
  - It is deliberately *not* a permanent suite test. The developer's unrelated Wave 2D work may
    legitimately edit those files, and a DEMO-0 test must not go red on it. If the Phase 19 re-check
    finds a difference, the difference is recorded; it is not "fixed".

- **D17-04: The Wave 2D publication divergence is recorded as a finding.** The on-disk registry and
  families are compared against every Wave 2D commit that published them, by a named command. Measured
  this session:

  | File | `4c1f29a26e` (v1.8) | `bb70cc1bdb` (v1.9) | `ced4a65f79` (v1.10) |
  |---|---|---|---|
  | `evaluator_registry.py`, `__init__.py`, `documentation_governance.py`, `release_integrity.py` | = | = | = |
  | `dependency_supply_chain.py` | = | = | ≠ |
  | the other six family modules | ≠ | ≠ | ≠ |

  Six of the ten family files match **no** published version, even on the Wave 2D branches. This is
  evidence for § 8 Q1: the control-specific code on disk is not a published artifact anywhere. It
  strengthens D16-01's "untracked on this branch"; it does not replace it.

### Evidence for the six § 8 answers (EXEC-01)

- **D17-05: Two named tests plus citations, no network.**
  1. An **AST import-closure test** proving the `evaluate` closure never reaches
     `evaluator_registry`, `evaluator_families`, or `pilots`. It needs a non-vacuity control: a
     synthetic importer must make it fire (observed RED first).
  2. A **fixture test** that drives `run_evaluation` in-process against a `tmp_path` repository, for a
     control that `wave2d_evaluator_registry_v1_5.json` marks `IMPLEMENTED`/`supported: true` (e.g.
     `EMS-CTRL-009`), and observes the bootstrap result (`WARNING`/`FAIL`, `evaluation_state:
     BLOCKED`, the bootstrap rationale). This shows that even a registry-"supported" control gets the
     bootstrap evaluator. Same shape as the existing `tests/test_evaluation.py`.

  Neither test executes an assessment of any real repository.

- **D17-06: Answers use a closed `YES` / `NO` / `PARTIAL` vocabulary, and every answer must cite
  something.** Each of the six carries exactly one value plus at least one citation, either a named
  test or a `file:line`. A check refuses any answer with no citation, and that check has a negative
  control observed firing. Machine-readable so Phase 19 consumes values, not prose.

- **D17-07: "The generic execution path" means `hayes-verify evaluate` only.** That is
  `cli._cmd_evaluate` → `orchestration.run_evaluation` → `collectors.collect_repository_evidence` +
  `evaluators.evaluate_request` → `contracts` validation. `pilots/orchestration.run_pilot` (three
  control-specific bindings: CTRL-009/010/018) and the untracked `EvaluatorRegistry` are recorded as
  **adjacent paths the CLI does not reach**, proven by D17-05's closure test rather than asserted.
  `validate-request` is not an execution path. Matches PROJECT.md's wording ("the current
  `hayes-verify evaluate` path").

- **D17-08: Answers read strictly: `YES` only when the path does the thing against the right
  authority.** Consistent with D16-01 / D16-11. Where a mechanism exists but falls short, the answer
  is `PARTIAL` or `NO`, and its citation states the shortfall. The developer reviewed these expected
  answers. **They are expected, not targets:** the tooling derives each from its evidence, and if a
  measurement disagrees with this table, the measurement wins and the difference is written down.

  | § 8 question | Expected | Basis |
  |---|---|---|
  | Q1 uses control-specific evaluator-registry bindings | `NO` | closure never imports the registry |
  | Q2 reaches bootstrap evaluator behavior | `YES` | `evaluators.py` "Bootstrap evaluator" + fixture run |
  | Q3 acquires real evidence | `PARTIAL` | real local bytes, but 2 fixed paths, no revision pin, no target identity |
  | Q4 uses fixture/synthetic evidence | `NO` | reads the caller-supplied path as-is |
  | Q5 repository collection is incomplete | `YES` | only `README.md` and `.github/workflows` |
  | Q6 uses current EMS applicability | `NO` | caller-asserted `applicability_state` string; zero `*_sha256` never verified |

### Conclusion and minimum gap (EXEC-02)

- **D17-09: The execution-path reconciliation is a generated JSON with a schema.**
  `generated/demo/demo_0_execution_path_reconciliation.json` is built by a new
  `src/hayes_verify/demo0_*.py` module. It gets a schema under `schemas/` with a negative control per
  structural constraint, following `demo0_authority_record.schema.json`. Phase 19 reads it for
  `generic_cli_demo_ready` and report § 9 ("generic CLI suitability"). Same standalone-precursor
  pattern as D15-13. — **Reversibility:** costly — Phase 19's summary and report consume its shape.

- **D17-10: The gap is framed against published authority first, with the candidate delta labelled
  separately.**
  - **Published gap:** measured strictly against committed objects. There, even the evaluator code
    is uncommitted (D16-01), so the gap starts before the wiring does.
  - **Candidate delta:** separately labelled, answering "if the untracked candidate set were
    published, the remaining gap would be…". For example: bind the registry into `run_evaluation`,
    retire the bootstrap evaluator, widen collection, bind applicability to EMS authority.

  Mirrors D16-04: one code path, one flag. **A named test proves that no candidate-side value feeds
  `generic_cli_demo_ready` or the published gap**, observed RED first. Measuring the delta is the
  deliverable; closing it is not.

- **D17-11: The gap is an ordered list of what is missing, never a design.** Each item names:
  - the § 8 question(s) it would flip;
  - its cited evidence;
  - the Phase 16 § 7 condition it touches (#4 route, #5 evaluator, #2 applicability, and so on).

  Items describe what is absent, with no code, no implementation plan, and no effort sizing.
  "Minimum" means the smallest set of missing capabilities whose presence would move every
  non-demo-ready answer.

- **D17-12: `generic_cli_demo_ready` is derived, never written.** A pinned predicate computes it from
  the six answers. Demo-ready polarity per question: Q1 `YES`, Q2 `NO`, Q3 `YES`, Q4 `NO`, Q5 `NO`,
  Q6 `YES`; the conclusion is `true` only when all six hold. A mutation test proves that flipping any
  single answer to its demo-ready value changes the conclusion or the gap list, so no answer is inert.
  Same "output, never target" discipline as CTRL-04. — **Reversibility:** costly — it defines the
  § 13 summary key Phase 19 emits.

### External target criteria and no-contact (TGT-01)

- **D17-13: The eight criteria are quoted verbatim, each with a stable ID and the evidence DEMO-1
  would need.** Each § 11 criterion is quoted exactly and given an ID. Alongside it goes the *kind*
  of evidence a future DEMO-1 would need to show it met, e.g. "immutable retrievable revision → a
  commit SHA resolvable by read-only means". Nothing is evaluated, and there are no pass/fail
  predicates: TGT-01 defines the filter and does not run it.

- **D17-14: The four names go on an exclusion list, and a test guards it.** A
  `not_authorized_by_roadmap_mention` list holds exactly Telerik, PBCONNECT, Hometown, and Bluto,
  each citing where it appears in roadmap material. The non-normative
  `EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md` carries 11 occurrences;
  it is cited only as *where the name appeared*, never as evidence. The candidate list is **empty**.
  A named test fails if any of the four, or any other target-repository identifier, appears anywhere
  else in the artifact. Bluto's entry also records that its AA4 one-run authorization
  `AA4-BLUTO-ONE-RUN-002` expired unused and does not transfer.
  **Recorded reconciliation:** spec § 11 *permits* recording the Telerik POC as a candidate if
  current evidence supports it. TGT-01 is stricter ("no target is named as a candidate"). The
  stricter requirement governs, which narrows a spec permission and violates no spec obligation.
  Write that reconciliation into the artifact or its record.

- **D17-15: `external_target_class = BLOCKED`, with an exact reason, is handed to Phase 19.**
  The criteria are defined, but no target is named, approved, or evaluated, so the class is
  `BLOCKED`, with a reason naming the missing approval and the absence of any candidate. The value is
  carried in the TGT artifact. Consistent with D16-09 (condition #6 `NOT_DEMONSTRATED` on every row)
  and spec § 17 (do not fabricate to avoid `BLOCKED`). `CANDIDATE_DEFINED` was rejected because it
  reads as a named candidate existing.

- **D17-16: No-contact is proven by an import-closure allowlist and the netblock plugin.**
  1. An **import-closure allowlist** on every new `demo0_*` module: no `socket`, `urllib`, `http`,
     `requests`, `ssl`. `subprocess` is reachable only through the existing `demo0_git_reader.py`
     verb allowlist, which must admit no `fetch` / `clone` / `ls-remote` / `pull` / `push`; the
     planner verifies that allowlist rather than assuming it.
  2. The phase's tests run under **`-p tests.aa4_suite_netblock`**, so any socket attempt fails.
     That flag must be passed explicitly: PROJECT.md records that the plugin is not installed under
     the baseline test command.

  Both are named checks (CLAUDE.md § threat models).

- **D17-17: The target criteria get their own artifact,**
  `generated/demo/demo_0_external_target_criteria.json`, with a schema, kept separate from the
  execution-path JSON because TGT-01 and EXEC-01/02 are different questions. Phase 19 reads both
  (report §§ 9 and 12).

### Claude's Discretion

- Module split: one `demo0_*` module producing both artifacts, or two.
- Exact field names and tokens in both artifacts, within D17-06's vocabulary and D17-12's predicate.
- Stable-ID format for the eight criteria (D17-13).
- Schema placement and file names under `schemas/`, following the `demo0_authority_record` precedent.
- The exact form of the named command for the untracked-manifest re-check (D17-03), and where each
  run's result is recorded.
- **Full-suite run budget.** Carried from Phases 15 and 16: runtime measured at 8.5–30 min in this
  tree, and concurrent pytest is unsafe (fixed `--basetemp`). Any full run must be explicitly
  budgeted in the plan; prefer per-file runs, and **always run every `tests/test_demo0_*.py`** after
  adding a module (see code_context → discovery-token hazard).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Normative: the governing specification

- `DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md` (repository root),
  `EMS-HAYES-DEMO-0-SPEC-1.0.0`. The sections this phase rests on:
  - § 8, the six questions: "Do not rewrite the CLI during DEMO-0"
  - § 11, the eight criteria: "Do not authorize it merely because it appears in roadmap documentation"
  - § 13, the summary keys `generic_cli_demo_ready` and `external_target_class`, and report §§ 9 and 12
  - § 14, the required tests
  - § 15, prohibited actions: no live endpoints, no GitHub App tokens, no push
  - § 17, "do not fabricate missing information to avoid `BLOCKED`"
- `.planning/REQUIREMENTS.md` has EXEC-01, EXEC-02, and TGT-01 in full, plus the Out of Scope list
  ("Rewriting the generic CLI"; "Naming, evaluating, contacting, or authorizing an external target").

### Planning: this milestone

- `.planning/ROADMAP.md` § "Phase 17: Execution Path & External Target Reconciliation": the three
  success criteria.
- `.planning/PROJECT.md` has two 2026-09-11 amendments: `evaluator_registry.py` and
  `evaluator_families/` are untracked on this branch (D17-01), and `v1_8` is candidate. It also
  records that the netblock plugin is not installed under the baseline test command (D17-16).
- `.planning/phases/15-authority-resolution-discovery/15-CONTEXT.md`, D15-01..D15-19, especially
  D15-06 (`PUBLISHED` is a git fact), D15-11 (`UNRESOLVED`), D15-12 (`demo0_*.py` modules
  auto-enrolled in the enforced-claim and line-length gates), and D15-13 (standalone precursor
  artifact).
- `.planning/phases/15-authority-resolution-discovery/15-COMPONENT-INVENTORY.md` records components
  1, 2, 3, 4, 5, and 6 (CLI, orchestration, folded-in applicability, evaluator registry, families,
  generic collectors). These are the discovery signatures a new module must not perturb.
- `.planning/phases/15-authority-resolution-discovery/15-AUTHORITY-DECISIONS.md` is the classifier
  record any source citation must agree with.
- `.planning/phases/16-control-support-matrix/16-CONTEXT.md`, D16-01..D16-15, especially D16-01
  (row + code both published), D16-04 (candidate shadow; D17-10 mirrors it), D16-08 (the ten § 7
  conditions D17-11 references), and D16-09 (no target class).

### Explicitly non-normative: never cite as evidence

- `EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md` is planning context
  only, non-normative by its own Part 04. D17-14 cites it **only** as the place where the four names
  appeared.

### Project constraints: binding on every task

- `CLAUDE.md`:
  - interpreter binding: `./.venv/Scripts/python.exe`, never bare `python` (T-1-28)
  - protected worktree: no `clean`/`reset`/`stash`/`checkout --`, lint only edited files (T-1-11)
  - every `mitigate` threat row names an executable check
  - no live run or external contact

### Phase 15/16 outputs and modules this phase builds on

- `generated/demo/demo_0_authority_record.json` holds the component inventory and classified source
  ledger.
- `generated/demo/demo_0_control_support_matrix.json` holds the per-row condition maps that D17-11's
  gap items reference.
- `schemas/demo0_authority_record.schema.json` + `tests/test_demo0_authority_record_schema.py` are
  the schema-with-negative-controls precedent.
- `src/hayes_verify/demo0_git_reader.py` has the verb allowlist D17-16 depends on;
  `src/hayes_verify/demo0_source_classifier.py` holds the publication classification;
  `src/hayes_verify/demo0_component_discovery.py` holds the discovery signatures.

### The execution path being reconciled (read, never modified)

- `src/hayes_verify/cli.py`: `main`, `_cmd_evaluate`; `pyproject.toml` `[project.scripts]
  hayes-verify = "hayes_verify.cli:main"`
- `src/hayes_verify/orchestration.py`: `run_evaluation`, and the applicability gate at line 10
- `src/hayes_verify/collectors.py`: `collect_repository_evidence`, two fixed candidate paths
- `src/hayes_verify/evaluators.py`: `evaluate_request`, the "Bootstrap evaluator" comment at line 7
- `src/hayes_verify/contracts.py`, `src/hayes_verify/provenance.py`: in the closure
- `src/hayes_verify/evaluator_registry.py`, `src/hayes_verify/evaluator_families/`: untracked,
  unreached
- `src/hayes_verify/pilots/orchestration.py`: `run_pilot`, `CONTROL_MAP` (adjacent, unreached)
- `examples/evaluation_request.json`: the `evaluate` input shape, with zero `*_sha256` values.
  (`examples/pilot_request.json` is a **modified Wave 2D path**; read it, never edit it.)
- `registry/wave2d_evaluator_registry_v1_5.json`: tracked; its `supported: true` rows supply
  D17-05's fixture control.
- `contracts/` (tracked): the request/result/evidence schemas `run_evaluation` validates against.
- `tests/test_evaluation.py`: the existing fixture-run precedent for D17-05 test 2.
- `tests/aa4_suite_netblock.py`: the socket-blocking plugin for D17-16.

</canonical_refs>

<code_context>
## Existing Code Insights

### Measurements taken during this discussion (2026-09-11). Use these; don't re-derive them blindly.

| Fact | Value |
|---|---|
| `evaluate` path size | `cli.py` 46 lines, `orchestration.py` 16, `collectors.py` 40, `evaluators.py` 28 |
| Tracked `src/` modules importing `evaluator_registry` / `evaluator_families` | 0 (excluding `demo0_*`) |
| `cli.py` history on this branch | one commit, `ac63778db8` |
| `git diff --stat v2.1` over cli/orchestration/evaluators/collectors | empty |
| `v2.1` tag | `85ddb92825`, 2026-09-09 19:44 -0400 |
| `evaluator_families/` on disk | 9 family modules + `__init__.py`, all untracked |
| Family files matching no Wave 2D publication | 6 of 10 (D17-04 table) |
| `collect_repository_evidence` candidates | `README.md`, `.github/workflows` only |
| `examples/evaluation_request.json` `*_sha256` | all zeros |
| `pilots.CONTROL_MAP` | EMS-CTRL-009, 010, 018 |
| Four names in the non-normative roadmap | 11 occurrences |

### Reusable Assets

- **`demo0_git_reader.py`**: the only sanctioned `subprocess` route, with its verb allowlist. It
  serves the `git show v2.1:<path>` reads D17-01 needs.
- **`demo0_source_classifier.py`**: every cited path goes through it (tracked vs untracked →
  `PUBLISHED` vs `CANDIDATE`); don't re-classify.
- **The Phase 16 candidate shadow** in `demo0_control_support_matrix.py`: the one-code-path-one-flag
  pattern D17-10 mirrors.
- **`tests/test_evaluation.py::test_bootstrap_evaluation_never_promotes`**: the `tmp_path` fixture
  run D17-05 extends.
- **The existing import-closure gates** (`assert_pure` / `import_closure` in the AA4 purity tests)
  for D17-16's allowlist.

### Established Patterns

- **Observed RED first.** This applies to D17-05's closure-test non-vacuity control, D17-06's
  refusal of uncited answers, D17-10's candidate-isolation test, D17-12's mutation test, and D17-14's
  exclusion-list test.
- **Prove by mutation kill, never by a count of forms** (D15-08). This matters most where live data
  never exercises an arm: every D17-12 answer flip, and the D17-14 "name appears elsewhere" arm
  (live data will never exercise it).
- **Where two documents disagree, write the reconciliation down.** In this phase: D17-01 (EXEC-02's
  "pre-milestone" wording vs untracked files), D17-14 (spec § 11's Telerik permission vs TGT-01's
  prohibition).

### Integration Points and hazards

- **Discovery-token hazard (Phase 16's CR lesson; PROJECT.md Key Decisions).** Phase 15's component
  discovery (`demo0_component_discovery.py`) matches source-code signatures across `src/`. The
  signatures are:
  - component 3: the `applicability_state` token, as a standalone search excluding the known carriers
  - component 1: `main()` via `pyproject.toml`
  - component 2: a `run_evaluation` import in `cli.py`
  - component 4: `EvaluatorRegistry`
  - component 6: `collect_repository_evidence`

  **A new `demo0_*` module that reconciles this exact path will naturally name these tokens**, and
  could silently reclassify an AUTH-04 component. That is exactly what Phase 16's
  `applicability_state` field did. The planner must check every discovery signature against the new
  module's source; keeping cited identifiers in data rather than Python source is one option. The
  fix, if one is needed, goes on the Phase 17 side, never in Phase 15's closed module. Guard:
  `test_matrix_module_does_not_perturb_phase_fifteen_component_discovery` is the precedent. Run
  every `tests/test_demo0_*.py`.
- New `src/hayes_verify/demo0_*.py` modules are auto-enrolled in the enforced-claim gate (D15-12)
  and the line-length regression gate. Memory note: ruff-clean long string literals go red only in
  `tests/test_lint_line_length_regression.py`, so run it after lint.
- Outputs go in `generated/demo/`, beside `demo_0_authority_record.json` and
  `demo_0_control_support_matrix.json`.
- Phase 19 reads both artifacts for the `demo_0_summary.json` keys `generic_cli_demo_ready` and
  `external_target_class`, and for report §§ 9 and 12.

</code_context>

<specifics>
## Specific Ideas

- **A "not suitable" conclusion is the likely result, and it is a result.** The ledger's value is
  that every `NO` or `PARTIAL` names exactly what is missing and cites where. The candidate delta
  shows exactly what publishing the untracked set would and would not change. The developer again
  chose the strict reading at every fork (strict answers, derived conclusion, `BLOCKED` target
  class, empty candidate list).
- **Don't let the byte-identity check claim more than it proves.** For the untracked files it
  proves "unchanged since the Phase 17 snapshot", not "unchanged since before the milestone". The
  artifact and record must say which is which.
- **Don't let the D17-04 divergence finding be read as a Wave 2D defect report.** It is recorded
  because it bears on § 8 Q1 (the code on disk is not a published version). Wave 2D work itself stays
  out of scope.

</specifics>

<deferred>
## Deferred Ideas

None raised in discussion; the discussion stayed within phase scope. Standing exclusions that bear
directly on this phase, restated so the planner doesn't drift into them:

- **Closing the integration gap** (wiring the registry, retiring the bootstrap evaluator, widening
  collection, binding applicability): DEMO-2+ work behind the human review gate.
- **Publishing the untracked registry, families, or `v1_8`** to shrink the gap: a separate
  authorized act (REQUIREMENTS.md Out of Scope).
- **Evaluating any target against the eight criteria**: DEMO-1.
- **Effort sizing of gap items**: offered and declined (D17-11), because it edges toward estimating
  unauthorized work.

</deferred>

---

*Phase: 17-Execution Path & External Target Reconciliation*
*Context gathered: 2026-09-11*
