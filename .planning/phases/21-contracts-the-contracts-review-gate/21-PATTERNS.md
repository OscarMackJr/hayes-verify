# Phase 21: Contracts & the Contracts Review Gate - Pattern Map

**Mapped:** 2026-09-17
**Files analyzed:** 14 new/modified (schemas, modules, tests, governance docs)
**Analogs found:** 12 / 14 (2 have no close analog: decision record doc, checkpoint record doc — governance prose, not code)

All analog paths below were confirmed git-tracked via `git ls-files` (no `.gsd/` mirror paths used).

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `schemas/demo1a_target_contract.schema.json` | config (schema) | request-response (validate) | `schemas/aa4_ctrl039_target_binding.schema.json` + `schemas/demo1a_reconciliation_record.schema.json` | role-match |
| `schemas/demo1a_supported_control_profile.schema.json` | config (schema) | request-response (validate) | `schemas/demo0_control_support_matrix.schema.json` | role-match |
| `schemas/demo1a_assessment_package.schema.json` | config (schema) | request-response (validate) | `schemas/aa4_governed_result.schema.json` + `schemas/demo0_summary.schema.json` | role-match |
| `schemas/demo1a_contract_defs.schema.json` (D21-06 shared `$defs`) | config (schema) | request-response | `schemas/demo1a_reconciliation_record.schema.json` (`$defs/commit_sha`, `$defs/citation`) | exact |
| `src/hayes_verify/demo1a_contracts.py` (validators) | service | request-response | `src/hayes_verify/aa4_evidence_contract.py` | exact |
| `src/hayes_verify/demo1a_profile_consumption_gate.py` (D21-07/08 refusal gate) | service (pure function) | request-response | `src/hayes_verify/aa4_evidence_contract.py` (error-message shape) + `src/hayes_verify/demo0_summary.py` (`strip_volatile_fields` raise-on-failure idiom) | role-match |
| `src/hayes_verify/demo1a_checkpoint_ancestry.py` (D21-12) | service | event-driven (git query) | `src/hayes_verify/demo1a_git_reader.py` | exact |
| `tests/test_demo1a_target_contract_schema.py` | test | request-response | `tests/test_aa4_launcher_purity.py` (structure) + existing `test_demo1a_*` schema tests pattern | role-match |
| `tests/test_demo1a_supported_control_profile_schema.py` | test | request-response | same as above | role-match |
| `tests/test_demo1a_assessment_package_schema.py` | test | request-response | same as above | role-match |
| `tests/test_demo1a_checkpoint_ancestry.py` | test | event-driven | `src/hayes_verify/demo1a_git_reader.py`'s own test file pattern (git-backed fixture repos) | role-match |
| Extension to `tests/test_aa4_suite_credential_sweep.py` (D21-16, D21-16a) | test | batch (sweep) | `tests/test_aa4_suite_credential_sweep.py` itself | exact |
| `tests/test_demo1a_phase21_governance.py` (Pitfall 4, bare-`python` sweep) | test | batch (sweep) | `tests/test_demo1a_phase_governance.py` | exact |
| `.planning/phases/21-.../21-DECISION-RECORD.md` (CONTRACT-04) | config (governance doc) | transform | no code analog — structure per D21-13 (alternatives + measured facts + one labelled recommendation per item); no PATTERNS entry needed |
| `.planning/phases/21-.../21-CHECKPOINT-CONTRACTS-REVIEW.md` (CONTRACT-05) | config (governance doc) | request-response (human ruling) | `.planning/phases/20-.../20-UAT.md` item 2 ruling record (verbatim-ruling shape) — see Shared Patterns | role-match |

## Pattern Assignments

### `schemas/demo1a_contract_defs.schema.json` and the three contract schemas (CONTRACT-01/02/03, D21-06)

**Analog:** `schemas/demo1a_reconciliation_record.schema.json` (most recent `demo1a_` schema with `$ref`/`const`), `schemas/aa4_ctrl039_target_binding.schema.json` (exact-SHA binding), `schemas/demo0_control_support_matrix.schema.json` (closed enum + `allOf`/`if`/`then`), `schemas/aa4_governed_result.schema.json` (`$defs/provenance`, `allOf` conditional).

**40-hex SHA pattern** — reuse the existing `$defs/commit_sha` shape:
```json
// schemas/demo1a_reconciliation_record.schema.json:126 [VERIFIED via RESEARCH.md]
"commit_sha": { "type": "string", "pattern": "^[0-9a-f]{40}$" }
```
CONTRACT-01's target identity field should `$ref` this same definition, hoisted into the new shared `demo1a_contract_defs.schema.json`, not redefine the regex a third time.

**Closed-enum + structural coupling pattern** (RESULT-01/03/04) — copy the `allOf`/`if`/`then` idiom directly:
```json
// schemas/demo0_summary.schema.json:90-124 [VERIFIED]
"allOf": [
  {
    "if": { "required": ["DEMO_0_STATUS"], "properties": { "DEMO_0_STATUS": { "const": "READY_FOR_SPECIFICATION" } } },
    "then": { "properties": { "BLOCKING_REASON": { "type": "null" } } }
  },
  {
    "if": { "required": ["DEMO_0_STATUS"], "properties": { "DEMO_0_STATUS": { "const": "BLOCKED" } } },
    "then": { "properties": { "BLOCKING_REASON": { "type": "string", "enum": [ /* closed reason list */ ] } } }
  }
]
```
The outcome tokens to reuse verbatim (D21-01: `PASS`, `FAIL`, `UNSUPPORTED`, `HUMAN_REVIEW_REQUIRED`, `AUTHORITY_GAP`, `NOT_APPLICABLE`) are a **subset** of DEMO-0's `machine_support_state` enum:
```json
// schemas/demo0_control_support_matrix.schema.json:337-349,114-135 [VERIFIED]
"machine_support_state": {
  "enum": [
    "AUTHORITY_GAP", "UNSUPPORTED", "EVALUATOR_GAP", "COLLECTOR_GAP",
    "RUNTIME_ROUTE_GAP", "DETECTOR_QUALITY_GAP", "HUMAN_REVIEW_REQUIRED",
    "PARTIAL", "MACHINE_READY"
  ]
}
```
Do not `$ref` the whole DEMO-0 enum — define D21-01's smaller six-token enum fresh in `demo1a_contract_defs.schema.json`, reusing only the token spellings.

**`additionalProperties: false` at every level** — every existing `demo0_*`/`demo1a_*`/`aa4_*` schema does this; verify with a negative-control fixture per object level (D21-06 requirement).

**Evidence-citation minItems idiom** (RESULT-02, "PASS/FAIL with zero evidence rejected") — model on:
```json
// demo0_control_support_matrix.schema.json condition_result.evidence: minItems: 1 [CITED in RESEARCH.md]
```
wrapped in an `allOf`/`if`(`outcome` in `[PASS,FAIL]`)/`then`(`evidence_citations` `minItems: 1`).

---

### `src/hayes_verify/demo1a_contracts.py` (validators, D21-06)

**Analog:** `src/hayes_verify/aa4_evidence_contract.py`

**Core pattern — Draft202012Validator + referencing.Registry** (copy this call shape exactly):
```python
# src/hayes_verify/aa4_evidence_contract.py:130-146,149-159 [VERIFIED]
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

def build_registry() -> Registry:
    defs_schema = _load_schema(CONTRACT_DEFS_SCHEMA_NAME)
    target_schema = _load_schema(TARGET_CONTRACT_SCHEMA_NAME)
    return Registry().with_resources(
        [
            (CONTRACT_DEFS_SCHEMA_NAME, Resource.from_contents(defs_schema)),
            (TARGET_CONTRACT_SCHEMA_NAME, Resource.from_contents(target_schema)),
        ]
    )

def target_contract_errors(record: dict) -> list[str]:
    schema = _load_schema(TARGET_CONTRACT_SCHEMA_NAME)
    registry = build_registry()
    validator = Draft202012Validator(schema, registry=registry)
    return sorted(error.message for error in validator.iter_errors(record))
```

**Critical trap (error handling / correctness), from the same file:**
`Draft202012Validator(schema).validate(record)` with **no** `registry=` raises
`_WrappedReferencingError: Unresolvable` for any record reaching a `$ref`'d key — even well-formed
ones — while a record *missing* that key validates cleanly under the same broken construction
(`src/hayes_verify/aa4_evidence_contract.py:28-34` [VERIFIED]). Always pass `registry=` explicitly;
a negative test asserting "missing referenced key is rejected" against a registry-less validator
would silently pass for the wrong reason.

---

### `src/hayes_verify/demo1a_profile_consumption_gate.py` (D21-07/D21-08 refusal gate)

**Analog:** `src/hayes_verify/aa4_evidence_contract.py` (return-list-of-error-messages shape) and `src/hayes_verify/demo0_summary.py` (raise-on-failure idiom for structural checks, applicable to D21-08's "approval record must exist at cited commit" check).

**Error handling / raise pattern to copy:**
```python
# src/hayes_verify/demo0_summary.py:1554-1601 [VERIFIED]
VOLATILE_FIELD_POINTERS: Final[frozenset[str]] = frozenset({
    "/reconciliation_evidence/built_at_utc",
    "/ems_dirty_path_count",
})

def strip_volatile_fields(record: dict, pointers=VOLATILE_FIELD_POINTERS) -> dict:
    stripped = copy.deepcopy(record)
    for pointer in pointers:
        try:
            _delete_json_pointer(stripped, pointer)
        except (KeyError, IndexError, TypeError, ValueError) as exc:
            raise Demo0SummaryInvalidError(
                f"strip_volatile_fields: pointer does not resolve: {pointer!r}: {exc}"
            ) from exc
    return stripped
```
Use the same "raise a named, specific exception with the exact pointer/field that failed" idiom for
the profile-consumption gate's reason codes (never a bare `return False`).

**Core pattern:** a pure function taking a parsed profile dict and returning either `None` (consumable)
or a named reason-code string when the approval block is absent/malformed/fixture-marked (D21-08).
No I/O inside the gate itself — loading is a caller concern, matching `aa4_evidence_contract.py`'s
split between `_load_schema` (I/O) and `*_errors` (pure).

---

### `src/hayes_verify/demo1a_checkpoint_ancestry.py` (D21-12)

**Analog:** `src/hayes_verify/demo1a_git_reader.py`

**Core pattern — read-only ancestry check, no verb widening:**
```python
# src/hayes_verify/demo1a_git_reader.py:561-581 [VERIFIED]
def is_ancestor(ancestor: str, descendant: str, *, repository_root: Path) -> bool:
    """`merge-base --is-ancestor`: return code 0 is true, 1 is false, anything else raises."""
    _require_object_name(ancestor)
    _require_object_name(descendant)
    returncode, _out, stderr = _run_git(
        "merge-base", "--is-ancestor", ancestor, descendant, repository_root=repository_root,
    )
    if returncode == 0:
        return True
    if returncode == 1:
        return False
    raise GitReadError(...)
```
`ALLOWED_GIT_VERBS = {"cat-file", "rev-parse", "for-each-ref", "merge-base"}`
(`src/hayes_verify/demo1a_git_reader.py:102-104` [VERIFIED]) already covers everything D21-12 needs.
**Do not add a fifth verb** (e.g. `log --follow`) without a fresh developer ruling — the module's own
docstring at lines 34-40 requires this.

**Error handling pattern:** any non-{0,1} return code raises `GitReadError` — reuse this exception
type rather than inventing a new one for the ancestry-gate module.

---

### Extension to `tests/test_aa4_suite_credential_sweep.py` (D21-16, amended by D21-16a)

**Analog:** the file itself — extend, do not fork.

**Binding correction (D21-16a, load-bearing):** D21-16's coverage test binds to
`tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`,
**not** `tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository`. The latter sweeps a
closed, asserted-length-13 tuple (`PHASE_FILES_OWNED`, `assert len(PHASE_FILES_OWNED) == 13`) that
cannot organically reach a new golden-package directory
(`tests/test_aa4_launcher_purity.py:303-318,356-359` [VERIFIED]). Do not propose editing
`PHASE_FILES_OWNED`.

**Core pattern to reuse:** the repo-wide `_scanned_surface()` (git-ls-files union untracked-not-ignored)
and `_PINNED_EXCLUDED_FILES`/`_PINNED_UNREADABLE_PATHS` equality-based accounting
(`tests/test_aa4_suite_credential_sweep.py:1-127,351-386` [VERIFIED, per RESEARCH.md]). D21-16's new
test should:
1. Assert every file under the proposed golden directory appears in `_scanned_surface()`.
2. Assert none of those paths are in the pinned exclusion/unreadable sets.
3. Plant a synthetic-offender marker in a fixture file under that directory and assert the sweep's
   `_is_offender` predicate would catch it (same technique as
   `test_the_sweep_reports_every_token_prefix_written_to_a_temp_path`).

**Anti-pattern:** never re-implement `_KEY_MATERIAL_PATTERNS`/`TOKEN_PATTERN`/`PEM_PATTERN`/
`FINE_GRAINED_PATTERN` — call the existing predicates.

---

### `tests/test_demo1a_phase21_governance.py` (Pitfall 4, bare-`python` sweep)

**Analog:** `tests/test_demo1a_phase_governance.py`

**Core pattern:** a phase-scoped sweep over `21-*.md` documents plus the new `demo1a_*` modules/tests
this phase adds, checking for bare-`python` example commands (T-1-28). Copy the scoping approach
verbatim from Phase 20's file (`tests/test_demo1a_phase_governance.py:1-53` [VERIFIED]) — each phase
ships its own new, phase-scoped governance sweep; earlier ones do not auto-extend.

---

## Shared Patterns

### Canonical JSON serialization (D21-05, D21-05a)
**Source (recommended form):** `src/hayes_verify/aa4_run_record_sink.serialize_record`
```python
# src/hayes_verify/aa4_run_record_sink.py:101-109 [VERIFIED via RESEARCH.md]
json.dumps(record, indent=2, sort_keys=True)  # + one trailing newline
```
**Apply to:** every new `demo1a_*.py` module in this phase that serializes anything a sha256 digest
is computed over (D21-05) or that the replay comparison touches. The competing form,
`src/hayes_verify/demo1a_reconciliation.write_record` (`sort_keys=False`,
`src/hayes_verify/demo1a_reconciliation.py:1791-1793` [VERIFIED]), must **not** also be used inside
this phase's surface — D21-05a routes the actual choice through the decision record (CONTRACT-04)
with `sort_keys=True` as the labelled recommendation, but any code this phase ships must not silently
pick the other one.

**Byte-safety corollary:** use `read_bytes()`, never `read_text()`, on any fixture-package content a
digest check touches (Windows `core.autocrlf` risk, `.planning/research/PITFALLS.md:108-149`).

### Git ancestry / read-only git access
**Source:** `src/hayes_verify/demo1a_git_reader.py` (`ALLOWED_GIT_VERBS`, `is_ancestor`, `_run_git`)
**Apply to:** `demo1a_checkpoint_ancestry.py` only. The `../ems` HEAD/branch/tag/dirty-count
re-measurement (D21-14) must stay a **planning-time or decision-record-generation-time shell command**
(e.g. `git -C ../ems rev-parse HEAD`, `git -C ../ems status --porcelain | wc -l`), never a call from
shipped `src/` code and never a widening of `ALLOWED_GIT_VERBS`.

### Verbatim human-ruling record shape (CONTRACT-05, D21-08's citation target)
**Source:** `.planning/phases/20-read-only-reconciliation-of-origin-main/20-UAT.md` item 2 ruling
(2026-09-17) and CLAUDE.md § Human checkpoints / § Never re-open a genuinely-performed checkpoint.
**Apply to:** `21-CHECKPOINT-CONTRACTS-REVIEW.md`. Record each ruling verbatim, label every agent
inference as an agent inference, state exactly which items/rows are covered (D21-10, D21-11 partial-
ruling rule), and never author or infer a ruling not given.

### Interpreter binding / bare-`python` sweep
**Source:** `tests/test_demo1a_phase_governance.py`
**Apply to:** all new Markdown docs and test/example commands this phase writes — the phase-scoped
sibling test above.

## No Analog Found

| File | Role | Data Flow | Reason |
|---|---|---|---|
| `.planning/phases/21-.../21-DECISION-RECORD.md` | config (governance doc) | transform | No prior CONTRACT-04-shaped decision record exists in-tree with the "alternatives + measured facts + one labelled recommendation, no defaults" structure D21-13 requires; build directly from D21-13/D21-14/D21-15/D21-16a's own text, which fully specifies the required shape |
| `.planning/phases/21-.../21-CHECKPOINT-CONTRACTS-REVIEW.md` | config (governance doc) | request-response (human ruling) | Closest precedent is `20-UAT.md`'s ruling record (see Shared Patterns), but this phase's checkpoint is a dedicated, dated file rather than a UAT item — structure per D21-09/D21-10/D21-11 |

## Metadata

**Analog search scope:** `src/hayes_verify/`, `schemas/`, `tests/` (top-level, no recursion needed —
flat layout), plus `.planning/phases/20-*/` for the checkpoint-record precedent.
**Files scanned:** 14 tracked candidate analogs confirmed via `git ls-files`; RESEARCH.md's own
`[VERIFIED]`/`[CITED]` excerpts reused directly rather than re-reading already-quoted ranges.
**Pattern extraction date:** 2026-09-17
