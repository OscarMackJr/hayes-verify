# Phase 25: Deterministic Collectors & Evaluators - Research

**Researched:** 2026-09-22
**Domain:** Deterministic evaluation logic over a frozen contract shape, composed behind an
existing pure-orchestrator seam (Python 3.12, stdlib + already-vendored `jsonschema`/`referencing`)
**Confidence:** HIGH for everything measured directly from source in this session (marked
`[VERIFIED: <how>]`); MEDIUM/LOW is flagged inline where a claim rests on a planning-time design
choice rather than a measurement.

## Summary

Phase 25 adds exactly two new `src/hayes_verify/demo1a_*.py` modules —
`demo1a_control_collectors.py` and `demo1a_control_evaluators.py` — that consume the Phase 24 seam
(`acquire_repository_evidence`) and the Phase 22 applicability resolver
(`demo1a_applicability_resolution`), and emit the frozen Phase 21 `control_result` shape for all 21
approved-profile controls. Nothing about the six-member `CONTROL_OUTCOMES` enum, the `control_result`
schema, or the profile changes; every governed evidence-quality stop is expressed as `outcome:
UNSUPPORTED` plus one of four new `condition_code` tokens in `rationale.condition_codes` (D25-01).

The most consequential measured finding this session: **the Phase 24 seam's public return dict
already contains the partitioned, class-level control-to-evidence association** (`acquired_controls`,
`unacquired_controls`, both computed internally by the private `_control_partition` and already
exposed as public dict keys on `acquire_repository_evidence()`'s return value). Collectors therefore
do **not** need to import any underscored (`_`-prefixed) helper from
`demo1a_evidence_acquisition.py` — everything D25-04 asks them to read (the partition, the merged
`records` tuple, `missing_paths`) is already public on the one entry point's return value. This
substantially narrows what "the seam's own `_control_partition`" in D25-04's ruling text needs to
mean in the plan: read `result["acquired_controls"]` / `result["unacquired_controls"]`, not
`acquisition._control_partition(...)`.

The second consequential finding: the evidence-to-control association the seam produces is
genuinely **class-level, not control-level** — an evidence record carries no `control_id` field
anywhere in its frozen six-field shape, and the profile carries no per-control required-path or
minimum-evidence field either. Every one of the 15 `EMS_REPOSITORY_EVIDENCE` controls will read the
identical `evidence_record_ids` list (every repository record acquired this run), because that is
what `_record_ids_of_class` computes and what D25-04 ruled collectors may rely on. This is a
**already-ruled, already-documented limit** (the acquisition module's own docstring states it), not
an open question — but it means "CONFLICTING" and "INSUFFICIENT" per-control evaluator logic in
Phase 25 must be written against this coarse, class-wide record set, and the evaluator's own
in-module minimum (there being no profile-level one) is a real design decision the plan must make
explicit and test.

**Primary recommendation:** two thin modules — a collector layer that does one seam call per run
(not per control) and returns each control's raw class-level record set, and an evaluator layer that
applies the D25-01 four-condition precedence chain purely over that record set — both following the
exact patterns `demo1a_evidence_acquisition.py` and `demo1a_applicability_resolution.py` already
established: chain-of-named-predicates over a `(code, predicate_name)` tuple, walked first-match-wins
through `globals()`, total predicates, `_call_seam`-style exception containment, and the launcher
gate's own `import_closure`/`assert_pure` reused (never re-implemented) for the D25-04 import-set
proof.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Evidence acquisition (read fixture bytes) | Provider seam (Phase 24, frozen) | — | Already built; Phase 25 never re-derives it (D25-04) |
| Class→control record association | Provider seam's public return value | Collector module (thin passthrough) | The seam already computes and returns `acquired_controls`/`unacquired_controls`; the collector reads, not recomputes |
| Applicability eligibility (is this control even in scope) | `demo1a_applicability_resolution` (Phase 22, frozen) | Evaluator module (consumes the stop) | D25-05: an unresolved-applicability control never reaches the evaluator; the collector/evaluator layer records the stop from the resolver's own output |
| Evidence-quality judgement (missing/unsupported/conflicting/insufficient) | Evaluator module (new, this phase) | — | The one genuinely new piece of domain logic this phase adds |
| Per-control result assembly (`control_result` shape) | Evaluator module (new, this phase) | `demo1a_contracts` (validation only, not construction) | Evaluators build the dict by hand to the frozen shape; `demo1a_contracts` is used only for outcome/condition vocabularies and canonical-JSON determinism checks in tests, not imported by the production modules unless the plan chooses to (see Don't Hand-Roll) |
| Package assembly, sealing, replay | Phase 26 (out of scope) | — | Phase 25 emits a tuple of `control_result` objects; nothing about writing a package |

## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| EVALUATE-01 | Collectors and evaluators run deterministically over the approved profile's controls, consuming evidence only through the provider seam. | `acquire_repository_evidence` signature and return shape fully measured below; D25-04's "one seam call, narrow inputs" ruling; the seam's public `acquired_controls`/`unacquired_controls` already do the class-partition work |
| EVALUATE-02 | Missing, unsupported, conflicting and insufficient evidence each yield their own governed outcome, each RED-first, none raising uncaught. | D25-01's four-condition-code design (measured against the closed six-member `CONTROL_OUTCOMES` enum and the open `condition_code` pattern); D25-06's RED-observation protocol; `_call_seam`'s exception-containment pattern to reuse for `test_no_governed_outcome_raises_uncaught` |
| EVALUATE-03 | Every per-control result carries machine-readable rationale citing evidence record IDs and eligibility conditions. | The measured `control_result.rationale.{summary, condition_codes}` schema shape, `evidence_citations`, `applicability_rule_citations`, and the measured `resolve_control_applicability` return shape supplying the eligibility condition codes for D25-05's stop |

## Standard Stack

### Core

No new external packages this phase. Everything needed is already a direct or transitive
dependency of the existing `demo1a_*` modules.

| Library | Version (measured) | Purpose | Why Standard (here) |
|---------|---------|---------|--------------|
| Python stdlib `typing` | 3.12.10 interpreter `[VERIFIED: ./.venv/Scripts/python.exe --version]` | `Protocol`, `Final` for the collector/evaluator seams, mirroring every existing `demo1a_*` module | Already the only non-`__future__` import in `demo1a_evidence_acquisition.py` |
| `jsonschema` | 4.26.0 `[VERIFIED: pip show jsonschema]` | Only needed if a plan chooses to validate a constructed `control_result` against the schema inside a test (production modules need not import it at all) | Already used by `demo1a_contracts.py` and every schema-validating test in the tree |
| `referencing` | 0.37.0 `[VERIFIED: pip show referencing]` | Same as above — only reached transitively through `demo1a_contracts` if the plan imports it | Already a Phase 21 dependency |
| `pytest` | 8.4.2 `[VERIFIED: pip show pytest]` | Test runner | Project-wide standard; `-p tests.aa4_suite_netblock` is mandatory per every existing `demo1a_*` test file's own reproduction line |

### Supporting

| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| `hashlib` (stdlib) | 3.12 stdlib | Only if a collector needs to recompute or compare `content_sha256` values for CONFLICTING detection (comparing two records' declared digests is enough; recomputing from bytes is a provider concern already done in Phase 24) | Evaluator-side conflict detection, if the plan chooses to compare `content_sha256` rather than raw content |

### Alternatives Considered

| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Reading `demo1a_contracts.CONTROL_OUTCOMES` for the `"UNSUPPORTED"` literal | A bare string literal `"UNSUPPORTED"` in the new modules | Importing `demo1a_contracts` pulls a wide transitive closure (`hashlib`, `json`, `pathlib`, `jsonschema`, `referencing`, `collections.abc`, plus its own first-party import of `aa4_run_record_sink`) into the D25-04 import-set test's allowlist — see Common Pitfalls. A literal keeps the production modules' closure to `{__future__, typing, hayes_verify}` but loses the "single source of truth" property CLAUDE.md's spirit favors elsewhere in this codebase. This is a genuine plan-time tradeoff, not settled by any D25 ruling — flagged in Open Questions. |
| Class-based collector/evaluator registry | Two plain modules + a frozen dict (D25-02, ruled) | Ruled out already — D25-02 explicitly rejects a class-based registry because it "recreates the scanner's target shape" (a `demo0_component_discovery.py` collision risk, see Common Pitfalls) |

**Installation:** none — no new packages to install this phase.

**Version verification performed:**
```
./.venv/Scripts/python.exe --version                       -> Python 3.12.10
./.venv/Scripts/python.exe -m pytest --version              -> pytest 8.4.2
./.venv/Scripts/python.exe -m pip show jsonschema           -> 4.26.0
./.venv/Scripts/python.exe -m pip show referencing          -> 0.37.0
```

## Package Legitimacy Audit

Not applicable — this phase installs no new external packages. Everything the collectors and
evaluators need is either Python stdlib or an already-installed, already-audited dependency of the
existing `demo1a_*` modules (`jsonschema`, `referencing`). No `pip install` or `npm install` step
belongs in any plan this phase produces.

## Architecture Patterns

### System Architecture Diagram

```
  approved profile (21 controls, frozen, Phase 23)
            |
            | control_id -> {collector_id, evaluator_id, evidence_source_classes[1],
            |                 when_authority_absent, human_review_triggers: []}
            v
  +-------------------------------------------------------------+
  | demo1a_control_collectors.py  (NEW, this phase)              |
  |                                                                |
  |  one call: acquire_repository_evidence(profile_provider=...,  |
  |    target_provider=..., repository_evidence_provider=...,     |
  |    platform_evidence_provider=...)   [Phase 24 seam, frozen]  |
  |                                                                |
  |  reads the PUBLIC return dict:                                |
  |    state, primary_reason, records, missing_paths,             |
  |    acquired_controls, unacquired_controls                     |
  |                                                                |
  |  for each of the 21 profile control_ids:                      |
  |    look up its entry in acquired_controls / unacquired_controls|
  |    -> hand the evaluator: control_id, its class's record set,  |
  |       missing_paths, declared_when_authority_absent (if any)   |
  +-------------------------------------------------------------+
            |
            | per-control: (control_id, records_of_class, missing_paths,
            |               applicability_stop_or_none)
            v
  +-------------------------------------------------------------+
  | demo1a_control_evaluators.py  (NEW, this phase)               |
  |                                                                |
  |  D25-05 gate: if demo1a_applicability_resolution reports       |
  |    APPLICABILITY_UNRESOLVED (or any non-resolved code) for      |
  |    this control -> emit the applicability stop, never call the |
  |    evidence-quality chain at all (evaluator "not invoked")     |
  |                                                                |
  |  else: D25-01's four-condition chain, first-match-wins:        |
  |    UNSUPPORTED (no provider / out-of-class)                    |
  |      -> MISSING (0 records / declared path absent)             |
  |      -> CONFLICTING (records disagree)                         |
  |      -> INSUFFICIENT (records agree, below evaluator's own      |
  |                        stated minimum)                          |
  |                                                                |
  |  builds one Phase 21 control_result dict per control            |
  +-------------------------------------------------------------+
            |
            v
   tuple[control_result, ...] + unresolved_conditions entries
   (frozen Phase 21 shape -- consumed unchanged by Phase 26)
```

### Recommended Project Structure

```
src/hayes_verify/
├── demo1a_evidence_acquisition.py     # Phase 24, frozen — the only evidence seam
├── demo1a_applicability_resolution.py # Phase 22, frozen — the only eligibility seam
├── demo1a_contracts.py                # Phase 21, frozen — CONTROL_OUTCOMES, canonical_json_bytes
├── demo1a_control_collectors.py       # NEW: one function per control (or one dispatch table),
│                                       #   each doing the class-level record lookup for its control
└── demo1a_control_evaluators.py       # NEW: one function per control (or one dispatch table),
                                        #   each applying the D25-01 chain and building control_result

tests/
├── test_demo1a_control_collectors.py  # NEW: import-set RED (D25-04 Task 1), binding-table test
├── test_demo1a_control_evaluators.py  # NEW: the four condition REDs + precedence RED (D25-06)
└── test_demo1a_phase_governance.py    # EXISTING: module-count pin widens 15->16->17 (D25-03)
```

### Pattern 1: Chain-of-named-predicates, first-match-wins, derived declaration

**What:** A tuple of `(CODE, "_predicate_name")` pairs walked in order through `globals()`, where
every predicate is total (never raises for any input shape) and the declared code tuple is derived
from the chain by comprehension rather than duplicated.

**When to use:** Any governed-stop precedence chain in this codebase — this is the house style for
`demo1a_evidence_acquisition._ACQUISITION_CHECKS` and
`demo1a_applicability_resolution.RESOLUTION_CODES`/`applicability_refusal`. D25-01's four-condition
precedence (UNSUPPORTED > MISSING > CONFLICTING > INSUFFICIENT) should be built the same way inside
`demo1a_control_evaluators.py`.

**Example (measured, `demo1a_evidence_acquisition.py:176-194,728-736`):**
```python
# Source: src/hayes_verify/demo1a_evidence_acquisition.py
_ACQUISITION_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (EVIDENCE_TARGET_NOT_RESOLVED, "_target_resolved"),
    # ... nine more, cheapest/most-consequential first
)
ACQUISITION_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(
    code for code, _predicate in _ACQUISITION_CHECKS
)
# ... at the entry point:
namespace = globals()
for code, predicate in _ACQUISITION_CHECKS:
    answer = bool(namespace[predicate](state))
    checks.append({"code": code, "predicate": predicate, "answer": answer})
    if not answer and primary_reason is None:
        primary_reason = code
```

### Pattern 2: `_call_seam`-style exception containment

**What:** Every call to something that could raise (a provider, or in Phase 25's case the
applicability resolver and any evaluator body) is wrapped so `Exception` never escapes a governed
result path.

**When to use:** D25-06's `test_no_governed_outcome_raises_uncaught` should drive every one of the
committed `_defective_`-prefixed cases through the public evaluator entry point and assert a result
object, never a raised exception — following `_call_seam`'s own contract exactly (measured,
`demo1a_evidence_acquisition.py:291-310`).

```python
# Source: src/hayes_verify/demo1a_evidence_acquisition.py:291-310
def _call_seam(seam: object, unavailable_code: str) -> tuple[object, str | None]:
    try:
        result = seam()  # type: ignore[operator]
    except Exception as exc:  # noqa: BLE001
        return {"provider_exception_type": type(exc).__name__}, unavailable_code
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}, unavailable_code
    return result, None
```

### Pattern 3: Import-closure proof reused, never re-implemented

**What:** `tests/test_aa4_launcher_purity.py::import_closure` (and, for a module that must be
**exactly** `{__future__, typing}`, `assert_pure`) is the repository's one AST-based import-closure
analyser, proven non-vacuous against nine violator fixtures (`test_purity_assertion_rejects_known_violation`)
and a positive control (`test_purity_assertion_accepts_clean_control`). Every existing `demo1a_*`
purity gate imports it rather than pasting a second copy, and pins that fact with
`assert import_closure is test_aa4_launcher_purity.import_closure` (or `assert_pure is ...`).

**When to use:** D25-04's import-set RED (Task 1 of the collectors plan). Because `demo1a_control_collectors.py`
and `demo1a_control_evaluators.py` will import `hayes_verify.demo1a_evidence_acquisition` (first-party),
`assert_pure`'s hardcoded `ALLOWED_IMPORTS = {"__future__", "typing"}` is **too narrow** for these two
new modules — `import_closure` follows first-party imports recursively and will add `"hayes_verify"`
itself to `tops`. The correct precedent to follow is **not** `assert_pure`, it is the wider-allowlist
pattern `demo1a_platform_evidence_provider`'s own test file uses:

```python
# Source: tests/test_demo1a_platform_evidence_provider.py:247-276 (measured pattern to copy)
from test_aa4_launcher_purity import FIRST_PARTY, import_closure

COLLECTOR_ALLOWED_IMPORTS: Final[frozenset[str]] = frozenset(
    {"__future__", "typing", "hayes_verify"}
)

def test_the_collector_import_closure_carries_only_the_declared_first_party_seam() -> None:
    tops, _dynamic = import_closure(_COLLECTOR_SOURCE_PATH, _COLLECTOR_MODULE_NAME)
    assert tops <= COLLECTOR_ALLOWED_IMPORTS, tops - COLLECTOR_ALLOWED_IMPORTS
```

`hayes_verify/__init__.py` is a one-line `__all__ = []` `[VERIFIED: Read]`, so following the
recursion into the package itself adds nothing further to `tops`. Following the recursion into
`demo1a_evidence_acquisition.py` adds nothing beyond `{__future__, typing}`, already inside the
allowlist. **If the plan also imports `demo1a_contracts`** (for `CONTROL_OUTCOMES` or
`canonical_json_bytes`), the transitive closure widens measurably — see Common Pitfalls below before
choosing that allowlist.

### Anti-Patterns to Avoid

- **Importing an underscored helper across a module boundary when the public return value already
  carries what you need.** `demo1a_evidence_acquisition._control_partition`,
  `_missing_paths_of`, `_record_ids_of_class` and `_classes_present_in` are all reachable through
  `acquire_repository_evidence()`'s own return dict (`acquired_controls`, `unacquired_controls`,
  `missing_paths`). No test in the tree today forbids importing a leading-underscore name across
  modules `[VERIFIED: Grep — no such governance test exists]`, so nothing would catch this at review
  time except a human reading D25-04's own text carefully; prefer the public surface.
- **A class-based collector/evaluator registry.** Explicitly ruled out at D25-02 because it
  "recreates the scanner's target shape" — see Common Pitfalls' banned-token discussion.
- **Re-deriving what the seam already computed.** The module docstring of
  `demo1a_evidence_acquisition.py` states this directly: "Phase 25 consumes these results; it does
  not re-derive them."

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|--------------|-----|
| Proving a module's import closure is bounded | A custom `ast.walk` scanner | `tests/test_aa4_launcher_purity.py::import_closure` (imported, never copied) | The repository already has a non-vacuous, nine-fixture-tested analyser; a second copy is exactly the un-tested-duplicate risk CLAUDE.md's Threat Models section exists to prevent (see `test_the_purity_analyser_is_the_launcher_gates_analyser`'s own precedent — every existing purity gate pins `assert_pure is test_aa4_launcher_purity.assert_pure`) |
| Canonical JSON / byte-identical determinism proof | A local `json.dumps(..., sort_keys=True)` call | `demo1a_contracts.canonical_json_bytes` (delegates to `aa4_run_record_sink.serialize_record`, D21-05) | One canonicalisation definition in the repository, not two |
| Schema-shape validation of a constructed `control_result` in a test | Hand-written field checks | `jsonschema.Draft202012Validator` via `demo1a_contracts`'s existing validator functions, `registry=` passed explicitly | The module docstring of `demo1a_contracts.py` names a specific historical bug (`_WrappedReferencingError: Unresolvable` silently passing a document missing a `$ref`'d key) that hand-written field checks would not catch |
| Detecting whether a defective case raises instead of returning a governed result | A bespoke try/except per test | The `_call_seam`-style total wrapper pattern, reused | Keeps "never raises uncaught" (EVALUATE-02) as one enforced property rather than N ad hoc assertions |

**Key insight:** Every piece of "hard" infrastructure this phase would otherwise be tempted to build
(import-closure proof, canonical JSON, schema validation, total-predicate chains) already exists in
this repository, built and tested against fixtures across Phases 21-24. Phase 25's only genuinely new
code is the four-condition evidence-quality judgement itself.

## Common Pitfalls

### Pitfall 1: `demo1a_contracts` pulls a much wider import closure than it looks

**What goes wrong:** A plan writes `from hayes_verify import demo1a_contracts as contracts` in
`demo1a_control_evaluators.py` to reach `CONTROL_OUTCOMES`, then the D25-04 import-set test's
allowlist has to grow far past `{__future__, typing, hayes_verify}`.

**Why it happens:** `demo1a_contracts.py`'s own measured import list is `hashlib`, `json`,
`collections.abc.Mapping`, `pathlib.Path`, `typing.Final`, `jsonschema.Draft202012Validator`,
`referencing.{Registry, Resource}`, and `hayes_verify.aa4_run_record_sink` (itself importing
`hashlib`, `json`, `pathlib`, `jsonschema.Draft202012Validator`) `[VERIFIED: Read, both files' import
blocks]`. None of these are network-capable, but the D25-04 import-set test's allowlist grows from
3 tokens to 7 (`__future__, typing, hayes_verify, hashlib, json, pathlib, jsonschema, referencing,
collections.abc` — 9, in fact) the moment either new module imports `demo1a_contracts`.

**How to avoid:** This is a genuine plan-time choice, not a defect — but decide it explicitly and
write the allowlist to match. The narrower option (bare `"UNSUPPORTED"` string literal, `condition_code`
values as local `Final[str]` constants mirroring `demo1a_evidence_acquisition`'s own `EVIDENCE_*`
constant style) keeps the two new modules' closure at exactly `{__future__, typing, hayes_verify}`.
See Open Questions.

**Warning signs:** The import-set test's allowlist growing past what the module docstring's own
"Import allowlist:" sentence states — the same overclaim-detection shape D25-04's own docstring text
warns about ("a docstring naming an enforcing gate not actually enforced").

### Pitfall 2: The banned-token scanner is not a single named test — it is the whole DEMO-0 regression

**What goes wrong:** A plan looks for "the D24-01 banned-token scanner" as one grep-based test
function to cite in a threat-model row, doesn't find one, and either invents a citation or leaves the
row unenforced.

**Why it happens:** The detection mechanism is `src/hayes_verify/demo0_component_discovery.py`'s
own `DECLARED_COMPONENTS` table (`[VERIFIED: Read]`, around line 184-280): each of the 17 spec § 4
components is resolved by searching source for a declared *signature* (a defined symbol name, a
source token, or a directory shape). A new module that happens to define a symbol matching one of
these signatures gets silently classified as (part of) that component — this is exactly the Phase 15
collision MEMORY.md records. There is no separate "scanner" — the mechanism fires as a side effect of
running the DEMO-0 component-discovery tests over whatever `src/` currently contains.

**How to avoid:** Do not restate the five banned tokens in the plan or in any RESEARCH.md-derived
document (Phase 24's own summary tripped a document sweep by quoting them — do not repeat that). Cite
the mechanism by file (`src/hayes_verify/demo0_component_discovery.py`'s `DECLARED_COMPONENTS`) and
the enforcement command: run the full `tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py`
set (measured: **1133 passed in 2130.87s**, `[VERIFIED: .planning/phases/24-target-resolution-fixture-acquisition/24-06-SUMMARY.md:153,296]`)
after each new module exists, and treat any new failure or reclassification as the collision firing.
Grep the two new module files by hand for the five tokens (readable from `DECLARED_COMPONENTS`
itself, or from this project's MEMORY.md) as a pre-commit check, same as plan 24-01's own acceptance
criteria did (`T-24-97`'s mitigation cell).

### Pitfall 3: `tests/test_demo0_*.py` alone collects 1119, not 1133

**What goes wrong:** A plan writes "run the DEMO-0 regression" as `pytest tests/test_demo0_*.py` and
gets a different, smaller passing count than every prior phase's pre-registered 1133, making a
genuine regression look like measurement noise (or vice versa).

**Why it happens:** Measured this session: `pytest --collect-only -q tests/test_demo0_*.py` collects
**1119** tests in 14.67s `[VERIFIED: ran this session]`. The historical 1133 figure is
`tests/test_demo0_*.py` **plus** `tests/test_portfolio_enforced_claim_gate.py`
`[VERIFIED: 24-06-SUMMARY.md:153]`.

**How to avoid:** Always run both globs together:
```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py
```
Budget ~35 minutes (2130.87s measured last phase) and background it (see Validation Architecture).

### Pitfall 4: The evidence-to-control association is class-level, not control-level — by design

**What goes wrong:** A collector or evaluator is written assuming `evidence_record_ids` on a
control's `acquired_controls` entry names only records relevant to that specific control, and a
CONFLICTING or INSUFFICIENT judgement is drawn from a record that actually belongs to a sibling
control of the same class.

**Why it happens:** `_record_ids_of_class` (and therefore `acquired_controls[i].evidence_record_ids`)
associates by `evidence_source_class` alone — there is no `control_id` field anywhere in the frozen
`$defs/evidence_record` six-field shape, and no per-control required-path or minimum-evidence field
in the approved profile (`[VERIFIED: Bash — grepped `demo1a_repository_evidence_provider.py` for
`declared_paths`/`control_id`, zero hits; read `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`
control entries directly, confirmed fields are exactly `collector_id, control_id, control_version,
evaluator_id, evidence_source_classes, human_review_triggers, when_authority_absent`]`). All 15
`EMS_REPOSITORY_EVIDENCE` controls will read the *identical* `evidence_record_ids` list this run.

**How to avoid:** This is a ruled behaviour (D25-04), not a defect to fix. Write the evaluator's
CONFLICTING/INSUFFICIENT logic explicitly over the shared class-wide record set, and name a test that
demonstrates two sibling controls of the same class receiving byte-identical `evidence_citations` on
a resolved-applicability fixture — proving the coarseness is understood and intentional rather than
silently relied upon.

### Pitfall 5: The profile has no evidence minimum — INSUFFICIENT's threshold must live somewhere named

**What goes wrong:** An evaluator hard-codes a "minimum records" number with no named source, and a
later reader cannot tell whether it is a real EMS requirement or an arbitrary placeholder.

**Why it happens:** Measured directly against a real control entry
(`docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`, `EMS-CTRL-009` and `EMS-CTRL-014`
both shown in full): the profile schema's per-control `required` fields are exactly `evidence_source_classes,
collector_id, evaluator_id, when_authority_absent, human_review_triggers` — no `minimum`, no
`required_paths`, nothing evidence-quantity-shaped `[VERIFIED: Read schemas/demo1a_supported_control_profile.schema.json:52-59]`.

**How to avoid:** State plainly in the plan where the minimum comes from — a `Final[int]` module
constant in `demo1a_control_evaluators.py`, named and documented as an evaluator-owned policy (not an
EMS declaration), the same way `demo1a_applicability_resolution.py` documents
`ems_required_non_repository_authority` as "a recorded EMS declaration, not a gate." This is flagged
in Open Questions because no D25 ruling fixes the actual number — the planner and/or a fresh
developer ruling should set it, not an unstated assumption buried in code.

### Pitfall 6: `_ARRIVALS` / line-length carried debt — do not add a fourth

**What goes wrong:** A new over-length line in either new module lands inside the line-length
regression gate's pinned carve-out set, silently growing the "carried debt" the developer has
already ruled to keep at its current size.

**Why it happens:** `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`
is the enforcing check `[VERIFIED: Grep]`; its exemption sets are cardinality-pinned
(`_PINNED_SINGLE_TOKEN_CARVE_OUT_COUNT = 16`, `_PINNED_ENFORCED_BY_EXEMPT_COUNT = 9`, both asserted
equal to a literal count in the same file). The standing carried-debt state is **1 failed, 7 passed**
across the line-length test module (unchanged since Phase 22).

**How to avoid:** Per D25-06's own ruling text: "any new over-length line is fixed in the plan that
adds it." Run `tests/test_lint_line_length_regression.py` after each task that adds a new module and
keep the 1-failed/7-passed baseline unchanged; do not add a new carve-out entry.

### Pitfall 7: One pytest at a time, background anything over ~60s

**What goes wrong:** A second concurrent `pytest` run against this same tree, sharing the fixed
`--basetemp` in `pyproject.toml`, has previously let throwaway-repository git plumbing execute
against *this* repository and move `refs/heads/main` (recorded in STATE.md, Phase 24). The DEMO-1A
glob alone measured **1287 tests collected in 1.62s** but the full run takes on the order of **35
minutes** (2095-2131s across the last three phases' measurements) — background it.

**How to avoid:** Never run two `pytest` invocations concurrently in this tree. Background anything
predicted to exceed 60s (`run_in_background: true`), poll, and read the runner's own summary line —
never a piped command's exit code (`| tail` reports `tail`'s exit code, not pytest's, per this
project's own MEMORY.md).

## Code Examples

### The seam's public return shape a collector reads (measured, no construction needed)

```python
# Source: src/hayes_verify/demo1a_evidence_acquisition.py:742-757 (return statement, verbatim shape)
{
    "schema_version": "1.0.0",
    "module": "demo1a_evidence_acquisition",
    "mode": "FIXTURES_ONLY",
    "state": "ACQUIRED" | "REFUSED",
    "primary_reason": str | None,          # first-match-wins refusal code, or None
    "reasons": tuple[str, ...],             # every falsey check's code, diagnosis only
    "checks": tuple[dict, ...],             # {"code", "predicate", "answer"} per chain position
    "records": tuple[dict, ...],            # merged repository+platform records, () if refused
    "missing_paths": tuple[str, ...],       # NEVER emptied on refusal -- the acquisition-gap disclosure
    "contracted_commit": str | None,
    "repository_commit": str | None,
    "acquired_classes": tuple[str, ...],    # in-scope classes actually present among returned records
    "acquired_controls": tuple[dict, ...],  # {control_id, evidence_source_class,
                                             #  acquisition_attempted: True, evidence_record_ids}
    "unacquired_controls": tuple[dict, ...],# {control_id, evidence_source_class,
                                             #  acquisition_attempted: False,
                                             #  declared_when_authority_absent}
}
```

### `resolve_control_applicability`'s return shape (D25-05's input, measured)

```python
# Source: src/hayes_verify/demo1a_applicability_resolution.py:911-1011 (docstring + signature)
def resolve_control_applicability(
    control_id: str,
    *,
    ems_commit: str,
    ems_repository_root: Path,
    target_classification: dict[str, str] | None = None,
) -> dict:
    ...
# Returns: {control_id, applicability, code, applicability_rule_citations,
#           ems_unresolved_reason, ems_required_non_repository_authority, resolution_basis}
# Measured this session, at the approved profile's own ems_pin (62a8955dc2...), over the full
# 80-control EMS catalog (the profile's 21 are a subset): every control resolves
# applicability == "APPLICABILITY_UNRESOLVED", code == "EMS_NOT_APPLICABLE_RULE_ABSENT",
# applicability_rule_citations == one entry citing
# registry/archive_assessment_applicability_authority.json at this pin. This directly confirms
# D22-07's standing ruling and gives D25-05's expected per-control condition code for the
# end-to-end run.
```

### The frozen `control_result` shape a Phase 25 evaluator must build (measured from schema)

```python
# Source: schemas/demo1a_assessment_package.schema.json:180-234
{
    "control_id": "EMS-CTRL-009",             # pattern ^EMS-CTRL-[0-9]{3}$
    "control_version": "1.0.0",               # must equal the profile's control_version
    "outcome": "UNSUPPORTED",                  # D25-01: stays UNSUPPORTED for every evidence-quality stop
    "rationale": {
        "summary": "...",                      # 20-2000 chars, one deterministic sentence (D25-07)
        "condition_codes": ["EVIDENCE_MISSING"] # unique, pattern ^[A-Z][A-Z0-9_]{2,63}$
    },
    "evidence_citations": [],                  # empty for D25-05's applicability stop; must be
                                                # unique EV-NNNN ids when non-empty
    "applicability_rule_citations": [],         # required key always present; empty unless the plan
                                                 # chooses to carry through the resolver's own citation
    "authority_gap_reason": None,               # must be null for UNSUPPORTED (schema conditional)
    "provenance": {
        "collector_id": "hayes.collector.ems_ctrl_009",  # from the profile, D25-02's binding table
        "evaluator_id": "hayes.evaluator.ems_ctrl_009"
    }
}
# RESULT-04 also requires a matching top-level unresolved_conditions entry for this control:
# {"control_id": "EMS-CTRL-009", "condition_code": "EVIDENCE_MISSING", "detail": "..."}
```

## State of the Art

Not applicable in the usual "library evolved" sense — this phase adds no new external dependency.
The one relevant "old approach -> current approach" shift is internal to this milestone: Phase 24's
own module docstring explicitly hands off the per-control association problem to Phase 25 ("deciding
which record answers which control is a collector concern and belongs to Phase 25 (EVALUATE-01)"),
so Phase 25 is *completing* a stated limit, not discovering a new one.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The two new modules should reuse `demo1a_platform_evidence_provider`'s wider-allowlist `import_closure` pattern rather than `assert_pure`'s hardcoded `{__future__, typing}` set, because they must import `hayes_verify.demo1a_evidence_acquisition` (first-party) | Pattern 3 / Pitfall 1 | If the plan instead tries to force `assert_pure`'s exact allowlist, the D25-04 import-set RED will never turn green without either widening `assert_pure` globally (touching a shared, heavily-relied-on gate) or abandoning the first-party import — a real design fork the plan must resolve explicitly, not silently |
| A2 | The evaluator's INSUFFICIENT minimum should be a named, documented module constant rather than derived from the profile | Pitfall 5 | If a future EMS profile version *does* carry a minimum-evidence field, an undocumented local constant would silently diverge from it; naming the constant and its rationale is what lets a later phase detect the divergence |
| A3 | Collectors need only the seam's public `acquired_controls`/`unacquired_controls`/`records`/`missing_paths` and never the underscored helpers directly | Pattern 3, Anti-Patterns | If some D25-04 plan-time detail requires finer-grained access the public dict doesn't expose (none identified in this session), the plan would need to widen the import boundary rather than the collector logic — worth re-checking against the actual profile/records shapes once real fixtures exist for this phase |

## Open Questions

1. **Should the new modules import `demo1a_contracts` for `CONTROL_OUTCOMES`/`canonical_json_bytes`, or use local literals/constants?**
   - What we know: Either choice satisfies every D25 ruling. `demo1a_contracts` is the single
     source of truth for the outcome vocabulary elsewhere in the codebase, but importing it widens
     the D25-04 import-set allowlist substantially (Pitfall 1).
   - What's unclear: Whether "narrow imports" (D25-04's own title) was meant to bias toward the
     smaller closure, or whether D25-04 only cares about *capability* (no filesystem/network reach)
     rather than closure *size*.
   - Recommendation: Keep production-module imports to `{__future__, typing, hayes_verify}` (literal
     outcome/condition-code constants, mirroring `demo1a_evidence_acquisition`'s own `EVIDENCE_*`
     constant style) and reserve `demo1a_contracts` for **test-only** use (schema validation,
     `canonical_json_bytes` for the D25-07 determinism check) — this is not a developer-ruling-level
     question, just a plan-time decision the planner should state and justify in the plan's own
     docstring/threat-model, the same way every other `demo1a_*` module states its import allowlist
     rationale.

2. **What is the evaluator's INSUFFICIENT minimum, concretely (how many records, or what other
   measurable property)?**
   - What we know: The profile declares no minimum. No existing `demo1a_*` module names an analogous
     "how much evidence is enough" policy to crib from.
   - What's unclear: Whether "1 record of the control's class is sufficient" (the simplest possible
     minimum, effectively making INSUFFICIENT unreachable in practice given the current fixture
     population) or some higher, EMS-informed number is intended.
   - Recommendation: This reads as a genuine judgement call, not a fact a test alone can settle —
     flag it for the planner to either set explicitly with a stated rationale (Claude's discretion,
     since D25's "Claude's Discretion: None" only covers the seven already-ruled questions, not every
     downstream implementation detail) or to raise as a fresh, narrow developer question if the
     planner judges it consequential enough. It does not block planning — a stated, tested default
     (e.g. "≥1 record") is sufficient to satisfy EVALUATE-02's "each yields its own governed outcome,
     RED-first" requirement, since the RED-observation protocol (D25-06) requires a `_defective_`
     case reaching zero-records-of-class regardless of where the threshold sits.

3. **Does `applicability_rule_citations` carry the resolver's own citation through for a D25-01
   evidence-quality UNSUPPORTED result (as opposed to a D25-05 applicability-stop UNSUPPORTED
   result)?**
   - What we know: The schema field is always present and never forbidden from being non-empty on an
     UNSUPPORTED outcome; only `NOT_APPLICABLE` requires `minItems: 1` there.
   - What's unclear: Whether carrying it through for every UNSUPPORTED result (both D25-01's and
     D25-05's) adds useful provenance or just noise, since D25-05 already puts the eligibility failure
     into `condition_codes`.
   - Recommendation: Leave empty for D25-01's four evidence-quality conditions (they are not
     applicability judgements); populate for D25-05's applicability-stop results only, from
     `resolve_control_applicability`'s own `applicability_rule_citations` field, since that is a
     citation about applicability specifically and the field's own name says so.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | All commands (T-1-28) | Yes | 3.12.10 | none — always use this path, never bare `python` |
| `pytest` | Test execution | Yes | 8.4.2 | — |
| `jsonschema` | Schema validation (test-only, or evaluator modules if Open Question 1 resolves toward importing `demo1a_contracts`) | Yes | 4.26.0 | — |
| `referencing` | Same as above, transitively | Yes | 0.37.0 | — |
| `-p tests.aa4_suite_netblock` pytest plugin | Network-block proof in every `demo1a_*` reproduction command | Yes (confirmed by every existing `demo1a_*` test file's own reproduction line; not independently re-verified this session) | — | — |
| Git (`git status`, `git rev-parse`) | Porcelain/HEAD baselines | Yes | HEAD `4e20d169b8`, porcelain 265 lines, both re-measured this session | — |

**Missing dependencies with no fallback:** none.
**Missing dependencies with fallback:** none.

## Validation Architecture

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 `[VERIFIED: pip show]` |
| Config file | `pyproject.toml` (fixed `--basetemp` — never override; see CLAUDE.md protected-worktree note and MEMORY's basetemp-collision entry) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_control_collectors.py tests/test_demo1a_control_evaluators.py` |
| Full DEMO-1A run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_*.py` (measured **1287 tests collected in 1.62s** this session; full execution took **2095.02s** at Phase 24's own close) |
| DEMO-0 regression command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py` (measured: `tests/test_demo0_*.py` alone collects **1119**; combined with the claim gate, prior phases measured **1133 passed in 2130.87s**) |

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| EVALUATE-01 | Collectors/evaluators run deterministically, evidence only via the seam | unit + import-closure | `pytest tests/test_demo1a_control_collectors.py -k import_closure` (D25-04's RED-first import-set test) | ❌ Wave 0 (new file) |
| EVALUATE-02 | Missing/unsupported/conflicting/insufficient each governed, RED-first, never raise | unit (parametrized over the four conditions + precedence fixture + ≥5 `_defective_` cases) | `pytest tests/test_demo1a_control_evaluators.py -k "missing or unsupported or conflicting or insufficient or precedence or no_governed_outcome_raises"` | ❌ Wave 0 (new file) |
| EVALUATE-03 | Every result carries machine-readable rationale citing evidence IDs and eligibility conditions | unit + schema validation | `pytest tests/test_demo1a_control_evaluators.py -k "control_result_shape or rationale or determinism"` | ❌ Wave 0 (new file) |
| D25-05 (E2E figures) | 21 controls, 21 stops, 0 resolved, 0 evaluators invoked, `NO_CONTROL_RESOLVED` | integration | A new end-to-end test composing the real profile, real applicability resolver at the approved-profile's `ems_pin`, and the two new modules over fixture evidence, asserting the exact tuple of five figures | ❌ Wave 0 (new file, likely in `tests/test_demo1a_control_evaluators.py` or a dedicated `tests/test_demo1a_phase25_end_to_end.py`) |
| Module-count pin (D25-03) | Widens 15→16 (collectors plan), 16→17 (evaluators plan), RED-first each time | unit | `pytest tests/test_demo1a_phase_governance.py -k test_every_shipped_demo1a_module_is_reached_by_the_scanner` | ✅ exists, needs RED-then-GREEN twice |

### Sampling Rate

- **Per task commit:** the quick run command above, plus `tests/test_demo1a_phase_governance.py`'s
  module-count test after any module addition.
- **Per wave/plan merge:** the full DEMO-1A glob (`tests/test_demo1a_*.py`, ~35 min, background it)
  plus the combined DEMO-0 regression (`tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py`,
  ~35 min, background it) — per this project's own established discipline, run both after each new
  `src/` module, not just at phase close.
- **Phase gate:** both full suites green, `tests/test_lint_line_length_regression.py` unchanged at
  1 failed/7 passed, credential sweep (`tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`)
  green, before `/gsd-verify-work`.

### Wave 0 Gaps

- [ ] `tests/test_demo1a_control_collectors.py` — covers EVALUATE-01, D25-02, D25-03 (first half), D25-04
- [ ] `tests/test_demo1a_control_evaluators.py` — covers EVALUATE-02, EVALUATE-03, D25-01, D25-03 (second half), D25-05, D25-06, D25-07
- [ ] `25-RED-OBSERVATIONS.md` — append-only, mirrors `24-RED-OBSERVATIONS.md`'s own format (date, executor, HEAD before the task, command, runner's own summary line, one verbatim failing assertion) — at minimum five sections per D25-06
- [ ] Framework install: none — pytest and its plugin are already installed and configured

## Security Domain

`security_enforcement` is not set in `.planning/config.json` (absent = enabled).

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V1 Architecture | Yes | Trust boundary between the frozen seam (impure, capability-holding) and the pure collector/evaluator layer must not be collapsed — enforced by the D25-04 import-closure test, following the exact pattern `demo1a_evidence_acquisition.py`'s own purity gates use |
| V2 Authentication | No | No end-user auth surface in this phase |
| V3 Session Management | No | Same |
| V4 Access Control | No | Same |
| V5 Input Validation | Yes | Every evaluator predicate must be total (never raise for any input shape), following `demo1a_applicability_resolution.py`'s and `demo1a_evidence_acquisition.py`'s own house style; malformed records from the seam (a record with an unhashable field, a non-string id, etc.) must resolve to a governed condition code, never propagate an exception — this is exactly EVALUATE-02's "none raises uncaught" clause |
| V6 Cryptography | No new surface | `content_sha256` comparison (if used for CONFLICTING detection) is a string-equality check over an already-computed digest from Phase 24 — no new hashing capability is added by this phase |
| V7 Error Handling and Logging | Yes | Every governed stop must be a returned result object with a named condition code, never a bare exception or an unstructured log line — same discipline as every existing `demo1a_*` chain |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| A provider/collector exception escaping a "pure" evaluator and crashing a run instead of producing a governed stop | Denial of Service | `_call_seam`-style total exception containment (Pattern 2), enforced by `test_no_governed_outcome_raises_uncaught` (D25-06) |
| The evaluator layer accidentally holding filesystem/network capability, defeating the seam boundary | Elevation of Privilege | D25-04's import-closure test, `import_closure` reused from `test_aa4_launcher_purity` (Pattern 3) |
| A new module accidentally naming a banned discovery-scanner signature, silently reclassifying an unrelated component | Spoofing | Run the full DEMO-0 + portfolio-claim-gate suite after each new module exists; grep the new files for the five signature tokens without restating them in any committed document (Pitfall 2) |
| A declared enforcing check (test name) in a plan's threat-model row that is never actually written | Repudiation | CLAUDE.md's own rule — every `mitigate` row in the plan's `<threat_model>` must name a real or plan-created test; see the proposed STRIDE register below |
| Credential/key material entering through the two new files or the RED-observations doc | Information Disclosure | Both files are tracked from first commit, so `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`'s `git ls-files`-derived surface covers them automatically; run it once both files exist |

### Proposed STRIDE Register Skeleton (for the planner to adopt, name real tests, and verify)

These rows follow the exact `T-24-8x`-style format measured from `24-07-PLAN.md`'s own
`<threat_model>` block. Every "mitigate" row below names either an already-existing test/mechanism
(marked "existing") or a test the planner must create in the same plan (marked "new — plan creates").
None of them should be copied into a plan verbatim without the planner confirming the exact test name
it actually wrote.

| Threat ID (example numbering) | Category | Component | Disposition | Mitigation Plan |
|---|---|---|---|---|
| T-25-01 | Tampering | A `mitigate` — INSUFFICIENT judged applicable when 0 or 1 records exist for a control's class, silently indistinguishable from MISSING | mitigate | new — plan creates a fixture proving MISSING (0 records) and INSUFFICIENT (>0, below the named minimum) resolve to different condition codes, with the precedence order test from D25-01 |
| T-25-02 | Repudiation | The D25-01 precedence order silently reversed or unenforced | mitigate | new — plan creates a two-condition fixture (e.g. a control whose class has zero records *and* no provider) and asserts UNSUPPORTED wins over MISSING, following `demo1a_evidence_acquisition`'s own first-match-wins pattern |
| T-25-03 | Elevation of Privilege | Either new module holding filesystem/network capability through an injected non-seam argument | mitigate | new — plan creates the D25-04 import-closure test using `import_closure` (existing: `tests/test_aa4_launcher_purity.py::import_closure`), with a RED leg from a planted disallowed import |
| T-25-04 | Tampering | A collector or evaluator importing an evidence provider or the target resolver directly, bypassing the one-seam-call rule | mitigate | new — plan creates an explicit "does not import its providers" test, mirroring `test_evidence_acquisition_does_not_import_its_providers` (existing pattern, `tests/test_demo1a_evidence_acquisition.py:480`) |
| T-25-05 | Denial of Service | A committed `_defective_` case (D25-06) raising instead of returning a governed result | mitigate | new — plan creates `test_no_governed_outcome_raises_uncaught`, parametrized over all `_defective_`-prefixed cases |
| T-25-06 | Spoofing | New module(s) colliding with a `demo0_component_discovery.py` signature | mitigate | existing mechanism (full `tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py` run) + new — plan's own acceptance criteria grep the two new files for the five tokens (do not restate them in the plan text) |
| T-25-07 | Repudiation | Module-count pin widened without a RED observed first (violates D25-03) | mitigate | existing test (`tests/test_demo1a_phase_governance.py::test_every_shipped_demo1a_module_is_reached_by_the_scanner`), RED captured in `25-RED-OBSERVATIONS.md` before each widening commit |
| T-25-08 | Tampering | Two runs over unchanged fixtures producing non-byte-identical `control_result` tuples (violates D25-07's determinism claim) | mitigate | new — plan creates a determinism test using `demo1a_contracts.canonical_json_bytes` over the results tuple, with an unsorted-order RED leg, following the precedent at `tests/test_aa4_run_record_sink.py::test_serializer_is_deterministic_across_key_insertion_order` |
| T-25-09 | Repudiation | A `control_result` for an unresolved-applicability control silently invoking the evaluator anyway (violates D25-05) | mitigate | new — plan creates a test asserting the evaluator function is never called (e.g. via a call-counting stub) when `resolve_control_applicability`'s code is not `RESOLVED_APPLICABLE`/`RESOLVED_NOT_APPLICABLE` |
| T-25-10 | Tampering | T-1-28/T-1-11 — an unbound interpreter or a destructive git command in the protected worktree | mitigate | existing: every command spelled `./.venv/Scripts/python.exe`; `git status --porcelain \| wc -l` reading `265` at each task boundary is an acceptance criterion |
| T-25-11 | Information Disclosure | Credential material entering through the two new files | mitigate | existing: `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` — both files tracked from first commit |
| T-25-12 | Repudiation | A `control_result`'s `rationale.summary` describing a condition the `condition_codes` array does not actually carry (an overclaim in the human-readable text) | mitigate | new — plan creates a test parsing `rationale.summary` for each known condition-code keyword and asserting agreement with `condition_codes`, or, more simply, builds `summary` deterministically *from* `condition_codes` so the two cannot diverge by construction |

## Sources

### Primary (HIGH confidence — measured directly this session)

- `src/hayes_verify/demo1a_evidence_acquisition.py` — read in full (757 lines); entry point,
  Protocol seams, chain, `_control_partition`, `_missing_paths_of`, `_record_ids_of_class`,
  `_classes_present_in`, return-dict shape all measured with line citations
- `src/hayes_verify/demo1a_applicability_resolution.py` — `RESOLUTION_CODES`, `resolve_control_applicability`,
  `resolve_every_control` signatures and docstrings read directly (lines 180-1030 region)
- `src/hayes_verify/demo1a_contracts.py` — `CONTROL_OUTCOMES`, `RESOLVED_OUTCOMES`, `UNRESOLVED_OUTCOMES`,
  `RUN_STATUSES`, `package_semantic_problems`, `canonical_json_bytes`, full import block, read directly
- `src/hayes_verify/demo1a_repository_evidence_provider.py`, `demo1a_platform_evidence_provider.py`,
  `demo1a_profile_approval_gate.py` — import blocks and relevant functions read directly
- `schemas/demo1a_assessment_package.schema.json` — `control_result`, `condition`, `known_limitation`
  `$defs` read in full (lines 1-323)
- `schemas/demo1a_contract_defs.schema.json` — `condition_code`, `binding_id`, `control_outcome`,
  `evidence_record_id`, `authority_gap_reason`, `run_status`, `applicability_rule_citation` `$defs`
  read directly
- `schemas/demo1a_supported_control_profile.schema.json` — per-control required fields read directly
- `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` — read directly via
  `./.venv/Scripts/python.exe`; 21 controls, two example entries printed in full
- `tests/test_aa4_launcher_purity.py` — `import_closure`, `assert_pure`, `ALLOWED_IMPORTS`, `FORBIDDEN_CALLS`
  read in full (lines 1-210)
- `tests/test_demo1a_platform_evidence_provider.py` — the wider-allowlist `import_closure` pattern
  (`PLATFORM_PROVIDER_ALLOWED_IMPORTS`) read directly, lines 240-340
- `tests/test_demo1a_evidence_acquisition.py` — import block and import-closure test bodies read directly
- `tests/test_demo1a_phase_governance.py` — module-count pin test read directly, lines 190-240
- `tests/test_lint_line_length_regression.py` — pinned-count constants grepped and confirmed present
- `tests/test_aa4_run_record_sink.py` — determinism test read directly, lines 250-270
- `src/hayes_verify/demo0_component_discovery.py` — `DECLARED_COMPONENTS` structure read directly
  (tokens deliberately not restated here, per D24-01's own stated hazard)
- `.planning/phases/24-target-resolution-fixture-acquisition/24-06-SUMMARY.md`,
  `24-07-PLAN.md` — DEMO-0 regression combined command and figure (1133/2130.87s), `<threat_model>`
  STRIDE register format, both read directly
- Live measurement this session: `./.venv/Scripts/python.exe -m pytest --collect-only -q tests/test_demo1a_*.py`
  → 1287 collected in 1.62s; `tests/test_demo0_*.py` alone → 1119 collected in 14.67s;
  `pip show jsonschema/referencing/pytest`; `git rev-parse HEAD` / `git status --porcelain | wc -l`
  (265, unchanged before and after); one measurement of `resolve_every_control` over the full 80-control
  EMS catalog at the approved profile's own pin (all `APPLICABILITY_UNRESOLVED` /
  `EMS_NOT_APPLICABLE_RULE_ABSENT`)

### Secondary (MEDIUM confidence)

- `.planning/phases/25-deterministic-collectors-evaluators/25-CONTEXT.md` and `25-DISCUSSION-LOG.md`
  — the seven D25 rulings, taken as locked per this agent's brief; every measured fact CONTEXT.md
  itself cites was independently re-measured in this session and agreed
- `.planning/STATE.md` — Phase 24 close figures, standing operational rules, cross-checked against
  live measurements where practical

### Tertiary (LOW confidence)

- None — every claim in this document is either read directly from source/schema/test this session,
  measured live, or explicitly marked as a planner-facing recommendation/open question rather than a
  fact.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH — no new packages; every version number directly queried this session
- Architecture: HIGH — every pattern cited is read from the actual source of the module it is
  attributed to, with line numbers
- Pitfalls: HIGH for Pitfalls 1-3, 6-7 (directly measured); MEDIUM for Pitfalls 4-5 (measured facts,
  but the "how to avoid" guidance is a design recommendation, not itself verified against Phase 25
  code that does not yet exist)
- Security/threat register: MEDIUM — the register skeleton is proposed, not yet backed by real tests;
  every row is explicitly marked "new — plan creates" where no existing test exists

**Research date:** 2026-09-22
**Valid until:** Phase 24's frozen seam and Phase 21's frozen contracts do not change during this
milestone, so the core findings here are stable for the milestone's remaining life (phases 25-27).
Re-verify the DEMO-0/DEMO-1A glob counts and the line-length carried-debt figures at the start of
each new plan within this phase, since they drift with every commit.

## Resolution of the Open Questions (orchestrator, 2026-09-22)

All three open questions above were settled during planning. They are **orchestrator decisions
under the developer's standing ruling of 2026-09-17**, not developer rulings, and the plans label
them as such.

1. **OQ1 — RESOLVED as this section recommends (narrow).** Neither
   `demo1a_control_collectors.py` nor `demo1a_control_evaluators.py` imports `demo1a_contracts`.
   Both closures are exactly `{__future__, typing, hayes_verify}` with no dynamic site. Vocabulary
   tokens are named module constants, and drift is prevented by a membership test in the test
   module (which imports `demo1a_contracts` freely). An earlier orchestrator resolution took the
   wide-import path; it was reversed before execution because D25-04's ruling text is narrow and
   the wide closure made a filesystem-capable site transitively reachable from the pure layer.
2. **OQ2 — RESOLVED.** `EVIDENCE_MINIMUM_RECORD_COUNT = 2`, a named module constant. At 1 the
   INSUFFICIENT branch would be unreachable and indistinguishable from MISSING, which D25-01
   forbids. Pinned by `test_the_insufficient_minimum_is_pinned_and_bounded`, which proves both
   sides of the boundary and that zero records give MISSING.
3. **OQ3 — RESOLVED as recommended.** `applicability_rule_citations` is populated only for a
   D25-05 applicability stop and stays empty for an evidence-quality result;
   `test_applicability_rule_citations_are_carried_only_for_applicability_stops` asserts both.

A fourth decision was taken at plan time and is recorded here for the same reason: **no PASS or
FAIL outcome is ever emitted.** No approved artifact declares a per-control pass criterion, so a
bundle clearing all four evidence-quality conditions stops under its own condition code rather
than claiming a result nothing supports. It carries an `accept` row in plan 25-02's threat model.
