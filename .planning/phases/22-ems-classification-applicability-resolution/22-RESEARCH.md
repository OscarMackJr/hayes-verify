# Phase 22: EMS Classification & Applicability Resolution - Research

**Researched:** 2026-09-17
**Domain:** Read-only Git object reading, a pure fact/classification adapter reused from AUTH-02, and interpretation of one EMS-committed applicability-rule document
**Confidence:** HIGH for the measured facts below (each backed by a tool call this session); MEDIUM/LOW for design recommendations, marked per item

<user_constraints>
## User Constraints (from 22-CONTEXT.md)

22-CONTEXT.md is not a developer-authored CONTEXT.md in the usual discuss-phase sense -- it is an
**agent decision record**, written by the orchestrator under the developer's 2026-09-17 standing
ruling that phases 22, 24, 25 and 26 run unattended. Its six items (D22-01..D22-06) are stated as
settled inputs for planning, not as developer rulings, and are reproduced verbatim below because
the planner must treat them with the same weight this document's contract requires for a
CONTEXT.md's Decisions section.

### D22-01 -- Classification facts come from the pinned commit's committed objects only

Phase 22 derives its classification facts from the tree of the developer-confirmed EMS commit,
through `demo1a_git_reader`'s existing four verbs. It does **not** reuse
`demo0_git_reader.path_git_state`'s live working-tree read for the classification step, and it does
not widen any allowlist. `demo0_control_support_matrix`'s `_load_ems_source` composition is a
structural precedent, not a liftable implementation -- Phase 22 must build a small adapter that maps
"present as a blob in the pinned tree / absent / unreadable" onto `classify_source`'s six booleans.
`classify_source` and `eligibility_authority_admission` are **not** reimplemented, touched or
wrapped in new logic.

### D22-02 -- Phase 22 mints its own EMS pin record rather than depending on a coincidence

Phase 22 reads the pin from the supported-control profile's `ems_pin.ems_commit` field, and a named
test asserts that value equals the pin the developer confirmed at D1. It does not import
`demo0_git_reader.RECORDED_EMS_PIN` as its source of truth, because that Phase 15 constant currently
matching the D1 pin is a coincidence nothing in the tree asserts.

### D22-03 -- No new schema; no new `demo1a_` module name reusing a discovery token

Phase 22 ships no new `schemas/demo1a_*.schema.json`. Its resolver returns data shaped to the
`applicability_rule_citations` contract the package schema already defines. New module and field
names avoid `applicability_state`, `run_evaluation`, `EvaluatorRegistry`,
`collect_repository_evidence` and `live_evaluat` entirely (bare substring match over
`src/hayes_verify/demo1a_*.py`), and no new schema `$id` may contain `result` or `evidence`.

### D22-04 -- The resolver refuses in the house shape, with a closed ordered code tuple

The resolver exposes a closed, ordered tuple of refusal/resolution codes with first-match-wins
precedence, a terminal unresolved state that is never `NOT_APPLICABLE` and never supported, a
`raise` for caller precondition failure kept distinct from a returned refusal code, and a
`CAPABILITY_CONTROL_GATES`-style AST-checked binding of each declared control to the named test that
gates it.

### D22-05 -- origin/main rows are not drawn on, as my decision rather than by extending D6

Phase 22's resolver draws on no `origin/main` row, and each considered row is recorded with why.
This is the agent's own conclusion (the nearest analogue,
`schemas/effective_applicability_snapshot.schema.json`, was judged `reference-only` in Phase 20),
not an extension of the developer's D6 ruling, which was asked only about the contracts.

### D22-06 -- Every resolved applicability cites its rule sources, proven by a non-vacuous test

A resolution carries the EMS rule sources it was derived from, each cited by commit, path and blob
id, and a named test proves the citation set is non-empty for every resolved applicability and that
the check fires when a citation is removed.

### Deferred / open (not this phase's to settle)

- Whether a later phase may draw on an origin/main row for implementation (D22-05's scope note).
- Whether `RECORDED_EMS_PIN` should be retired in favour of a single milestone-wide pin record.

### Binding repository overrides (carried from 21-01-PLAN.md, binding on every Phase 22 plan)

`.planning/phases/21-contracts-the-contracts-review-gate/21-01-PLAN.md` section "Repository
overrides" items 1-18 bind this phase exactly as they bound Phase 21. In summary (see that plan for
exact wording): the bound interpreter only; no `git clean`/`reset`/`stash`/`checkout --`/`ruff
--fix`/repo-wide `ruff`; no history-mutating git verbs anywhere including test code, except a
throwaway repository under `tmp_path` through the existing `_throwaway_git` helper; no network, no
GitHub App, no live target, every SHA in a fixture synthetic unless measured; one pytest process at
a time, the netblock plugin, never `--basetemp`, anything over 60 seconds backgrounded; the DEMO-0
regression (`tests/test_demo0_*.py` plus `tests/test_portfolio_enforced_claim_gate.py`) after any
`demo1a_*` module or schema edit, and the full `tests/test_demo1a_*.py` glob at plan end; the five
discovery tokens banned bare-substring in any `demo1a_*.py` text, no new schema `$id` containing
`result`/`evidence`, no new file under `generated/`, `contracts/` or `docs/`; ruff and the
line-length regression gate on every edited file; explicit-path commits, no `add -A`; no tracking
helpers, no edits to `.planning/STATE.md`/`ROADMAP.md`/`REQUIREMENTS.md`; no agent-authored human
ruling; UTF-8 LF-only bytes on every written file; measurement wins over a pre-registered literal;
a porcelain line-count check before and after every task; the closed-surfaces list (do not touch
`demo1a_git_reader.py`'s verb allowlist, `demo1a_reconciliation.py`, `demo1a_readonly_proof.py`,
`demo1a_adoption_manifest.py`, any `demo0_*` file, `CLAUDE.md`, `.gitignore`, `.gitattributes`,
`pyproject.toml`, anything in `../ems`); a RED-observation record for every negative control.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| APPLIC-01 | Repository classification and effective applicability for a declared fixture target resolve from the committed objects of the developer-confirmed EMS commit only; candidate and working-tree EMS files never admitted as authority, enforced through AUTH-02's existing source classifier rather than a reimplementation | See "The adapter's fact derivation" and "Measured facts" below: `demo1a_git_reader.walk_blobs` proven to read `../ems` at the pinned commit and reproduce `git ls-tree`'s blob ids exactly; `classify_source`/`eligibility_authority_admission` proven, unmodified, to classify all four candidate EMS source paths `PUBLISHED` and admit them, from pinned-commit-derived facts alone |
| APPLIC-02 | Unknown or unresolvable classification or applicability stays unresolved; a named test proves it never falls through to `NOT_APPLICABLE` or to supported | See "Fail-closed vocabulary" and "The single biggest finding" below: the real EMS applicability-rule document is schema-locked, for all 80 controls, to a terminal unresolved result today -- the resolver's fail-closed path is the one the real data exercises, and a synthetic/throwaway-commit test is needed to prove the resolver can also *reach* `APPLICABLE`/`NOT_APPLICABLE` rather than being unconditionally unresolved by construction |
| APPLIC-03 | Every resolved applicability cites the EMS rule sources it was derived from | See "The citation shape" below: `demo1a_contract_defs.schema.json`'s `$defs.applicability_rule_citation` (`ems_commit`, `path`, `blob`, `additionalProperties: false`, no `role` field) is the exact, already-shipped target shape; do not reuse `demo1a_reconciliation.py`'s own citation dict literal, which carries a `role` field this shape does not admit |
</phase_requirements>

## Summary

Phase 22 has less "engine" to build than its name suggests, and a genuinely surprising amount of
what it needs to say is already true of the committed data before any code is written. Three things
converge:

1. **The classifier is already correct and already reusable exactly as D22-01 says.** This session
   proved, by direct measurement against the real `../ems` worktree at the developer-confirmed pin,
   that a small stateless adapter mapping "present as a blob in the pinned tree" onto
   `classify_source`'s six booleans reproduces `PUBLISHED` for every one of the four EMS source
   paths DEMO-0 already cites, using the unmodified `classify_source` and
   `eligibility_authority_admission` functions with no new logic. `demo1a_git_reader.walk_blobs`,
   pointed at `../ems` with no code change, returns exactly the blob ids `git ls-tree` reports at the
   pinned commit -- the reader module's genericity (no hardcoded root) that Phase 20 built for
   `origin/main` reads works unmodified against a second foreign repository.

2. **The EMS applicability-rule document itself is schema-locked to "unresolved" for the entire
   80-control population, at the exact pinned commit.** This is the single most consequential finding
   in this research and is elaborated below. It is not a defect in anything Hayes has built; it means
   the resolver's honest, correct, verified output today -- run over the real committed data, for any
   declared fixture target -- is `APPLICABILITY_UNRESOLVED` for all 80 controls, every time. The
   phase's own goal ("never default to supported or not-applicable... on missing or unresolvable
   input") is therefore not a hypothetical edge case this resolver must merely tolerate; it is the
   universal, currently-observed case. This makes the resolver's fail-closed path trivially
   exercisable by the real data -- but it also means a test suite that only exercises the real data
   can never prove the resolver's `APPLICABLE`/`NOT_APPLICABLE` branches are reachable at all, which
   is why a synthetic throwaway-commit fixture is not optional (see Pitfall 1).

3. **The citation shape Phase 22 must emit already exists, verbatim, and differs from the nearest
   in-repo precedent.** `demo1a_contract_defs.schema.json`'s `$defs.applicability_rule_citation`
   requires exactly `ems_commit`, `path` and `blob`, with `additionalProperties: false`. It does
   **not** carry the `role` field `demo1a_reconciliation.py`'s own citation dict literal always
   includes. Copying that module's citation-building pattern by eye, rather than reading the shipped
   `$defs` entry, is a live hazard for whoever plans or executes this phase.

**Primary recommendation:** build one new, small, pure-adapter module
(`src/hayes_verify/demo1a_applicability_resolution.py`, name subject to the token-collision check
in "Naming under the token ban") that (a) walks the pinned EMS commit's tree once via
`demo1a_git_reader.walk_blobs`, (b) derives `classify_source`'s six booleans for
`registry/archive_assessment_applicability_authority.json` (and, as a discretionary secondary
input, `registry/control_catalog.yaml`) using the fact-derivation mapping below, (c) calls
`classify_source` and `eligibility_authority_admission` unmodified, (d) if admitted, parses the
JSON content and looks up the named control's entry, interpreting only the fields whose meaning is
unambiguous today (`default_applicability_result`, `not_applicable_rule`,
`classification_unknown_treatment`) and refusing (never guessing) on any rule shape it does not
recognise, and (e) returns a result carrying the exact `{ems_commit, path, blob}` citation shape
plus a closed, ordered resolution/refusal code, modelled structurally on
`demo1a_profile_consumption_gate.py`'s `profile_consumption_refusal` /
`ProfileConsumptionPreconditionError` split.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Read the pinned EMS commit's committed objects | Backend / library (`demo1a_git_reader`) | -- | Pure, allowlisted, read-only subprocess wrapper; already exists, closed surface, not edited |
| Classify a cited EMS source path (PUBLISHED/CANDIDATE/ACTIVATED/UNRESOLVED) | Backend / library (`demo0_source_classifier`) | -- | Pure function over already-resolved booleans; AUTH-02's existing classifier, reused unmodified per D22-01 |
| Admit or refuse a classified source as authority | Backend / library (`demo0_source_classifier.eligibility_authority_admission`) | -- | Existing, reused unmodified |
| Map pinned-commit tree facts onto the classifier's six booleans (the new adapter) | Backend / library (new `demo1a_*` module) | -- | This phase's one genuinely new piece of logic; deliberately thin |
| Interpret the EMS applicability-rule document's per-control fields into APPLICABLE/NOT_APPLICABLE/APPLICABILITY_UNRESOLVED | Backend / library (new `demo1a_*` module) | -- | This phase's second new piece of logic; must refuse rather than guess on an unrecognised rule shape |
| Cite the EMS rule source(s) a resolution was derived from | Backend / library (new `demo1a_*` module), feeding `schemas/demo1a_assessment_package.schema.json`'s `applicability_rule_citations` | Contract schema (already shipped, Phase 21) | Citation shape is fixed by the existing `$defs.applicability_rule_citation`; Phase 22 populates it, does not define it |
| Consume Phase 22's per-control resolution to build the supported-control profile | Backend / library (Phase 23, not this phase) | -- | ROADMAP: "Phase 23... the applicability resolver feeds the profile's condition 2" |

There is no browser, frontend-server, or CDN tier in this phase -- it is a pure backend/library
concern operating over two local Git working trees (`hayes-verify` and `../ems`) with no network or
UI surface.

## Standard Stack

No new runtime dependency. This phase composes existing, already-declared modules and libraries.

### Core (existing, reused unmodified)

| Library / Module | Version | Purpose | Why standard here |
|---------|---------|---------|--------------|
| `src/hayes_verify/demo1a_git_reader.py` | in-repo, Phase 20 | Read-only, four-verb (cat-file/rev-parse/for-each-ref/merge-base) git reader, generic over `repository_root` | Confirmed this session to read `../ems` correctly at the pinned commit with zero code change; the only sanctioned way this phase reads committed objects (D22-01) |
| `src/hayes_verify/demo0_source_classifier.py` | in-repo, Phase 15 | `classify_source`, `eligibility_authority_admission` | AUTH-02's classifier; D22-01 requires reuse, not reimplementation; confirmed this session to classify all four candidate EMS paths `PUBLISHED` from pinned-commit-derived facts |
| `PyYAML` | `>=6.0,<7` (installed `6.0.3`, confirmed this session) | Parse `registry/control_catalog.yaml` if the discretionary secondary input (see "What effective applicability means") is adopted | Already a declared project dependency (`pyproject.toml:13`), used identically by `demo0_control_support_matrix._load_ems_source` |
| `json` (stdlib) | -- | Parse `registry/archive_assessment_applicability_authority.json` | No new dependency |

### Supporting

| Library | Version | Purpose | When to use |
|---------|---------|---------|-------------|
| `jsonschema` | `>=4.23,<5` (declared) | Not directly needed by Phase 22's own logic (no new schema), but any test asserting the shape of a citation dict against the existing `$defs.applicability_rule_citation` may validate through the existing `demo1a_contracts` loader | Only if the planner wants schema-level assertions in the resolver's own tests, beyond hand-checking dict shape |

### Alternatives Considered

| Instead of | Could use | Tradeoff |
|------------|-----------|----------|
| The new thin adapter (D22-01) | Reuse `demo0_control_support_matrix._load_ems_source`'s composition directly | Explicitly ruled out by D22-01: that composition classifies EMS's live working tree, which is exactly the authority source this phase must never admit |
| Reusing `demo0_git_reader.path_git_state` against `../ems`'s working tree, then discarding the `modified`/`ignored` facts | Build pinned-commit facts from `demo1a_git_reader.walk_blobs` alone | The working-tree read still executes `git status`/`ls-files`/`check-ignore` against live, currently-dirty (116 uncommitted paths, measured this session) state; even discarding two of the three facts, the read itself touches the wrong authority surface, which is what D22-01's "no DEMO-1A module reads `../ems`'s working tree" sentence forbids |

**Installation:** none. No new package for any ecosystem.

**Version verification:** `PyYAML` `6.0.3` and `jsonschema` (constrained `>=4.23,<5`) are already
installed in the project's bound virtual environment, confirmed by direct import this session; no
new install command applies to this phase.

## Package Legitimacy Audit

**Not applicable.** This phase installs no new package in any ecosystem. Every library the proposed
adapter needs (`PyYAML`, stdlib `json`) is an existing, already-declared project dependency reused
unchanged. No `package-legitimacy check` is required.

## Architecture Patterns

### System Architecture Diagram

```
 developer-confirmed EMS pin (ems_commit, sourced from the caller -- e.g. Phase 23's
 approved profile's ems_pin.ems_commit field, D22-02; NOT demo0_git_reader.RECORDED_EMS_PIN)
        |
        v
 demo1a_git_reader.walk_blobs(ems_commit, repository_root=../ems)      [one call, whole tree,
        |                                                                cached for reuse across
        v                                                                every path this phase cites]
 { path -> (mode, blob_id) } for every path in the pinned tree
        |
        |  look up the fixed EMS source path(s) this phase cites
        v
 the new adapter: pinned-commit facts -> classify_source's six booleans
   exists     = path in the blob map
   tracked    = exists (tautological at a fixed commit -- see "fact derivation")
   modified   = False (constant-by-construction -- no working copy is ever read)
   ignored    = False (constant-by-construction -- .gitignore does not apply to committed content)
   draft_named= is_draft_named(path)               (pure string check, reused unchanged)
   read_failed= True iff any underlying git call raised, or repository_root_confirmed() is False
        |
        v
 demo0_source_classifier.classify_source(...)          [UNMODIFIED -- AUTH-02, D22-01]
        |
        v
 PUBLISHED / CANDIDATE / ACTIVATED / UNRESOLVED
        |
        v
 demo0_source_classifier.eligibility_authority_admission(classification, source_path=path)
        |                                                        [UNMODIFIED -- AUTH-02]
        +-- refused (CANDIDATE / UNRESOLVED / unnamed / unknown) --> resolver returns
        |                                                            APPLICABILITY_UNRESOLVED,
        |                                                            zero citations, a distinct
        |                                                            refusal code -- the source was
        |                                                            never read, so nothing is cited
        |
        v (admitted: PUBLISHED or ACTIVATED)
 demo1a_git_reader.read_blob_bytes(blob_id, repository_root=../ems)  [read the admitted source's
        |                                                             committed bytes]
        v
 parse JSON (archive_assessment_applicability_authority.json) / YAML (control_catalog.yaml)
        |
        v
 look up the one control_id entry this resolution call is for
        |
        +-- entry absent --> APPLICABILITY_UNRESOLVED, cite the admitted source anyway (it WAS
        |                     read; the entry is simply not present for this control)
        |
        +-- default_applicability_result == APPLICABILITY_UNRESOLVED, or
        |   classification_unknown_treatment fires, or not_applicable_rule's shape is not one this
        |   resolver recognises --> APPLICABILITY_UNRESOLVED, cite the admitted source
        |
        +-- a recognised not_applicable_rule genuinely evaluates against declared target
        |   classification facts (none exist anywhere in this milestone today -- see Open
        |   Questions) --> NOT_APPLICABLE, cite the admitted source(s) the rule was read from
        |
        +-- all classification_prerequisites are known and satisfy a recognised APPLICABLE rule
            --> APPLICABLE, cite the admitted source(s)
        |
        v
 { control_id, resolution, applicability_rule_citations: [{ems_commit, path, blob}, ...],
   resolution_code }
        |
        v
 consumed by Phase 23 (profile condition 2) and, eventually, by Phase 25/26's control_outcome
```

### Recommended Project Structure

```
src/hayes_verify/
├── demo1a_git_reader.py                    # existing, unedited (D22-01's read channel)
├── demo0_source_classifier.py              # existing, unedited (AUTH-02, reused per D22-01)
└── demo1a_applicability_resolution.py      # NEW -- this phase's one module (name pending the
                                             #   live token-collision check below)

tests/
└── test_demo1a_applicability_resolution.py # NEW -- this phase's test module
```

No new schema, no new fixture directory beyond ordinary test fixtures, no new `generated/`,
`contracts/` or `docs/` path (all forbidden by the binding overrides).

### Pattern 1: The pinned-commit adapter (D22-01's "input producer, not a second classifier")

**What:** A pure function (or small set of functions) that, given `ems_commit`, `repository_root`
(`../ems`) and a `path`, returns exactly the six keyword arguments `classify_source` requires --
never re-implementing `classify_source`'s own precedence table.

**When to use:** Every time this phase needs to know whether a cited EMS source path is admissible
authority at the pinned commit.

**Example (measured this session against the real `../ems` worktree):**
```python
# Source: this session's own measurement, composing only demo1a_git_reader (unedited) and
# demo0_source_classifier (unedited). Not a file that exists yet -- illustrates the composition.
from pathlib import Path
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo0_source_classifier as classifier

def classify_ems_source_at_pin(path, *, ems_commit, ems_repository_root):
    try:
        if not reader.repository_root_confirmed(repository_root=ems_repository_root):
            return classifier.classify_source(
                exists=False, tracked=False, modified=False, ignored=False,
                draft_named=False, read_failed=True,
            )
        blobs = reader.walk_blobs(ems_commit, repository_root=ems_repository_root)
    except (reader.GitReadError, reader.MalformedObjectNameError):
        return classifier.classify_source(
            exists=False, tracked=False, modified=False, ignored=False,
            draft_named=False, read_failed=True,
        )
    exists = path in blobs
    return classifier.classify_source(
        exists=exists,
        tracked=exists,
        modified=False,
        ignored=False,
        draft_named=classifier.is_draft_named(path),
        read_failed=False,
    )
```

Measured result of this exact composition, run against `../ems` at
`62a8955dc28d9458cd1167fad314926e057c31fc`, for all four DEMO-0-cited EMS source paths:
`PUBLISHED` / `SOURCE_COMMITTED_AND_CLEAN` for every one, and `eligibility_authority_admission`
admits all four. `classify_source` and `eligibility_authority_admission` were **not modified** to
get this result.

### Pattern 2: Refusal-code precedence with a distinct precondition-error escape hatch (D22-04)

**What:** `demo1a_profile_consumption_gate.py`'s shape: a pure `..._refusal(...) -> code | None`
function walking a fixed precedence tuple, a `require_...(...)` wrapper that raises a
`...RefusedError` carrying the code, and a *separate*, narrower `...PreconditionError` raised when
the **caller's own argument** (there, `reachable_from`; here, most likely `ems_commit` or
`repository_root`) does not resolve at all -- so "the gate is wired wrong" is distinguishable from
"the gate correctly refused."

**When to use:** For the resolver's top-level entry point. A malformed or unresolvable `ems_commit`
(the caller's fault) should raise; a resolvable commit whose EMS content says "unresolved," or whose
source classifies `CANDIDATE`, should return a refusal/resolution code -- never raise.

**Example (structural precedent, not to be edited -- cite, do not copy verbatim):**
```python
# Source: src/hayes_verify/demo1a_profile_consumption_gate.py:254-389 (read this session)
class ProfileConsumptionPreconditionError(ValueError):
    """Raised when the caller-supplied `reachable_from` does not resolve to a commit in the
    repository. [...] a caller needs to be able to tell those two apart."""

def profile_consumption_refusal(profile, *, repository_root, reachable_from):
    """The refusal code for `profile`, or `None` if it is consumable, in `REFUSAL_CODES`
    precedence order (D21-07)."""
    ...

def require_consumable_profile(profile, *, repository_root, reachable_from):
    refusal = profile_consumption_refusal(profile, repository_root=repository_root,
                                           reachable_from=reachable_from)
    if refusal is not None:
        raise ProfileConsumptionRefusedError(refusal, detail=...)
    return profile
```

### Anti-Patterns to Avoid

- **Reusing `demo1a_reconciliation.py`'s citation dict literal by eye.** That module's citations
  carry `role`, `commit`, `path`, `blob` (four keys). The shipped `applicability_rule_citation`
  `$defs` entry Phase 22 must populate has exactly three keys -- `ems_commit`, `path`, `blob` -- and
  `additionalProperties: false`. A citation dict copied from the reconciliation module's pattern
  will fail schema validation the first time anything validates it against that `$defs` entry.
- **Treating "EMS says unresolved" as a defect to work around.** The correct behaviour, given the
  measured state of the pinned commit, is to report `APPLICABILITY_UNRESOLVED` for all 80 controls.
  Building a resolver that special-cases the real data to produce something else would be
  fabricating an outcome EMS itself has not authorized.
- **Guessing at an unrecognised `not_applicable_rule` shape.** Because every one of the 80 real
  entries has `not_applicable_rule: null`, nothing in this repository has ever seen what a populated
  rule looks like. A resolver that tries to interpret an unfamiliar non-null shape by convention
  (e.g., "it's probably a JSON-logic expression, evaluate it") is inventing EMS authority Hayes does
  not have. Refuse on an unrecognised shape; never guess.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Deciding whether an EMS source path is authoritative | A second PUBLISHED/CANDIDATE/UNRESOLVED classifier, or an inline `if tracked and not modified` check | `demo0_source_classifier.classify_source` / `eligibility_authority_admission`, unmodified | D22-01 requires this explicitly; the existing classifier already has eight tested reason codes, a fail-closed non-bool-fact guard (row 0), and a documented precedence table -- reimplementing any part of it is exactly the "reimplementation" criterion 1 forbids |
| Reading a specific blob's bytes at a specific commit | A new subprocess wrapper, or a second `cat-file` invocation path | `demo1a_git_reader.read_commit` / `walk_blobs` / `read_blob_bytes`, unmodified | Closed surface (binding override 15); already proven this session to work against a second repository root unmodified |
| Interpreting an EMS rule Hayes has never seen a populated example of | A speculative rule-evaluation engine (JSON-logic, a mini-DSL, a set of hand-coded heuristics guessing at intent) | Nothing -- refuse via the fail-closed vocabulary until EMS actually ships a populated `not_applicable_rule` | Building an interpreter for a shape you have zero real examples of is inventing behaviour, not implementing a spec; every one of the 80 real entries is `null` today (see "The single biggest finding") |

**Key insight:** this phase's genuinely novel work is small on purpose -- a fact adapter and a
per-control field interpreter over one already-well-understood JSON document. Every temptation to
build "more" (a generic rule engine, a second classifier, a broader EMS reader) either duplicates
something that already exists and is closed, or invents authority over data EMS has not yet
supplied.

## Common Pitfalls

### Pitfall 1: A test suite over only the real EMS data can prove the fail-closed path but never the resolving path

**What goes wrong:** Because all 80 real `archive_assessment_applicability_authority.json` entries
are schema-locked to `APPLICABILITY_UNRESOLVED` with `not_applicable_rule: null`, a resolver that is
actually broken -- one that *always* returns `APPLICABILITY_UNRESOLVED` regardless of what it reads,
even given a genuinely resolvable rule -- would pass every test written only against the real data.
D22-06's own non-vacuity requirement ("a named test proves the citation set is non-empty for every
resolved applicability and that the check fires when a citation is removed") has the identical
shape of problem one level up.

**Why it happens:** The real data this phase must read is, today, uniformly one value. Any test
asserting "the resolver returns `APPLICABILITY_UNRESOLVED` over the real EMS data" is true both of a
correct resolver and of a resolver that ignores its input entirely.

**How to avoid:** Build at least one throwaway-git-repository fixture (the
`tests/test_demo1a_readonly_proof.py::_throwaway_git` precedent, or an equivalent the plan
constructs fresh) carrying a synthetic commit whose applicability-rule JSON has a **non-null**
`not_applicable_rule` your resolver's interpreter recognises, and drive the resolver end to end
against that synthetic commit to prove it can reach `NOT_APPLICABLE` (or `APPLICABLE`) at all. Pair
every "resolves" test with a planted-removal negative leg per D22-06.

**Warning signs:** Every test in the new module passes, but none of them constructs its own git
tree or JSON fixture -- they all read `../ems` directly. That is the vacuity trap.

### Pitfall 2: The repository-wide `applicability_state` token match is broader than the DEMO-1A-specific sweep

**What goes wrong:** Two independent gates ban the literal substring `applicability_state`:
`tests/test_demo1a_reconciliation.py::test_no_demo1a_module_carries_a_phase_fifteen_signature_token`
(scoped to `src/hayes_verify/demo1a_*.py` only), and, more dangerously,
`src/hayes_verify/demo0_component_discovery.py`'s own live `ComponentDeclaration` for `spec_item=3`
("onboarding/current-policy applicability"), whose `signature_kind="source_token"`,
`token="applicability_state"` and `token_dirs=("src/hayes_verify",)` (line 225-226, read this
session) scans **every** file under `src/hayes_verify`, not only `demo1a_*.py` ones, excluding only
`orchestration.py` and `pilots/orchestration.py` by name. A new module anywhere under
`src/hayes_verify` that contains the exact lowercase substring `applicability_state` -- in a
docstring, a comment, a variable name, anywhere -- silently reclassifies that DEMO-0 component's
discovery result, exactly the failure this repository's own memory records for Phase 15
(`generated-dir-artifacts-cannot-classify-candidate.md`'s sibling finding,
`phase-15-discovery-token-collision.md`).

**Why it happens:** The token match is a bare, case-sensitive `token in text` substring check with
no word-boundary logic (confirmed by reading `_resolve_source_token` this session); it does not
distinguish "the literal five-word phrase" from an incidental substring occurrence.

**How to avoid:** Before naming anything in the new module, grep the exact proposed text (module
docstring, every identifier, every string literal) for the five banned substrings
(`applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`,
`live_evaluat`), case-sensitively, and separately confirm none of the proposed schema-adjacent field
names accidentally contains `result` or `evidence` as a substring (irrelevant here since no new
schema `$id` is created, but worth checking any new Python constant name for hygiene). The
candidate name this research proposes, `demo1a_applicability_resolution.py`, was checked this way:
it contains none of the five tokens (`resolution` does not contain `result` as a contiguous
substring: `r-e-s-o-l-u-t-i-o-n` diverges from `r-e-s-u-l-t` after the third character).

### Pitfall 3: The DEMO-1A module-count pin needs a matching move, every time

**What goes wrong:** `tests/test_demo1a_phase_governance.py::test_every_shipped_demo1a_module_is_reached_by_the_scanner`
pins `len(module_paths) == 7` today (measured this session; the set is `demo1a_git_reader.py`,
`demo1a_reconciliation.py`, `demo1a_readonly_proof.py`, `demo1a_adoption_manifest.py`,
`demo1a_contracts.py`, `demo1a_profile_consumption_gate.py`, `demo1a_checkpoint_ancestry.py`).
Plans 21-01, 21-02 and 21-06 each had to move this pin by one when they added a module. A phase 22
plan adding one new `demo1a_*.py` module must add its filename to `expected_modules` and change the
assertion to `== 8`, or the phase governance test fails on an otherwise-correct module.

**Why it happens:** The pin is an equality assertion by design (a strict superset check would let a
module silently go unreached), so every new module is a mandatory, deliberate edit to this one test.

**How to avoid:** Treat this edit as part of the same task that adds the new module, not an
afterthought; the CONTEXT.md-adjacent precedent (Phase 21) always did it in the same commit as the
module it was pinning.

### Pitfall 4: `../ems`'s working tree is genuinely dirty right now (116 paths), and it changes over time

**What goes wrong:** `git --no-optional-locks status --porcelain` against `../ems`, run this
session, reports 116 dirty paths -- confirmed identical to the 21-DECISION-RECORD.md D1 measurement,
so nothing has moved since Phase 21's checkpoint, but this is a live, mutable worktree an engineer
elsewhere may still be editing. None of the four EMS applicability-related source paths this phase
cites are currently among the 116 dirty paths (confirmed this session via a scoped status read), so
today a live-tree read and a pinned-commit read would agree for these specific files -- but that
agreement is incidental, not structural, and is exactly the drift D22-01 exists to make impossible
to depend on.

**Why it happens:** `../ems` is someone else's actively-developed repository, not a frozen fixture.

**How to avoid:** Never call anything in `demo0_git_reader` (the live-working-tree reader) from the
new module, even "just to compare." The adapter must derive every fact from
`demo1a_git_reader.walk_blobs`/`read_blob_bytes` at the pinned commit only, so a future divergence
in `../ems`'s working tree cannot silently change this phase's answer.

### Pitfall 5: There is currently no committed source of per-target classification facts anywhere in this milestone

**What goes wrong:** The EMS applicability-rule document's `classification_prerequisites` (eight
fields: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`,
`service_criticality`, `data_classification`) describe facts about the **target repository** the
rule would need in order to ever resolve `APPLICABLE` or `NOT_APPLICABLE`. The already-shipped,
checkpoint-approved `schemas/demo1a_target_contract.schema.json` (read in full this session) carries
exactly `schema_version`, `contract_kind`, `authority_domain`, `target_id`, and
`repository.{repository_kind, repository_name, commit_sha}` -- no classification field anywhere,
and `additionalProperties: false` at every level forbids adding one informally. An executor tempted
to "just add the classification facts to the target contract so applicability can resolve" would be
editing a frozen, developer-approved Phase 21 contract, which is out of this phase's scope and out
of the closed-surfaces list.

**Why it happens:** The gap is structural, not an oversight this phase can fix: nothing between
Phase 20 and Phase 24 in the current ROADMAP defines where target classification facts would come
from.

**How to avoid:** Do not attempt to invent a classification-facts channel in this phase. Build the
resolver so that "classification prerequisites are absent" is itself one more fail-closed path
(folding into `APPLICABILITY_UNRESOLVED`), and record the gap as an open question for the developer
rather than as a defect to route around (see Open Questions).

### Pitfall 6: A new `demo1a_*.py` module needs its own governance-sweep coverage or an inherited one

**What goes wrong:** `tests/test_demo1a_phase21_governance.py` exists specifically because
`tests/test_demo1a_phase_governance.py`'s own interpreter/runner sweep (`_TEST_GLOB`/`_MODULE_GLOB`
= `test_demo1a_*.py` / `demo1a_*.py`) reaches every `demo1a_*` test and module file regardless of
phase, but does **not** reach a given phase's own `.planning/phases/NN-*/NN-*.md` planning
documents -- each phase has needed its own narrow interpreter-sweep test file for its own planning
prose (the 21-05 precedent). A Phase 22 plan that writes `.planning/phases/22-*/22-*.md` documents
containing an accidental bare-interpreter or bare-runner invocation has no existing gate catching it
until such a file is added, unless the plan does the override-17-style manual one-liner check by
hand at each document-writing step (as this research document did).

**Why it happens:** Each phase's planning documents are a new, ungated file set until that phase
explicitly extends coverage to them.

**How to avoid:** Either add a `tests/test_demo1a_phase22_governance.py` analogous to Phase 21's, or
have every plan run the equivalent hand check after writing any `22-*.md` document, and say
explicitly which approach was chosen.

## Code Examples

### The measured, unmodified classification result (illustrative reproduction of this session's finding)

```python
# Source: this session's own measurement (composes demo1a_git_reader and demo0_source_classifier,
# both read this session, neither edited).
from hayes_verify import demo0_source_classifier as c

for path in (
    "registry/control_catalog.yaml",
    "registry/wave2d/scope.json",
    "registry/control_scope_registry.yaml",
    "registry/archive_assessment_applicability_authority.json",
):
    result = c.classify_source(
        exists=True, tracked=True, modified=False, ignored=False,
        draft_named=c.is_draft_named(path), read_failed=False,
    )
    # every one of the four returns {"classification": "PUBLISHED",
    #                                 "reason": "SOURCE_COMMITTED_AND_CLEAN", ...}
```

### The exact citation shape to emit (from the already-shipped $defs entry)

```json
// Source: schemas/demo1a_contract_defs.schema.json, $defs.applicability_rule_citation
// (read in full this session). additionalProperties: false -- exactly these three keys.
{
  "ems_commit": "62a8955dc28d9458cd1167fad314926e057c31fc",
  "path": "registry/archive_assessment_applicability_authority.json",
  "blob": "26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b"
}
```

Both the `ems_commit` and `blob` values above are measured this session (`git ls-tree` against
`../ems` at the pinned commit, cross-checked against `demo1a_git_reader.walk_blobs`'s own output --
both returned the identical blob id). They are real, committed values, not synthetic placeholders;
a test asserting this exact triple is asserting a fact about the real pinned commit, not a fixture.

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|---------------|--------|
| DEMO-0's own applicability condition (Phase 16's condition 2, `_evaluate_applicability_condition`) reads EMS's live working tree via `demo0_git_reader` | Phase 22 must read the EMS pinned commit's committed objects only, via `demo1a_git_reader` | This phase (D22-01) | The two mechanisms will currently agree in outcome (both would classify the four sources `PUBLISHED`/admitted) because `../ems`'s working tree happens to be clean for these specific paths right now -- but Phase 22's mechanism is the only one immune to future drift |
| No standalone applicability resolver exists in `src/` (confirmed by CONTEXT.md and re-confirmed this session -- the closest thing, `demo0_control_support_matrix._evaluate_applicability_condition`, answers a different question: whether Hayes' own reconciliation authority is settled, not whether a control applies to an external target) | This phase creates the first one | This phase | New capability, not a replacement of an existing one |

**Not deprecated, just newly relevant:** `demo1a_git_reader`'s deliberate genericity over
`repository_root` (documented in its own module docstring as a difference from its copy source,
`stream_git_object_provider.py`) was built for reading `origin/main` inside *this* repository in
Phase 20. This phase is the first to exploit it against a **second, external repository root**
(`../ems`), and this session's direct measurement confirms that works with zero code change.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | `applicability_rule_citations` should be non-empty for *every* resolution the resolver returns (including a genuinely `APPLICABILITY_UNRESOLVED` one caused by the admitted source's own content, not by a refused/unadmitted source), not only for a `NOT_APPLICABLE` outcome as the shipped schema's `allOf` conditional strictly requires | "Fail-closed vocabulary" reasoning in Architecture Patterns / Summary point 3 | If wrong, the resolver may under-cite (schema-valid but not meeting D22-06's plain "every resolved applicability" wording) or the planner may over-build citation plumbing the schema does not actually gate. This is a genuine judgment call this research surfaces rather than resolves -- recommend confirming with the developer or resolving it explicitly in planning, since it changes what the non-vacuity test in D22-06 must assert against |
| A2 | `registry/control_catalog.yaml`'s `classification_status` field should NOT gate applicability resolution (Recommendation A1 in "What effective applicability means", i.e., consult `archive_assessment_applicability_authority.json` alone) | Architecture Patterns / "What effective applicability means" | If wrong (i.e., if the developer wants DEMO-0's own PROVISIONAL-status caution folded into Phase 22's resolver too), the practical output does not change today (both readings converge on `APPLICABILITY_UNRESOLVED` for all 80 controls, since the catalog is uniformly `PROVISIONAL`), but the citation set the resolver emits, and its future behaviour once EMS approves the catalog, would differ |
| A3 | The resolver should be parameterized per `control_id`, returning one resolution per (target, control) pair, rather than one whole-document verdict | Summary / Architecture Patterns | Sourced from ROADMAP's own Phase 23 dependency note ("the applicability resolver feeds the profile's condition 2") and PROFILE-01's "per-control condition map" wording -- reasonably strong textual support, but not something this phase's own requirements state in so many words |
| A4 | The proposed module name `demo1a_applicability_resolution.py` is an acceptable choice, not merely a non-colliding one | "Naming under the token ban" / Pitfall 2 | Verified non-colliding against every currently-known banned token and discovery signature this session, but the planner or a later reviewer may still prefer a different name; the collision check, not the specific name, is the load-bearing part of this recommendation |

**If this table is empty:** N/A -- see rows above.

## Open Questions

1. **Where would target-classification facts (the EMS document's eight `classification_prerequisites`) ever come from in this milestone?**
   - What we know: the target contract schema (frozen, Phase 21) carries none; nothing in Phases
     20-21's shipped surface supplies them; the EMS document itself only ever supplies the
     *prerequisite list*, never values for a specific external target.
   - What's unclear: whether this is a permanent, accepted gap for v4.0 (every control stays
     `APPLICABILITY_UNRESOLVED` for the life of this milestone, which is consistent with the
     charter's fixtures-only, never-infer posture) or whether a later phase (23, or an amendment to
     21's contracts) is expected to add such a channel.
   - Recommendation: state this plainly to the developer rather than have Phase 22 or Phase 23
     invent a channel unasked. This is very likely deliberate -- consistent with DEMO-1A's own
     charter -- but it should be confirmed, not assumed silently.

2. **Should the resolver also consult `registry/control_catalog.yaml`'s `classification_status`, in addition to the applicability-authority document?**
   - What we know: DEMO-0's own condition 2 does (folding a `PROVISIONAL` catalog status into its
     own `NOT_DEMONSTRATED` outcome). Phase 22 is not bound to replicate DEMO-0's own logic (D22-05
     establishes Phase 22 reaches its own conclusions rather than extending a prior ruling), and the
     applicability-authority document is itself the EMS-designated authority specifically for this
     question (its own `document_id` is `EMS-ARCHIVE-ASSESSMENT-APPLICABILITY-AUTHORITY`).
   - What's unclear: whether the developer wants the extra caution folded in regardless.
   - Recommendation: Recommendation A1 in "What effective applicability means" (consult the
     applicability-authority document alone); flag as Assumption A2 above.

3. **Does `applicability_rule_citations` need to be non-empty for a resolution that is `APPLICABILITY_UNRESOLVED` because the admitted source's own content says so (not because the source was refused)?**
   - What we know: the shipped schema's `allOf` conditional only *requires* `minItems: 1` when
     `outcome == NOT_APPLICABLE`; D22-06's prose says "every resolved applicability."
   - What's unclear: whether "resolved" in D22-06 means "the resolver reached and returned an
     answer" (in which case an `UNRESOLVED` answer caused by reading a real, admitted source should
     still cite it) or "resolved to `APPLICABLE`/`NOT_APPLICABLE` specifically."
   - Recommendation: build to the stricter reading (cite whenever a source was actually read and
     consulted, regardless of the terminal state) since it is a strict superset of the schema's own
     requirement and directly serves the phase's audit purpose ("cite the rule sources they were
     derived from"); confirm with the developer if the planner disagrees.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|--------------|-----------|---------|----------|
| `../ems` working copy, read-only | Every fact this phase derives | Yes -- confirmed present at `C:\temp\standars\ems`, HEAD `62a8955dc28d9458cd1167fad314926e057c31fc` (matches the D1-confirmed pin exactly) | branch `feature/ems-aa3-archive-applicability-authority`, 116 dirty paths (none among the four cited source paths) | None needed -- present and correct |
| Bound Python interpreter (`./.venv/Scripts/python.exe`) | All commands in this phase | Yes, confirmed this session | project venv | N/A -- CLAUDE.md forbids a fallback (bare `python` resolves the wrong repository) |
| `PyYAML` | Parsing `registry/control_catalog.yaml` if adopted | Yes, `6.0.3` installed, confirmed by import this session | `>=6.0,<7` declared | N/A |
| `jsonschema` | Only if the planner adds schema-level citation assertions | Yes, declared `>=4.23,<5` | -- | N/A |

**Missing dependencies with no fallback:** none.

**Missing dependencies with fallback:** none.

## Validation Architecture

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 (confirmed this session) |
| Config file | `pyproject.toml`, `[tool.pytest.ini_options]` |
| Quick run command | bound-interpreter pytest, module-scoped invocation with the project's netblock plugin, over the new test module alone |
| Full suite command | the project's declared `test_command` in `.planning/config.json` (bound interpreter, `-q --tb=short`, netblock plugin, no path filter) |

Per this repository's rule about paraphrasing runnable commands in a `22-*.md` document, exact
command lines are intentionally not reproduced here; they follow the same bound-interpreter,
netblock-plugin, no-`--basetemp` shape every other Phase 21/22 document uses, scoped to whichever
test file(s) a given check needs.

### Phase Requirements -> Test Map

| Req ID | Behavior | Test Type | Automated Command (paraphrased) | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| APPLIC-01 | The adapter classifies the four (or however many the plan settles on) EMS source paths `PUBLISHED`/admitted from pinned-commit facts alone, and a synthetic modified/untracked/ignored variant classifies `CANDIDATE`/`UNRESOLVED` | unit | bound-interpreter pytest over the new test module | Not yet -- Wave 0 |
| APPLIC-01 | A source read via the new adapter is proven never to depend on `../ems`'s live working-tree state (e.g., a test double or throwaway repo whose working tree is dirtied has no effect on the pinned-commit read) | unit | same file | Not yet -- Wave 0 |
| APPLIC-02 | Over the real pinned commit, every one of the 80 real controls resolves `APPLICABILITY_UNRESOLVED`, never `NOT_APPLICABLE`, never a supported-shaped token | unit (integration-flavoured, reads real `../ems`) | same file | Not yet -- Wave 0 |
| APPLIC-02 | A synthetic/throwaway commit whose rule genuinely resolves proves the resolver's `APPLICABLE`/`NOT_APPLICABLE` branches are reachable (the non-vacuity leg Pitfall 1 requires) | unit | same file, throwaway-git fixture | Not yet -- Wave 0 |
| APPLIC-02 | An unrecognised `not_applicable_rule` shape refuses (returns `APPLICABILITY_UNRESOLVED`/a named code) rather than raising or guessing | unit | same file | Not yet -- Wave 0 |
| APPLIC-03 | Every returned resolution's citation list matches the exact `{ems_commit, path, blob}` shape and validates against `$defs.applicability_rule_citation` | unit | same file | Not yet -- Wave 0 |
| APPLIC-03 | A planted-removal negative leg: with a citation stripped from a resolution, the D22-06 non-vacuity check fires | unit | same file | Not yet -- Wave 0 |

### Sampling Rate

- **Per task commit:** the new test module alone, bound interpreter, netblock plugin.
- **Per wave merge:** the DEMO-0 regression (`tests/test_demo0_*.py` plus
  `tests/test_portfolio_enforced_claim_gate.py`), backgrounded, per binding override 6.
- **Phase gate:** the full `tests/test_demo1a_*.py` glob, backgrounded, green before
  `/gsd-verify-work`.

### Wave 0 Gaps

- [ ] `tests/test_demo1a_applicability_resolution.py` (or the planner's chosen name) -- covers
      APPLIC-01/02/03; does not exist yet.
- [ ] A throwaway-git fixture helper for the non-vacuity leg (Pitfall 1) -- either reuse
      `tests/test_demo1a_readonly_proof.py::_throwaway_git` by import, or build an equivalent scoped
      to this module's own tests; does not exist for this module's purpose yet.
- [ ] `tests/test_demo1a_phase_governance.py`'s module-count pin move from 7 to 8 (Pitfall 3) --
      not a new test, but a mandatory edit accompanying the new module.
- [ ] A decision on Pitfall 6 (a `test_demo1a_phase22_governance.py` file, or a manual per-document
      check) -- not built yet either way.

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-------------------|
| V1 Architecture | Yes | The trust-boundary discipline this phase inherits: EMS's committed objects are the only admissible authority; a candidate/working-tree source is refused by construction (AUTH-02, reused) |
| V5 Input Validation | Yes | Every EMS-sourced value (path strings, JSON/YAML content, control IDs) is treated as untrusted external input; parse failures must become `read_failed`/a refusal code, never an uncaught exception or a silently-substituted default |
| V6 Cryptography | No new surface | Blob-id comparison is Git's own SHA-1 object naming, already validated by the existing `OBJECT_NAME_PATTERN`/`_require_object_name` guards in `demo1a_git_reader`; this phase adds no new hashing or crypto |
| V12 File and Resources | Yes (narrow) | All file access is committed-object reads through the allowlisted, closed `demo1a_git_reader` surface; no new filesystem path is opened directly by this phase's own code |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|----------------------|
| A candidate or working-tree EMS file silently admitted as authority (the exact failure D22-01 exists to prevent) | Spoofing | The adapter derives every fact from `demo1a_git_reader.walk_blobs`/`read_blob_bytes` at the pinned commit only; never call `demo0_git_reader`'s live-tree functions from the new module. A named test should assert the new module imports no `demo0_git_reader` symbol (an import-closure check, following the precedent named in ACQUIRE-02's own requirement text elsewhere in this milestone) |
| Applicability silently defaulting to `NOT_APPLICABLE` or a supported-shaped token on missing/unresolvable input (APPLIC-02's own named threat) | Tampering / Repudiation | The closed, ordered resolution-code tuple with a terminal `APPLICABILITY_UNRESOLVED` state, and the non-bool/absent-fact fail-closed row-0 pattern `classify_source` already uses, replicated in the new interpreter for EMS content fields |
| A resolution asserting rule provenance it cannot back with a real, resolvable citation | Repudiation | D22-06's own non-vacuity test: every citation must resolve to its named blob (mirroring `demo1a_reconciliation.citation_resolution_problems`'s pattern of re-reading the cited `commit:path` and comparing blobs, though that function itself is a closed surface and must not be imported or edited) |
| A malformed or attacker-influenced `ems_commit`/`repository_root` argument causing a wrong repository to be read, or a crash | Tampering / Denial of Service | `_require_object_name`'s 40-hex-only pattern (already enforced inside `demo1a_git_reader`, unmodified) and `repository_root_confirmed` (also unmodified) both already guard this; the new module must not bypass them by constructing its own subprocess call |

## Sources

### Primary (HIGH confidence -- measured directly this session)

- `../ems` repository, read-only, via `git -C ../ems` inspection commands and via
  `demo1a_git_reader.walk_blobs`/`read_commit` called directly against `repository_root=../ems`:
  HEAD `62a8955dc28d9458cd1167fad314926e057c31fc`, branch
  `feature/ems-aa3-archive-applicability-authority`, 116 dirty working-tree paths, none among the
  four cited source paths.
- `../ems` at the pinned commit: `registry/archive_assessment_applicability_authority.json`
  (blob `26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b`), `registry/control_catalog.yaml` (blob
  `03c9faa44af37860fe268a74bcb4468e8bfd34c4`), `registry/control_scope_registry.yaml` (blob
  `9e896688c58eedd9930f1f5a11acc48d14458934`), `registry/wave2d/scope.json` (blob
  `c91ef2dec124ffdc39f64bde810dd635e4d4a365`) -- every blob id cross-checked between `git ls-tree`
  and `demo1a_git_reader.walk_blobs`, identical both times.
- `../ems` at the pinned commit: `schemas/archive_assessment_applicability_authority.schema.json`,
  read in full -- confirms `default_applicability_result` and `not_applicable_rule` are schema-const
  (`APPLICABILITY_UNRESOLVED` and `null` respectively) for all 80 entries, not merely
  coincidentally uniform in the current data.
  `src/hayes_verify/demo0_source_classifier.py`, read in full this session, unmodified.
- `src/hayes_verify/demo1a_git_reader.py`, read in full this session, unmodified; its `walk_blobs`
  proven this session to read `../ems` correctly with zero code change.
- `src/hayes_verify/demo0_control_support_matrix.py` (`_load_ems_source`,
  `_evaluate_applicability_condition`, `PUBLISHED_EMS_SOURCE_PATHS`, constants), read this session --
  the structural precedent D22-01 names, and the source of the `_SETTLED_CLASSIFICATION_STATUS`
  finding (control_catalog.yaml is uniformly `PROVISIONAL`, never `APPROVED`, at this commit).
- `src/hayes_verify/demo1a_profile_consumption_gate.py` (`REFUSAL_CODES`,
  `CAPABILITY_CONTROL_GATES`, `ProfileConsumptionPreconditionError`,
  `profile_consumption_refusal`, `require_consumable_profile`), read this session -- the D22-04
  structural model.
- `src/hayes_verify/demo1a_reconciliation.py`, citation-building code and
  `citation_resolution_problems`, read (grep + targeted reads) this session -- confirms the `role`
  field this module's own citations carry, which the target shape does not.
- `schemas/demo1a_contract_defs.schema.json`, `schemas/demo1a_assessment_package.schema.json`,
  `schemas/demo1a_supported_control_profile.schema.json`, `schemas/demo1a_target_contract.schema.json`,
  all read in full this session.
- `src/hayes_verify/demo0_component_discovery.py`, `spec_item=3` declaration and
  `_resolve_source_token`, read this session -- confirms the repository-wide, case-sensitive
  substring hazard in Pitfall 2.
- `tests/test_demo1a_phase_governance.py`, read this session -- module-count pin currently at 7,
  glob patterns `test_demo1a_*.py`/`demo1a_*.py`.
- `.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md` (Phase 22 and Phase 23 sections),
  `.planning/phases/21-contracts-the-contracts-review-gate/21-DECISION-RECORD.md`,
  `21-CHECKPOINT-CONTRACTS-REVIEW.md`, `21-01-PLAN.md`, all read this session.
- `pyproject.toml`, `PyYAML`/`jsonschema` versions confirmed by direct import this session.

### Secondary (MEDIUM confidence)

- None used -- every claim above traces to a direct read or tool call this session, or to the
  22-CONTEXT.md agent-decision record (reproduced verbatim, not independently re-derived).

### Tertiary (LOW confidence)

- None.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH -- no new dependency; every reused module read in full this session.
- Architecture (adapter shape, citation shape, refusal-code model): HIGH for what is measured
  (blob ids, schema shapes, classifier behaviour); MEDIUM for the specific module/function names
  proposed, which are recommendations subject to planner judgment, not settled facts.
- The applicability-document finding (Summary point 2 / Pitfall 1): HIGH -- schema-enforced, not
  merely data-coincidental, confirmed by reading both the data file and its own JSON Schema.
- Open questions (target classification channel, citation-vacuity threshold): genuinely open;
  flagged as such rather than resolved by assumption.

**Research date:** 2026-09-17
**Valid until:** Until `../ems`'s pinned commit or the developer-confirmed pin changes, or until
Phase 21's contracts are amended -- whichever comes first. The core finding (100% of the 80 controls
`APPLICABILITY_UNRESOLVED` at this exact commit) is commit-specific and must be re-measured if the
pin ever moves.
