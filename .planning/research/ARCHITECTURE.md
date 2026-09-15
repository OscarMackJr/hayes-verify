# Architecture Research — DEMO-1A Integration

**Domain:** Fixture-only assessment transaction integrating into an existing evidence
collection/evaluation engine (Hayes Verify) that already carries a governed, AA4-derived pure/impure
decision architecture.
**Researched:** 2026-09-15
**Confidence:** HIGH for reuse classification and file-level integration points (measured against
committed objects, `git status`, and the DEMO-0 reuse/gap artifacts); MEDIUM for the EMS
classification/applicability resolver's shape (no executable precedent exists anywhere to measure
against — see § EMS Classification/Applicability Resolver).

## System Overview — where DEMO-1A sits

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│  EXISTING, UNTOUCHED                                                             │
│  ┌────────────────────┐   ┌──────────────────────────┐   ┌─────────────────┐    │
│  │ Generic Wave2D CLI  │   │ AA4 D8 modules (frozen)   │   │ Portfolio layer │    │
│  │ cli/collectors/     │   │ aa4_live_runtime.py       │   │ stream_*.py     │    │
│  │ contracts/evaluators│   │ aa4_run_orchestration.py  │   │ (v2.0, closed)  │    │
│  │ /orchestration/     │   │ aa4_*_provider.py         │   └─────────────────┘    │
│  │ provenance.py       │   │ (all AA4-BLUTO/CTRL-039   │                         │
│  │ generic_cli_demo_   │   │  hard-bound; see below)   │   ┌─────────────────┐    │
│  │ ready = false       │   └──────────────────────────┘   │ evaluator_       │   │
│  └────────────────────┘                                   │ registry.py +    │   │
│                                                             │ evaluator_       │   │
│  ┌────────────────────┐                                   │ families/        │   │
│  │ pilots/ (live gh    │                                   │ UNTRACKED —      │   │
│  │ CLI collectors +    │                                   │ never import     │   │
│  │ orchestration)      │                                   └─────────────────┘   │
│  └────────────────────┘                                                          │
├──────────────────────────────────────────────────────────────────────────────────┤
│  DEMO-0 GENERAL-PURPOSE ENGINE (committed, PUBLISHED, not target-bound) — REUSE   │
│  demo0_git_reader.py (dual/multi-root git reader, repository_root is a required  │
│  parameter, no hardcoded root) · demo0_source_classifier.py (four-state          │
│  PUBLISHED/CANDIDATE/ACTIVATED/UNRESOLVED admission gate) ·                      │
│  demo0_population_gate.py · demo0_control_support_matrix.py (ten-condition /     │
│  nine-state control support engine) · demo0_external_target_criteria.py (eight  │
│  criteria named, never evaluated)                                                │
├──────────────────────────────────────────────────────────────────────────────────┤
│  NEW: DEMO-1A (fixtures only, this milestone)                                    │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐  ┌────────────┐  ┌──────────────┐  │
│  │ Target    │→│ EMS Class./│→│ Supported-  │→│ Fixture    │→│ Collectors/  │  │
│  │ Contract  │  │Applicability│ │Control      │  │Acquisition │  │ Evaluators   │  │
│  │ resolver  │  │ resolver   │  │Profile      │  │(Protocol- │  │ (deterministic│  │
│  │ (GENERAL- │  │ (NEW —     │  │builder      │  │seamed)    │  │ per-control) │  │
│  │ IZE aa4_  │  │ no code    │  │(GENERALIZE  │  │(REFERENCE-│  │ (NEW; not    │  │
│  │ live_     │  │ precedent  │  │demo0_control│  │PATTERN off│  │ bootstrap    │  │
│  │ runtime)  │  │ exists)    │  │_support_    │  │aa4_fixture│  │ evaluators,  │  │
│  │           │  │            │  │matrix)      │  │_evidence_ │  │ not untracked│  │
│  │           │  │            │  │             │  │provider)  │  │ registry)    │  │
│  └───────────┘  └───────────┘  └───────────┘  └────────────┘  └──────────────┘  │
│         ↓               ↓              ↓               ↓               ↓         │
│  ┌────────────────────────────────────────────────────────────────────────────┐  │
│  │  One orchestration entry point (NEW, sibling to cli.py — never edits it)   │  │
│  │  modeled on aa4_run_orchestration.py's gate-then-seal shape (GENERALIZE)   │  │
│  │  and pilots/orchestration.py's validate→collect→evaluate→validate shape    │  │
│  │  (REFERENCE_PATTERN_ONLY)                                                  │  │
│  └────────────────────────────────────────────────────────────────────────────┘  │
│         ↓                                                                        │
│  ┌────────────────────────────────────────────────────────────────────────────┐  │
│  │  Assessment package sink (GENERALIZE aa4_run_record_sink.py: single writer,│  │
│  │  exclusive create, sha256 digest — repointed at a NEW schema + a new       │  │
│  │  gitignored write root, e.g. evidence/demo1a_runs/)                        │  │
│  └────────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────────┘
```

**Governing constraint that shapes every box above:** nothing in this milestone may modify
`src/hayes_verify/aa4_*.py` (frozen D8 scope, CLAUDE.md-adjacent authority), `demo0_*.py` (v3.0
verified modules — no stated reason to touch any of them; DEMO-1A only *consumes* them), the
untracked Wave 2D `evaluator_registry.py` / `evaluator_families/` (never import, per the DEMO-0
execution-path reconciliation's own enforced test
`test_the_evaluate_closure_never_reaches_the_registry_families_or_pilots`), or anything under
`../ems`. Every integration below is therefore **additive**: new sibling modules that copy a pattern
and scope it to DEMO-1A, exactly the precedent Phase 15 itself used and documented as
`D15-03 (copy-and-scope)` when it built `demo0_git_reader.py` as "a *new sibling* module, not an
edit" of `stream_git_object_provider.py`.

## Component Reuse — resolved against the committed reuse matrix

`generated/demo/demo_0_component_reuse_matrix.json`'s fourteen rows classify the **AA4 D8 surface**
against *an AA4-shaped reuse context*. None of its `REUSE_AS_IS` rows can be imported unmodified into
DEMO-1A (they are typed to the AA4 CTRL-039 target and the AA4-BLUTO-ONE-RUN-002 authorization), but
every row's **pattern** is a direct architectural precedent. Re-reading each row's classification for
what it tells a DEMO-1A builder — never re-classifying the AA4 surface itself, which is out of scope
this milestone:

| # | Component (AA4 file) | DEMO-0 classification | What DEMO-1A actually does with it |
|---|---|---|---|
| 1/8 | `aa4_live_runtime.py` (target + runtime binding) | `GENERALIZE` — hard-bound to the frozen CTRL-039/AA4-BLUTO tuple | **Strongest template for the Target Contract resolver.** Copy the shape — a `Protocol`-injected zero-argument `GitObjectProvider` seam, a field-disjoint `NamedTuple` result, a frozen precedence-ordered reason-code tuple, "could-not-verify" outranking "verified-and-failed" (D-11), never-raise, and a `READY_STATIC`/`BLOCKED` envelope with `additionalProperties: false` — into a new `demo1a_target_contract.py` that reconstructs *any* repository's identity/commit/scope from an injected provider, not the one AA4 tuple. |
| 2 | reviewer authority schema | `BLOCKED_PENDING_AUTHORITY` | Not needed. DEMO-1A has no CTRL-039-style distinct-reviewer gate; the analogous human act is the milestone-closing review gate itself (a `checkpoint:human-verify`, never a schema-driven reviewer identity check). |
| 3 | `aa4_real_evidence.py` (evidence acquisition contract) | `BLOCKED_PENDING_AUTHORITY`, `design_value_only: true` | Its *governing authority* (AA4-BLUTO-ONE-RUN-002) is irrelevant to DEMO-1A. Its *design* — capability held by an adjacent impure module, consumed only through zero-argument seams — is exactly what `aa4_fixture_evidence_provider.py` (row 6) already demonstrates in shipped, non-blocked form; use that one instead. |
| 4 | GitHub read-only client (`pilots/github_collectors.py`, `evaluator_families/github_*`) | `BLOCKED_PENDING_AUTHORITY` (family modules are `CANDIDATE`; `pilots/github_collectors.py` itself is `PUBLISHED` but outside the AA4-governed surface) | `pilots/github_collectors.py` is real, committed, and calls `gh api` live via `subprocess`. **It is the shape a future DEMO-1B live provider would take**, but DEMO-1A must never invoke it — no live acquisition is authorized this milestone. Read it only as the response-shape reference for the recorded-fixture substitute (see § Recorded platform responses). |
| 5 | `aa4_github_app_launcher.py` | `REFERENCE_PATTERN_ONLY` | Not needed — no GitHub App use is authorized in DEMO-1A. Its `CredentialProvider` Protocol ("must never return the secret value or its path") is a useful precedent *only if* a future phase adds any credentialed access, which DEMO-1A does not. |
| 6 | `aa4_fixture_evidence_provider.py` (typed evidence sources) | `REFERENCE_PATTERN_ONLY`, `design_value_only: true` | **The direct template for DEMO-1A's fixture acquisition layer.** Zero-argument `Protocol` seams (`FixtureEvidenceSource`, `CommittedAuthorizationSource`/`FixtureAuthorizationSource`, `UtcClock`, `GovernedProvenanceSource`), a `_require_in_fixture_dir` resolve-and-contain boundary guard, deterministic sha256-over-canonical-JSON observation digesting, and the documented "zero-argument contract is what makes the purity claim about the pure caller *true*" discipline (a `Path`-typed seam parameter defeats the purity claim even though the import-closure gate cannot see it). Copy this shape into a new fixture evidence provider scoped to DEMO-1A's own fixture directory. |
| 7 | `aa4_git_object_provider.py` (frozen local git-object evidence) | `REFERENCE_PATTERN_ONLY`, `design_value_only: true` | Its **direct descendant already exists and is reusable now**: see `demo0_git_reader.py` below — a third-generation copy-and-scope of this exact pattern that DEMO-1A can point at a fixture repository root as-is. |
| 9/14 | `schemas/aa4_governed_result.schema.json` (governed result contract / evidence-result persistence) | `REUSE_AS_IS` | **Adopt this schema's shape directly** for every DEMO-1A governed decision (target contract, profile row, per-control result): `additionalProperties: false`, `state` in `{READY_STATIC, BLOCKED}` (or a DEMO-1A-specific pair), `allOf`/`if`/`then` coupling state to a non-empty `reasons` array so "a silent-default record is invalid by construction rather than merely unasserted," `$defs/reason` and `$defs/provenance` shared shapes. The `module` field's `^aa4_[a-z0-9_]+$` pattern must change for a non-`aa4_` module family — this is a **new schema modeled on this one**, not a literal `$ref` into it, because the pattern and enum values are AA4-specific. |
| 10 | one-run authorization | `BLOCKED_PENDING_AUTHORITY` | Not consumed. DEMO-1A's own "single-use authorization" (per the milestone charter) is issued only at the human review gate closing v4.0, and is DEMO-1B's concern, not built this milestone. |
| 11 | `aa4_run_orchestration.py` (run-consumption semantics) | `REFERENCE_PATTERN_ONLY`, `design_value_only: true` | Template for the **orchestration entry point's sequencing**: every check evaluated unconditionally (never short-circuited) so a record always reports every gate; no dispatcher/collector invoked until every precondition gate has run; a single seal call at the end. The specific CTRL-039 four-gate content does not transfer; the *sequence discipline* does. |
| 12/14 | `aa4_run_record_sink.py` (blocked-run / evidence-result persistence) | `REUSE_AS_IS` | **Reuse the write-capability shape, not the file.** `RunRecordSink`'s single-writer discipline (one file in the whole phase surface may call `open`), exclusive-create (`"x"` mode, never `"w"` — refuses to silently replace a sealed record), `serialize_record`/`record_sha256` (`sort_keys=True`, one trailing newline, the same idiom `pilots/github_collectors.py` already uses), and a `SealedRecordValidator` returning a three-key verdict (`validator_available` / `valid` / `errors`, because "the checker could not run" and "the record is wrong" are different findings) are all schema-agnostic *except* that the module hardcodes `SEALED_RECORD_SCHEMA_NAME` and a bespoke `EVIDENCE_RUNS_DIR`. A new sink module pointed at the DEMO-1A assessment-package schema and a new gitignored root (`evidence/demo1a_runs/`, following the exact "measured: the alternative root carries eighteen tracked files including three modified Wave 2D paths — a sink rooted there would sit one path-join bug away from protected user work" reasoning that picked `evidence/aa4_runs/` originally) is the correct DEMO-1A construct. |
| 13 | "live evaluator" | `BLOCKED_PENDING_AUTHORITY`, genuinely absent (`discovery_status: "absent"`) | Confirms there is **no live evaluator anywhere to reuse**, AA4 or otherwise. DEMO-1A's collectors/evaluators are new work, full stop — see § Collectors/Evaluators below. |

### The DEMO-0 engine itself (not in the 14-row matrix, but the strongest reuse candidates of all)

`demo0_*.py` was never classified against the AA4 reuse context because it postdates that
classification — Phase 15/16 built it *after* Phase 18 wrote the matrix. It is committed,
`PUBLISHED`, verified in v3.0, and — critically — **not hard-bound to the AA4 target**:

- **`demo0_git_reader.py`** — a hardened, read-only, **multi-repository** git reader. Its own
  docstring states the load-bearing difference from its ancestor
  (`stream_git_object_provider.py:92`, which hardcodes this repository's root as a module default):
  "every public function here takes `repository_root: Path` as a required keyword-only parameter and
  this module declares no module-level default root of its own." It already reads two independent
  roots today (this repository and `../ems`). **This is directly reusable for DEMO-1A's target
  repository acquisition** — point `repository_root` at a fixture repository and the six-verb
  allowlist (`cat-file`, `rev-parse`, `status`, `describe`, `ls-files`, `check-ignore`), the
  `--no-optional-locks`/`GIT_OPTIONAL_LOCKS=0` no-write guarantee, and the environment/config-override
  capability controls all apply unchanged. Classify this: `REUSE_AS_IS` for DEMO-1A's local,
  read-only target-repository acquisition (never for a live network target — it shells to local
  `git`, never a remote).
- **`demo0_source_classifier.py`** — the pure four-state (`PUBLISHED`/`CANDIDATE`/`ACTIVATED`/
  `UNRESOLVED`) source-admission pipeline, plus `eligibility_authority_admission`, the single gate
  through which a cited authority source must pass before it may raise any control's eligibility.
  `REUSE_AS_IS` for DEMO-1A's EMS-authority admission question: whenever the new resolver needs to
  ask "is this EMS source I just read admissible authority, or merely candidate," this is the
  function that answers it — never a second classifier.
- **`demo0_control_support_matrix.py`** — the ten-condition / nine-state machine-support engine that
  produced the 0-of-80 measurement this milestone starts from. `GENERALIZE`: DEMO-1A's Q3-ruled
  "bounded set, EMS asks" profile builder is explicitly this module's *next* step — feed condition 2
  (`APPLICABILITY_RESOLVABLE`/`APPLICABILITY_AUTHORITY_NOT_ADMITTED`, currently always
  `NOT_DEMONSTRATED` because no target classification exists) from the new EMS classification/
  applicability resolver instead of leaving it stubbed, and reuse
  `MACHINE_SUPPORT_STATE_PRECEDENCE`/`select_machine_support_state` unchanged.
- **`demo0_external_target_criteria.py`** — writes TGT-01's eight criteria down as text and evidence
  needed, with `criteria_evaluated` hard-pinned `False` and `candidates` hard-pinned `[]` — by design,
  because v3.0 authorized no target. **DEMO-1A's Target Contract resolver is the module that finally
  evaluates these eight criteria against a real (fixture, this milestone) candidate** — the criteria
  text and `CRITERION_EVIDENCE_NEEDED` map are directly reusable as the predicate specification;
  evaluating them is new.
- **`demo0_population_gate.py` / `demo0_authority_record.py`** — the EMS 80-control population
  gate and the reader-backed authority-record builder (including the `published_activation_record`
  provenance-binding closure Phase 15 added at `demo0_authority_record.classify_source_with_
  activation_record`). Reusable as the pattern for pinning EMS authority identity when the target
  contract's EMS binding is constructed — read, never re-derive.

### `contracts.py` / Wave2D contract bundle — reference only, never edit

`src/hayes_verify/contracts.py`'s `ContractBundle` loads `contracts/schemas/wave2d_evaluation_
{request,result}.schema.json` against `contracts/contract_freeze.json`'s sha256 pins.
`aa4_evidence_contract.py`'s own docstring records *why* Phase 3 built an adjacent module instead of
extending `ContractBundle`: "`contracts.py` has eight importers, several of them serving the Wave 2D
workstream `REQUIREMENTS.md` marks 'must be preserved untouched'... Editing that class widens the
blast radius of a change this phase does not need to make." The same reasoning applies unchanged to
DEMO-1A. **Never add a `validate_target_contract`/`validate_profile`/`validate_package` method to
`ContractBundle`.** Build a new, adjacent loader (`demo1a_contracts.py`, modeled on `aa4_evidence_
contract.py`'s `_read_schema_bytes` resolve-and-contain guard and `build_registry()` cross-`$ref`
resolution pattern) over a **new** `schemas/demo1a_*.schema.json` family, following the precedent
`demo0_*.schema.json` already set of a schema family that lives beside, not inside, the frozen
Wave2D bundle.

`wave2d_evidence_record.schema.json`'s thirteen-key evidence-record shape (contract_version, wave,
evidence_id, request_id, control_id, target_id, evidence_type, source, collected_at_utc, sha256,
observation, provenance, sensitive) is a proven, already-validated shape for a single evidence
observation. DEMO-1A's per-evidence-record schema should either reuse this shape directly (if a
`wave` and `contract_version` tag make sense for DEMO-1A observations) or diverge deliberately and
say so — but should not silently reinvent an equivalent shape with different field names.

## The pure/impure seam — the one discipline every new DEMO-1A module must follow

Every AA4 and DEMO-0 module reviewed enforces the same boundary, and DEMO-1A's new modules must too:

1. **A pure decision module never imports a capability-bearing module.** `aa4_live_runtime.py`'s
   import closure is exactly `{__future__, typing}`; it reaches Git only through an injected
   `Protocol` (`GitObjectProvider`) whose real implementation (`aa4_git_object_provider.py`) is never
   imported by the pure module. `demo0_source_classifier.py` states the same discipline in its own
   docstring: "This module is pure: no `subprocess`, no filesystem read... Every fact this module's
   functions act on arrives as a parameter."
2. **The capability-bearing counterpart exposes only zero-argument seams.** Every provider in
   `aa4_fixture_evidence_provider.py` and `aa4_git_object_provider.py` is a class whose `__init__`
   binds every path/config the seam needs, and whose `__call__` takes no argument. The documented
   reason (`aa4_fixture_evidence_provider.py`'s own docstring, "The import allowlist bounds the
   import, not the capability"): a module that accepts a `Path` argument and reads it holds full
   filesystem capability even while its import-closure test passes clean. **DEMO-1A's new fixture
   evidence provider, target-repository provider, and EMS-authority provider must all follow the
   zero-argument-`__call__` contract**, not merely avoid `import subprocess`.
3. **Nothing raises on a governance condition.** Every provider and every pure decision function
   classifies failure into a returned dict/reason code (`D-05`, restated in every module read above).
   `UnsupportedGitVerbError`/`SchemaPathOutsideContractsBundleError`/`RunPathOutsideEvidenceRootError`
   are the one sanctioned exception class per module — always for a **programming-error boundary
   violation**, always caught and converted at the capability seam so the raise never crosses into
   the pure caller as an ungoverned crash.
4. **Reason-code precedence is a frozen tuple, iterated, never an if/elif chain.** Both
   `aa4_live_runtime.PRIMARY_REASON_PRECEDENCE` and `demo0_control_support_matrix.
   MACHINE_SUPPORT_STATE_PRECEDENCE` are declared constants a function iterates to build its ordered
   `reasons` list — "could not verify" outranking "verified and failed" in both. DEMO-1A's new
   governed-result reason vocabulary should follow the identical shape.
5. **"Never raises" and "fails closed" are different properties, and the project has already been
   burned by conflating them** (v2.0's three CR fail-opens; CLAUDE.md's own T-1-19/T-1-22/T-1-07
   entries). Every negative test in this project's own history exercises absence and emptiness of a
   field, never only a wrong value. DEMO-1A's own threat model must name the enforcing test for every
   `mitigate` row per CLAUDE.md's rule — this reuse matrix's own citations (every row carries a named
   test or artifact path) is the pattern to copy.

## The EMS classification / applicability resolver — locate what exists, name what does not

**No executable classification or applicability compiler exists in this repository or in `../ems`.**
Searched both trees for `applicability`/`onboarding` (177 hits in `../ems`, reviewed for anything
under `scripts/`); confirmed nothing named after "new repository onboarding" exists as a script —
only as governance *records*. Specifically:

- `../ems/registry/new_repository_onboarding_{identity,classification,effective_applicability,
  support_semantics,evidence,human_review,outcome,assessment_plan,execution_composition,
  bundle_certification,reassessment_retention}_authority.json` (11 authority-scope files) plus
  `_requirements.json`, `_traceability.json`, `_publication_history.json`, `_publication_
  certification.json` — eighteen files total, matching the count v3.0 already measured and recorded
  in `PROJECT.md`. **Re-verified this session** (`git status --porcelain -- registry/new_repository_
  onboarding_*.json` in `../ems`): all eighteen are still `??` (untracked) at the same pinned HEAD
  `62a8955dc28d9458cd1167fad314926e057c31fc` v3.0 used. Under this repository's own `demo0_source_
  classifier.classify_source`, an untracked source classifies `CANDIDATE` / `SOURCE_UNTRACKED` —
  never admissible authority (`eligibility_authority_admission` refuses `CANDIDATE` with
  `AUTHORITY_REFUSED_CANDIDATE_SOURCE`) — regardless of the file's own self-declared
  `"authority_status": "CONTROLLED_PUBLISHED"` field (D15-06/T-15-122's rule that a record's own
  self-attestation is never read as authority; classification is derived from git facts about the
  record's own path).
- These files are **normative-value records** (a `requirement_id` / `decision_id` / `normative_
  value` / `approval_provenance` shape recording a human governance ruling about what a future
  capability *should* do — e.g. `new_repository_onboarding_classification_authority.json`'s
  `ONB-REQ-02-002`: *"UNKNOWN is explicit with source/timestamp; it never becomes false or
  NOT_APPLICABLE; a dependent policy condition yields APPLICABILITY_UNRESOLVED and HUMAN_REVIEW"*).
  They describe **intended behavior for an EMS-side "New Repository Onboarding MVP" capability that
  itself has no implementation anywhere in `../ems`'s `scripts/`** — there is no
  `Compute-RepositoryApplicability.py`, no `Classify-NewRepository.py`, nothing that reads these
  authority records and produces a classification or applicability verdict. The only applicability
  *code* in `../ems/scripts/` (`Evaluate-RepositoryApplicability.py`, `Apply-PolicyApplicability.py`,
  the `Wave2D*Applicability*` scripts) belongs to a different, older subsystem — Pass4/5 Wave1
  baseline policy-applicability and the Wave2D per-control applicability freeze pipeline — not the
  new-repository-onboarding capability these eighteen records describe, and not something DEMO-1A may
  import from a sibling repository regardless.

**Implication for the roadmap.** DEMO-1A's "EMS repository classification and applicability
resolution" is **wholly new code**, not a reuse or a generalize of anything that exists. It should:

1. Treat the eighteen `new_repository_onboarding_*_authority.json` records as **non-authoritative
   design reference only** — informative prose about intended semantics (e.g. the
   `UNKNOWN`-never-becomes-`NOT_APPLICABLE` rule, the `APPLICABILITY_UNRESOLVED`+`HUMAN_REVIEW`
   pairing, the immutable-snapshot-freeze rule), never cited as a resolving source and never read
   programmatically by the resolver, because they cannot pass `eligibility_authority_admission`.
   `demo0_external_target_criteria.py`'s own discipline — quoting a source verbatim with an exact
   citation, refusing rather than paraphrasing — is the right model for *how* to cite this material if
   the roadmap chooses to.
2. Reuse `demo0_source_classifier`'s four-state admission machinery as the resolver's own "is this
   EMS source I actually read (control catalog, scope registry, or any future published
   applicability authority) admissible" gate — this part **is** reusable, because it classifies
   sources generically, not by subject matter.
3. Feed its verdict into `demo0_control_support_matrix`'s condition 2
   (`APPLICABILITY_RESOLVABLE`/`APPLICABILITY_AUTHORITY_NOT_ADMITTED`) exactly where that module
   already has a labelled but unfilled hook — the DEMO-0 measurement's own reason code
   `APPLICABILITY_REQUIRES_TARGET_CLASSIFICATION` is this exact gap, named by the milestone's own
   pre-registered measurement.
4. Produce its own verdict vocabulary independently of EMS's aspirational
   `APPLICABLE`/`NOT_APPLICABLE`/`APPLICABILITY_UNRESOLVED` naming unless a later phase's research
   confirms that vocabulary is safe to borrow — it is EMS's *design intent* for a capability EMS has
   not built, not a contract Hayes Verify can bind to.

## Recorded platform responses substituting for live reads (the DEMO-1A → DEMO-1B seam)

Three existing collector shapes bracket the substitution DEMO-1A must design for:

| Shape | File | Capability |
|---|---|---|
| Local filesystem, unpinned | `collectors.py` | Reads two fixed candidate paths (`README.md`, `.github/workflows`) off a caller-supplied `repository_name`, no revision pin — the generic CLI's own measured shortfall (`GAP-Q3`/`GAP-Q5`). Not a model to copy. |
| Fixture, committed | `aa4_fixture_evidence_provider.py` | `FixtureEvidenceSource` globs `EVIDENCE_FIXTURE_GLOB` under a confined directory, builds a contracts-shaped record, validates it, and classifies (never raises) on read/parse failure. Zero-argument seam, bound at construction. |
| Live, network | `pilots/github_collectors.py` | Shells to `gh api ...` via `subprocess`, parses JSON, and shapes the same kind of evidence record (`_evidence()` helper, `sha256(json.dumps(observation, sort_keys=True))` — the same digest idiom `aa4_fixture_evidence_provider.py` reuses). Live-only; not part of the DEMO-0 governed-closure and never authorized to run in DEMO-1A. |

**The seam that lets 1B swap in live reads without redesigning 1A:** define a single `Protocol`
(e.g. `PlatformEvidenceProvider`, zero-argument `__call__`) that both a `FixturePlatformEvidenceSource`
(DEMO-1A; built this milestone, modeled on `aa4_fixture_evidence_provider.FixtureEvidenceSource`) and
a future `LiveGithubEvidenceSource` (DEMO-1B; wraps `pilots/github_collectors.py`'s `gh api` calls or
a proper read-only GitHub client, built only after the human review gate) implement identically. The
orchestration entry point and every collector/evaluator downstream of it consume only the Protocol,
never a concrete provider class — exactly how `aa4_live_runtime.build_ctrl039_runtime_binding`
consumes `GitObjectProvider` without ever importing `aa4_git_object_provider`. **This is the single
most load-bearing architectural decision for meeting the milestone's own stated constraint** ("DEMO-1A's
architecture must let 1B swap recorded responses for live read-only ones without redesign") — get the
Protocol boundary right in DEMO-1A's contracts phase and 1B becomes an injection change, not a rewrite.

Recorded fixtures should be shaped as **already-parsed observation payloads** (the shape
`pilots/github_collectors.py`'s `observation` dicts already establish per endpoint — e.g.
`api_success`/`api_status`/`protected`/`required_status_checks_present`/`raw_summary` for branch
protection), so a future live provider and the DEMO-1A fixture provider can share one evaluator
without the evaluator knowing which one supplied the observation. This is the same "provenance
distinguishes source, not shape" discipline `aa4_fixture_evidence_provider.build_contracts_
provenance`'s `command_or_method: "committed fixture inspection"` field already demonstrates — the
*evidence record* is shaped identically regardless of source; only `provenance.command_or_method` and
`source` (`fixture:...` prefix) say which route produced it.

## Data flow: target → profile → acquisition → collectors/evaluators → per-control results → package

```
1. TARGET CONTRACT
   Injected GitObjectProvider (pointed at a fixture repo root; demo0_git_reader-style, multi-root)
     → demo1a_target_contract.reconstruct_target_binding()  [pure; GENERALIZE aa4_live_runtime shape]
     → {repository_identity, exact_commit_sha, owner_approval_ref} + governed envelope
       (READY_STATIC-equivalent / BLOCKED, reason-coded, aa4_governed_result-shaped)

2. EMS CLASSIFICATION & APPLICABILITY RESOLUTION  [NEW — no precedent, see above]
   Pinned EMS authority (../ems, read via demo0_git_reader at the same pinned commit AUTH-01 uses)
     + demo0_source_classifier.eligibility_authority_admission (REUSE_AS_IS)
     → per-control {classification_verdict, applicability_verdict, admitted_sources[]}

3. SUPPORTED-CONTROL PROFILE  [GENERALIZE demo0_control_support_matrix.py]
   demo_0_control_support_matrix.json's ten-condition machinery, condition 2 now fed from step 2,
   MACHINE_SUPPORT_STATE_PRECEDENCE unchanged
     → a bounded candidate profile (subset of the 80 controls) — proposed, never final, until the
       developer approves it (Q3 ruling: "EMS-side gaps become written requests to EMS governance,
       never values set by Hayes")

4. READ-ONLY ACQUISITION WITH PROVENANCE  [REFERENCE_PATTERN off aa4_fixture_evidence_provider.py]
   PlatformEvidenceProvider Protocol → FixturePlatformEvidenceSource (this milestone) →
   contracts-shaped (or DEMO-1A-shaped) evidence records, sha256-digested, provenance-stamped

5. DETERMINISTIC COLLECTORS/EVALUATORS  [NEW per-control logic]
   For each control in the bounded profile: collect (step 4) → evaluate (new, fail-closed on
   missing/unsupported/conflicting/insufficient evidence — never the bootstrap evaluator's fixed
   BLOCKED stub, never the untracked evaluator_families/)
     → per-control governed result (aa4_governed_result-shaped: state, reasons, checks, provenance)

6. ASSESSMENT PACKAGE  [GENERALIZE aa4_run_record_sink.py]
   run manifest + target/authority bindings + evidence records + per-control results + evaluator
   rationale + provenance + unresolved/human-review conditions + known limitations
     → RunRecordSink-shaped single-writer, exclusive-create, sha256-digested seal
     → evidence/demo1a_runs/ (new, gitignored, zero-tracked-files root — same reasoning that picked
       evidence/aa4_runs/ originally)

7. ONE ORCHESTRATION ENTRY POINT  [NEW, sibling to cli.py; GENERALIZE aa4_run_orchestration.py's
   gate-then-seal sequencing + REFERENCE pilots/orchestration.py's validate→collect→evaluate→
   validate→check-promotion shape]
   Sequences steps 1-6, JSON output, deterministic replay (same inputs → byte-identical package,
   following aa4_run_record_sink.serialize_record's sort_keys=True/single-newline idiom)

8. CERTIFICATION PACKAGE + HUMAN REVIEW GATE
   Prepared, never ruled — an agent may prepare the packet; only the developer may rule on it
   (CLAUDE.md § Human checkpoints, unconditional)
```

## Recommended build order (contracts-first, review gate before implementation)

The charter's Q4 ruling is explicit and binding on sequencing: *"the first phase writes the target,
profile and assessment-package contracts and stops for developer review before any implementation
phase."* That is not a preference this research is adding — it is the one hard ordering constraint
the roadmap must respect.

1. **Phase: Contracts.** Three new JSON Schemas under `schemas/` (`demo1a_target_contract.schema.
   json`, `demo1a_supported_control_profile.schema.json`, `demo1a_assessment_package.schema.json`),
   each modeled on the `additionalProperties: false` / `$defs`-shared / `allOf`-coupled shape of
   `schemas/aa4_governed_result.schema.json` and `schemas/aa4_ctrl039_target_binding.schema.json`.
   No collector, no evaluator, no orchestration code — schema plus, at most, a pure "does this shape
   parse and self-validate" module (mirroring `demo0_external_target_criteria.py`'s
   criteria-as-text-only stance: define the shape, evaluate nothing yet).
   **Stop.** `checkpoint:human-verify gate="blocking"` — the developer reviews the three contracts.
   Never agent-approved, never inferred from silence (CLAUDE.md § Human checkpoints).
2. **Phase: EMS classification & applicability resolver.** New pure module + injected EMS-authority
   provider (reusing `demo0_git_reader` against `../ems`'s pinned root), tested only against fixture/
   synthetic target identities — never a named real candidate, mirroring TGT-01's own discipline that
   a target is authorized only at a human gate.
3. **Phase: Supported-control profile builder.** `GENERALIZE demo0_control_support_matrix.py`,
   condition 2 wired to phase 2's resolver, output validated against the phase-1 profile contract.
4. **Phase: Target contract resolver.** `GENERALIZE aa4_live_runtime.py`'s shape against a fixture
   repository root via `demo0_git_reader`, output validated against the phase-1 target contract.
5. **Phase: Fixture acquisition layer.** `PlatformEvidenceProvider` Protocol +
   `FixturePlatformEvidenceSource` (REFERENCE off `aa4_fixture_evidence_provider.py`), confined fixture
   directory, deterministic digesting.
6. **Phase: Deterministic collectors/evaluators.** New per-control logic over the bounded profile
   from phase 3, consuming phase 5's evidence, fail-closed on every named evidence-quality condition.
7. **Phase: Orchestration entry point + assessment package sink.** Sequence phases 2-6, `GENERALIZE
   aa4_run_record_sink.py` into the phase-1 package contract, new `evidence/demo1a_runs/` root, JSON
   output + deterministic replay.
8. **Phase: DEMO-1A certification package + the milestone-closing human review gate.** Assemble the
   packet naming what the developer must rule on (target repository, exact SHA, owner approval,
   supported-control profile, evidence-source classes, single-use authorization, any CLAUDE.md
   amendment DEMO-1B needs). An agent may prepare this; it may not rule, and DEMO-1B does not open
   until the developer does.

Every phase after 1 is gated on phase 1's review having actually happened — the roadmap should encode
that as a literal blocking dependency, not an assumed one, because this project's own history
(CLAUDE.md's cited T-1-07) shows exactly this kind of gate being auto-approved by a subagent when it
was not made a structural dependency.

## Anti-Patterns to avoid (drawn from this project's own recorded history)

### Widening a shared, multi-importer module instead of building a sibling
`aa4_evidence_contract.py`'s own docstring documents the near-miss Phase 3 avoided by *not* extending
`ContractBundle`. DEMO-1A repeating that mistake against `contracts.py`, `collectors.py`, or
`evaluators.py` would put a Wave 2D-preserved file one edit away from breaking eight importers.
**Instead:** every DEMO-1A contract/collector/evaluator is a new file.

### Treating a `GENERALIZE`-classified AA4 file as importable
Nothing in the reuse matrix's `GENERALIZE` or `REFERENCE_PATTERN_ONLY` rows should be imported by
DEMO-1A code — they are patterns to copy-and-scope (the D15-03 precedent), not libraries to depend
on. Importing `aa4_live_runtime` from a DEMO-1A module would silently reintroduce the frozen
CTRL-039/AA4-BLUTO tuple into a supposedly-generalized target resolver.
**Instead:** copy the shape into a new module; never `from hayes_verify.aa4_live_runtime import ...`.

### Reading `evaluator_registry.py` / `evaluator_families/` for "inspiration" via import
They are untracked, `CANDIDATE`, and the DEMO-0 execution-path reconciliation's own enforced test
(`test_the_evaluate_closure_never_reaches_the_registry_families_or_pilots`) exists specifically to
prove nothing on the governed path reaches them. A DEMO-1A module that imports either would break
that invariant's spirit even if no existing test catches the new import.
**Instead:** read the family/control binding shape (`EvaluatorRegistry.lookup`/`require_supported`)
as *design reference only*, and build DEMO-1A's own binding table from scratch, scoped to the small
bounded profile the developer approves.

### Citing a `CANDIDATE` EMS source as resolving authority
The eighteen `new_repository_onboarding_*` records look authoritative (self-declared
`"authority_status": "CONTROLLED_PUBLISHED"`) but are untracked. A resolver that reads
`authority_status` off the record's own JSON rather than deriving classification from git facts about
the record's path repeats exactly the defect D15-06/T-15-122 closed for source classification
generally.
**Instead:** run every EMS source DEMO-1A reads through `demo0_source_classifier`, never trust a
record's self-description.

### Building the fixture/live substitution as an `if is_live: ... else: ...` branch
This defeats the entire purpose of the Protocol seam and forces a redesign at DEMO-1B.
**Instead:** the orchestration layer holds a `PlatformEvidenceProvider`-typed reference; which
concrete class it received is decided once, at composition time, outside the orchestration module —
exactly how `build_ctrl039_runtime_binding` never asks whether its `git_object_provider` argument is
"the real one."

## Integration Points — file and symbol level

| New DEMO-1A component | Reuses (as pattern or directly) | Never touches |
|---|---|---|
| `demo1a_target_contract.py` (pure) | Shape of `aa4_live_runtime.py` (`GitObjectProvider` Protocol, `NamedTuple` result, precedence tuple, envelope); directly consumes `demo0_git_reader.path_git_state`/`resolve_head_commit` via an injected provider | `aa4_live_runtime.py` itself (no import) |
| `demo1a_ems_applicability.py` (pure, NEW) | `demo0_source_classifier.classify_from_git_state` / `eligibility_authority_admission` (direct import, `REUSE_AS_IS`) | `../ems` (no write); the 18 `new_repository_onboarding_*` records (reference only, never cited as authority) |
| `demo1a_supported_control_profile.py` | `demo0_control_support_matrix.py`'s condition/state constants and `select_machine_support_state` logic (`GENERALIZE` — read the module, port the constants and precedence table, feed condition 2 from the new resolver) | `demo0_control_support_matrix.py`'s own writer/CLI (do not overwrite `generated/demo/demo_0_control_support_matrix.json` — that artifact belongs to v3.0 and must stay byte-stable) |
| `demo1a_fixture_evidence_provider.py` (impure, zero-arg seams) | Shape of `aa4_fixture_evidence_provider.py` (`_require_in_fixture_dir`, `UtcClock`, canonical-JSON digesting) | `aa4_fixture_evidence_provider.py` itself (no import); `pilots/github_collectors.py` (read for response shape only, never invoked) |
| `demo1a_collectors_evaluators.py` (or per-control modules) | Response-shape precedent from `pilots/github_collectors.py`'s `observation` dicts (structure only) | `evaluator_registry.py`, `evaluator_families/` (never import — untracked, CANDIDATE) |
| `demo1a_orchestration.py` (new CLI/entry point) | Sequencing shape of `aa4_run_orchestration.py`; validate→collect→evaluate→validate→check-promotion shape of `pilots/orchestration.py` | `cli.py`, `orchestration.py` (never edited — the generic path stays `generic_cli_demo_ready = false` by design; DEMO-1A does not make it `true`) |
| `demo1a_run_record_sink.py` (impure, one file may call `open`) | `aa4_run_record_sink.py`'s `RunRecordSink`/`serialize_record`/`SealedRecordValidator` shape, repointed at a new schema and `evidence/demo1a_runs/` | `aa4_run_record_sink.py` itself (no import); `EVIDENCE_RUNS_DIR` (that root stays AA4's) |
| `schemas/demo1a_*.schema.json` (new schema family) | Shape of `schemas/aa4_governed_result.schema.json` / `aa4_ctrl039_target_binding.schema.json` | `contracts/schemas/wave2d_*.schema.json`, `contracts/contract_freeze.json` (Wave2D's, preserved untouched) |

## Sources

- `generated/demo/demo_0_component_reuse_matrix.json` (committed, v3.0 Phase 18) — the fourteen-row
  AA4 reuse classification this research re-reads for pattern precedent.
- `generated/demo/demo_0_execution_path_reconciliation.json` (committed, v3.0 Phase 17) — the generic
  CLI's measured closure, the six Q1-Q6 gaps, and the enforced non-reach test names.
- `generated/demo/demo_0_runtime_gap_matrix.json` (committed, v3.0 Phase 18) — the three runtime-gap
  criterion-level findings (structural AST proofs, not prose assertions).
- `.planning/PROJECT.md`, `.planning/v4.0-MILESTONE-START-RULINGS.md` — the DEMO-1A charter and the
  developer's verbatim Q1-Q6 rulings this research treats as binding sequencing constraints.
- `CLAUDE.md` — the threat-model mitigation rule, the interpreter-binding and protected-worktree
  invariants, and the human-checkpoint rule applied throughout this research's recommendations.
- Direct reads of `src/hayes_verify/{contracts,orchestration,provenance,collectors,evaluators,cli}.py`,
  every `aa4_*.py` module, `demo0_{source_classifier,external_target_criteria,control_support_matrix,
  git_reader}.py`, `evaluator_registry.py`, `pilots/{orchestration,github_collectors}.py`, and the
  schemas `aa4_governed_result.schema.json` / `aa4_ctrl039_target_binding.schema.json`.
- `../ems` (read-only): `git status --porcelain -- registry/new_repository_onboarding_*.json` and
  `git rev-parse HEAD` (re-measured this session, unchanged from v3.0's pin at `62a8955dc2`), plus
  direct reads of `registry/new_repository_onboarding_classification_authority.json` and
  `registry/new_repository_onboarding_effective_applicability.json` to characterize the record shape.
  A `WebSearch`/external-provider lookup was not used for this research — every finding above is
  measured directly against committed or working-tree repository state, which is the only source
  hierarchy tier this question admits (HIGH confidence throughout, per the classify-confidence seam's
  own rule that a direct repository measurement outranks any external source).

---
*Architecture research for: DEMO-1A (v4.0) integration into Hayes Verify*
*Researched: 2026-09-15*
