# Phase 18: AA4 Reuse & Runtime Gap Classification - Pattern Map

**Mapped:** 2026-09-12
**Files analyzed:** 10 new files (2 modules, 2 schemas, 6 tests) + 1 doc-record addendum
**Analogs found:** 10 / 10 (all `demo0_*` family — no file in this phase lacks a close analog)

**Tracked-source gate:** every analog path below was verified with
`git ls-files -- <path>` this session; all resolved non-empty (tracked). No gitignored mirror is
cited anywhere in this document.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/demo0_component_reuse_matrix.py` | service (discovery + derived-ledger builder) | transform (declare → discover → classify → derive → validate → write) | `src/hayes_verify/demo0_component_discovery.py` (declare/discover/pin shape) + `src/hayes_verify/demo0_control_support_matrix.py` (derived-predicate/admission shape) | exact (composite of two analogs, both in same family) |
| `src/hayes_verify/demo0_runtime_gap_matrix.py` | service (criteria-derivation builder) | transform (pre-registered criteria → AST/git fact extraction → derived status → validate → write) | `src/hayes_verify/demo0_execution_path_reconciliation.py` (citation-role / derived-answer shape) + `src/hayes_verify/demo0_external_target_criteria.py` (roadmap-exclusion / `eligibility_authority_admission` gate) | exact |
| `schemas/demo0_component_reuse_matrix.schema.json` | config (JSON Schema) | request-response (schema validated against a record) | `schemas/demo0_authority_record.schema.json` | exact |
| `schemas/demo0_runtime_gap_matrix.schema.json` | config (JSON Schema) | request-response | `schemas/demo0_execution_path_reconciliation.schema.json` | exact |
| `tests/test_demo0_component_reuse_matrix.py` | test | request-response (semantic + non-vacuity assertions) | `tests/test_demo0_control_support_matrix.py` | exact |
| `tests/test_demo0_component_reuse_matrix_schema.py` | test | request-response (schema negative controls) | `tests/test_demo0_authority_record_schema.py` | exact |
| `tests/test_demo0_component_reuse_matrix_mutation_kills.py` | test | event-driven (mutation ledger, flip-input-observe-output) | `tests/test_demo0_control_support_matrix_mutation_kills.py` | exact |
| `tests/test_demo0_runtime_gap_matrix.py` | test | request-response | `tests/test_demo0_control_support_matrix.py` (role-match; nearest published test with derived-predicate assertions) | role-match |
| `tests/test_demo0_runtime_gap_matrix_schema.py` | test | request-response | `tests/test_demo0_authority_record_schema.py` | exact |
| `tests/test_demo0_runtime_gap_matrix_mutation_kills.py` | test | event-driven | `tests/test_demo0_control_support_matrix_mutation_kills.py` | exact |

No migration, route, hook, provider, or store files are implied by this phase — it is a pure
discovery/artifact/test triad, matching the existing `demo0_*` family shape exactly.

## Pattern Assignments

### `src/hayes_verify/demo0_component_reuse_matrix.py` (service, transform)

**Analogs:** `src/hayes_verify/demo0_component_discovery.py` (declare/discover/pin skeleton) and
`src/hayes_verify/demo0_control_support_matrix.py` (mode-aware derived admission — the D18-07
precedent).

**Declared-table pattern with a hard cardinality assert** (`demo0_component_discovery.py:190-448`,
also cited in RESEARCH.md's Pattern 1):
```python
DECLARED_COMPONENTS: Final[tuple[ComponentDeclaration, ...]] = (
    ComponentDeclaration(
        spec_item=1,
        spec_phrase="CLI",
        signature_kind="module_symbol",
        signature=Signature(entry_point_script="hayes-verify"),
        cardinality="one",
        declared_paths=("src/hayes_verify/cli.py",),
        folded_into=None,
        notes=(...),
    ),
    # ... 16 more, spec_item 1..17 in order
)
assert len(DECLARED_COMPONENTS) == 17, (
    f"DECLARED_COMPONENTS lost or gained an entry -- found {len(DECLARED_COMPONENTS)}, "
    "expected exactly 17 (spec § 4's own count)"
)
```
Copy this shape verbatim for the new module's fourteen-row table (D18-04's
`assert len(DECLARED_COMPONENTS) == 14`), with D18-02's per-symbol anchoring for the two colliding
pairs (`target binding` → `reconstruct_frozen_target_binding`; `runtime binding` →
`build_ctrl039_runtime_binding`; `blocked-run persistence` → sealed-record writer symbol;
`evidence/result persistence` → serializer/digest symbol) instead of anchoring either pair to its
shared file.

**Derived, never-written predicate — the D18-07 precedent** (`demo0_control_support_matrix.py:423-440`):
```python
def _admission_info(classification: object, *, source_path: str, mode: str) -> dict:
    if mode == PUBLISHED_AUTHORITY_MODE:
        return eligibility_authority_admission(classification, source_path=source_path)
    if mode == CANDIDATE_SHADOW_MODE:
        admitted = classification in {PUBLISHED, ACTIVATED, CANDIDATE}
        refusal_reason = (
            None if admitted else f"CANDIDATE_SHADOW_REFUSED_UNRESOLVED_SOURCE: {source_path}"
        )
        return {"admitted": admitted, "refusal_reason": refusal_reason, ...}
    raise ValueError(f"unknown matrix mode: {mode!r}")
```
D18-07's `BLOCKED_PENDING_AUTHORITY`-outranks-technical-state precedence order should be a function
of exactly this shape: read already-classified facts, return a value, never let a caller assign the
field a literal. Every arm needs a mutation-kill test proving it is load-bearing (no arm is a decoy).

**Error type naming convention** (from the same family, e.g.
`ExternalTargetCriteriaInvalidError` / `ExternalTargetCriteriaRefusedError` in
`demo0_external_target_criteria.py`, `ExecutionPathReconciliationInvalidError` /
`ExecutionPathReconciliationRefusedError` in `demo0_execution_path_reconciliation.py`): name a
`<ArtifactName>InvalidError` for schema/semantic failures and a `<ArtifactName>RefusedError` for
input preconditions the module declines to proceed past (e.g. an `evidence`-role citation pointing
at a non-`PUBLISHED` path — D18-13's refusal).

---

### `src/hayes_verify/demo0_runtime_gap_matrix.py` (service, transform)

**Analogs:** `src/hayes_verify/demo0_execution_path_reconciliation.py` (derived-answer + typed
citation shape) and `src/hayes_verify/demo0_external_target_criteria.py` (roadmap-exclusion via
`eligibility_authority_admission`).

**Pre-registered polarity/answer table — the D18-11 precedent**
(`demo0_execution_path_reconciliation.py:176-188`):
```python
ANSWER_VALUES: Final[tuple[str, ...]] = ("YES", "NO", "PARTIAL")
DEMO_READY_ANSWERS: Final[dict[str, str]] = {
    "Q1": "YES", "Q2": "NO", "Q3": "YES", "Q4": "NO", "Q5": "NO", "Q6": "YES",
}
```
D18-11 requires this table (the three gaps' pre-registered criteria) to be written and committed in
a task that derives **no** status, with a drift assertion so a later edit is visible in the diff —
mirror the `assert len(...)` guard pattern from the component table above, applied to the criteria
count/keys instead of row count.

**Typed citation roles — CITATION_KINDS pattern** (`demo0_execution_path_reconciliation.py:190-192`):
```python
CITATION_KINDS: Final[tuple[str, ...]] = ("test", "source_line")
TEST_CITATION_PATTERN: Final[str] = r"^tests/[A-Za-z0-9_]+\.py::test_[a-z0-9_]+$"
SOURCE_LINE_CITATION_PATTERN: Final[str] = r"^[A-Za-z0-9_./-]+:[0-9]+(-[0-9]+)?$"
```
Extend this with D18-13's third dimension — `evidence` / `criteria_source` / `named_in` — as an
additional required field alongside `kind`/`ref`, each regex-validated the same way (never a bare
string).

**Roadmap-exclusion gate — the exact mechanism REUSE-02's `evidence`-role allowlist needs**
(`demo0_external_target_criteria.py:316-335`):
```python
def roadmap_document_record(*, repository_root: Path) -> dict:
    git_state = path_git_state(ROADMAP_DOCUMENT_PATH, repository_root=repository_root)
    classification = classify_from_git_state(ROADMAP_DOCUMENT_PATH, git_state)
    admission = eligibility_authority_admission(
        classification["classification"], source_path=ROADMAP_DOCUMENT_PATH
    )
    return {
        "path": ROADMAP_DOCUMENT_PATH,
        "classification": classification["classification"],
        "authority_admitted": bool(admission["admitted"]),
        "role": ("non-normative planning context (its own Part 04); cited only as where a "
                 "name appeared, never as evidence (D17-14)"),
    }
```
Apply this verbatim to `EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md`
(confirmed untracked, `??` in `git status`): compute its classification (`CANDIDATE` or
`UNRESOLVED`), compute `authority_admitted` (will be `False`), and structurally refuse any
`evidence`-role citation pointing at it — the RED observation D18-13 requires before the check is
believed.

**Writer three-guard shape** (`demo0_external_target_criteria.py:533-561`):
```python
def write_external_target_criteria(record: dict, *, output_path: Path) -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(record), key=lambda error: list(error.path))
    if errors:
        first = errors[0]
        raise ExternalTargetCriteriaInvalidError(f"{first.json_path}: {first.message}")

    contradictions = _semantic_contradictions(record)
    if contradictions:
        raise ExternalTargetCriteriaInvalidError(contradictions[0])

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("w", encoding="utf-8", newline="\n") as handle:
            json.dump(record, handle, indent=2, sort_keys=False, ensure_ascii=False)
            handle.write("\n")
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise
```
Copy this verbatim (schema validate → semantic self-check → atomic `.tmp` + `os.replace`,
unlink-on-failure) for both new writers. Both new modules import `Draft202012Validator` from
`jsonschema`, exactly as `demo0_execution_path_reconciliation.py:49` and
`demo0_external_target_criteria.py:43` already do — no new dependency.

**D4-15 unperformed-ruling field (D18-12) — no code analog exists for the ruling itself** (it is a
data field, not a derived value): the row must carry the ruling's absence as data
(`ruling_id: "D4-15"`, `record_path: ".planning/phases/04-run-orchestration/04-09-SUMMARY.md"`,
`ruling_status: "NOT_PERFORMED"`, `re_presented_at: "Phase 6 GATE-02"`), never a computed boolean —
this is the one field in this phase that is deliberately *not* derived, because deriving it would
itself be an agent ruling on D4-15, which CLAUDE.md forbids.

---

### `schemas/demo0_component_reuse_matrix.schema.json` and
### `schemas/demo0_runtime_gap_matrix.schema.json` (config, request-response)

**Analogs:** `schemas/demo0_authority_record.schema.json` (negative-control precedent) and
`schemas/demo0_execution_path_reconciliation.schema.json` (citation-shape precedent, verified
present at `schemas/demo0_execution_path_reconciliation.schema.json:1-78`).

Both existing schemas are Draft-2020-12 with `additionalProperties: false` at every object level —
copy that root-level constraint exactly; it is the structural constraint the CLAUDE.md threat-model
rule accepts in place of a named test (e.g. "no unexpected field can be written" is enforced by the
schema, not asserted in prose).

---

### Tests (all six new test files)

**Analog:** `tests/test_demo0_authority_record_schema.py` for the two `*_schema.py` files —
follow its per-constraint-negative-control pattern (one test function per `additionalProperties`/
enum/pattern constraint, each asserting the schema rejects a specific malformed input).

**Analog:** `tests/test_demo0_control_support_matrix_mutation_kills.py` for the two
`*_mutation_kills.py` files — its two named functions are the exact shape D18-07's and D18-11's
mutation-kill requirement needs:
```
test_every_declared_mutant_is_killed_by_its_named_control
test_the_mutation_ledger_matches_the_registry
```
Each declared mutant (one per predicate input) must be paired with the assertion it flips; the
ledger-matches-registry test proves no declared mutant was silently dropped.

**Analog:** `tests/test_demo0_control_support_matrix.py` for the two `*.py` (non-schema,
non-mutation) test files, including the discovery-token non-perturbation guard verified present
verbatim at `tests/test_demo0_control_support_matrix.py:1057-1071`:
```
test_matrix_module_does_not_perturb_phase_fifteen_component_discovery
```
This exact test name/shape must be copied into both new `test_demo0_component_reuse_matrix.py` and
`test_demo0_runtime_gap_matrix.py` — the discovery-token hazard (a new module naming Phase 15's
signature stems in its own source, e.g. `applicability_state`, silently reclassifying an AUTH-04
component) is the single most likely regression this phase can cause in a module it must not touch.

**Test-naming convention observed across the whole family:** `test_demo0_<artifact>.py` (semantic +
non-vacuity assertions), `test_demo0_<artifact>_schema.py` (schema negative controls),
`test_demo0_<artifact>_mutation_kills.py` (mutation ledger). All three suffix forms are required per
new artifact — this is not optional scaffolding, it is the pattern every sibling module already
follows without exception.

## Shared Patterns

### Publication classification (route every citation through this — never re-derive)
**Source:** `src/hayes_verify/demo0_source_classifier.py` (tracked)
**Apply to:** both new modules, for every path citation in both artifacts.
```
classify_from_git_state(path, git_state) -> {"classification": PUBLISHED|CANDIDATE|ACTIVATED|UNRESOLVED, "reason": ..., "facts": {...}}
eligibility_authority_admission(classification, source_path=...) -> {"admitted": bool, "refusal_reason": ...}
```
D18-13/14/15/16 all route through this exactly as `demo0_control_support_matrix.py` and
`demo0_external_target_criteria.py` already do. Do not build a second classifier scoped to
"AA4-only" candidates — RESEARCH.md's Critical Finding demonstrates the real cost of an ad-hoc
heuristic (it would have misclassified a gitignored file as `CANDIDATE` when the production
classifier correctly returns `UNRESOLVED`/`SOURCE_PATH_GITIGNORED`, per `.gitignore:11` and
`classify_source`'s own precedence order at `demo0_source_classifier.py:325-402`).

### Git-state reads (the only sanctioned subprocess route)
**Source:** `src/hayes_verify/demo0_git_reader.py` (tracked)
**Apply to:** both new modules.
```
ALLOWED_GIT_VERBS = {"status", "describe", "rev-parse", "cat-file", "ls-files", "check-ignore"}  # demo0_git_reader.py:111-113
```
Both new modules must import `path_git_state` from here, never call `subprocess` directly.

### Enforced-claim gate auto-enrollment
**Source:** `tests/test_portfolio_enforced_claim_gate.py` (tracked)
`_SWEPT_MODULE_STEM_GLOBS` already covers `demo0_*.py` (D15-12) — both new modules are
auto-enrolled without edits to this test. `_discovery_drift` is the declared-vs-discovered pin-`==`
pattern D18-01 and D18-15 both follow.

### Lint line-length regression
**Source:** `tests/test_lint_line_length_regression.py` (tracked)
New `src/` modules auto-enroll at 100 columns. Lint only the files the task edits (T-1-11); run
this regression test after lint, not before — ruff-clean long string literals only fail here.

### Netblock enforcement for any full-suite run
**Source:** `tests/aa4_suite_netblock.py` (tracked)
Pass `-p tests.aa4_suite_netblock` explicitly on any run touching the new modules (D17-16) — the
plugin is not installed under the baseline test command per `.planning/PROJECT.md`.

## No Analog Found

None. Every file this phase implies has a tracked, verified analog within the existing `demo0_*`
family — this is by design (RESEARCH.md's own framing: "Phase 18 adds no new technology").

## Metadata

**Analog search scope:** `src/hayes_verify/demo0_*.py`, `schemas/demo0_*.schema.json`,
`tests/test_demo0_*.py`, plus `docs/aa4-d8-corrected-readiness-declaration.md` and
`schemas/aa4_d8_closure_record.json` for the D8-citation shape.
**Files scanned:** 16 tracked candidate paths, all confirmed via `git ls-files` this session.
**Pattern extraction date:** 2026-09-12
**Note:** All code excerpts above are reproduced from 18-RESEARCH.md's own already-verified
`[VERIFIED: ... read this session]` extractions to avoid re-reading ranges already in context; line
numbers cited are as given there and were tracked-source-gate-checked independently in this pass.
