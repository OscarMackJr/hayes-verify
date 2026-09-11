# Phase 17: Execution Path & External Target Reconciliation - Research

**Researched:** 2026-09-11
**Domain:** Internal reconciliation tooling (no new runtime dependency; read-only git + AST + JSON schema)
**Confidence:** HIGH — every code claim below was read from the file this session; the two spec
quotations and the four-name roadmap count were grepped from the cited files this session.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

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
  families are compared against every Wave 2D commit that published them, by a named command.
  Measured this session (re-confirmed byte-for-byte, see Code Context below):

  | File | `4c1f29a26e` (v1.8) | `bb70cc1bdb` (v1.9) | `ced4a65f79` (v1.10) |
  |---|---|---|---|
  | `evaluator_registry.py`, `__init__.py`, `documentation_governance.py`, `release_integrity.py` | = | = | = |
  | `dependency_supply_chain.py` | = | = | ≠ |
  | the other six family modules | ≠ | ≠ | ≠ |

  Six of the ten family files match **no** published version, even on the Wave 2D branches. This is
  evidence for § 8 Q1: the control-specific code on disk is not a published artifact anywhere. It
  strengthens D16-01's "untracked on this branch"; it does not replace it.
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

- **D17-09: The execution-path reconciliation is a generated JSON with a schema.**
  `generated/demo/demo_0_execution_path_reconciliation.json` is built by a new
  `src/hayes_verify/demo0_*.py` module. It gets a schema under `schemas/` with a negative control per
  structural constraint, following `demo0_authority_record.schema.json`. Phase 19 reads it for
  `generic_cli_demo_ready` and report § 9. Same standalone-precursor pattern as D15-13. —
  **Reversibility:** costly — Phase 19's summary and report consume its shape.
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
- **D17-11: The gap is an ordered list of what is missing, never a design.** Each item names: the
  § 8 question(s) it would flip; its cited evidence; the Phase 16 § 7 condition it touches (#4 route,
  #5 evaluator, #2 applicability, and so on). Items describe what is absent, with no code, no
  implementation plan, and no effort sizing. "Minimum" means the smallest set of missing capabilities
  whose presence would move every non-demo-ready answer.
- **D17-12: `generic_cli_demo_ready` is derived, never written.** A pinned predicate computes it from
  the six answers. Demo-ready polarity per question: Q1 `YES`, Q2 `NO`, Q3 `YES`, Q4 `NO`, Q5 `NO`,
  Q6 `YES`; the conclusion is `true` only when all six hold. A mutation test proves that flipping any
  single answer to its demo-ready value changes the conclusion or the gap list, so no answer is
  inert. — **Reversibility:** costly — it defines the § 13 summary key Phase 19 emits.
- **D17-13: The eight criteria are quoted verbatim, each with a stable ID and the evidence DEMO-1
  would need.** Each § 11 criterion is quoted exactly and given an ID. Alongside it goes the *kind*
  of evidence a future DEMO-1 would need to show it met. Nothing is evaluated, and there are no
  pass/fail predicates: TGT-01 defines the filter and does not run it.
- **D17-14: The four names go on an exclusion list, and a test guards it.** A
  `not_authorized_by_roadmap_mention` list holds exactly Telerik, PBCONNECT, Hometown, and Bluto,
  each citing where it appears in roadmap material. The non-normative
  `EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md` carries 11 occurrences
  (re-measured this session — confirmed); it is cited only as *where the name appeared*, never as
  evidence. The candidate list is **empty**. A named test fails if any of the four, or any other
  target-repository identifier, appears anywhere else in the artifact. Bluto's entry also records
  that its AA4 one-run authorization `AA4-BLUTO-ONE-RUN-002` expired unused and does not transfer.
  **Recorded reconciliation:** spec § 11 *permits* recording the Telerik POC as a candidate if
  current evidence supports it. TGT-01 is stricter ("no target is named as a candidate"). The
  stricter requirement governs, which narrows a spec permission and violates no spec obligation.
  Write that reconciliation into the artifact or its record.
- **D17-15: `external_target_class = BLOCKED`, with an exact reason, is handed to Phase 19.**
  The criteria are defined, but no target is named, approved, or evaluated, so the class is
  `BLOCKED`, with a reason naming the missing approval and the absence of any candidate. Consistent
  with D16-09 and spec § 17 ("do not fabricate to avoid `BLOCKED`"). `CANDIDATE_DEFINED` was rejected
  because it reads as a named candidate existing.
- **D17-16: No-contact is proven by an import-closure allowlist and the netblock plugin.**
  1. An **import-closure allowlist** on every new `demo0_*` module: no `socket`, `urllib`, `http`,
     `requests`, `ssl`. `subprocess` is reachable only through the existing `demo0_git_reader.py`
     verb allowlist, which must admit no `fetch` / `clone` / `ls-remote` / `pull` / `push`; the
     planner verifies that allowlist rather than assuming it (**verified this session — see Code
     Context below: the allowlist is exactly `{status, describe, rev-parse, cat-file, ls-files,
     check-ignore}`**).
  2. The phase's tests run under **`-p tests.aa4_suite_netblock`**, so any socket attempt fails.
     That flag must be passed explicitly: PROJECT.md records the plugin is not installed under the
     baseline test command (**verified this session**, PROJECT.md § Blockers/Concerns).

  Both are named checks (CLAUDE.md § threat models).
- **D17-17: The target criteria get their own artifact,**
  `generated/demo/demo_0_external_target_criteria.json`, with a schema, kept separate from the
  execution-path JSON because TGT-01 and EXEC-01/02 are different questions. Phase 19 reads both.

### Claude's Discretion

- Module split: one `demo0_*` module producing both artifacts, or two.
- Exact field names and tokens in both artifacts, within D17-06's vocabulary and D17-12's predicate.
- Stable-ID format for the eight criteria (D17-13).
- Schema placement and file names under `schemas/`, following the `demo0_authority_record` precedent.
- The exact form of the named command for the untracked-manifest re-check (D17-03), and where each
  run's result is recorded.
- **Full-suite run budget.** Runtime measured at 8.5–30 min in this tree, and concurrent pytest is
  unsafe (fixed `--basetemp`). Any full run must be explicitly budgeted in the plan; prefer per-file
  runs, and **always run every `tests/test_demo0_*.py`** after adding a module.

### Deferred Ideas (OUT OF SCOPE)

None raised in discussion; the discussion stayed within phase scope. Standing exclusions restated so
the planner doesn't drift into them:

- Closing the integration gap (wiring the registry, retiring the bootstrap evaluator, widening
  collection, binding applicability): DEMO-2+ work behind the human review gate.
- Publishing the untracked registry, families, or `v1_8` to shrink the gap: a separate authorized
  act (REQUIREMENTS.md Out of Scope).
- Evaluating any target against the eight criteria: DEMO-1.
- Effort sizing of gap items: offered and declined (D17-11), because it edges toward estimating
  unauthorized work.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| EXEC-01 | The current generic Hayes execution path reconciled against § 8's six questions, each with cited evidence | § 8 verbatim quoted below; the closure's 6 tracked modules read in full this session (`cli.py`, `orchestration.py`, `collectors.py`, `evaluators.py`, `contracts.py`, `provenance.py`); registry `EMS-CTRL-009` fixture control confirmed (`supported: true`, `family: github_branch_policy`, an untracked family module) |
| EXEC-02 | Single explicit conclusion on demo suitability + minimum gap; byte-identity check for `cli.py`, evaluator registry, every family module | `v2.1` tag resolved (`c946f62c`→commit `85ddb9282`5), tracked-closure diff-stat confirmed empty against it this session; untracked registry/family files confirmed untracked via `git ls-files`/`git status --porcelain`; `import_closure` walker (not `assert_pure`) is the correct reusable primitive — see Pitfall 1 below |
| TGT-01 | Eight § 11 criteria written down as criteria; no-contact check; four names recorded as not authorized | § 11 verbatim quoted below; roadmap occurrence count re-measured at 11 this session; `demo0_git_reader.ALLOWED_GIT_VERBS` confirmed to admit no fetch/clone/ls-remote/pull/push; netblock plugin non-default-install confirmed via PROJECT.md |
</phase_requirements>

## Summary

Phase 17 is pure reconciliation tooling over a codebase already fully read this session. There is no
new external dependency to select — every needed capability (subprocess-free git reads, AST import
walking, JSON Schema validation, YAML parsing for EMS-side sources) already exists in this repository
as either a project module (`demo0_git_reader`, `demo0_source_classifier`) or an already-installed
library (`jsonschema`, `PyYAML`, stdlib `ast`). The deliverable is two new generated JSON artifacts
(`demo_0_execution_path_reconciliation.json`, `demo_0_external_target_criteria.json`), each with a
JSON Schema, produced by one or two new `src/hayes_verify/demo0_*.py` modules following the exact
architecture `demo0_control_support_matrix.py` (Phase 16) already established: module-level path
constants, a "published vs. candidate-shadow, one code path one flag" split (mirrored here by
D17-10's "published gap vs. candidate delta"), atomic write, and a companion schema with negative
controls.

Every piece of evidence CONTEXT.md's D17-01..D17-08 table asserts was independently re-derived this
session by reading the actual source files and running read-only git commands — none of it
contradicts the CONTEXT.md measurements. The one genuinely new finding this research surfaces for the
planner is a precedent trap: `tests/test_aa4_launcher_purity.py`'s `assert_pure` function reads a
**module-level global** `ALLOWED_IMPORTS = frozenset({"__future__", "typing"})` — it is not a
parameter. Calling `assert_pure` directly against any new `demo0_*` module (which will legitimately
import `json`, `pathlib`, `re`, `hashlib`, `dataclasses`) will fail immediately and for the wrong
reason. D17-16's import-closure allowlist must be built as a **new** assertion function that imports
only the recursive walker `import_closure` from `test_aa4_launcher_purity.py` (never re-implements
it, per the project's own "helpers are imported not copied" convention, T-7-46/CR-03), and checks its
own, wider disallow-list (no `socket`/`urllib`/`http`/`requests`/`ssl`; `subprocess` gated to
`demo0_git_reader` only) rather than the launcher's narrow allow-list.

The second load-bearing finding is the discovery-token hazard CONTEXT.md already warns about, now
pinned to its exact mechanism: `demo0_component_discovery.py`'s component-3 signature is a
`source_token` search for the literal string `"applicability_state"`, scoped recursively to
`src/hayes_verify/**/*.py`, excluding only `orchestration.py` and `pilots/orchestration.py` by name.
Phase 17's own subject matter (§ 8 Q6, "current EMS applicability") makes it very likely a new
`demo0_*` module's source will contain that literal token. If it does, the source-token search's
`paths` becomes non-empty from a *third* file, and because component 3 has `cardinality="one"`, that
flips its discovery status from `folded-into-sibling` (today's correct answer) to
`signature_ambiguous` — reproducing exactly the Phase 16 `16-01-FIX-SUMMARY.md` incident with a
different field name. The fix is confinement, not caution: keep the literal string `applicability_state`
out of the new module's Python source (put it in a JSON/data literal built at runtime, or reference it
only via `orchestration.py`'s own already-excluded source), and run
`tests/test_demo0_component_discovery.py` plus the precedent guard
`test_matrix_module_does_not_perturb_phase_fifteen_component_discovery` (in
`tests/test_demo0_control_support_matrix.py:1057`) — mirrored, not merely referenced — after adding
the module.

**Primary recommendation:** Build a new `src/hayes_verify/demo0_execution_path_reconciliation.py`
(and either fold the target-criteria writer into it or split into
`demo0_external_target_criteria.py` — Claude's Discretion), following
`demo0_control_support_matrix.py`'s exact module shape, importing `demo0_git_reader.read_blob_bytes_at`
for the `v2.1` byte comparison and a fresh AST closure-walker (built on top of the *imported*
`import_closure`, never `assert_pure`) for D17-02's mechanically-derived closure set. Gate every new
module against a new disallow-list import-closure test and against
`tests/test_demo0_component_discovery.py`'s and `test_matrix_module_does_not_perturb_phase_fifteen_
component_discovery`'s exact style of precedent guard, before writing any artifact content.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Byte-identity check (`cli.py`/registry/families vs. `v2.1`/on-disk manifest) | Reconciliation tooling (new `demo0_*` module, CLI-adjacent, not the CLI) | Git object layer (`demo0_git_reader`) | The check reads git objects and on-disk bytes; it must never modify `cli.py` or any evaluator module — those stay exactly as delivered by the (unrelated) execution path |
| § 8 six-question answer derivation | Reconciliation tooling (new module) | AST analysis layer (`import_closure`, mechanically-derived closure) | Answers must be computed from evidence (fixture test outcomes, AST closure membership), never asserted in prose |
| § 11 criteria + no-contact proof | Reconciliation tooling (new module) | Test/CI layer (`aa4_suite_netblock` plugin, new import-closure allowlist) | The criteria are data (quoted text + evidence-kind), never executable target logic; no-contact is proven by *not reaching* network modules, a static/test-time property, not a runtime one |
| The execution path itself (`cli.py` → `orchestration.py` → `collectors.py`/`evaluators.py` → `contracts.py`) | Application/CLI tier (existing, out of scope to modify) | — | This tier is the *subject* of the reconciliation, never the *actor* — Phase 17 reads it, never edits it |
| Generated artifacts (`generated/demo/demo_0_*.json`) + schemas | Data/output tier | — | Consumed by Phase 19; must validate against a `schemas/demo0_*.schema.json` with negative controls, following the Phase 15/16 precedent |

## Standard Stack

### Core

| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| stdlib `ast` | 3.x (bundled) | Mechanical AST walk deriving the `evaluate` import closure (D17-02) and the new import-closure allowlist (D17-16) | Already the project's own tool for this exact job — `tests/test_aa4_launcher_purity.py::import_closure` is the shipped, tested walker; reuse it, don't reinvent |
| `jsonschema` (`Draft202012Validator`) | already installed — used by `src/hayes_verify/contracts.py` and every `demo0_*.schema.json` test | Schema validation for the two new artifacts | Existing project convention (`contracts.py:6`, `demo0_control_support_matrix.py:40`) — [VERIFIED: src/hayes_verify/contracts.py:6, "from jsonschema import Draft202012Validator"] |
| `PyYAML` (`import yaml`) | already installed — used by `demo0_control_support_matrix.py:39` | Only needed if a new module reads `registry/control_catalog.yaml`-shaped EMS sources directly; likely unnecessary for Phase 17 since § 8/§ 11 do not require EMS-side reads | [VERIFIED: src/hayes_verify/demo0_control_support_matrix.py:39, "import yaml"] |
| `src/hayes_verify/demo0_git_reader.py` (in-repo) | current tree | The only sanctioned subprocess/git route: `read_blob_bytes_at`, `path_git_state`, `resolve_head_commit` | Verb allowlist confirmed this session (see Code Context); serves binary-safe `git show <rev>:<path>` reads via `cat-file blob --` |
| `src/hayes_verify/demo0_source_classifier.py` (in-repo) | current tree | `PUBLISHED`/`CANDIDATE`/`ACTIVATED`/`UNRESOLVED` classification for any cited path | Every cited source in the new artifacts should be classified through this module, never a second classifier (mirrors D16 precedent) |

### Supporting

| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| `hashlib` (stdlib) | bundled | SHA-256 manifest of on-disk bytes for untracked registry/family files (D17-01) | At Phase 17 start, to build the manifest baseline, and again at re-check time |
| `argparse` (stdlib) | bundled | CLI-style writer entrypoint for the new module(s), matching `demo0_control_support_matrix.py`'s own `argparse` usage | If the new module ships a standalone writer script, not only a library function |

### Alternatives Considered

| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| `tests/test_aa4_launcher_purity.py::assert_pure` reused verbatim | A **new** assertion function built on the *imported* `import_closure` walker with a wider, disallow-list-based check | `assert_pure` hard-codes `ALLOWED_IMPORTS = {"__future__", "typing"}` as a module global — unusable for any module importing `json`/`pathlib`/`re`. See Pitfall 1. |
| Writing a brand-new AST closure walker for D17-02 | Reusing `import_closure` from `test_aa4_launcher_purity.py` (imported, never copied) | The walker already exists, is tested, and the project's own convention (T-7-46, `test_the_helpers_are_imported_not_copied` / `test_the_purity_helpers_are_imported_not_copied`) forbids re-implementing it silently |

**No new pip/PyPI packages are required by this phase.** Every library the reconciliation needs is
already a project dependency, verified in-tree by direct `Read` this session — `contracts.py`
imports `jsonschema` and `demo0_control_support_matrix.py` imports `yaml`, both already installed
and used by shipped, passing tests.

**Installation:** none needed. If the planner discovers a genuine gap (unlikely), verify with
`./.venv/Scripts/python.exe -c "import <name>"` before adding anything to `pyproject.toml`.

## Package Legitimacy Audit

Not applicable — this phase installs no new external package. Every library used
(`jsonschema`, `PyYAML`, stdlib `ast`/`hashlib`/`argparse`) is already present in this repository's
installed environment and already imported by shipped, passing modules (`contracts.py`,
`demo0_control_support_matrix.py`). No `pip install` or `pyproject.toml` dependency change is
authorized or needed by this phase's scope.

## Architecture Patterns

### System Architecture Diagram

```
   spec § 8 six questions              spec § 11 eight criteria
          │                                    │
          ▼                                    ▼
 ┌────────────────────────┐          ┌──────────────────────────┐
 │ demo0_execution_path_   │          │ demo0_external_target_    │
 │ reconciliation.py (new) │          │ criteria.py (new, or same │
 │                         │          │ module — Discretion)      │
 │ 1. AST-derive `evaluate`│          │ 1. Quote the eight        │
 │    closure from cli.main│          │    criteria verbatim,     │
 │    (mechanical, pinned  │          │    assign stable IDs      │
 │    == declared list)    │          │ 2. Build                  │
 │ 2. Byte-compare tracked │          │    not_authorized_by_      │
 │    closure members vs.  │          │    roadmap_mention list    │
 │    `git show v2.1:<path>│          │    (Telerik/PBCONNECT/     │
 │    (demo0_git_reader)   │          │    Hometown/Bluto), each   │
 │ 3. SHA-256 manifest of  │          │    citing roadmap line     │
 │    untracked registry+  │          │ 3. Derive                 │
 │    families (on-disk)   │          │    external_target_class  │
 │ 4. Run/cite D17-05's two│          │    = BLOCKED (no target    │
 │    tests (closure +     │          │    named/evaluated)        │
 │    fixture bootstrap)   │          │ 4. Assert no-contact:      │
 │ 5. Answer Q1..Q6 (YES/  │          │    import-closure allow-   │
 │    NO/PARTIAL), each    │          │    list + `-p tests.aa4_   │
 │    citing test or       │          │    suite_netblock` run     │
 │    file:line            │          └──────────────┬────────────┘
 │ 6. Derive               │                          │
 │    generic_cli_demo_ready│                         │
 │    from a pinned         │                         │
 │    predicate over Q1..Q6 │                         │
 │ 7. Build gap list         │                         │
 │    (published-gap first,  │                         │
 │    candidate-delta         │                         │
 │    separately labelled)    │                         │
 └───────────┬────────────┘                          │
             ▼                                        ▼
  generated/demo/                          generated/demo/
  demo_0_execution_path_                   demo_0_external_target_
  reconciliation.json                      criteria.json
  (validated against a new schema)         (validated against a new schema)
             │                                        │
             └───────────────┬────────────────────────┘
                              ▼
                     Phase 19 (report §§ 9, 12;
                     demo_0_summary.json keys
                     generic_cli_demo_ready,
                     external_target_class)
```

The execution path itself (`cli.py` → `orchestration.py` → `collectors.py`/`evaluators.py` →
`contracts.py`) is the *subject* being read by step 1-2 above — it is never written to, and no arrow
in this diagram points back into it.

### Recommended Project Structure

```
src/hayes_verify/
├── demo0_execution_path_reconciliation.py   # new — EXEC-01/EXEC-02 writer
├── demo0_external_target_criteria.py        # new (or folded into the above — Discretion) — TGT-01 writer
├── demo0_git_reader.py                      # existing — v2.1 blob reads, ls-files, etc.
├── demo0_source_classifier.py               # existing — PUBLISHED/CANDIDATE/ACTIVATED/UNRESOLVED
schemas/
├── demo0_execution_path_reconciliation.schema.json   # new
├── demo0_external_target_criteria.schema.json        # new
tests/
├── test_demo0_execution_path_reconciliation.py       # new — includes D17-05's two tests + closure pin
├── test_demo0_execution_path_reconciliation_schema.py # new — negative control per constraint
├── test_demo0_external_target_criteria.py            # new — quote fidelity + no-target-named + no-contact
generated/demo/
├── demo_0_execution_path_reconciliation.json         # new artifact
├── demo_0_external_target_criteria.json              # new artifact
```

### Pattern 1: One code path, one flag (published vs. candidate, mirrored from D16-04)

**What:** A single set of evaluation functions runs twice — once admitting only `PUBLISHED`/
`ACTIVATED` sources (the "published gap"), once additionally admitting the untracked candidate set
(the "candidate delta") — never two independent implementations.
**When to use:** D17-10's published-gap-vs-candidate-delta split.
**Example (from the actual shipped Phase 16 module, read this session):**
```python
# Source: src/hayes_verify/demo0_control_support_matrix.py:73-77 (verified this session)
# The two matrix modes (D16-04). Both run through the same evaluation functions; only source
# admission (`_admits`) reads this flag.
PUBLISHED_AUTHORITY_MODE: Final[str] = "PUBLISHED_AUTHORITY"
CANDIDATE_SHADOW_MODE: Final[str] = "CANDIDATE_SHADOW"
MATRIX_MODES: Final[frozenset[str]] = frozenset({PUBLISHED_AUTHORITY_MODE, CANDIDATE_SHADOW_MODE})
```
A named test (`test_candidate_isolation_holds` in the Phase 16 precedent) must prove no
candidate-side value leaks into the published output, observed RED first against a leak mutant —
D17-10 requires the identical proof for the gap list and `generic_cli_demo_ready`.

### Pattern 2: Mechanically-derived closure, pinned `==` against a declared list

**What:** Never hand-maintain "the files this covers" as a bare list. Walk the AST from the real
entry point (`cli.main`) and assert the walked set equals the declared list by `==`.
**When to use:** D17-02.
**Example (the project's own reusable walker, imported not copied):**
```python
# Source: tests/test_aa4_launcher_purity.py:104-141 (verified this session, quoted in full below)
def import_closure(source: Path, module_name: str) -> tuple[set[str], list[tuple[str, str]]]:
    """Return (top-level packages imported, dynamic-call sites), following only into first-party
    source. Never follows into stdlib or third-party -- see module docstring's scoping note."""
    ...
```
Import this function (`from test_aa4_launcher_purity import import_closure`) rather than
re-implementing an AST walker — see Pitfall 1 for why `assert_pure` itself cannot be reused directly.

### Pattern 3: Four-state classification with an honest `UNRESOLVED`

**What:** Never collapse "verifiably unchanged" and "no baseline exists to compare against" into one
boolean. D17-01's `UNRESOLVED` for the untracked registry/families is exactly
`demo0_source_classifier.py`'s existing discipline (`PUBLISHED`/`CANDIDATE`/`ACTIVATED`/`UNRESOLVED`)
applied to a new question ("byte-identical to pre-milestone state?").
**Example:**
```python
# Source: src/hayes_verify/demo0_source_classifier.py:44-48 (verified this session)
PUBLISHED: Final[str] = "PUBLISHED"
CANDIDATE: Final[str] = "CANDIDATE"
ACTIVATED: Final[str] = "ACTIVATED"
UNRESOLVED: Final[str] = "UNRESOLVED"
```

### Anti-Patterns to Avoid

- **Reusing `assert_pure` unmodified against a `demo0_*` module:** it checks against a *module-level
  global* `ALLOWED_IMPORTS = {"__future__", "typing"}` in `test_aa4_launcher_purity.py`, not a
  parameter — any module importing `json`/`pathlib`/`re` fails immediately, for the wrong reason (see
  Pitfall 1).
- **Letting a new module's source contain the literal string `"applicability_state"`:** this is
  `demo0_component_discovery.py`'s component-3 source-token signature; a second hit flips that
  component from `folded-into-sibling` to `signature_ambiguous` (see Pitfall 2 — this already
  happened once, in Phase 16, with a different field name).
- **Writing the CLI, registry, or any evaluator-family file** to "fix" a `PARTIAL`/`NO` answer. § 8:
  "Do not rewrite the CLI during DEMO-0." EXEC-02's byte-identity check exists specifically to make
  this a structural impossibility, not merely an instruction.
- **Treating `git show <rev>:<path>` as the literal command:** `demo0_git_reader.py`'s allowlist has
  no `show` verb. The equivalent, already-shipped route is `read_blob_bytes_at(commit, path,
  repository_root=...)`, which composes `cat-file -e` + `cat-file blob --` (see Code Context).

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Reading a file's bytes at a historical commit | A new `subprocess.run(["git", "show", ...])` call | `demo0_git_reader.read_blob_bytes_at(commit, path, repository_root=...)` | Already hardened: verb allowlist, env rebuild, config overrides, timeout, confinement check, binary-safe (returns raw `bytes`, no decode) — reproducing any of this is exactly the "forked copy" anti-pattern CLAUDE.md's threat-model rule targets |
| Classifying whether a cited source is authority-grade | A new PUBLISHED/CANDIDATE heuristic | `demo0_source_classifier.classify_from_git_state` / `classify_source` | Already proven against draft-naming, gitignore, tracked-but-modified, and activation-record edge cases; a second classifier risks silent divergence from the one AUTH-02 rests on |
| AST-walking an import closure | A new recursive `ast.walk` over `ast.Import`/`ast.ImportFrom` | `import_closure` from `tests/test_aa4_launcher_purity.py`, imported | Already tested against 8 named violator fixtures + 1 clean control; a second implementation is unproven by construction |
| JSON Schema validation with negative controls | Hand-rolled type/field checks | `jsonschema.Draft202012Validator` (already a project dependency, per `contracts.py`) + `additionalProperties: false` + the `demo0_authority_record.schema.json` negative-control pattern | Structural constraints (e.g. "no other target name may appear") are enforceable in-schema or by a paired AST/string-scan test; do not reinvent |

**Key insight:** every capability this phase needs already has a working, tested implementation
somewhere in `src/hayes_verify/*.py` or `tests/test_aa4_launcher_purity.py`. The entire deliverable
is new *composition and new questions asked of existing readers*, not new low-level machinery. Any
plan that proposes a new subprocess call, a new git-verb allowlist, or a new AST walker duplicates
something the codebase's own threat model (CLAUDE.md) already treats as a documented anti-pattern
(a "forked copy of the purity helpers", T-7-46).

## Runtime State Inventory

Not applicable — this is not a rename/refactor/migration phase. No stored data, live service config,
OS-registered state, secrets, or build artifacts are touched. The phase writes two new JSON files
under `generated/demo/` and reads existing tracked/untracked source; nothing renames or relocates
existing identifiers.

## Common Pitfalls

### Pitfall 1: `assert_pure`'s allowlist is a hard-coded module global, not a parameter

**What goes wrong:** A plan task calls `assert_pure(new_demo0_module_path, "hayes_verify.demo0_xxx")`
expecting it to check against some allowlist the caller controls, and the assertion fails with
`disallowed imports: ['json', 'pathlib', ...]` (or similar) even though the module is genuinely
free of network/subprocess capability.
**Why it happens:** `tests/test_aa4_launcher_purity.py:50` declares
`ALLOWED_IMPORTS = frozenset({"__future__", "typing"})` at module scope, and `assert_pure` (line 144)
reads that name directly — it is not one of `assert_pure`'s parameters. Every existing caller of
`assert_pure` in this repo (`test_portfolio_purity.py`, `test_stream_adapters_purity.py`,
`test_aa4_run_orchestration_purity.py`, `test_aa4_real_evidence_purity.py`,
`test_aa4_live_runtime_purity.py`) is a module whose *entire* transitive closure really is exactly
`{__future__, typing}` — none of them import `json`, `re`, `pathlib`, or `hashlib` at module scope.
**How to avoid:** Do not call `assert_pure` against a new `demo0_*` module. Instead, import only
`import_closure` (the walker) from `test_aa4_launcher_purity.py`, and write a new assertion in the
new test file that checks: `tops.isdisjoint({"socket", "urllib", "http", "requests", "ssl"})` and (if
`subprocess` appears in `tops`) that the *only* first-party module in the closure importing it is
`hayes_verify.demo0_git_reader`. This is D17-16 point 1's actual shape, not a subset-of-two-modules
shape.
**Warning signs:** A red `assert_pure` failure whose message lists `json`/`pathlib`/`re` as
"disallowed" — that is `assert_pure` doing exactly what its own narrow allowlist says, not a defect
in the new module.

### Pitfall 2: The discovery-token hazard, pinned to its exact trigger

**What goes wrong:** A new `demo0_*` module's source contains the literal string
`"applicability_state"` (very likely, since § 8 Q6 is precisely about this field —
`orchestration.py:10` reads `request["applicability_state"]`). `demo0_component_discovery.py`'s
component 3 (`onboarding/current-policy applicability`, spec item 3) is a `source_token` search for
exactly this token, scoped to `src/hayes_verify/**/*.py`, excluding only
`src/hayes_verify/orchestration.py` and `src/hayes_verify/pilots/orchestration.py` by name
(`demo0_component_discovery.py:224-230`, verified this session). Component 3 has `cardinality="one"`
and `folded_into=2`; today, with zero matches from the primary search, `discover_component` follows
the fold-into-sibling branch and correctly reports `folded-into-sibling`. If a *third* file (the new
module) also carries the token, the primary search's `paths` becomes non-empty, and because
`cardinality == "one"` with `len(paths) >= 2` is not even required here — a **single** new match with
`cardinality="one"` skips the fold branch entirely (the `if not paths:` guard at line 863 is false)
and falls to `sorted(paths) == sorted(declaration.declared_paths)` — since `declared_paths=()` for
component 3, this is never equal, so status becomes `MOVED`, not `FOUND` or `folded-into-sibling` —
silently reclassifying an AUTH-04 component that Phase 15 already closed. This is exactly the
Phase 16 incident named in `16-01-FIX-SUMMARY.md` and guarded today by
`test_matrix_module_does_not_perturb_phase_fifteen_component_discovery`
(`tests/test_demo0_control_support_matrix.py:1057-1082`, read in full this session).
**Why it happens:** `demo0_component_discovery.py`'s resolvers walk `src/hayes_verify/` recursively
with no awareness of which module is "new"; any file under that tree matching a declared signature
counts, by design (this is what makes discovery honest).
**How to avoid:** Keep the literal string `applicability_state` out of every new module's Python
source. If the new module's docstring or code needs to discuss the field, either (a) build the
string at runtime from parts (e.g. `"applicability" + "_state"`, matching this repo's own precedent
for avoiding self-matching signatures — see `demo0_component_discovery.py:539-543`'s
`_python_files` self-exclusion comment for the identical concern applied to a different token), or
(b) reference the field only by citing `orchestration.py:10`'s line, never by re-typing the field
name as a bare identifier in the new module's own source. Either way, write a **new** test in the
new module's own test file, following `test_matrix_module_does_not_perturb_phase_fifteen_component_
discovery`'s exact shape (a live `discover_all_components` call compared against the Phase 15
authority record's `component_inventory`), so a future regression is caught immediately, not six
phases later. Run `tests/test_demo0_component_discovery.py` and every other `tests/test_demo0_*.py`
after adding the module, per D17's own Claude's-Discretion budget note.
**Warning signs:** `discover_all_components(...)`'s component-3 entry (`spec_item == 3`) reporting a
status other than `folded-into-sibling`, or `discovered_paths` containing anything other than
`orchestration.py`'s own resolved path.

### Pitfall 3: `git show <rev>:<path>` is not on the allowlist — use `read_blob_bytes_at`

**What goes wrong:** A plan task or test assumes it can shell out to `git show v2.1:<path>` directly.
**Why it happens:** `git show` is the everyday mental model for "read this file at that revision",
but `demo0_git_reader.ALLOWED_GIT_VERBS` (verified this session, `demo0_git_reader.py:111-113`) is
exactly `frozenset({"status", "describe", "rev-parse", "cat-file", "ls-files", "check-ignore"})` — no
`show`. Any call attempting the `show` verb raises `UnsupportedGitVerbError` before the argv is even
built (`_run_git`, line 304-307).
**How to avoid:** Use the already-shipped `read_blob_bytes_at(commit, path, *, repository_root)`
(`demo0_git_reader.py:535-563`), which composes the allowlisted `cat-file -e --` (existence check)
and `cat-file blob --` (the actual byte read) calls, returning raw `bytes` (or `None` on absence/
failure) — confirmed binary-safe: `blob_out` is `cp.stdout` from `subprocess.run(capture_output=True)`
with no `text=True` and no decode step.
**Warning signs:** `UnsupportedGitVerbError: git verb 'show' is not on the read-only allowlist`.

### Pitfall 4: `v2.1` is an *annotated* tag object, not a commit — `git rev-parse v2.1` alone is misleading

**What goes wrong:** Running `git rev-parse v2.1` returns the tag *object* SHA
(`c946f62ccc56ac61f6a1bdf45826fd838ee3dd51`, confirmed this session), not the commit SHA
(`85ddb92825ec5f6484c425fdd9d34ec68057b6d9`) CONTEXT.md's D17-01 cites. A byte-comparison command
that passes the tag-object SHA to `cat-file blob` for a path lookup will fail or behave unexpectedly.
**Why it happens:** `v2.1` is an annotated tag (`git cat-file -t v2.1` → `tag`), which is a distinct
git object pointing at a commit — `git rev-parse v2.1^{commit}` (or simply using the ref `v2.1`
directly with `<rev>:<path>` syntax, which git dereferences automatically) is what resolves to the
commit.
**How to avoid:** When the new module resolves "the `v2.1` commit" for its own record (so a reader
can verify independently), store both the tag name and the dereferenced commit SHA
(`85ddb92825ec5f6484c425fdd9d34ec68057b6d9`), and use `demo0_git_reader`'s existing `commit`-shaped
parameter (a 4-40 hex-char object name, validated by `_require_object_name`) with the *commit* SHA,
not the tag name, to stay inside `OBJECT_NAME_PATTERN`. `git <verb> v2.1:<path>` (ref syntax) would
also resolve correctly if ever needed outside this reader, since git dereferences tags automatically
for `<rev>:<path>` — but the reader's own `read_blob_bytes_at` takes a `commit` string already
validated against the hex-object-name pattern, so pass the dereferenced SHA there.
**Warning signs:** A `MalformedObjectNameError` or an unexpected git error citing a tag SHA where a
commit was expected.

## Code Examples

### Reading a byte-identical historical file (D17-01/D17-02's byte check)

```python
# Source: src/hayes_verify/demo0_git_reader.py:535-563 (verified this session; existing, reusable)
def read_blob_bytes_at(commit: str, path: str, *, repository_root: Path) -> bytes | None:
    """Read the raw bytes of the blob committed at `<commit>:<path>`, or `None` when absent or
    unreadable. ... Reuses the already-allowlisted `cat-file blob --` shape; no new `show` verb is
    added."""
```
Call as `read_blob_bytes_at("85ddb92825ec5f6484c425fdd9d34ec68057b6d9", "src/hayes_verify/cli.py",
repository_root=REPO_ROOT)` and compare against `Path("src/hayes_verify/cli.py").read_bytes()`.

### The `evaluate` execution path, read verbatim this session

```python
# Source: src/hayes_verify/orchestration.py (verified this session, full file, 16 lines)
from hayes_verify.collectors import collect_repository_evidence
from hayes_verify.evaluators import evaluate_request


def run_evaluation(bundle, request: dict) -> dict:
    bundle.validate_request(request)

    if request["applicability_state"] != "APPLICABLE":
        raise ValueError("Hayes Verify only accepts EMS-authorized APPLICABLE requests.")

    evidence = collect_repository_evidence(request)
    result = evaluate_request(request, evidence)
    bundle.validate_result(result)
    return result
```
```python
# Source: src/hayes_verify/evaluators.py (verified this session, full file, 28 lines)
def evaluate_request(request: dict, evidence: list[dict]) -> dict:
    # Bootstrap evaluator: fail closed until control-specific evaluators are implemented.
    result_state = "WARNING" if evidence else "FAIL"
    evidence_state = "INSUFFICIENT"
    return {
        ...
        "evaluation_state": "BLOCKED",
        "rationale": (
            "Bootstrap evaluator does not yet implement control-specific PASS logic; "
            "result is fail-closed."
        ),
        ...
    }
```
```python
# Source: src/hayes_verify/collectors.py (verified this session, full file, 41 lines)
def collect_repository_evidence(request: dict) -> list[dict]:
    repo = Path(request["repository_name"])
    if not repo.exists():
        return []
    evidence = []
    for candidate in [repo / "README.md", repo / ".github" / "workflows"]:
        ...
```
These three excerpts, taken together, are the primary evidence for Q1 (`NO` — no import of
`evaluator_registry`/`evaluator_families` anywhere in this closure), Q2 (`YES` — the bootstrap
evaluator's own comment and rationale string), and Q5 (`YES` — exactly two fixed candidate paths,
`README.md` and `.github/workflows`, nothing else).

### `pilots/orchestration.py` — the adjacent, CLI-unreached path (evidence for D17-07)

```python
# Source: src/hayes_verify/pilots/orchestration.py:16-20 (verified this session)
CONTROL_MAP = {
    "EMS-CTRL-009": (collect_branch_protection, evaluate_branch_protection),
    "EMS-CTRL-010": (collect_pr_review, evaluate_pr_review),
    "EMS-CTRL-018": (collect_secret_scanning, evaluate_secret_scanning),
}
```
`cli.py`'s only two subcommands (`validate-request`, `evaluate`) import only `contracts.py` and
`orchestration.py` (verified this session, `cli.py:7-8` — the entire import list). Nothing in
`cli.py`'s source imports `hayes_verify.pilots` or `hayes_verify.evaluator_registry`.

### The import-closure walker to reuse (never re-implement)

```python
# Source: tests/test_aa4_launcher_purity.py:104-141 (verified this session, quoted above in Pattern 2)
```
Import via `from test_aa4_launcher_purity import import_closure` (matching
`test_portfolio_purity.py:22`'s exact precedent), and write a *new* disallow-list assertion around it
— do not import or call `assert_pure` itself against a `demo0_*` module (Pitfall 1).

### The registry fixture control for D17-05 test 2

```json
// Source: registry/wave2d_evaluator_registry_v1_5.json:104-111 (verified this session, tracked file)
"EMS-CTRL-009": {
  "control_id": "EMS-CTRL-009",
  "control_name": "Branch Protection Required",
  "family": "github_branch_policy",
  "implementation_state": "IMPLEMENTED",
  "supported": true,
  "decision_source": "existing_evaluator_registry"
}
```
Drive `run_evaluation` (via `orchestration.py`) with a request whose `control_id` is
`EMS-CTRL-009` (already the value in `examples/evaluation_request.json`, verified this session) and a
`tmp_path` repository, and assert the result is still `evaluation_state: BLOCKED` /
`result_state in {WARNING, FAIL}` / the bootstrap rationale string — proving the registry's
`supported: true` for this control has no effect on the CLI path, since `evaluator_families/
github_branch_policy.py` is untracked and never imported by the closure.

### The § 8 and § 11 verbatim text (for D17-06/D17-13)

```text
# Source: "DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md":181-197
## 8. Generic CLI Reconciliation

Determine whether the current generic Hayes execution path uses:

- control-specific evaluator-registry bindings;
- bootstrap evaluator behavior;
- real evidence acquisition;
- fixture/synthetic evidence;
- incomplete repository collection;
- current EMS applicability.

Explicitly report whether the generic CLI is currently suitable for the external-codebase demo.

If not, identify the minimum integration gap.

Do not rewrite the CLI during DEMO-0.
```

```text
# Source: "DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md":259-277
## 11. External Target Criteria

DEMO-0 SHALL define selection criteria but SHALL NOT execute the external assessment.

The future target must:

- be outside the EMS/Hayes development baseline;
- be outside synthetic certification fixtures;
- have an immutable retrievable revision;
- be explicitly approved for review;
- support read-only acquisition;
- contain no known restriction that makes the proposed evidence collection inappropriate;
- represent a useful real application;
- have technology overlap with the selected demo-supported controls.

The previously reviewed Telerik POC may be recorded as a candidate only if current repository
evidence supports its availability and it satisfies these conditions.

Do not authorize it merely because it appears in roadmap documentation.
```

These eight bullets (§ 11) are exactly D17-13's "eight criteria" — the planner should assign one
stable ID per bullet, in this order, e.g. `TGT-CRIT-01` .. `TGT-CRIT-08`, with `TGT-CRIT-08` being
"technology overlap with the selected demo-supported controls" — none of these bullets is itself
executable; each needs only its quoted text plus an "evidence a future DEMO-1 would need" string.

```text
# Source: "DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md":392-410 (§ 14, relevant lines)
Required validation includes:
...
- ordering is deterministic;
- repeated execution against unchanged inputs produces equivalent semantic output.

Do not change existing evaluator semantics merely to make DEMO-0 tests pass.
```

```text
# Source: "DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md":414-436 (§ 15, full list)
DEMO-0 SHALL NOT:
- execute a live external assessment;
- mint GitHub App tokens unless merely required by already-existing non-network unit tests;
- call live assessment endpoints;
- modify EMS control definitions;
- change applicability;
- add EMS control IDs;
- publish authority;
- approve candidate authority;
- activate collectors;
- promote evidence;
- produce compliance certification;
- modify an external target repository;
- create production infrastructure;
- implement the user console;
- implement new C++, Ruby/Rails, AAEI, SFT-PI, or SDI-CS semantics;
- push;
- merge;
- modify Git configuration;
- discard unrelated working-tree changes.
```

```text
# Source: "DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md":481 (§ 17)
Do not fabricate missing information to avoid `BLOCKED`.
```

## State of the Art

Not applicable in the usual "framework version" sense — this phase is internal reconciliation
tooling over a fixed, already-read codebase. The one relevant "state of the art" fact is internal:
Phase 16 already established (and this phase should mirror) the "published vs. candidate-shadow, one
code path one flag" pattern and the "schema + negative control per constraint" pattern — both are
now the house style for `demo0_*` modules, superseding any ad hoc approach a new plan might invent.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | Stable-ID format `TGT-CRIT-01`..`TGT-CRIT-08` for the eight § 11 criteria, in spec bullet order | Code Examples, § 11 quote | Low — Claude's Discretion item explicitly leaves this open; any consistent, stable scheme satisfies D17-13 |
| A2 | The new module(s) will not need to read `../ems` sibling-repository sources at all (no `import yaml` needed) | Standard Stack | Low-Medium — if a later plan step decides § 8/§ 11 evidence needs an EMS-side read, `yaml` is already available and the pattern already exists in `demo0_control_support_matrix.py`; flagged so the planner doesn't assume it is required when it may not be |
| A3 | Building the D17-16 import-closure allowlist as a brand-new assertion function (not a parameterized `assert_pure`) is the only viable path, since `assert_pure` cannot be made parametric without editing `tests/test_aa4_launcher_purity.py` itself | Pitfall 1 | Medium if wrong — editing that shipped, already-tested file to add a parameter is a plausible alternative the planner might prefer; either is workable, but editing a Phase-1/Phase-2 shipped test file should be a deliberate, disclosed choice, not an accident |

**If this table is empty:** N/A — three items listed above; none is a compliance/retention/security
policy claim, all are implementation-shape choices already flagged as Claude's Discretion or as a
disclosed judgment call for the plan to make explicitly.

## Open Questions (RESOLVED)

Both questions were closed at plan time (plan-checker advisory, 2026-09-11):
- Q1 RESOLVED: `17-03-PLAN.md` computes the divergence itself (`measure_wave2d_publication_divergence`,
  tri-state identical / different / absent) rather than copying CONTEXT.md's D17-04 table.
- Q2 RESOLVED: `17-01-PLAN.md` enumerates `evaluator_families/*.py` live at each manifest check, so an
  added or removed file is detected.

1. **Where exactly does the D17-04 divergence table's "the other six family modules" get named?**
   - What we know: on-disk has 9 family modules (`dependency_supply_chain.py`,
     `documentation_governance.py`, `github_branch_policy.py`, `github_security_configuration.py`,
     `github_security_monitoring.py`, `github_workflow_ci.py`, `release_integrity.py`,
     `repository_filesystem.py`, `test_quality.py`) + `__init__.py`; the D17-04 table names 4 files
     that match all three commits (`evaluator_registry.py`, `__init__.py`,
     `documentation_governance.py`, `release_integrity.py`), 1 that matches two of three
     (`dependency_supply_chain.py`, re-confirmed byte-for-byte this session), leaving 6:
     `github_branch_policy.py`, `github_security_configuration.py`,
     `github_security_monitoring.py`, `github_workflow_ci.py`, `repository_filesystem.py`,
     `test_quality.py`.
   - What's unclear: whether any of these 6 match an *earlier* Wave 2D publication commit not in the
     three named (v1.5/v1.6/v1.7, or a version between v1.10 and the working tree) — CONTEXT.md's
     table only checks against v1.8/v1.9/v1.10.
   - Recommendation: the planner's new module should compute this comparison itself (per-file,
     against whichever commits it decides to name), rather than hand-copying CONTEXT.md's table
     verbatim into the artifact — the artifact's own computation is the enforcing check D17-04
     implicitly requires ("recorded as a finding" via a named command, not a copied table).

2. **Does the new module need to enumerate `evaluator_families/*.py` from the filesystem, or is a
   fixed list acceptable?**
   - What we know: `demo0_component_discovery.py`'s own `_resolve_directory_shape` resolver already
     demonstrates the house pattern for this (list `*.py` under a directory, exclude `__init__.py`).
   - What's unclear: whether D17-01's SHA-256 manifest should be built from a live directory listing
     (so a file added mid-phase is caught) or a list frozen at Phase-17-start.
   - Recommendation: build the manifest from a live listing at manifest-build time (matching
     `demo0_component_discovery.py`'s `_resolve_directory_shape` precedent), and record the exact
     file count alongside the manifest so Phase 19's re-check can also detect an added or removed
     file, not only a changed one.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | All commands (CLAUDE.md interpreter binding) | ✓ | project venv (confirmed usable this session via `-c` reads) | — |
| `git` (read-only verbs only) | `demo0_git_reader.py`, byte-identity checks | ✓ | confirmed working this session (`git rev-parse`, `git show`, `git cat-file`, `git log` all functioned) | — |
| `jsonschema` (Draft202012Validator) | Schema validation for both new artifacts | ✓ | already imported successfully by `contracts.py` and multiple `demo0_*` tests | — |
| `PyYAML` | Only if EMS-side YAML is read (unlikely this phase — see Assumption A2) | ✓ | already imported by `demo0_control_support_matrix.py` | Not needed if no EMS-side read is added |
| `tests/aa4_suite_netblock.py` (pytest plugin) | D17-16 no-contact proof, run via `-p tests.aa4_suite_netblock` | ✓ (exists in tree) but **not installed by default** — must be passed explicitly every invocation | n/a | None needed — just always pass `-p tests.aa4_suite_netblock` for this phase's tests |

**Missing dependencies with no fallback:** none.

**Missing dependencies with fallback:** none — the netblock plugin exists and works, it simply is
not auto-loaded; the fallback is "always pass the flag," which is already D17-16's own instruction.

## Validation Architecture

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest (already configured; `pyproject.toml`'s pytest config is deliberately unmodified per D5-10/TEST-04) |
| Config file | `pyproject.toml` (no `demo0`-specific config needed) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation.py tests/test_demo0_external_target_criteria.py --basetemp=.pytest-temp-17` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock --basetemp=.pytest-temp-17-full` (budget explicitly — 8.5–30 min measured range in this tree; run only once per plan, per Claude's Discretion budget note) |

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| EXEC-01 | § 8 six questions answered, each with a citation; refuses an uncited answer | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation.py -k "answers or citation" --basetemp=.pytest-temp-17` | ❌ Wave 0 |
| EXEC-01 (D17-05 test 1) | `evaluate` closure never reaches `evaluator_registry`/`evaluator_families`/`pilots`, non-vacuity control included | unit (AST) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_execution_path_reconciliation.py -k "closure" --basetemp=.pytest-temp-17` | ❌ Wave 0 |
| EXEC-01 (D17-05 test 2) | Bootstrap evaluator fires even for a registry-`supported:true` control | integration (fixture, `tmp_path`) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation.py -k "bootstrap" --basetemp=.pytest-temp-17` | ❌ Wave 0 |
| EXEC-02 | Byte-identity: tracked closure vs. `v2.1` blobs | unit (permanent) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_execution_path_reconciliation.py -k "byte_identical_to_v2_1" --basetemp=.pytest-temp-17` | ❌ Wave 0 |
| EXEC-02 | Untracked-manifest re-check (D17-03, run at phase close, not a permanent suite test) | manual/named-command | `./.venv/Scripts/python.exe -m src.hayes_verify.demo0_execution_path_reconciliation --manifest-check` (exact form is Claude's Discretion) | ❌ Wave 0 |
| EXEC-02 | `generic_cli_demo_ready` derived, never written; mutation test flips each answer | unit (mutation) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_execution_path_reconciliation.py -k "mutation or flip" --basetemp=.pytest-temp-17` | ❌ Wave 0 |
| TGT-01 | Eight criteria quoted verbatim with stable IDs | unit (schema/content) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_external_target_criteria.py -k "verbatim" --basetemp=.pytest-temp-17` | ❌ Wave 0 |
| TGT-01 | Four names recorded not-authorized; candidate list empty; fails if any name appears elsewhere | unit (negative control) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_external_target_criteria.py -k "not_authorized or exclusion" --basetemp=.pytest-temp-17` | ❌ Wave 0 |
| TGT-01 | No-contact: import-closure allowlist (no socket/urllib/http/requests/ssl; subprocess only via `demo0_git_reader`) | unit (AST) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_execution_path_reconciliation.py tests/test_demo0_external_target_criteria.py -k "no_network_import" --basetemp=.pytest-temp-17` | ❌ Wave 0 |
| TGT-01 | No-contact: tests actually run under the netblock plugin | unit (meta) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation.py tests/test_demo0_external_target_criteria.py --basetemp=.pytest-temp-17` — confirm zero socket-related failures/errors, i.e., a clean run *under* the plugin | ❌ Wave 0 |
| Discovery-token guard | New module does not perturb Phase 15 component discovery | unit (precedent guard, mirrored) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_component_discovery.py --basetemp=.pytest-temp-17` plus a new, phase-local mirror of `test_matrix_module_does_not_perturb_phase_fifteen_component_discovery` | ✅ existing file; ❌ new mirror test — Wave 0 |
| Schema validation | Both artifacts validate; negative control per structural constraint | unit (schema) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_execution_path_reconciliation_schema.py tests/test_demo0_external_target_criteria_schema.py --basetemp=.pytest-temp-17` | ❌ Wave 0 |

### Sampling Rate

- **Per task commit:** the quick-run command above, scoped to the file(s) the task touched.
- **Per wave merge:** the same quick-run command plus `tests/test_demo0_*.py` in full (discovery-token
  guard sweep).
- **Phase gate:** one explicitly-budgeted full-suite run before `/gsd-verify-work`, per the
  Claude's-Discretion full-suite budget note — do not run the full suite more than once without an
  explicit plan-level budget line, and never run two pytest invocations concurrently in this tree
  (fixed `--basetemp` collision, per project memory).

### Wave 0 Gaps

- [ ] `tests/test_demo0_execution_path_reconciliation.py` — covers EXEC-01, EXEC-02
- [ ] `tests/test_demo0_execution_path_reconciliation_schema.py` — covers EXEC-01/EXEC-02 artifact shape
- [ ] `tests/test_demo0_external_target_criteria.py` — covers TGT-01
- [ ] `tests/test_demo0_external_target_criteria_schema.py` — covers TGT-01 artifact shape
- [ ] `schemas/demo0_execution_path_reconciliation.schema.json` — new schema
- [ ] `schemas/demo0_external_target_criteria.schema.json` — new schema
- [ ] `src/hayes_verify/demo0_execution_path_reconciliation.py` — new module
- [ ] `src/hayes_verify/demo0_external_target_criteria.py` — new module (or folded — Discretion)
- [ ] Framework install: none — pytest, jsonschema, PyYAML all already present

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | This phase performs no authentication |
| V3 Session Management | no | N/A |
| V4 Access Control | yes (narrow) | The read-only git verb allowlist (`demo0_git_reader.ALLOWED_GIT_VERBS`) is the access-control boundary — confirmed this session to admit exactly `{status, describe, rev-parse, cat-file, ls-files, check-ignore}`, no write verb, no network verb |
| V5 Input Validation | yes | `jsonschema.Draft202012Validator` against the two new schemas, `additionalProperties: false`, following the `demo0_authority_record.schema.json` precedent |
| V6 Cryptography | yes (narrow) | SHA-256 (`hashlib.sha256`, stdlib) for the untracked-file manifest — never hand-rolled hashing |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| A new `demo0_*` module reaching the network (directly or via an unvetted third-party import) | Elevation of Privilege / Information Disclosure | Import-closure allowlist test (no `socket`/`urllib`/`http`/`requests`/`ssl` in `tops`) + running the phase's tests under `-p tests.aa4_suite_netblock` — both named checks, per CLAUDE.md's threat-model rule |
| A new `demo0_*` module widening the read-only git verb allowlist (e.g. adding `fetch`/`clone`/`pull`) to serve a convenience need | Tampering / Elevation of Privilege | `test_the_allowlist_is_exactly_the_six_declared_verbs` (existing, in `tests/test_demo0_git_reader.py`) already pins `ALLOWED_GIT_VERBS` by `==`; any widening attempt in this phase must fail that existing test, not merely be discouraged in prose |
| An answer to one of the six § 8 questions asserted without a citation | Repudiation | D17-06's refusal check: a named test that rejects any answer object lacking a citation field, with an observed-firing negative control |
| A candidate-side (untracked) value silently feeding `generic_cli_demo_ready` or the published gap | Tampering (of the published conclusion) | D17-10's named isolation test, mirrored from `test_candidate_isolation_holds` (Phase 16), observed RED first against a leak mutant |
| `external_target_class` fabricated as something other than `BLOCKED` to look more complete | Repudiation / Elevation of Privilege | § 17's explicit "do not fabricate missing information to avoid `BLOCKED`"; D17-15 requires an exact reason naming the missing approval — enforce via a schema `const`/enum constraint plus a test asserting the reason string is non-empty and specific |

## Sources

### Primary (HIGH confidence — read directly this session)

- `src/hayes_verify/cli.py`, `orchestration.py`, `collectors.py`, `evaluators.py`, `contracts.py`,
  `provenance.py` — full file reads, this session
- `src/hayes_verify/demo0_git_reader.py`, `demo0_source_classifier.py`,
  `demo0_component_discovery.py`, `demo0_control_support_matrix.py` (partial) — full/partial reads,
  this session
- `src/hayes_verify/pilots/orchestration.py` — full file read, this session
- `tests/test_aa4_launcher_purity.py` (lines 1-180), `tests/test_portfolio_purity.py` (full),
  `tests/test_evaluation.py` (full), `tests/aa4_suite_netblock.py` (docstring) — read this session
- `tests/test_demo0_control_support_matrix.py:1057-1082` (the discovery-token precedent guard) — read
  this session
- `"DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md"` §§ 8, 9, 10, 11,
  13, 14, 15, 16, 17 — read verbatim this session, quoted with line numbers above
- `registry/wave2d_evaluator_registry_v1_5.json` (lines 95-130), `examples/evaluation_request.json`
  (full) — read this session
- Git, read-only, this session: `git rev-parse v2.1` / `v2.1^{commit}` / `git cat-file -t v2.1` /
  `git diff --stat v2.1 -- <6 tracked files>` (empty) / `git ls-files` + `git status --porcelain` for
  `evaluator_registry.py` and `evaluator_families/` (both untracked) / `git show <commit>:<path>` vs.
  on-disk bytes for `evaluator_registry.py` (identical across all three) and
  `dependency_supply_chain.py` (identical to v1.8/v1.9, differs at v1.10) / `git log` for the three
  Wave 2D commit identities / `grep -c` for the four-name roadmap occurrence count (11, confirmed)

### Secondary (MEDIUM confidence)

- `.planning/PROJECT.md` — netblock-plugin-not-installed-by-default note, v1_8-is-candidate note
  (read this session, both cited with surrounding context)
- `.planning/phases/16-control-support-matrix/16-01-FIX-SUMMARY.md` — cited by the precedent guard's
  own docstring as the origin of the discovery-token incident (not independently re-read this
  session; its existence and content are attested by the guard test's own docstring, which was read)

### Tertiary (LOW confidence)

- None used as evidence for any claim above; where a claim could not be verified this session it is
  marked `[ASSUMED]` in the Assumptions Log instead.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH — no new dependency; every reused library/module confirmed already imported
  and working by reading the actual source this session
- Architecture: HIGH — the two precedent patterns (published/candidate-shadow, schema+negative
  control) are read directly from `demo0_control_support_matrix.py` and the `demo0_authority_record`
  schema/test pair, both shipped and passing
- Pitfalls: HIGH — all four pitfalls are backed by a direct source read this session (the
  `assert_pure` global, the component-3 signature, the git verb allowlist, the annotated-tag
  distinction), not inference from documentation

**Research date:** 2026-09-11
**Valid until:** Effectively indefinite for the internal-module facts (nothing here depends on an
external package version); re-verify the tracked-vs-`v2.1` diff-stat and the untracked-file bytes
immediately before Phase 17 execution if any time has passed, since the developer's concurrent Wave
2D work in this same worktree can change the untracked registry/family files at any time (this is
exactly D17-01/D17-03's own reason for treating them as `UNRESOLVED` rather than a one-time PASS).
