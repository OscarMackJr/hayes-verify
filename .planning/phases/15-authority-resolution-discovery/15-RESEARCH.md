# Phase 15: Authority Resolution & Discovery - Research

**Researched:** 2026-09-09
**Domain:** Read-only cross-repository git forensics, publication-state classification, fail-closed
population validation, signature-based component discovery — all inside an existing, heavily
pattern-governed Python 3.12 repository. No new external technology is introduced.
**Confidence:** HIGH for stack/reuse-pattern findings (all measured directly against this tree's own
code and tests); MEDIUM for the EMS-side field semantics (read from EMS source files, not EMS's own
documentation); LOW/flagged-ASSUMED nowhere — every claim below is either a direct code read, a
direct `git`/`grep` measurement, or explicitly marked as this document's own proposal for the
planner to adopt or reject.

## Summary

Phase 15 builds four small, pure, well-precedented artifacts on top of code this repository already
has three working examples of: a hardened read-only git reader (`stream_git_object_provider.py`,
`aa4_git_object_provider.py`), a declare-then-discover-then-pin `==` comparison
(`_discovery_drift` in `tests/test_portfolio_enforced_claim_gate.py`), and a mutation-kill harness
proving a gate's own killing power rather than counting fixture forms
(`tests/test_governance_gate_mutation_kills.py`, built by plan `14-14`). No new package is required
anywhere in this phase — `jsonschema>=4.23,<5` is already a project dependency, used only inside
`tests/`, never imported by `src/hayes_verify/` (measured: zero `import jsonschema` hits under
`src/`). The four locked-decision groups (dual-read git access, publication classification with a
fourth `UNRESOLVED` state, mutation-proved population gate, signature-based component discovery)
each map onto one of these three house patterns directly; the work is composition and scoping, not
invention.

Two genuine open engineering questions remain for the planner to resolve, both flagged below rather
than answered: (1) several of the spec's 17 Hayes components have **more than one** plausible
current-tree path (`orchestration.py` vs `aa4_run_orchestration.py` vs `pilots/orchestration.py`;
`portfolio_certification_gate.py` vs the readiness-declaration doc vs the per-stream
`*_certification.json` files) — the signature declared for each must be precise enough to resolve
the ambiguity, or the discovery pin will bind to the wrong one; and (2) one component, "AA4 live
evaluator", was searched for by every plausible filename stem this session and **genuinely found
nothing** — this is very likely the first of the 17 to land `absent` in AUTH-04's inventory, and the
plan should expect and accept that rather than treat it as a search failure.

**Primary recommendation:** Copy `stream_git_object_provider.py`'s three-control shape
(verb allowlist checked before `subprocess.run`, `ALLOWED_GIT_ENV_NAMES` rebuild,
`repository_root_confirmed` defence-in-depth) into a new `demo0_git_reader.py` with a six-verb
allowlist (`status`, `tag`, `describe`, `rev-parse`, `for-each-ref` or a plain `branch
--show-current`, `show`) and a caller-supplied `repository_root` so one module reads both Hayes and
`../ems`; build the population gate and the four-state classifier as pure functions taking parsed
data (never a live git call) so the D15-08 mutation harness can drive them without subprocess
overhead; and follow `_discovery_drift`'s declare/discover/pin shape verbatim for D15-15, adapted
from a stem-glob comparison to a per-component signature-match comparison.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Git identity resolution (commit/branch/tag/dirty-count, both repos) | Data/Storage-adjacent (git-as-datastore) | — | Read-only shell to `git`, no HTTP, no DB; the "storage" here is each repository's own object store |
| EMS blob read (`git show <commit>:<path>`) | Data/Storage-adjacent | — | Same as above — reads committed objects, never the working tree, for authority |
| Working-tree candidate read (`../ems` file read) | Data/Storage-adjacent | — | Explicitly untrusted per D15-01; read for comparison only, never for authority |
| Publication classification (PUBLISHED/CANDIDATE/ACTIVATED/UNRESOLVED) | Backend/business-logic (pure function) | — | Takes git facts + path predicates as input, no I/O of its own |
| 80-control population gate | Backend/business-logic (pure function) | — | Takes parsed catalog dict as input; the parse/read is a separate I/O step |
| Component discovery (signature search) | Backend/business-logic + filesystem-adjacent | — | Searches the tree for a declared signature; pure given a file-listing input, impure at the outer call that lists the tree |
| Authority record assembly (`demo_0_authority_record.json`) | Backend/business-logic → generated artifact | — | Composes the above pure outputs into one JSON document; no network, no external service |
| Test/mutation harness | Test tier only | — | Never reachable from `src/`; this phase's tooling lives entirely under `src/hayes_verify/demo0_*.py` (production) and `tests/` (proof) |

There is no browser, SSR, or CDN tier in this phase — DEMO-0 produces JSON and Markdown artifacts
consumed by later phases and eventually a UI that does not exist yet (spec §2: "The user interface
SHALL eventually consume these authorities; it SHALL NOT become a third policy engine").

## Project Constraints (from CLAUDE.md)

- **Interpreter binding (T-1-28):** every command in every plan must invoke
  `./.venv/Scripts/python.exe`, never bare `python`. Confirmed this session:
  `./.venv/Scripts/python.exe --version` → `Python 3.12.10`, resolves to this repository's own
  venv.
- **Protected worktree (T-1-11):** no `git clean`/`reset`/`stash`/`checkout --`, no `ruff check
  --fix`, no repo-wide `ruff check src tests`. Lint only files a task edits.
- **Threat-model rule:** every `mitigate` row in this phase's plans must name an executable check
  (a test function name, a schema constraint, or a runnable command) or carry `accept`. This
  research names the specific test functions the planner should cite for every locked decision
  below — see § Decision-by-Decision Implementation Guidance.
- **Scope fence:** no live run, no evidence acquisition, no result persistence, no GitHub App use,
  no workflow dispatch, no push/merge/binding activation, in any phase of this milestone. Every
  success criterion must be checkable by fixture test, code inspection, or written record. Nothing
  in this phase's proposed design requires any of those.
- **Human checkpoints:** none are anticipated in this phase's plans (no `checkpoint:human-verify`
  gate is implied by any of the 15 locked decisions or the four success criteria). If the planner
  introduces one, it must follow CLAUDE.md's rules verbatim (never auto-approved, never
  agent-ruled).

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

**EMS read mode — working tree vs committed objects**

- **D15-01: Dual read, blob is authority.** Every EMS source is read twice — the pinned blob via
  `git show <resolved_commit>:<path>`, and the working-tree file. Authority *always* comes from the
  blob. Tree content is recorded as `CANDIDATE` and never trusted as authority.
- **D15-02: Blob/tree divergence blocks per-row, not per-run.** Any matrix row whose authority chain
  touches a path where blob and tree disagree gets `demo_eligible = false` with an exact
  `blocking_reason` naming the path and the divergence. The run continues and the ledger is still
  produced.
- **D15-03: New git reader, copy-and-scope.** A new `demo0` git reader copies the hardening pattern
  from `src/hayes_verify/stream_git_object_provider.py` — verb allowlist checked *before*
  `subprocess.run`, argument-injection fence, no write verbs — with its own allowlist and a
  caller-supplied repository root.
- **D15-04: EMS commit drift is resolved, recorded, and flagged — not refused.** Resolve whatever
  `../ems` HEAD actually is via spec §3's source order, record it as the authority, and emit an
  explicit drift field naming both the recorded pin (`62a8955dc2`) and the resolved commit.

**The 80-control population source**

- **D15-05: Primary plus corroborator.** `../ems/registry/control_catalog.yaml` is the primary
  population authority. `../ems/registry/wave2d/scope.json` corroborates. Disagreement on the exact
  ID set is `DEMO_0_STATUS = BLOCKED` with an exact reason.
- **D15-06: `PUBLISHED` is a git fact. Content-declared status is a separate field.** A committed,
  clean object is `PUBLISHED`. EMS-side `classification_status` (e.g. `PROVISIONAL` on
  `control_catalog.yaml`, `APPROVED` on `control_scope_registry.yaml`) is recorded as its own
  distinctly-named field on every row citing that source. Phase 16 decides what `PROVISIONAL` does
  to eligibility; Phase 15 only records the fact.
- **D15-07: Draft-naming demotes to `CANDIDATE`, overriding the git rule.** AUTH-02 names three
  `CANDIDATE` triggers — uncommitted, untracked, or draft-named. The matcher must catch both
  `_draft` and `.draft` forms. Exactly one file collides today:
  `../ems/config/license_compliance_policy.draft.yaml` (tracked and clean, so `PUBLISHED` by git,
  but draft-named, so `CANDIDATE` by this rule). Pin that filename by name in the test.
- **D15-08: The population gate is proved by mutation kill over the real catalog.** Take the real
  `control_catalog.yaml`, apply programmatic mutants — drop an ID, duplicate one, drop
  `EMS-CTRL-001`, drop `EMS-CTRL-080`, empty the `controls` list, remove the `controls` key, corrupt
  the YAML — and assert each kills the gate with its own exact reason. Field-absence and
  field-emptiness are mutation operators, not just wrong values.

**`ACTIVATED` semantics and source classification**

- **D15-09: `ACTIVATED` is defined, and provably unoccupied.** Define it as "a source whose
  authority has been activated by a published activation record." Record in writing that no such
  published record exists today, backed by a named test asserting the `ACTIVATED` partition is
  empty.
- **D15-10: Those two untracked EMS files are AUTH-02's RED fixture.**
  `../ems/registry/real_repository_onboarding_pilot_authority.json` and
  `../ems/registry/real_repository_onboarding_pilot_execution_prerequisites.json` are the real
  candidate sources AUTH-02's mandated RED observation uses.
- **D15-11: A deliberate fourth state, `UNRESOLVED`, blocking per-row.** A cited source path fitting
  none of `PUBLISHED`/`CANDIDATE`/`ACTIVATED` — gitignored, fetched via read-only GitHub, or simply
  absent — is `UNRESOLVED` and blocks `demo_eligible` for every row citing it. This is a fourth
  state added to a three-state requirement; write the addition down, citing plan `13-02`'s
  enforcement-kind classifier as precedent.

**Tooling and output home**

- **D15-12: `src/hayes_verify/demo0_*.py`, and the enforced-claim gate is widened to cover it.**
  `tests/test_lint_line_length_regression.py` auto-enrolls new `src/`/`tests/` `.py` files with no
  action needed. `tests/test_portfolio_enforced_claim_gate.py`'s `_SWEPT_MODULE_STEM_GLOBS` (line
  99) must be widened to include `demo0_*.py`, with its drift assertion (line 126) updated in the
  same edit. `scripts/` is rejected (ungated 137-file remainder, would disturb Phase 12's pinned
  floor).
- **D15-13: Phase 15 writes a standalone precursor,
  `generated/demo/demo_0_authority_record.json`.** Complete and self-contained at phase close,
  carrying both repository identities, the EMS branch/tag/dirty-count, the classified source
  ledger, the population-gate result, and the component inventory. Phase 19 reads it to build
  `demo_0_summary.json` fresh.
- **D15-14: The inventory carries the spec's 17 components, not AUTH-04's 14.** Spec §4 lists 17;
  AUTH-04 and ROADMAP SC4 collapse four AA4 entries into one "the AA4 modules". The arithmetic
  checks out (17 − 4 + 1 = 14) — deliberate summarisation, not a dropped item. Expand back to 17 and
  write the reconciliation down.
- **D15-15: Components are found by declared signature, discovered independently, then compared.**
  Each component declares what it *is* (an exported entry point, a schema `$id`, a registry key, a
  module symbol), not where it lives. Discovery searches the tree for that signature
  independently, and the result is pinned `==` against a declared expected path. Agreement is
  `found`; a mismatch is `moved` (both paths recorded); no match is `absent`.

### Claude's Discretion

- **Dirty-path count filtering.** `../ems` has 116 dirty paths, 8 of which are `.pytest-*` scratch
  directories. Planner's call whether AUTH-01's count is raw-116 or filtered, but **whichever it is
  must be stated in the artifact and both numbers recorded**.
- **Read failure vs genuine absence.** A read failure is an `UNRESOLVED`-class condition (D15-11),
  not an `absent` finding — these must not collapse into one state.
- **Full-suite run budget.** Whether Phase 15 needs its own full-suite run. Suite runtime measured
  between 8.5 and 30 minutes in this same tree on the same day. Prefer targeted per-file runs and
  cite standing evidence where possible.

### Deferred Ideas (OUT OF SCOPE)

- What `classification_status: PROVISIONAL` does to `demo_eligible` — Phase 16 (CTRL-03).
- Reconciling the Hayes published/candidate registry split in both directions — Phase 16 (CTRL-05).
- Whether a control-name mismatch between `control_catalog.yaml` and `wave2d/scope.json` is itself a
  finding — available as a bonus signal if Phase 16 wants it, not pursued here.
- Extracting a shared hardened git-reader core — declined for this phase; copy-and-scope
  duplication is accepted, per the milestone's measuring-not-changing thesis.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| AUTH-01 | Both repository identities recorded exactly, resolved from Git, with EMS branch/tag/dirty-count | § Decision-by-Decision Guidance #5 (git reader verb table); § Code Examples (identity resolution snippet); § Environment Availability (git 2.54.0 confirmed, `../ems` reachable and at the pinned commit right now) |
| AUTH-02 | PUBLISHED/CANDIDATE/ACTIVATED distinguishable everywhere; named test proves CANDIDATE cannot raise `demo_eligible` | § Decision-by-Decision Guidance #6 (four-state decision table); § Architecture Patterns (mutation-kill + RED-first precedent); D15-09/D15-10/D15-11 fixture paths already identified and confirmed present |
| AUTH-03 | 80-control population gate fails closed on every malformed shape, own exact `BLOCKING_REASON` per arm | § Decision-by-Decision Guidance #1 (mutation harness, adapted from `test_governance_gate_mutation_kills.py`); § Don't Hand-Roll |
| AUTH-04 | Current Hayes components discovered by signature, each marked absent where genuinely absent | § Decision-by-Decision Guidance #2 (17-component signature table, with genuine absences already flagged); § Decision-by-Decision Guidance #3 (17-vs-14 reconciliation) |
</phase_requirements>

## Standard Stack

### Core

| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python stdlib `subprocess` | 3.12.10 (project venv) | Shell to `git`, read-only, allowlisted | Already the only mechanism this repository uses for git access; no library wraps git anywhere in this tree |
| Python stdlib `re`, `pathlib`, `json`, `hashlib` | 3.12.10 | Object-name validation, path predicates, JSON parse, blob hashing | Matches `stream_git_object_provider.py` exactly |
| `jsonschema` | 4.26.0 installed (`pyproject.toml` pins `>=4.23,<5`) [VERIFIED: local venv `import jsonschema; jsonschema.__version__`] | Schema validation for `demo_0_authority_record.json` (if a schema is written) | Already a project dependency; used only inside `tests/`, never `src/` — 10+ existing test files import it (`test_aa4_ctrl039_target_binding_schema.py`, `test_aa4_governed_result_schema.py`, etc.) |

**No new package is required by this phase.** Every capability D15-01 through D15-15 needs is
already available via the stdlib or `jsonschema`, which is already installed and already the
project's established pattern for schema validation confined to the test tier.

### Supporting

None. This phase's "supporting" layer is entirely this repository's own prior-phase code, reused by
copy-and-scope per D15-03 and precedent, not by import (import would couple a v3.0 module to a
v2.0-pinned, test-governed surface — see § Don't Hand-Roll).

### Alternatives Considered

| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Copy-and-scope the git reader (D15-03) | Extend `stream_git_object_provider.py`'s allowlist to add `status`/`tag`/`branch` | Rejected by the user's own decision: widening a shipped, test-pinned v2.0 allowlist is a weakening TEST-03 forbids. Not re-litigated here. |
| `subprocess.run(["git", ...])` per-call | GitPython or `pygit2` | Rejected: this repo has never imported a git library anywhere (measured: zero hits for `gitpython`/`pygit2` in `pyproject.toml` or any `import git` in `src/`/`tests/`), and every existing hardened reader is a `subprocess` allowlist. Introducing a library here would be the first exception to an established, security-reviewed pattern (CR-02/CR-03) for no functional gain — `subprocess` already does everything AUTH-01 needs. |
| In-process mutation harness (per `test_governance_gate_mutation_kills.py`) | A standalone mutation-testing tool (`mutmut`, `cosmic-ray`) | Rejected: those tools mutate arbitrary AST nodes across a whole module and require their own runner/config; this repo's own harness is narrower, in-house, and already proven twice (Phase 11 wave, Phase 14 wave 14) to catch the exact defect class (a control that passes vacuously). Introducing a new external mutation tool would add a dependency for a job the existing pattern already does, and would not automatically integrate with `apply_mutant`'s module-attribute-swap technique this repo's tests already share. |

**Installation:** None required — no new package.

## Package Legitimacy Audit

**No external packages are installed by this phase.** `jsonschema` is already a pinned dependency
(`pyproject.toml: "jsonschema>=4.23,<5"`) and already present in the venv (`4.26.0`, confirmed by
direct import this session). The Package Legitimacy Gate protocol is not applicable — no `pip
install`/`npm install` step exists in any plan this research proposes.

**Packages removed due to slopcheck verdict:** none — no candidate packages were evaluated, because
none are needed.
**Packages flagged as suspicious:** none.

## Architecture Patterns

### System Architecture Diagram

```
                    ┌─────────────────────────────┐
                    │  Caller (Phase 15's own      │
                    │  test-tier orchestration,    │
                    │  no CLI entry point in this  │
                    │  phase — see D15-13)         │
                    └──────────────┬────────────────┘
                                   │
                 ┌─────────────────┼─────────────────┐
                 ▼                 ▼                 ▼
     ┌───────────────────┐ ┌───────────────┐ ┌──────────────────┐
     │ demo0_git_reader   │ │ demo0_        │ │ demo0_component_ │
     │ (I/O, subprocess   │ │ classifier    │ │ discovery         │
     │ allowlist, D15-03) │ │ (pure fn,     │ │ (filesystem walk  │
     │                    │ │ D15-06/07/09/ │ │ + signature match,│
     │ resolves: HEAD,    │ │ 11)           │ │ D15-15)           │
     │ branch, tag,       │ │               │ │                   │
     │ dirty-count, blob  │ │ takes git     │ │ takes a declared  │
     │ bytes at commit    │ │ facts +       │ │ signature per     │
     │                    │ │ path, returns │ │ component, walks  │
     │ (Hayes repo AND    │ │ PUBLISHED/    │ │ src/ + schemas/,  │
     │ ../ems, same       │ │ CANDIDATE/    │ │ returns found/    │
     │ module, two        │ │ ACTIVATED/    │ │ moved/absent      │
     │ repository_root    │ │ UNRESOLVED    │ │                   │
     │ instances)         │ │               │ │                   │
     └─────────┬──────────┘ └───────┬───────┘ └─────────┬─────────┘
               │                    │                    │
               ▼                    ▼                    │
     ┌────────────────────┐ ┌───────────────┐             │
     │ demo0_population_   │ │ (per-source    │             │
     │ gate (pure fn,      │ │ ledger entry)  │             │
     │ D15-05/08)          │ │                │             │
     │                      │ └───────┬───────┘             │
     │ takes parsed          │        │                    │
     │ catalog.yaml +         │        │                    │
     │ scope.json dicts,       │        │                    │
     │ returns DEMO_0_STATUS +  │        │                    │
     │ BLOCKING_REASON or the   │        │                    │
     │ validated 80-ID set       │        │                    │
     └──────────┬─────────────────┘       │                    │
                │                          │                    │
                └──────────────┬───────────┴────────────────────┘
                               ▼
                 ┌───────────────────────────────┐
                 │ generated/demo/                 │
                 │ demo_0_authority_record.json     │
                 │ (D15-13's precursor artifact --   │
                 │ assembled, not written incrementally) │
                 └───────────────────────────────┘
```

### Recommended Project Structure

```
src/hayes_verify/
├── demo0_git_reader.py         # D15-03: subprocess allowlist, dual-repo capable
├── demo0_source_classifier.py  # D15-06/07/09/11: PUBLISHED/CANDIDATE/ACTIVATED/UNRESOLVED, pure
├── demo0_population_gate.py    # D15-05/08: 80-control gate, pure, mutation-driven
└── demo0_component_discovery.py # D15-15: declare-then-discover-then-pin

schemas/
└── demo0_authority_record.schema.json   # optional but recommended, follows house convention

generated/demo/
└── demo_0_authority_record.json   # D15-13's output, new directory

tests/
├── test_demo0_git_reader.py
├── test_demo0_source_classifier.py
├── test_demo0_population_gate.py
├── test_demo0_component_discovery.py
└── test_demo0_mutation_kills.py    # D15-08's mutation harness, modelled on
                                     # test_governance_gate_mutation_kills.py
```

Four small pure-logic modules plus one I/O module keeps the mutation harness cheap: D15-08 only
needs to drive `demo0_population_gate.py`'s pure functions, never subprocess or the real git binary,
exactly as `test_governance_gate_mutation_kills.py` never shells to git either.

### Pattern 1: Copy-and-scope a hardened git reader

**What:** A new module reproduces the three named controls from
`src/hayes_verify/stream_git_object_provider.py` verbatim (verb allowlist checked before
`subprocess.run`, `ALLOWED_GIT_ENV_NAMES` env rebuild, `GIT_CONFIG_OVERRIDES` passed as `-c` before
the verb, `repository_root_confirmed` defence-in-depth), with its own allowlist scoped to what this
phase actually needs.

**When to use:** Any time a phase needs a git capability outside an existing hardened reader's
allowlist. Established three times already in this repository (`10-08`, `13-02`, `13-08` per
CONTEXT.md; the `aa4_git_object_provider.py` → `stream_git_object_provider.py` lineage is the fourth
and most on-point example, since it is a git-reader-to-git-reader copy specifically).

**Example — the allowlist and confinement check to copy (source:
`src/hayes_verify/stream_git_object_provider.py:92-234`):**
```python
# Source: src/hayes_verify/stream_git_object_provider.py
ALLOWED_GIT_VERBS: Final[frozenset[str]] = frozenset(
    {"cat-file", "rev-parse", "for-each-ref", "merge-base"}
)

def _run_git(verb: str, *args: str, repository_root: Path) -> tuple[int, bytes, str]:
    if verb not in ALLOWED_GIT_VERBS:
        raise UnsupportedGitVerbError(...)
    config_args: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        config_args += ["-c", override]
    cp = subprocess.run(
        ["git", "-C", str(repository_root), *config_args, verb, *args],
        capture_output=True, check=False, env=_git_env(),
        timeout=GIT_SUBPROCESS_TIMEOUT_SECONDS,
    )
    return cp.returncode, cp.stdout, cp.stderr.decode("utf-8", errors="replace")

def repository_root_confirmed(repository_root: Path) -> bool:
    rc, out, _err = _run_git("rev-parse", "--show-toplevel", repository_root=repository_root)
    if rc != 0:
        return False
    reported = out.decode("utf-8", errors="replace").strip()
    if not reported:
        return False
    return Path(reported).resolve() == Path(repository_root).resolve()
```
`demo0_git_reader.py` copies this shape with `ALLOWED_GIT_VERBS` widened to the six verbs D15
needs (see § Decision-by-Decision Guidance #5) and no other structural change.

### Pattern 2: Declare, discover independently, pin `==`, fail on drift both ways

**What:** A constant declares the *expected* set (names, paths, or signatures). A function derives
the *discovered* set live from the tree (a glob, `git ls-files`, or in this phase's case a
signature search). A third function computes `(missing, unexpected) = (expected - discovered,
discovered - expected)` and a test asserts both are empty — never a single `==` on the whole set,
because that collapses "narrowed" and "widened" into one undifferentiated failure message.

**When to use:** Exactly D15-15's shape — components declared by signature, discovered
independently by tree search, pinned by comparison.

**Example (source: `tests/test_portfolio_enforced_claim_gate.py:151-157`):**
```python
# Source: tests/test_portfolio_enforced_claim_gate.py
def _discovery_drift(
    discovered: frozenset[str], expected: frozenset[str]
) -> tuple[frozenset[str], frozenset[str]]:
    """(missing, unexpected) -- expected - discovered and discovered - expected."""
    return (expected - discovered, discovered - expected)
```
For D15-15, adapt this from a stem-set comparison to a per-component result: each of the 17
declared components resolves independently to `found` (discovered path == declared path),
`moved` (discovered path exists but != declared path — both recorded), or `absent` (no match for
the declared signature anywhere in the searched tree). The aggregate test asserts every declared
component resolved to exactly one of the three states, with zero silently skipped — the
"vacuous derivation" guard `_swept_module_files` already demonstrates
(`assert files, "swept module surface derivation found nothing -- vacuous derivation"`).

### Pattern 3: Mutation-kill harness over a real artifact

**What:** A registry of named mutants, each swapping one real function/constant for a broken
replacement via a context manager that restores the original in a `finally`; each mutant names its
own killer test and an exact message substring; a driving test applies every mutant and asserts the
named killer fails with the named substring; a second, mandatory non-vacuity test proves the
unmutated baseline is green before and after the whole sweep and that nothing leaked.

**When to use:** D15-08 exactly. See § Decision-by-Decision Guidance #1 for the concrete mutant
registry this phase needs.

**Example (source: `tests/test_governance_gate_mutation_kills.py:63-77, 124-161`):**
```python
# Source: tests/test_governance_gate_mutation_kills.py
@contextlib.contextmanager
def apply_mutant(module: ModuleType, attribute: str, replacement: Callable):
    """Swap module.attribute for replacement, restoring the original in a finally."""
    original = getattr(module, attribute)
    setattr(module, attribute, replacement)
    try:
        yield
    finally:
        setattr(module, attribute, original)

def run_module_tests(module: ModuleType) -> dict[str, str]:
    """Run every zero-parameter module-level test_* callable in-process; return name->message
    for those that raised. Catches BaseException, not Exception -- pytest's own outcome
    exceptions derive from BaseException."""
    fails: dict[str, str] = {}
    for name, candidate in _module_level_zero_arg_tests(module):
        try:
            candidate()
        except pytest.skip.Exception:
            continue
        except AssertionError as exc:
            fails[name] = str(exc)
        except BaseException as exc:  # noqa: BLE001
            fails[name] = f"{type(exc).__name__}: {exc}"
    return fails
```
This harness is generic over "a module with `test_*` callables" — it is not specific to the fence
gate it was built for. D15-08's plan should write a **new**, phase-15-scoped
`tests/test_demo0_population_gate_mutation_kills.py` reproducing this exact shape (`apply_mutant`,
`run_module_tests`, a `Mutant`/`MutantTarget` dataclass pair, a ledger file), rather than importing
the Phase 14 harness — the two gate surfaces (fence-mask parsing vs. 80-control population
validation) share no code, and importing across an unrelated phase's test file would create the
cross-phase test coupling this repository's own convention (Phase 9→10→11 sweep-and-scope
precedent) deliberately avoids.

### Anti-Patterns to Avoid

- **Importing a prior phase's hardened reader instead of copying it.** `aa4_live_runtime.py` never
  imports `aa4_git_object_provider.py`'s `subprocess`-touching internals directly — the whole point
  of a Protocol-based injection seam plus a separate impure module is that the impure surface stays
  small and auditable. A `demo0_*` module importing `stream_git_object_provider.py`'s internals
  would couple this phase's allowlist to a CONTROL-03-governed constant it does not own.
- **A discovery pin that compares a derivation to itself.** `_swept_module_files` explicitly warns
  against this ("a derivation that compared a derivation to itself would prove nothing" — echoed in
  D10-06's `_discovery_drift` non-vacuity leg design). D15-15's discovery function and its declared
  expectation must be independently authored — the declared 17-component signature table (below)
  should be typed by hand from the spec, never generated from a first pass of the discovery scan.
- **A mutation registry whose non-vacuity leg re-derives its own comparison base.** Plan `13-13`'s
  WR-01/WR-02 finding (STATE.md, Phase 13) records exactly this failure mode: a "total equals sum"
  assertion that used the same derivation on both sides was demonstrated to hold even when the
  underlying split was deliberately broken. D15-08's own count assertions (e.g. "80 unique IDs")
  must be checked against an independent source (the corroborator, `wave2d/scope.json`'s own
  `scope_count: 80`), not against a second read of the same file being validated.
- **Treating a `CANDIDATE` classification as an escape hatch for a source the code cannot parse.**
  D15-11 exists precisely to forbid this: an unparseable or absent source is `UNRESOLVED`, never
  silently demoted to `CANDIDATE`.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Git subprocess invocation with env/config hardening | A fresh `subprocess.run(["git", ...])` call site per function | Copy `stream_git_object_provider.py`'s `_run_git`/`_git_env`/`GIT_CONFIG_OVERRIDES` shape wholesale | Two prior code reviews (CR-02, CR-03) found and closed specific injection vectors (`GIT_DIR` override, `core.fsmonitor` arbitrary-program execution via the allowlisted `status` verb) that a fresh implementation would have to rediscover |
| JSON Schema validation | Hand-written field-presence checks scattered through the classifier/gate modules | `jsonschema.validate` inside the **test tier only** (per this repo's own convention — no `src/` module imports `jsonschema`) | 10+ existing schema test files already do this; a hand-rolled check duplicates what the schema declaration already states declaratively, and risks drifting from the schema file itself |
| Set-difference comparison for a declare/discover pin | A single `discovered == expected` assertion | `_discovery_drift`'s `(missing, unexpected)` tuple shape | A bare `==` produces an unhelpful failure message on any mismatch; the tuple form immediately tells a reader whether the surface narrowed, widened, or both |
| Mutation test harness | A bespoke ad-hoc "break the code and see what happens" script per gate | `apply_mutant`/`run_module_tests`/`Mutant`/`MutantTarget` shape from `test_governance_gate_mutation_kills.py`, re-declared fresh for this phase's target module | This shape already solved GE-03 through GE-08 (fence-blind ledger self-counts, `BaseException` escape, module-list drift, ID-to-name pairing collapse, parametrized-test exclusion) — a fresh script would need to rediscover all five |
| YAML/JSON parse-and-validate for the population source | Manual string scanning of `control_catalog.yaml` for `EMS-CTRL-NNN` patterns | Standard `yaml.safe_load` (already a dependency — check `pyproject.toml`) or `json.loads`, then structural field checks against the parsed dict | Manual regex scanning over YAML text cannot distinguish a commented-out ID from a real one, and is exactly the "asserted in prose" shape CTRL-01 exists to forbid downstream — parse to structured data first |

**Key insight:** every one of this phase's "don't hand-roll" items already has a working,
test-proven implementation somewhere in this same repository. The task is disciplined copying
(never importing across the phase boundary, per D15-03's own argued rationale) plus re-scoping to
this phase's exact six-verb / four-state / mutant-registry needs — not invention.

## Decision-by-Decision Implementation Guidance

This section answers the seven items the orchestrator's prompt named as open questions CONTEXT.md
leaves. Each subsection is written to be directly actionable by the planner.

### 1. The mutation-kill harness (D15-08)

**Reusable harness confirmed to exist:** `tests/test_governance_gate_mutation_kills.py`, built by
plan `14-14` (`.planning/phases/14-v1-0-debt-triage/14-14-SUMMARY.md`,
`14-MUTATION-LEDGER.md`). It is a generic in-process mutation harness (`apply_mutant`,
`run_module_tests`, `Mutant`/`MutantTarget` dataclasses, a Markdown ledger with a five-column
table parsed and pinned `==` against the registry). **It is not importable for reuse across
phases** — it is scoped tightly to four Phase-14-named modules
(`checkpoint_gate`, `debt_closure_gate`, `evidence_contract_gate`, `live_runtime_purity_gate`) and
its own ledger path is a module-level constant pointing at
`.planning/phases/14-v1-0-debt-triage/14-MUTATION-LEDGER.md`. The correct move is to **reproduce
the same shape in a new file**, not extend or import the existing one.

**Concrete design for D15-08's population-gate harness:**

- New file: `tests/test_demo0_population_gate_mutation_kills.py`.
- New ledger: `.planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md`
  (five columns: ID, mutant name, target module/function, killer test, message substring — same
  shape as `14-MUTATION-LEDGER.md`).
- The gate under test (`demo0_population_gate.py`) must take a **parsed dict**, not a file path, so
  `apply_mutant` can swap the loader function rather than needing to write a scratch file to disk on
  every mutation. Load `control_catalog.yaml` once via `yaml.safe_load` at test collection time (or
  inside a fixture), then mutate the resulting Python dict before passing it to the gate function —
  this sidesteps needing a real corrupted-YAML-on-disk fixture for every "wrong shape" mutant.
- **Mutant registry, derived directly from AUTH-03's and SC3's named cases, each an ABSENCE or
  EMPTINESS operator per D15-08's own requirement, not only a wrong-value operator:**

  | ID | Mutant name | Operation on the parsed dict | Expected `BLOCKING_REASON` substring |
  |---|---|---|---|
  | PM-01 | `id_dropped` | Remove one control ID from the list (e.g. `EMS-CTRL-042`) | names the missing ID, `MISSING_CONTROL_IDS` non-empty |
  | PM-02 | `id_duplicated` | Duplicate one control ID | names the duplicate ID, `DUPLICATE_CONTROL_IDS` non-empty |
  | PM-03 | `endpoint_001_missing` | Remove `EMS-CTRL-001` specifically | `EMS_CTRL_001_PRESENT = false` |
  | PM-04 | `endpoint_080_missing` | Remove `EMS-CTRL-080` specifically | `EMS_CTRL_080_PRESENT = false` |
  | PM-05 | `controls_list_emptied` | Replace the `controls` list with `[]` | `DISCOVERED_CONTROL_COUNT = 0`, short population |
  | PM-06 | `controls_key_absent` | Delete the `controls` key from the dict entirely | field-absence, distinct message from PM-05's field-emptiness |
  | PM-07 | `population_too_long` | Append a synthetic 81st ID | long population, count mismatch |
  | PM-08 | `malformed_shape` | Replace the whole parsed value with a non-dict (e.g. a bare list or `None`) | structurally malformed, distinct message from every field-level mutant above |
  | PM-09 | `corroborator_disagrees` | Mutate the `wave2d/scope.json`-derived ID set (not the catalog) to differ by one ID | AUTH-03/D15-05's corroborator-disagreement `BLOCKED` path, distinct from a catalog-only defect |

  Every arm SC3 names verbatim (short population, long population, duplicated ID, missing
  endpoint, malformed catalog) is covered (PM-05/07, PM-07, PM-02, PM-03/04, PM-08); PM-06 and
  PM-09 add the field-absence leg and the corroborator-disagreement leg D15-05/SC3's
  "absence and emptiness of the fields it reads" wording additionally requires.

- **Non-vacuity requirement (mirrors `test_the_mutation_harness_is_not_vacuous_and_restores_every_
  module`):** the unmutated real catalog must produce `DEMO_0_STATUS != BLOCKED` (or whatever the
  gate's positive-path return value is) both before and after the full mutant sweep, and every
  mutated attribute must be restored `is`-identical to its original afterward.
- **"Each mutant kills with its own reason" assertion shape:** follow
  `test_the_mutation_kill_ledger_matches_the_registry`'s per-mutant substring-containment check —
  never a single shared "the gate returned BLOCKED" assertion across all nine mutants, which would
  let PM-01 and PM-02 share a killer without proving their *reasons* differ.
- **How a non-killing mutant is reported:** exactly as `test_every_declared_mutant_is_killed_by_its_
  named_control` does — collect every survivor into a `problems: list[str]` and assert it's empty at
  the end, naming the mutant ID, the target, and what actually happened (or "did not fail at all").

### 2. Signature-based component discovery (D15-15) — all 17 components

**Signature kinds available in this codebase, by precedent:**
- **Module-symbol signature** — a specific function/class name exported from a `.py` file (follows
  `_discovery_drift`'s own stem-based version, refined to a symbol inside the stem).
- **Schema `$id` signature** — every `schemas/*.schema.json` file in this repo declares a unique
  `$id` (e.g. `"https://hayes-verify.local/schemas/aa4_one_run_authorization.schema.json"`,
  confirmed this session). Searching for a `$id` substring is more robust than a filename glob,
  since a schema could be renamed without its `$id` changing (or vice versa, which would itself be
  a `moved` finding).
- **Registry-key signature** — a specific top-level JSON/YAML key present in a file (e.g.
  `authorization_id`, `control_id`) rather than the filename.
- **Directory-shape signature** — a directory whose contents match a declared pattern (used for
  `evaluator_families/`, a package directory rather than a single file).

**The 17-component table, with real-tree findings from this session (measured via targeted `find`/
`grep`, not exhaustive — the planner's own discovery function must confirm these, not copy them
uncritically):**

| # | Spec §4 component | Proposed signature kind | Signature | Current tree finding this session |
|---|---|---|---|---|
| 1 | CLI | module symbol | `main()` or an `argparse`/Click entry point in a top-level module | **FOUND**, unambiguous: `src/hayes_verify/cli.py` |
| 2 | Orchestration | module symbol | a function/class implementing the run pipeline, e.g. `run_assessment`/`Orchestrator` | **AMBIGUOUS** — three candidates found: `src/hayes_verify/orchestration.py`, `src/hayes_verify/aa4_run_orchestration.py` (this is item 10 below, not this one), `src/hayes_verify/pilots/orchestration.py`. The declared signature must be specific enough (e.g. a named top-level function unique to the *generic* path) to resolve which one spec §4's plain "orchestration" (distinct from its own separately-listed "AA4 run orchestration") means. |
| 3 | Onboarding / current-policy applicability | module symbol or registry key | a function/constant named `applicability` or similar | **PARTIAL** — no dedicated `onboarding` file exists anywhere in the Hayes tree (only EMS has onboarding-named files, and those are EMS-side, out of scope for AUTH-04). `applicability` as a term appears inside `src/hayes_verify/orchestration.py`. Likely finding: this component is present but *folded into* orchestration.py rather than a standalone module — record that explicitly rather than reporting `absent`. |
| 4 | Evaluator registry | module symbol | the registry-loading function/constant | **FOUND**, unambiguous: `src/hayes_verify/evaluator_registry.py` |
| 5 | Evaluator families | directory-shape signature | a package directory under `src/hayes_verify/` whose files match a per-family naming convention | **FOUND**: `src/hayes_verify/evaluator_families/` (directory) plus `src/hayes_verify/evaluators.py` — the planner should decide whether the signature is the directory or the directory-plus-dispatcher-module pair. |
| 6 | Generic collectors | module symbol | a collector-dispatch function | **FOUND**, unambiguous: `src/hayes_verify/collectors.py` |
| 7 | AA4 real-evidence support | module symbol | — | **FOUND**: `src/hayes_verify/aa4_real_evidence.py` (part of the collapsed "AA4 modules" group — see item 3 below for the 17-vs-14 reconciliation) |
| 8 | AA4 live runtime | module symbol | — | **FOUND**: `src/hayes_verify/aa4_live_runtime.py` |
| 9 | AA4 live evaluator | module symbol | — | **GENUINELY NOT FOUND this session.** Searched by every plausible filename stem (`*live_evaluat*`) and by grep for `live_evaluat` across `src/hayes_verify/*.py` — zero hits either way. This is the strongest current candidate for a real `absent` finding in AUTH-04's inventory. The planner should not spend further search budget assuming a rename; record it as absent unless a fresh, independent signature search finds something this session's narrower search missed. |
| 10 | AA4 run orchestration | module symbol | — | **FOUND**, unambiguous: `src/hayes_verify/aa4_run_orchestration.py` |
| 11 | Evidence/result schemas | schema `$id` signature | any `schemas/*.schema.json` whose `$id` or filename contains `evidence` or `result` | **FOUND, multiple**: `schemas/aa4_governed_result.schema.json`, `schemas/hayes_verify_pilot_semantic_evidence.schema.json` at minimum. This is a *set*, not a single path — the declared signature should probably resolve to a list, not one path, or the inventory should record it as a named group. |
| 12 | Evaluation status vocabulary | registry-key / constant signature | an enum-like constant naming the reconciliation states (`MACHINE_READY`, etc.) or the project's own evaluation-result status vocabulary | **NOT CONFIRMED this session** — a narrow grep for `MACHINE_READY`/`EVALUATION_STATUS` inside `aa4_run_orchestration.py` found nothing; the real vocabulary constant's name was not identified. Flag for the planner's own discovery pass with a broader search (e.g. grep across all of `src/hayes_verify/*.py` for a frozenset/enum of status-like strings) before concluding absence — this session's search was narrower than what AUTH-04 needs. |
| 13 | Consumer manifest | file-content signature | a JSON file with a `consumers` or `manifest` top-level key | **FOUND**, unambiguous: `contracts/consumer_manifest.json` |
| 14 | Published AA4 authorities | file-content signature, PUBLISHED-classified | a tracked, clean JSON matching `record_kind: "AUTHORIZATION_OF_RECORD"` or an equivalent "of record" marker | **FOUND** one genuine instance: `schemas/aa4_one_run_authorization.json`, tracked, containing `"record_kind": "AUTHORIZATION_OF_RECORD"`, `"authorization_id": "AA4-BLUTO-ONE-RUN-002"` — this is the same authorization CLAUDE.md's own Scope section says "expired unused." This is item 14's most direct finding. `schemas/aa4_release_approver_authority.schema.json` (the schema, not an instance) is a second candidate the planner should check for a corresponding published instance file. |
| 15 | AA4 authority candidates | file-content signature, CANDIDATE-classified (untracked or candidate-named) | a file matching a `.candidate.json` naming convention or an untracked authority-shaped JSON | **FOUND**: `generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json` — its own filename carries `.candidate.`, a strong, explicit signature. |
| 16 | Readiness certifications | file-content or module signature | a certification-outcome-shaped JSON (`portfolio_certification_outcome.schema.json`'s shape) or the gate module itself | **AMBIGUOUS, multiple plausible referents**: `src/hayes_verify/portfolio_certification_gate.py` (the gate module), `schemas/portfolio_certification_outcome.schema.json` (its schema), `docs/aa4-d8-corrected-readiness-declaration.md` (a written declaration, not a certification artifact), and per-control `generated/pilot-live-certification/EMS-CTRL-*/*/live_evaluation_certification.json` files (many instances, not one). The planner must decide which of these spec §4's single phrase "readiness certifications" refers to — most likely the portfolio-level gate/schema pair, not the per-control instance files, but this is a genuine judgement call, not a measured fact. |
| 17 | One-run execution authorization model | schema + reader signature | `schemas/aa4_one_run_authorization.schema.json` plus a module reading it | **FOUND**, unambiguous: schema at `schemas/aa4_one_run_authorization.schema.json`; readers at `src/hayes_verify/aa4_fixture_evidence_provider.py` and `src/hayes_verify/stream_adapter_aa4.py` (both reference `aa4_one_run_authorization` by name, confirmed via grep this session). |

**Genuinely absent, flagged now so the plan does not over-budget search time:** component 9 (AA4
live evaluator). **Ambiguous, needs a planner decision before the signature can be declared
precisely:** components 2 (orchestration) and 16 (readiness certifications). **Needs a broader
discovery pass than this session performed:** component 12 (evaluation status vocabulary).

**Declared-vs-discovered `==` pin shape**, following `_discovery_drift`:

```python
def component_discovery_drift(
    discovered: dict[str, str], expected: dict[str, str]
) -> tuple[frozenset[str], frozenset[str], dict[str, tuple[str, str]]]:
    """(missing_components, unexpected_components, moved) where `moved` maps component name to
    (declared_path, discovered_path) for every component discovered at a path other than declared."""
    declared_names = frozenset(expected)
    discovered_names = frozenset(discovered)
    missing = declared_names - discovered_names
    unexpected = discovered_names - declared_names
    moved = {
        name: (expected[name], discovered[name])
        for name in declared_names & discovered_names
        if expected[name] != discovered[name]
    }
    return missing, unexpected, moved
```
This is a genuine three-way outcome (`found` when `name in both and paths agree`, `moved` when
`name in both and paths differ`, `absent` when in `missing`), which is richer than
`_discovery_drift`'s two-way `(missing, unexpected)` — component discovery needs the third arm
because SC4 explicitly requires distinguishing "moved" from "absent", a distinction the enforced-
claim gate's stem-only comparison does not need to make.

### 3. The 17-vs-14 component reconciliation (D15-14)

Spec §4's verbatim 17-item list (numbered for this document only):

1. CLI
2. orchestration
3. onboarding/current-policy applicability
4. evaluator registry
5. evaluator families
6. generic collectors
7. AA4 real-evidence support
8. AA4 live runtime
9. AA4 live evaluator
10. AA4 run orchestration
11. evidence/result schemas
12. evaluation status vocabulary
13. consumer manifest
14. published AA4 authorities
15. AA4 authority candidates
16. readiness certifications
17. one-run execution authorization model

AUTH-04's (and ROADMAP SC4's) 14-item list, in the same order, with the collapse marked:

1. CLI
2. orchestration
3. current-policy applicability
4. evaluator registry
5. evaluator families
6. generic collectors
7. **"the AA4 modules"** ← collapses spec items 7, 8, 9, 10 (AA4 real-evidence support, AA4 live
   runtime, AA4 live evaluator, AA4 run orchestration) into one entry
8. evidence/result schemas
9. evaluation status vocabulary
10. consumer manifest
11. published AA4 authorities
12. AA4 candidates
13. readiness certifications
14. one-run authorization model

**Arithmetic confirmed: 17 − 4 + 1 = 14.** Exactly four spec items (7, 8, 9, 10 — the four
AA4-prefixed entries immediately following "generic collectors") collapse into AUTH-04's single
"the AA4 modules" phrase; every other item maps 1:1 (spec's "onboarding/current-policy
applicability" → AUTH-04's "current-policy applicability" is a wording trim, not a content drop).
This document's own § 2 table above expands the four collapsed items back out (components 7-10),
per D15-14's locked decision, and finds them at four **distinct** current-tree paths with two
distinct statuses (three found, one genuinely absent) — confirming D15-14's own stated rationale
that "one 'absent' or 'found' cannot honestly stand for four answers" is not hypothetical: item 9
(AA4 live evaluator) really is absent while its three siblings really are present, a fact the
collapsed AUTH-04 phrasing would have hidden entirely.

### 4. The `demo_0_authority_record.json` schema (D15-13)

**Existing `generated/` artifact conventions checked this session:** `generated/aa4/`,
`generated/bootstrap/`, `generated/pilot-live-certification/`, `generated/scaffold-certification/`,
`generated/wave2d/` all exist; `generated/demo/` does not yet exist (confirmed: `ls generated/demo/`
→ "No such file or directory"). Creating it is consistent with the established
`generated/<workstream>/` convention (D15-13's own rationale). Sibling schemas in `schemas/` follow
a consistent shape: `"$schema": "https://json-schema.org/draft/2020-12/schema"`, a unique `$id`
under `https://hayes-verify.local/schemas/`, `"additionalProperties": false`, every field in
`required`, `enum` for closed vocabularies, `type: ["string", "null"]` for nullable-but-required
fields (per `aa4_one_run_authorization.schema.json`'s `granted_to`/`granted_by` pattern). Schema
validation, when it exists in this repo, lives in `tests/`, never `src/` — no `src/hayes_verify/`
module imports `jsonschema`.

**Proposed shape**, following that house convention:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://hayes-verify.local/schemas/demo0_authority_record.schema.json",
  "title": "DEMO-0 authority resolution and discovery precursor record",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "hayes_verify_commit",
    "ems": {"...": "see below"},
    "source_ledger",
    "population_gate_result",
    "component_inventory"
  ],
  "properties": {
    "schema_version": { "const": "1.0.0" },
    "hayes_verify_commit": { "type": "string", "minLength": 4 },
    "ems": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "resolved_commit", "recorded_pin", "commit_drift_from_pin",
        "branch", "latest_tag", "dirty_path_count_raw", "dirty_path_count_filtered",
        "filtered_path_patterns"
      ],
      "properties": {
        "resolved_commit": { "type": "string", "minLength": 4 },
        "recorded_pin": { "type": "string", "const": "62a8955dc2" },
        "commit_drift_from_pin": { "type": "boolean" },
        "branch": { "type": "string" },
        "latest_tag": { "type": ["string", "null"] },
        "dirty_path_count_raw": { "type": "integer", "minimum": 0 },
        "dirty_path_count_filtered": { "type": "integer", "minimum": 0 },
        "filtered_path_patterns": { "type": "array", "items": { "type": "string" } }
      }
    },
    "source_ledger": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["path", "repository", "classification", "content_declared_status", "reason"],
        "properties": {
          "path": { "type": "string" },
          "repository": { "enum": ["hayes-verify", "ems"] },
          "classification": { "enum": ["PUBLISHED", "CANDIDATE", "ACTIVATED", "UNRESOLVED"] },
          "content_declared_status": { "type": ["string", "null"] },
          "reason": { "type": "string" }
        }
      }
    },
    "population_gate_result": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "DEMO_0_STATUS", "BLOCKING_REASON", "EXPECTED_CONTROL_COUNT",
        "DISCOVERED_CONTROL_COUNT", "UNIQUE_CONTROL_IDS", "EMS_CTRL_001_PRESENT",
        "EMS_CTRL_080_PRESENT", "MISSING_CONTROL_IDS", "DUPLICATE_CONTROL_IDS"
      ],
      "properties": {
        "DEMO_0_STATUS": { "enum": ["READY_FOR_SPECIFICATION", "BLOCKED"] },
        "BLOCKING_REASON": { "type": ["string", "null"] },
        "EXPECTED_CONTROL_COUNT": { "const": 80 },
        "DISCOVERED_CONTROL_COUNT": { "type": "integer" },
        "UNIQUE_CONTROL_IDS": { "type": "integer" },
        "EMS_CTRL_001_PRESENT": { "type": "boolean" },
        "EMS_CTRL_080_PRESENT": { "type": "boolean" },
        "MISSING_CONTROL_IDS": { "type": "array", "items": { "type": "string" } },
        "DUPLICATE_CONTROL_IDS": { "type": "array", "items": { "type": "string" } }
      }
    },
    "component_inventory": {
      "type": "array",
      "minItems": 17,
      "maxItems": 17,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["component_name", "spec_section_item", "status", "declared_path", "discovered_path"],
        "properties": {
          "component_name": { "type": "string" },
          "spec_section_item": { "type": "string" },
          "status": { "enum": ["found", "moved", "absent"] },
          "declared_path": { "type": ["string", "null"] },
          "discovered_path": { "type": ["string", "null"] }
        }
      }
    }
  }
}
```

**Two recorded dirty-path numbers, per the Claude's-Discretion item:** `dirty_path_count_raw` (116
as measured) and `dirty_path_count_filtered` (raw minus the 8 `.pytest-*` scratch directories, if
the planner chooses filtering) both appear, with `filtered_path_patterns` naming exactly what was
excluded — satisfying "whichever it is must be stated in the artifact and both numbers recorded"
literally.

**What Phase 16 and Phase 19 need from this record, based on ROADMAP's own stated dependency:**
Phase 16's goal text says it "cannot be assembled before the authority [AUTH-03's population gate]
and [AUTH-04's] component inventory is resolved" — so `population_gate_result`'s validated 80-ID
set (not just the boolean status) and `component_inventory`'s per-component paths are the two
fields Phase 16 will read to build the 19-field-per-control matrix. Phase 19 (OUT-03) needs every
field populated from measured values with no template default — this record's role as Phase 19's
own upstream input means every field here must already be a real measurement, never a placeholder,
even though this record itself is explicitly a "precursor" (D15-13) rather than the final
`demo_0_summary.json`.

### 5. The git reader's new allowlist (D15-03)

| Verb | Argument shape needed | Purpose | Injection-fence handling |
|---|---|---|---|
| `status` | `--porcelain --short` (no path args needed for a whole-tree dirty count; `-- <path>` form if a per-path check is ever needed) | Dirty-path count (AUTH-01) | No untrusted argument reaches this call if invoked with no path args; if a path arg is ever added, it must follow `aa4_git_object_provider.py`'s own `worktree_matches_head` precedent: `"status", "--porcelain", "--", path` — the `--` separator before the path is mandatory, copied verbatim from that function (`aa4_git_object_provider.py:206-208`) |
| `tag` | `--list --sort=-creatordate` (to get the latest by creation order) or `--points-at <commit>` for a fixed-commit lookup | Latest tag | No untrusted string interpolated — these are literal flags, not caller-supplied |
| `describe` | `--tags --abbrev=0` (nearest tag ancestor) — **preferred over `tag --list` if "latest tag" means "most recent reachable from HEAD" rather than "most recently created anywhere"** — the planner must decide which semantic AUTH-01 wants and document it | Latest tag (alternative to `tag`) | Same — no untrusted input |
| `rev-parse` | `--abbrev-ref HEAD` (branch name), `HEAD` (commit — already used by `provenance.py`), `--show-toplevel` (confinement check, copy verbatim) | Branch name, commit identity, confinement | Already proven safe in both existing readers |
| `for-each-ref` | already allowlisted in `stream_git_object_provider.py` — could be reused for a branch/tag lookup instead of adding `tag`/`describe`, if the planner prefers one fewer new verb | Alternative branch/tag resolution | Already fenced |
| `show` | `<commit>:<path>` form, **exactly following `read_blob_at`'s pattern**: the whole `<commit>:<path>` string placed after a `--` separator, with `commit` validated by an `OBJECT_NAME_PATTERN`-style regex (`^[0-9a-f]{4,40}$`) *before* it is ever concatenated into the `commit:path` string | Blob read at pinned commit (AUTH-02's dual-read) | This is the highest-risk verb — the colon-joined `<commit>:<path>` form means a malicious or malformed `path` (not just `commit`) could still reach git's pathspec parser if it begins with `-`. `read_blob_at`'s `--` separator placement (`"cat-file", "blob", "--", spec`) is exactly the defence needed; `demo0_git_reader.py` should use `git show --` (or continue with `cat-file blob --`, which `stream_git_object_provider.py` already uses for this exact purpose and needs no new verb at all) |
| `ls-files` / `check-ignore` | `ls-files --error-unmatch -- <path>` (tracked check), `check-ignore -- <path>` (gitignore check, note: `check-ignore` exits 1 when the path is NOT ignored — a non-error negative result, must not be misread as a subprocess failure) | Classification: tracked/untracked/ignored (feeds D15-06/D15-07/D15-11's four-state classifier) | Both need the `--` separator before the path argument, following the same pattern; `check-ignore`'s exit-code semantics (0 = ignored, 1 = not ignored, 128 = error) must be read carefully — conflating exit 1 with exit 128 would misclassify every non-ignored path as a read failure, colliding with the `UNRESOLVED` read-failure case D15-11's Claude's-Discretion item already flags as needing to stay distinct from genuine absence |

**Recommendation: `cat-file blob --` (already allowlisted, already used by `read_blob_at`) can serve
D15-03's blob-read need without adding a new `show` verb at all** — `stream_git_object_provider.py`
already solves the `<commit>:<path>` injection-fence problem for this exact operation. The
`demo0_git_reader.py` allowlist should therefore be: `{"status", "tag", "rev-parse", "cat-file",
"ls-files", "check-ignore"}` (six verbs, `for-each-ref`/`describe`/`show` all avoidable), unless the
planner determines `describe` gives a materially different "latest tag" semantic than `tag
--list --sort=-creatordate` for this specific repository — worth a one-line measurement
(`git tag --sort=-creatordate | head -1` vs `git describe --tags --abbrev=0` against `../ems`) before
locking the final six-verb set into a plan.

### 6. The four-state classifier's decision table (D15-06, D15-07, D15-11)

| tracked? | modified (blob≠tree)? | ignored? | exists? | draft-named? | read failed? | → Classification | Rationale |
|---|---|---|---|---|---|---|---|
| — | — | — | — | — | **yes** | `UNRESOLVED` | Claude's-Discretion item: a read failure is UNRESOLVED-class, never `absent` — checked first, before any other predicate |
| — | — | — | **no** | — | no | `UNRESOLVED` | D15-11: a cited path that does not exist at all (not merely untracked) |
| — | — | **yes** | yes | — | no | `UNRESOLVED` | D15-11: a `.gitignore`d file is neither committed nor a normal untracked candidate — genuinely unclassifiable by the three-state vocabulary alone |
| yes | no | no | yes | **yes** (`_draft`/`.draft`) | no | `CANDIDATE` | D15-07: draft-naming overrides the git-clean rule — this is the row `../ems/config/license_compliance_policy.draft.yaml` falls into (tracked, clean, but `.draft.yaml`) |
| yes | no | no | yes | no | no | `PUBLISHED` | D15-06: committed and clean is the baseline positive case |
| yes | **yes** | no | yes | — | no | `CANDIDATE` | Tracked-but-modified: D15-01/D15-02's blob/tree divergence — the working-tree content is a candidate, never authority; this is the two live cases (`adjudication_rules.json`, `policy_decisions.json`) |
| no | — | no | yes | — | no | `CANDIDATE` | Untracked (whether draft-named or not — draft-naming is a second, independent reason to land here, not required) |
| — | — | — | — | (any) | — | `ACTIVATED` | **Never assigned by any predicate above** — D15-09 defines it as requiring "a published activation record," and no such record exists in either repository today (measured: zero `PUBLISHED`/`ACTIVATED` vocabulary hits in `src/`/`tests/`/`schemas/`, and the two files carrying `ACTIVATION`-adjacent vocabulary are both untracked, hence `CANDIDATE` by the row above, not `ACTIVATED`). The classifier function should have no code path that can return `ACTIVATED` at all today — it exists as a declared enum member for future use, proven empty by a named test asserting the partition is empty over the real source ledger, not by the classifier being structurally incapable of emitting it. |

**Draft-name matcher, precise shape needed.** AUTH-02's literal wording is `_draft`-named; D15-07
requires catching `.draft` too, pinned against the one live collision
(`../ems/config/license_compliance_policy.draft.yaml`). A regex catching both without
false-positiving on unrelated names (e.g. a hypothetical `draft_policy.yaml`, which is a real
prefix-form draft name and *should* match, versus `drafting_notes.yaml`, which should not):

```python
import re
# Matches: "_draft" as a whole path-segment-or-suffix token, OR ".draft" immediately before
# the final extension. Does NOT match "drafting_notes.yaml" (no underscore/dot boundary before
# "draft") or "draftsman.py".
_DRAFT_NAME_RE = re.compile(
    r"(?:^|[_./])draft(?:[_.]|$)", re.IGNORECASE
)

def is_draft_named(path: str) -> bool:
    stem_and_suffixes = path.rsplit("/", 1)[-1]  # basename only, avoid matching a directory
    return bool(_DRAFT_NAME_RE.search(stem_and_suffixes))
```
Verified by hand against the two named cases this session: `license_compliance_policy.draft.yaml`
→ `.draft.` matches the `[_.]draft[_.]` middle alternative (`.draft.` — dot before, dot after) →
`True`. A hypothetical `draftsman.py` → `draft` is followed by `s`, not `_`/`.`/end-of-string → no
match → `False`. The plan must pin this exact regex (or an equivalent one it derives independently)
by test against both the real collision file and at least one deliberate non-match, per this
repository's own non-vacuity convention.

### 7. Test-run budget (Claude's Discretion)

**Standing full-suite baseline for TEST-03 comparison, measured this session from STATE.md's own
most recent record (not re-run):** the last authorised full-suite run in this tree closed at **`1
failed, 1362 passed in 352.67s`** (`.planning/STATE.md` line 862, referencing plan `14-14`'s run).
The one failure is a named, disclosed, pre-existing environmental artifact
(`.pytest-temp-verify4/` leftover from a prior session), not a real regression — TEST-03's "no
smaller, no less green than the v2.1 close baseline" comparison should be made against this exact
figure (1362 passed / 1 known-environmental-failed), not against a hypothetical "0 failed" target.

**Concurrency hazard confirmed:** `pyproject.toml` pins `addopts = "--basetemp=.pytest-temp"` — a
fixed, non-parallel-safe basetemp shared by every pytest invocation in this working directory.
Every plan in this phase must run pytest sequentially, never in the background concurrently with
another plan's pytest run, exactly as Phases 12-14 did.

**Recommended per-plan budget for Phase 15:**
- **Per-task, targeted runs only:** `./.venv/Scripts/python.exe -m pytest -q
  tests/test_demo0_<module>.py --basetemp=.pytest-temp` after each new module lands — cheap (these
  are new, small, pure-function-heavy test files with no git subprocess calls in the classifier/gate
  tests, and few in the git-reader test).
- **One combined run across the phase's own five new test files** at phase close, mirroring plan
  `14-14`'s "Five-file targeted run" pattern (71 collected in that case) — expect on the order of
  30-60 new tests across `test_demo0_git_reader.py`, `test_demo0_source_classifier.py`,
  `test_demo0_population_gate.py`, `test_demo0_component_discovery.py`, and
  `test_demo0_population_gate_mutation_kills.py`.
- **At most one full-suite run for the whole phase**, taken once, at the very end, after every
  `demo0_*` module and test file is committed — reconciled arithmetically against the 1362-baseline
  (`1362 + <new test count> passed`, `1 failed` unchanged, per the same reconciliation shape plan
  `14-14`'s own SUMMARY used). Given this phase adds no new *fixture* corpus scan (unlike Phase 14's
  wave-13 work, which re-scanned every `*-SUMMARY.md`), a runtime near the low end of the observed
  8.5-30 minute range is more likely than the high end — but the plan should still explicitly
  budget for up to 30 minutes and treat a run started once as spent, per the standing "every plan
  owns its own wave" rule.
- **Do not** re-run the full suite per-plan across a 5-plan phase (the pattern Phase 12 used when it
  had a much larger blast radius across ~250+ files) — Phase 15's blast radius is four new `src/`
  modules plus their five test files plus one gate-widening edit
  (`_SWEPT_MODULE_STEM_GLOBS`), closer in size to Phase 13's or Phase 11's single-digit-file phases,
  which took 1-2 full-suite runs total, not 5-6.

## Common Pitfalls

### Pitfall 1: A discovery signature too loose to be non-vacuous

**What goes wrong:** A signature like "any file under `src/hayes_verify/` matching `*orchestrat*`"
matches three files (component 2's own measured ambiguity above) and the discovery function
silently picks the first alphabetically, or worse, the last one it happened to iterate — producing
a `found` result that is actually wrong.
**Why it happens:** The signature was written to make the search succeed, not to uniquely identify
the component the spec means.
**How to avoid:** Every declared signature must resolve to exactly zero or one path when run
against the real tree today; if it resolves to more than one, the signature itself needs
refinement (a more specific symbol name, a docstring marker, or an explicit disambiguation note in
the inventory) before the discovery function is trusted. `test_the_swept_module_discovery_pin_is_
not_vacuous`'s narrowed/widened synthetic-set legs are the template for proving the comparison
function itself (not just today's tree) behaves correctly under both directions of drift.
**Warning signs:** A discovery function that returns a single path per component with no way to
report "found more than one candidate."

### Pitfall 2: `check-ignore`'s exit code 1 misread as a subprocess error

**What goes wrong:** `git check-ignore -- <path>` exits 1 when the path is *not* ignored — a normal,
expected outcome, not a failure. A `_run_git` caller that treats any non-zero exit as "the read
failed" will misclassify every non-ignored path as `UNRESOLVED` via the read-failure branch, which
silently swallows the entire `PUBLISHED`/`CANDIDATE` classification behind a wall of false
`UNRESOLVED`s.
**Why it happens:** `_run_git`'s existing callers (`repository_root_confirmed`, `resolve_object`)
all use verbs where `rc != 0` genuinely does mean failure — `check-ignore`'s three-way exit code
(0/1/128) is a new shape this reader has not needed before.
**How to avoid:** A dedicated wrapper for `check-ignore` that distinguishes exit 0 (ignored), exit 1
(not ignored — a normal boolean `False`, not an error), and exit ≥2 (a genuine read failure, only
this maps to `UNRESOLVED`).
**Warning signs:** Every file in the source ledger reports `UNRESOLVED` in a first draft — this is
the single most likely first-run defect in this phase's classifier, and should be the first thing
checked if it happens.

### Pitfall 3: The `ACTIVATED` partition-emptiness test silently becomes vacuous

**What goes wrong:** D15-09 requires a named test asserting the `ACTIVATED` partition is empty "a
test that fails the moment anything claims the state." If the classifier function has *no code
path at all* that can return `ACTIVATED` (per the decision table above), a test asserting "no row
in the real ledger is `ACTIVATED`" is trivially true regardless of input — it would pass even if
the classifier were completely broken in some unrelated way, because nothing in the function under
test can ever produce that value.
**Why it happens:** The requirement is phrased as an assertion about *output* (the partition is
empty), but the interesting claim is about the *classifier's own reachable states* — the same
distinction `test_governance_gate_mutation_kills.py`'s docstring draws about "a control never
observed to fire proves nothing."
**How to avoid:** Two separate tests, not one: (a) drive the classifier over the real source
ledger and assert zero `ACTIVATED` results (the requirement's literal ask), and (b) a structural or
mutation-style non-vacuity leg proving the *enum member itself* is reachable in principle — e.g. a
synthetic input matching D15-09's own definition ("a source whose authority has been activated by a
published activation record") that the classifier *would* correctly route to `ACTIVATED` if such a
record existed, confirming the classifier is not structurally incapable of the state rather than
merely never having encountered a trigger for it today.
**Warning signs:** The `ACTIVATED` test's assertion reads only `assert "ACTIVATED" not in
classifications` with no accompanying test that a synthetic activated-record input produces
`ACTIVATED` — this is the "control that cannot fire" shape CLAUDE.md's own threat-model rule exists
to catch.

### Pitfall 4: Mutation harness runtime cost from real git subprocess calls

**What goes wrong:** If `demo0_population_gate.py`'s functions call `subprocess.run(["git", ...])`
directly rather than taking a pre-parsed dict, then `apply_mutant`'s per-mutant sweep (9 mutants ×
however many targets) each triggers a fresh subprocess spawn, making the mutation test file
noticeably slower than `test_governance_gate_mutation_kills.py` (which is pure Python, no
subprocess, throughout its whole 12-mutant sweep).
**Why it happens:** Coupling I/O (git read) and logic (population validation) in one function,
rather than separating them per § Architecture Patterns' recommended module split.
**How to avoid:** `demo0_git_reader.py` reads and parses; `demo0_population_gate.py` receives
already-parsed dicts. The mutation harness only ever imports and drives the second module.
**Warning signs:** The mutation test file's collection or run time is measurably slower than the
other `demo0_*` test files despite similar test counts.

## Code Examples

### EMS commit resolution with drift detection (D15-04)

```python
# Illustrative composition, following provenance.py's minimal shape (src/hayes_verify/provenance.py:8-15)
# plus stream_git_object_provider.py's confinement check, adapted to a caller-supplied repository_root.

RECORDED_PIN: Final[str] = "62a8955dc28d9458cd1167fad314926e057c31fc"  # STATE.md's own pin

def resolve_ems_identity(ems_repository_root: Path) -> dict:
    if not repository_root_confirmed(ems_repository_root):
        return {"resolved_commit": None, "provider_error": "REPOSITORY_CONFINEMENT_FAILED"}
    rc, out, _err = _run_git("rev-parse", "HEAD", repository_root=ems_repository_root)
    resolved_commit = out.decode("utf-8").strip() if rc == 0 else None
    return {
        "resolved_commit": resolved_commit,
        "recorded_pin": RECORDED_PIN,
        "commit_drift_from_pin": resolved_commit is not None and resolved_commit != RECORDED_PIN,
        "provider_error": None if rc == 0 else "COMMIT_RESOLUTION_FAILED",
    }
```
Measured this session: `git -C ../ems rev-parse HEAD` returns
`62a8955dc28d9458cd1167fad314926e057c31fc`, matching `RECORDED_PIN` exactly — `commit_drift_from_
pin` would currently evaluate `False`. This can change between research and execution; the field
must be computed at run time, never hard-coded to `False`.

### RED-first AUTH-02 test skeleton (D15-10's real fixtures)

```python
# Illustrative -- follows this repo's "observed RED against the real candidate before it is
# trusted" convention (D15-01's own rationale, D15-10's fixture choice).

_D15_10_CANDIDATE_PATHS = (
    "registry/real_repository_onboarding_pilot_authority.json",
    "registry/real_repository_onboarding_pilot_execution_prerequisites.json",
)

def test_a_candidate_source_cannot_raise_demo_eligible_to_true():
    """Observed RED first (per AUTH-02's own mandate): drive the real classifier over one of the
    two genuine, untracked EMS onboarding files, confirm it classifies CANDIDATE (never PUBLISHED
    or ACTIVATED), then confirm any row citing it as its sole authority source cannot reach
    demo_eligible=True regardless of every other field being otherwise satisfied."""
    classification = classify_source(_D15_10_CANDIDATE_PATHS[0], repository_root=EMS_ROOT)
    assert classification["state"] == "CANDIDATE"
    row = build_row(evidence_authority_source=_D15_10_CANDIDATE_PATHS[0], **_otherwise_complete_row)
    assert row["demo_eligible"] is False
    assert _D15_10_CANDIDATE_PATHS[0] in row["blocking_reason"]
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|---------------|--------|
| A single git allowlist widened per phase's own new need | Copy-and-scope: each phase gets its own narrow allowlist, never widening a shipped one | Established by `stream_git_object_provider.py` in Phase 7, reaffirmed by D15-03 | Prevents TEST-03 weakening; each reader's blast radius stays auditable in one file |
| Hand-counted fixture forms as proof a gate "covers" its cases | Mutation-kill proof: each case is a named mutant with a named killer and message | Plan `14-14`, after three consecutive overclaims (`14-09`, `14-10`, `14-12`) | D15-08 inherits this directly — SC3's five named cases become mutant-registry instances, not a hand-written fixture list |
| A ledger-plus-`exists()` component inventory | Declare-then-discover-then-pin, three-way (found/moved/absent) | `_discovery_drift` pattern, generalized here for D15-15 | Distinguishes "moved" from "absent" — the exact distinction SC4 requires and a path-ledger cannot make |
| Three-state PUBLISHED/CANDIDATE/ACTIVATED vocabulary taken as exhaustive | A deliberate fourth state, `UNRESOLVED`, for the genuinely unclassifiable | D15-11, citing plan `13-02`'s enforcement-kind classifier precedent | Prevents "unknown" from silently reading as "candidate" |

**Deprecated/outdated:** none specific to this phase's own domain — every pattern cited above is
this repository's own current, actively-maintained convention, not an externally deprecated
technology.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | Component 2 ("orchestration")'s intended referent among the three candidate files (`orchestration.py`, `aa4_run_orchestration.py`, `pilots/orchestration.py`) is `src/hayes_verify/orchestration.py` specifically, since `aa4_run_orchestration.py` is already spec item 10's own separate entry | § Decision-by-Decision Guidance #2 | If wrong, the discovery pin binds to the wrong file and the inventory misreports which orchestration path is "current" |
| A2 | Component 16 ("readiness certifications") refers to the portfolio-level gate/schema pair (`portfolio_certification_gate.py` / `portfolio_certification_outcome.schema.json`), not the per-control instance files under `generated/pilot-live-certification/` | § Decision-by-Decision Guidance #2 | If wrong, the inventory names the wrong artifact class as the "current equivalent" spec §4 asks for |
| A3 | Component 12 ("evaluation status vocabulary")'s actual current-tree location was not found by this session's narrow search and needs a broader one at plan time | § Decision-by-Decision Guidance #2 | If the planner also cannot find it, this becomes a second genuine `absent` finding rather than a search-budget gap — must be resolved one way or the other before the plan is written, not left open into execution |
| A4 | "Latest tag" in AUTH-01 means "most recent tag reachable from HEAD" (→ `git describe --tags --abbrev=0`), not "most recently created tag anywhere in the ref namespace" (→ `git tag --sort=-creatordate \| head -1`) — these can differ | § Decision-by-Decision Guidance #5 | If EMS's tag history has any out-of-order tagging, the two commands could report different "latest" tags; the plan should pick one explicitly and record which |
| A5 | The `dirty_path_count_filtered` field, if the planner chooses to filter, should exclude exactly the 8 `.pytest-*` scratch directories CONTEXT.md measured — no other exclusion category was identified this session | § Decision-by-Decision Guidance #4 (schema) | If other transient-directory patterns exist in `../ems`'s 114 untracked paths beyond `.pytest-*`, the filtered count could still include scratch noise; the planner should re-enumerate the untracked path list at execution time rather than trusting this session's category alone |

**None of the above are marked `[ASSUMED]` in the sense of unverified package names or unverifiable
compliance claims** — every assumption here is a scoping/interpretation judgement about ambiguous
spec wording applied to a codebase this session directly inspected, not a claim about an external
fact. Each is resolvable by the planner (or the plan-checker) reading the same files this session
read, at the cost of a few more minutes of search.

## Open Questions (RESOLVED)

> Both questions below were put to the developer during `/gsd:plan-phase 15` and ruled on before the
> planner was spawned. The rulings are recorded as **D15-16** and **D15-17** in `15-CONTEXT.md` and
> are implemented in the plans named against each. Retained in full because the reasoning that
> produced each question is part of the record.
>
> **A note on Question 1, added after planning.** The plan-time search this question asked for found
> spec item 12 ("evaluation status vocabulary") **present**, at
> `contracts/registry/evaluation_status_vocabulary.json`. This session's grep searched only
> `src/hayes_verify/*.py` and therefore could not have reached a `contracts/`-resident file. The gap
> was one of search scope, not of absence — which is the precise failure mode D15-16 was ruled to
> prevent, observed one step after the ruling.

1. **RESOLVED (D15-16, plan `15-06` Task 1).** Does "AA4 live evaluator" (spec item 9) genuinely not
   exist, or was this session's search too narrow?
   - What we know: no file matching `*live_evaluat*` exists under `src/hayes_verify/`, and no
     `.py` file contains the substring `live_evaluat` anywhere in `src/hayes_verify/*.py`.
   - What's unclear: whether the capability exists under a differently-named module (e.g. folded
     into `aa4_live_runtime.py` itself, which this session did not open in full to check for an
     internal "live evaluator" concept distinct from the runtime).
   - Recommendation: the plan's discovery task should open `aa4_live_runtime.py` in full before
     concluding `absent` — if the runtime module itself *contains* live-evaluator logic without a
     separate module, that changes whether the finding is "absent" or "present, folded into a
     sibling component" (the same shape this document already found for component 3, applicability).

2. **RESOLVED (D15-17, plans `15-04` and `15-05`).** Should the population gate treat
   `wave2d/scope.json`'s disagreement with `control_catalog.yaml` as its own distinct
   `BLOCKING_REASON` from a malformed-catalog reason, or share the same field with different text?
   — Ruled: its own distinct reason and its own mutant (PM-09), as this document recommended.
   - What we know: D15-05 requires disagreement between primary and corroborator to be `BLOCKED`.
   - What's unclear: whether AUTH-03's exact-`BLOCKING_REASON`-per-arm requirement extends to this
     corroborator-disagreement arm as a distinct case from the five SC3 names explicitly (short,
     long, duplicate, missing-endpoint, malformed) — SC3's five do not include "two sources
     disagree" as a named arm.
   - Recommendation: treat it as a sixth, additionally-named arm (this document's PM-09 mutant) —
     safer to over-cover than to leave a real `BLOCKED` path without its own named test, and D15-05's
     own text ("Disagreement on the exact ID set is `DEMO_0_STATUS = BLOCKED` with an exact reason")
     reads as a requirement in its own right, independent of SC3's enumeration.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `git` | Every git read this phase performs | ✓ | 2.54.0.windows.1 (confirmed `git --version` this session) | — |
| `./.venv/Scripts/python.exe` | All test/tool execution (T-1-28) | ✓ | 3.12.10 | — |
| `jsonschema` (installed) | Optional schema validation in tests | ✓ | 4.26.0 | If absent for some reason, schema validation can be dropped in favor of hand-written field checks, but this is not needed — it is already installed |
| Sibling repository `../ems` | Every EMS-side read (AUTH-01, AUTH-02, AUTH-03) | ✓ | HEAD `62a8955dc28d9458cd1167fad314926e057c31fc`, exactly matching the recorded pin at research time (confirmed `git -C ../ems rev-parse HEAD` this session) | If `../ems` becomes unreachable at execution time, spec §3's fallback order applies: (2) sibling repo unavailable → (3) an authoritative Git reference already bound by Hayes contracts → (4) read-only GitHub retrieval. Neither (3) nor (4) is scoped as available in this repository's own state; a genuine `../ems` outage at execution time should be treated as a real blocker requiring human input, not silently worked around |

**Missing dependencies with no fallback:** none identified.

**Missing dependencies with fallback:** `../ems` reachability has spec-defined fallbacks, but none
of the fallback tiers were verified reachable this session (no configured local EMS path beyond
`../ems` was found, no GitHub read-only credential path was checked — out of this phase's scope
fence anyway, since no live GitHub access is authorized).

## Validation Architecture

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest (version not pinned to a literal in `pyproject.toml`; installed in `./.venv`) |
| Config file | `pyproject.toml` — `[tool.pytest.ini_options]` (confirmed: `addopts = "--basetemp=.pytest-temp"`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_<module>.py --basetemp=.pytest-temp` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp` |

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| AUTH-01 | Hayes commit + EMS commit resolved from git, not transcribed; branch/tag/dirty-count present | unit | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_git_reader.py -x --basetemp=.pytest-temp` | ❌ Wave 0 |
| AUTH-01 | `commit_drift_from_pin` computed live, not hard-coded | unit, non-vacuity | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_git_reader.py -k drift -x --basetemp=.pytest-temp` | ❌ Wave 0 |
| AUTH-02 | Every cited source classified PUBLISHED/CANDIDATE/ACTIVATED/UNRESOLVED | unit | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_source_classifier.py -x --basetemp=.pytest-temp` | ❌ Wave 0 |
| AUTH-02 | A CANDIDATE source cannot raise `demo_eligible` to true, observed RED first against the real D15-10 fixtures | unit, RED-first | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_source_classifier.py -k candidate_cannot -x --basetemp=.pytest-temp` | ❌ Wave 0 |
| AUTH-02 | `ACTIVATED` partition is empty over the real ledger, AND the classifier is not structurally incapable of it | unit + structural non-vacuity (Pitfall 3) | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_source_classifier.py -k activated -x --basetemp=.pytest-temp` | ❌ Wave 0 |
| AUTH-03 | Population gate fails closed on all 9 mutant arms (5 SC3-named + absence/emptiness + corroborator-disagreement), each with its own exact `BLOCKING_REASON` | mutation-kill | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_population_gate_mutation_kills.py -x --basetemp=.pytest-temp` | ❌ Wave 0 |
| AUTH-03 | The unmutated real catalog passes (80 unique IDs, both endpoints present, no missing/dup) | unit, positive path | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_population_gate.py -k real_catalog -x --basetemp=.pytest-temp` | ❌ Wave 0 |
| AUTH-04 | All 17 components resolve to found/moved/absent, none silently skipped | unit + non-vacuity (`_discovery_drift`-style) | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_component_discovery.py -x --basetemp=.pytest-temp` | ❌ Wave 0 |
| AUTH-04 | `_SWEPT_MODULE_STEM_GLOBS` widened to include `demo0_*.py`, drift assertion updated in the same edit | regression | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -x --basetemp=.pytest-temp` | ✓ exists, needs edit not creation |

### Sampling Rate

- **Per task commit:** the quick run command for whichever `test_demo0_*.py` file that task's code
  touches.
- **Per wave merge:** all five new `demo0` test files together
  (`./.venv/Scripts/python.exe -m pytest tests/test_demo0_*.py --basetemp=.pytest-temp`), plus
  `tests/test_portfolio_enforced_claim_gate.py` (the widened gate).
- **Phase gate:** one full-suite run, reconciled arithmetically against the 1362-passed/1-failed
  standing baseline, before `/gsd:verify-work`.

**Correction, 2026-09-10 (plan 15-25).** The ten validation commands above (this table's nine
rows, plus the per-wave-merge parenthetical) were rewritten from the bare test-runner console
script to the repository-bound relative venv interpreter form, per the developer's ruling
recorded in `STATE.md` § Decisions and `15-GAP-RED-OBSERVATIONS.md` § Plan 15-25. Reason: the
bare console script resolves through `PATH`, which in this repository can silently reach a
sibling worktree's own installation instead of this repository's own (CLAUDE.md § Environment
invariants, T-1-28). Each row's behavior, test type, and file-exists status are unchanged; only
each command's leading portion was rewritten.

### Wave 0 Gaps

- [ ] `tests/test_demo0_git_reader.py` — covers AUTH-01
- [ ] `tests/test_demo0_source_classifier.py` — covers AUTH-02
- [ ] `tests/test_demo0_population_gate.py` — covers AUTH-03's positive path
- [ ] `tests/test_demo0_population_gate_mutation_kills.py` — covers AUTH-03's fail-closed arms
- [ ] `tests/test_demo0_component_discovery.py` — covers AUTH-04
- [ ] `.planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md` — the five-column
      mutant ledger D15-08's harness pins itself against
- [ ] `generated/demo/` — new directory, no existing scaffold
- [ ] `schemas/demo0_authority_record.schema.json` — optional but recommended; no existing scaffold
- No new pytest framework install needed — pytest is already the project's framework, already
  configured in `pyproject.toml`

**What would make each named check fail — the "control that cannot fire" audit this project's own
defect class requires:**

- `test_demo0_git_reader.py`'s drift test fails if `commit_drift_from_pin` is ever hard-coded to
  `False`/`True` rather than computed from a live `rev-parse HEAD` call — the non-vacuity leg
  should monkeypatch a fake resolved commit different from `RECORDED_PIN` and assert the field
  flips to `True`, proving the field is not a dead literal.
- `test_demo0_source_classifier.py`'s CANDIDATE-cannot-raise-eligibility test fails (must be
  observed failing pre-fix, per AUTH-02's own RED-first mandate) if the classifier or the
  eligibility function is ever changed to skip the classification check — the RED capture should be
  taken against a deliberately-disabled classification gate before the real gate is trusted, exactly
  as D15-01's own docstring rationale demands ("a control that cannot fire is this project's
  signature defect class").
- `test_demo0_source_classifier.py`'s `ACTIVATED`-emptiness test fails to be meaningful (Pitfall 3)
  unless it is paired with a synthetic-input non-vacuity leg proving the classifier *can* reach
  `ACTIVATED` given a matching D15-09-shaped input — without that leg, the test can never fail no
  matter how broken the classifier becomes, because nothing in the real ledger triggers the state
  either way.
- `test_demo0_population_gate_mutation_kills.py`'s per-mutant assertions fail if any of the 9
  mutants (PM-01 through PM-09) survives — i.e., if the real gate's field-absence/field-emptiness
  handling regresses to only checking wrong-*values* — mirroring
  `test_every_declared_mutant_is_killed_by_its_named_control`'s own "a survivor is a finding about
  the controls" framing.
- `test_demo0_component_discovery.py`'s aggregate test fails if the discovered/declared comparison
  ever narrows silently (a component search regresses to matching nothing) or widens silently (a
  signature becomes too loose and matches an unintended file) — both directions must have their own
  assertion leg, per `test_the_swept_module_discovery_pin_is_not_vacuous`'s template.
- `tests/test_portfolio_enforced_claim_gate.py`'s widened glob test fails if `demo0_*.py` modules
  are added to `src/hayes_verify/` but `_SWEPT_MODULE_STEM_GLOBS`/`_SWEPT_MODULE_STEMS` are not
  updated in the same commit — this is the specific regression D15-12 exists to prevent, and the
  existing drift assertion (line 126) already makes it fail loudly if the two constants disagree.

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-------------------|
| V2 Authentication | no | This phase performs no authentication — read-only local git and filesystem access only |
| V3 Session Management | no | No session state anywhere in this phase's design |
| V4 Access Control | no | No access-control decision is made by this phase's code — it *reports* publication state, it does not gate access to anything |
| V5 Input Validation | **yes** | Every git object name (commit SHA) and every path string this phase's reader accepts from parsed EMS artifact content (not from a hardcoded literal) must be validated before reaching `subprocess.run`'s argv — following `_require_object_name`'s `OBJECT_NAME_PATTERN` (`^[0-9a-f]{4,40}$`) precedent, plus the `--` separator convention for every path argument (`read_blob_at`'s pattern) |
| V6 Cryptography | no | No cryptographic operation beyond `hashlib.sha256` for blob-content hashing, which is not itself a cryptographic *control* in this phase's design (no signature verification, no key material) |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|----------------------|
| Argument injection via a leading `-` in a caller-supplied path or object name reaching `subprocess.run`'s argv | Tampering | `_require_object_name`-style regex validation before the argv is built, plus a `--` separator before every path-shaped argument — copied verbatim from `stream_git_object_provider.py`/`aa4_git_object_provider.py`'s own already-reviewed pattern (CR-03's finding) |
| Ambient `GIT_DIR`/`GIT_WORK_TREE` environment variables silently redirecting which repository a read targets | Spoofing | `ALLOWED_GIT_ENV_NAMES` rebuild (never inherit-and-filter) plus `repository_root_confirmed`'s defence-in-depth check — both copied verbatim |
| `core.fsmonitor` (or any other config-triggered hook) executing an arbitrary program via an allowlisted verb | Elevation of Privilege | `GIT_CONFIG_OVERRIDES` passed as `-c <setting>` before the verb, outranking every config file — copied verbatim; this is exactly why `status` (needed by AUTH-01) must carry the full `GIT_CONFIG_OVERRIDES` tuple, not a bare invocation |
| `git check-ignore`'s exit-code-1-as-error misread (Pitfall 2) | Tampering (a misclassification silently changes which sources are treated as authority) | A dedicated exit-code-aware wrapper distinguishing 0/1/≥2, tested against both a genuinely-ignored and a genuinely-not-ignored real path |
| A component discovery signature broad enough to match an attacker-plantable file (e.g. a signature matching "any JSON with a `control_id` key" could match a crafted file placed anywhere in the tree) | Spoofing | Out of this phase's realistic threat model — the discovery search is scoped to `src/hayes_verify/` and `schemas/`, both fully controlled by this repository's own commit history, not an external or attacker-writable location. Noted for completeness, not treated as a live risk requiring a dedicated mitigation task. |

## Sources

### Primary (HIGH confidence — direct code/file reads and command output this session)

- `src/hayes_verify/stream_git_object_provider.py` (full read) — hardened reader pattern, D15-03's
  copy source
- `src/hayes_verify/aa4_git_object_provider.py` (full read) — sibling reader, `status` verb
  precedent
- `src/hayes_verify/provenance.py` (full read) — minimal cross-repository resolution precedent
- `tests/test_portfolio_enforced_claim_gate.py` (targeted read, lines 1-200) — `_SWEPT_MODULE_STEM_
  GLOBS`, `_discovery_drift`, non-vacuity test pattern
- `tests/test_lint_line_length_regression.py` (targeted read, lines 100-170) — `_tracked_python_
  surface`, `git ls-files` derivation
- `tests/test_governance_gate_mutation_kills.py` (full read) — the mutation harness shape D15-08
  adapts
- `.planning/phases/14-v1-0-debt-triage/14-14-SUMMARY.md` (full read) — mutation harness provenance
  and "mutation kill, never a count of forms" rule origin
- `DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md` (full read) —
  normative spec, §§3-18
- `.planning/REQUIREMENTS.md` (full read) — AUTH-01..04 verbatim, traceability table
- `.planning/ROADMAP.md` (targeted read) — Phase 15/16 goal text, success criteria
- `.planning/phases/15-authority-resolution-discovery/15-CONTEXT.md` (full read) — all 15 locked
  decisions, discretion items, deferred ideas
- `.planning/STATE.md` (targeted reads) — the `62a8955dc2` pin, deferred items, standing full-suite
  baseline (`1 failed, 1362 passed in 352.67s`)
- `.planning/config.json` (full read) — `nyquist_validation` absent, so Validation Architecture
  section included per instruction
- Direct command output this session: `git --version` (2.54.0.windows.1), `./.venv/Scripts/python.exe
  --version` (3.12.10), `git -C ../ems rev-parse HEAD` (matches pin exactly), `import jsonschema;
  jsonschema.__version__` (4.26.0), `pip`-adjacent `pyproject.toml` dependency read (`jsonschema>=
  4.23,<5`), `find`/`grep` sweeps across `src/hayes_verify/`, `schemas/`, `generated/`, `contracts/`
  for all 17 spec §4 components (see § Decision-by-Decision Guidance #2 for exact commands and
  results)

### Secondary (MEDIUM confidence)

- None — every finding in this document traces to a direct primary-source read or command output
  taken this session. No web search was performed or needed; this phase's entire domain is this
  repository's own existing code and documents.

### Tertiary (LOW confidence)

- None.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH — no new package, every claim verified against the installed venv and
  `pyproject.toml` directly
- Architecture: HIGH — every pattern cited is a direct read of working, committed code in this same
  repository, not an external reference
- Pitfalls: HIGH for Pitfalls 1, 2, 4 (derived directly from measured tree ambiguity and existing
  exit-code semantics); MEDIUM for Pitfall 3 (a reasoned extrapolation from this project's own
  stated defect class, not yet observed to occur in this specific phase)
- Component discovery findings (§ Decision-by-Decision Guidance #2): HIGH for the 14 confidently
  resolved components; explicitly flagged MEDIUM/open for components 2, 9, 12, 16 — the planner must
  close these before or during Wave 0, not treat this table as final

**Research date:** 2026-09-09
**Valid until:** This research is tied to a specific commit state of both `hayes-verify` and
`../ems`. The EMS-side dirty-path count (116) and the exact tracked/untracked file lists are
volatile — re-verify immediately before planning execution begins if more than a few hours have
elapsed, since D15-04 itself anticipates commit drift as a normal condition, not an edge case. The
Hayes-side code patterns cited (git reader shape, discovery pattern, mutation harness) are stable
until a future phase deliberately changes them — treat those as valid for the life of this
milestone (v3.0).
