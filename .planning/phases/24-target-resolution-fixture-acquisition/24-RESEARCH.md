# Phase 24: Target Resolution & Fixture Acquisition - Research

**Researched:** 2026-09-20
**Domain:** Read-only git-object identity resolution and fixture-only evidence acquisition, inside
an established Python/pytest governance codebase (no new runtime dependencies).
**Confidence:** HIGH for what already exists and was measured this session; MEDIUM-LOW for the
concrete shape of net-new Phase 24 modules, which is deliberately unresearched territory
(Claude's Discretion per `24-CONTEXT.md`) and is flagged accordingly throughout.

## Summary

Phase 24 has almost no third-party-library research surface: this is a Python 3 codebase with an
established, heavily-precedented internal idiom (verb-allowlisted read-only git readers, AST-based
"purity"/import-closure gates, a pure-orchestrator/impure-provider split, first-match-wins refusal
chains derived from a single declared tuple, `demo1a_*.py`-glob boundary sweeps). The work is
**apply the existing idiom to two new problems** — verifying a fixture repository's identity against
a contracted SHA, and acquiring evidence read-only for the approved profile's evidence-source
classes — while closing three inherited guard gaps from the Phase 23 close (D24-05, wave 1, before
any other Phase 24 module exists).

Every piece of the target shape already has a close analogue in the tree:
`demo1a_profile_approval_gate.py`'s `_APPROVAL_CHECKS` tuple is the exact template for TARGET-01's
"one refusal code per failure mode" (D24-04); `demo1a_git_reader.py`'s four-verb allowlist
(`cat-file`, `rev-parse`, `for-each-ref`, `merge-base`) already covers everything a read-only
identity resolver needs and is **not** one of the three modules TARGET-02 requires proved
byte-unchanged; and `aa4_real_evidence.py` + `aa4_fixture_evidence_provider.py` is a working,
tested example of the exact pure-orchestrator/impure-fixture-provider split ACQUIRE-02's
"transport-agnostic provider seam" calls for — a reference to **read, not import** (D24-02: Phase 24
builds its own `demo1a_`-namespace seam so it inherits every Phase 23 sweep for free).

The single most consequential finding this session — not previously flagged anywhere in the
canonical refs — is that **the approved profile (R1, 21 controls) uses four evidence-source classes
that neither ACQUIRE-01 nor ACQUIRE-02 names an acquisition path for.** ACQUIRE-01/02 and the
ROADMAP goal text name exactly two kinds, "repository evidence" and "platform evidence" — traced to
`DEMO_1A_PROFILE_CANDIDATE.json`'s own R2-rule text, which restricts to `EMS_REPOSITORY_EVIDENCE` /
`EMS_PLATFORM_EVIDENCE` only. But the developer's M2 ruling selected **R1** (21 controls, not R2's
17), and R1 includes four controls (EMS-CTRL-030, 052, 062, 075) whose classes are
`EMS_SERVICE_EVIDENCE`, `EMS_ORGANIZATIONAL_EVIDENCE`, `EMS_APPLICATION_EVIDENCE` and
`EMS_EMS_EVIDENCE` respectively — none of which is "repository" or "platform" evidence. All four
already carry `when_authority_absent: "UNSUPPORTED"` in the approved profile, which is consistent
with (but does not itself prove) an "acquisition intentionally not attempted for these four" design.
See Open Questions.

**Primary recommendation:** Wave 1 is a guard-only plan closing T-23-105/AR-4, VER-23-01 and
SEC-23-01 exactly as `24-CONTEXT.md` D24-05 specifies, touching no acquisition code. Later waves
build `demo1a_evidence_acquisition.py` (the fixed `acquire_repository_evidence` entry point,
D24-01) as a **pure orchestrator** in the `aa4_real_evidence.py` shape, a **new, separate**
`demo1a_`-namesped impure fixture/platform provider module (name is Claude's discretion) in the
`aa4_fixture_evidence_provider.py` shape, and a **target resolver** module built directly on
`demo1a_git_reader.py` (reused, not re-implemented) whose four-code refusal chain follows
`demo1a_profile_approval_gate._APPROVAL_CHECKS`'s exact "declared tuple == enforced order,
resolved by name at call time" pattern. Before any of that: get the developer or the planner to
resolve the four-evidence-class scope gap above, because it changes what `acquire_repository_evidence`
must be able to return.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Target identity resolution (verify declared identity == contracted SHA) | Domain logic (`src/hayes_verify`, git-object tier) | — | Pure read-only verification over git objects; no HTTP/API tier exists in this milestone (fixtures only, CLAUDE.md § Scope) |
| Repository evidence acquisition (git content at contracted SHA) | Domain logic (`src/hayes_verify`, git-object tier) | Fixture filesystem (`tests/fixtures/demo1a/...`) | Reads committed/throwaway git objects through `demo1a_git_reader`; no network tier permitted |
| Platform evidence acquisition (non-repository classes) | Domain logic (impure provider module) | Fixture filesystem (authored JSON response fixtures) | Transport-agnostic seam over recorded fixture bytes; a live HTTP transport is explicitly deferred to DEMO-1B (v4.1), out of scope here |
| Provenance stamping / digest recomputation | Domain logic (pure builder functions) | — | Mirrors `aa4_fixture_evidence_provider.build_fixture_evidence_record`'s canonicalize-then-hash pattern; no external service |
| Evidence-record schema conformance | Contract tier (`schemas/demo1a_assessment_package.schema.json` `$defs/evidence_record`, frozen by Phase 21) | — | Phase 24 produces conformant records; it does not touch the schema (closed surface, override precedent) |
| Import-closure / network-block proof | Test tier (`tests/test_aa4_launcher_purity.assert_pure`-style analyser, `tests/aa4_suite_netblock.py`) | — | Proof-of-absence controls belong beside the module they prove, not inside production code |
| Credential sweep coverage of new fixtures | Test tier (`tests/test_aa4_suite_credential_sweep.py`, repository-wide `git ls-files` derivation) | — | Already covers any new tracked-or-untracked-but-not-ignored path automatically; no phase-specific code needed |

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

- **D24-01 (acquisition entry-point naming).** The repository-evidence acquisition entry point is
  `acquire_repository_evidence`, in module `demo1a_evidence_acquisition.py`. Binding on every plan
  in this phase: no new Phase 24 module, function, constant or test name may contain
  `applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, or
  `live_evaluat`. After adding any new `src/hayes_verify` module, run **all**
  `tests/test_demo0_*.py`, not just this phase's own files.
- **D24-02 (platform-evidence provider seam).** Build a **new `demo1a_`-namespace provider seam**,
  rather than reusing or adapting `aa4_fixture_evidence_provider.py`. The cost accepted is
  re-implementation rather than reuse of 307 proven lines, bought in exchange for inheriting every
  Phase 23 sweep without widening SEC-23-01's exposure.
- **D24-03.** The seam is **transport-agnostic** and platform evidence comes **only** from
  authored, recorded fixture responses. An import-closure check and the network block must prove no
  network call is possible (ROADMAP criterion 3).
- **D24-04 (target-identity failure taxonomy).** **One named refusal code per failure mode** — a
  moved ref, a short SHA, a substituted repository and a missing object each get their own code.
  Shape to follow: Phase 23's 11-code first-match-wins chain, with the declared tuple derived from
  the enforced order so the two cannot drift (IN-01). Each code gets its own named test and a
  load-bearing negative control that fires when the control is removed. Per-code reachability must
  be provable.
- **D24-05 (guard-work sequencing).** A **dedicated guard plan, first** — wave 1 closes all three
  inherited guard items before any other Phase 24 module exists:
  1. **T-23-105 / AR-4** — widen the composed ancestry walk in `demo1a_profile_ancestry.py` (a
     supplementary first-parent walk over the declared set using `read_commit`, `diff_tree_blobs`,
     `is_ancestor`, all already in `demo1a_git_reader.ALLOWED_GIT_VERBS`, unioned with the composed
     findings, leaving `demo1a_checkpoint_ancestry.py` untouched under override 28) **and** populate
     `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` (ships empty), in the same phase.
  2. **VER-23-01** — widen `_consumes_a_profile` in `tests/test_demo1a_profile_boundaries.py` to
     treat the candidate path `docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json`, or an unruled rule id,
     as consumption, with a named test and a planted leg proving it fires. Developer-ruled
     2026-09-20, verbatim: "Widen the sweep (Recommended)".
  3. **SEC-23-01** — the boundary sweeps iterate `_all_module_names()` =
     `directory.glob("demo1a_*.py")`, so a non-`demo1a_`-prefixed later-phase module is invisible to
     both sweeps (T-23-43, T-23-50). D24-02's choice of a `demo1a_` seam keeps this phase's own
     modules inside the existing glob; the remedy here is about later-phase and non-`demo1a_`
     modules, not about Phase 24's own surface.

### Claude's Discretion

Module decomposition beyond the two names fixed in D24-01 (`acquire_repository_evidence` /
`demo1a_evidence_acquisition.py`), the internal shape of the provider seam, the concrete
refusal-code spellings, wave count and plan boundaries beyond "guards first", and the fixture
repository layout.

### Deferred Ideas (OUT OF SCOPE)

- **IN-02, IN-03, IN-05, IN-07** from `23-REVIEW.md` remain open as information under Phase 23's
  override 40 (an orchestrator decision, not a developer ruling). Not Phase 24 work unless a Phase
  24 change touches the same code.
- **The Phase 23 governance sweep's declared sets are stale** (12 undeclared documents, all still
  swept by the live glob; only the reach checks are stale). Belongs to a Phase 23 housekeeping pass
  or the milestone close, not to Phase 24.
- **The ROADMAP criterion-2 rewording** recorded in `23-13-SUMMARY.md` is an orchestrator edit, not
  a Phase 24 plan task.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| TARGET-01 | A read-only target resolver verifies at read time that a fixture repository's declared identity resolves to exactly the contracted SHA; a moved ref, short SHA, substituted repository or missing object is each a governed stop. | § B below: `demo1a_git_reader`'s four verbs are sufficient; `demo1a_profile_approval_gate._APPROVAL_CHECKS` is the exact refusal-chain template; `_init_throwaway`/`_throwaway_git` (`tests/test_demo1a_profile_consumption_gate.py:83-94`) is the established fixture-repo-under-`tmp_path` idiom for provoking each failure mode without a network call. |
| TARGET-02 | The resolver uses its own verb allowlist. A named check proves the three existing pinned allowlists (`aa4_git_object_provider.py`, `stream_git_object_provider.py`, `demo0_git_reader.py`) stay byte-unchanged. | § B: `demo1a_git_reader.ALLOWED_GIT_VERBS` (four verbs) is **not** one of the three pinned modules and may be reused as-is; override 28's `git diff --quiet <rev> -- <paths>` pattern is the byte-unchanged proof shape, pinned to a stated revision (this session's HEAD: `398e70353c52c8a6c10132e655b559b9861d6781`). |
| ACQUIRE-01 | Repository evidence is acquired read-only from fixture repositories at the contracted SHA, for exactly the evidence-source classes the approved profile names. | § C: 15 of the approved profile's 21 controls carry `EMS_REPOSITORY_EVIDENCE`; `demo1a_git_reader.walk_blobs`/`read_blob_bytes`/`diff_tree_blobs` already provide everything needed to read committed content at a pinned SHA. |
| ACQUIRE-02 | Platform evidence comes only from authored, recorded fixture responses, behind a transport-agnostic provider seam. An import-closure check and the network block prove no network call is possible. | § C: 2 controls carry `EMS_PLATFORM_EVIDENCE`; `aa4_fixture_evidence_provider.py` + `aa4_real_evidence.py` is a working reference for the seam shape; `tests/test_aa4_launcher_purity.assert_pure`/`import_closure` is the reusable import-closure analyser; `tests/aa4_suite_netblock.py` is the existing socket-level network block. **Open question:** 4 more controls carry three other evidence classes this requirement text does not name — see Open Questions. |
| ACQUIRE-03 | Every evidence record carries provenance (source, method, time, digest) with the fixture source marker. Digests are recomputed rather than trusted, and a package containing unmarked evidence is refused. | § C: the exact shape already exists, frozen, at `schemas/demo1a_assessment_package.schema.json:150-178` (`evidence_record`: `evidence_record_id`, `evidence_source_class`, `source` pinned `^fixture:...$`, `acquisition_method`, `recorded_at_utc`, `content_sha256`); `tests/fixtures/demo1a/contracts/assessment_package.valid.json` already exercises this shape with example values `FIXTURE_FILE_READ`/`FIXTURE_RECORDED_RESPONSE`. |
| ACQUIRE-04 | Recorded fixtures contain no credential or token material. A named test proves the credential sweep covers every new fixture directory. | § D: `tests/test_aa4_suite_credential_sweep.py` derives its surface from `git ls-files` (tracked) union `git ls-files --others --exclude-standard` (untracked-but-not-ignored) — any new fixture directory under `tests/fixtures/` is automatically covered once files exist there; no phase-specific sweep code is needed, only placement outside `.gitignore`'s `generated/`/`evidence/` entries. |

</phase_requirements>

## Project Constraints (from CLAUDE.md)

These are binding on every Phase 24 plan; the planner should treat them with the same authority as
locked decisions:

1. **Threat models: a mitigation must name what enforces it.** Every `mitigate` row in a plan's
   STRIDE register must name a test function, schema constraint, or runnable command, or carry
   `accept` with a rationale. A gate the plan describes but does not create must name the task that
   creates it.
2. **Interpreter binding (T-1-28).** Always `./.venv/Scripts/python.exe`, never bare `python`.
   Measured this session: this repository's own venv is at that path and was used for every command
   below.
3. **Protected worktree (T-1-11).** No `git clean`/`reset`/`stash`/`checkout --`. No
   `ruff check --fix` or repo-wide `ruff check`. Porcelain baseline measured this session:
   **265** lines (`git status --porcelain | wc -l`, 2026-09-20) — matches the figure `STATE.md`
   records at the Phase 23 close, confirming no drift since.
4. **Scope.** No live run, live evidence acquisition, GitHub App use, workflow dispatch, push,
   merge, or binding activation in any phase of this milestone. Every success criterion must be
   checkable by fixture test, code inspection, or written record.
5. **Human checkpoints.** Never auto-approved, never agent-authored, never re-ruled or
   re-interpreted once genuinely performed. D24-01..05 and the Phase 23
   `23-CHECKPOINT-PROFILE-REVIEW.md` ruling (committed alone at `3c8e899f0c`) are both in this
   category for Phase 24 — read-only.
6. **Bash cwd persistence / piped pytest exit codes / never `--basetemp`.** Use absolute paths;
   never judge a pytest result from a piped command's exit code; never pass `--basetemp`.

## Standard Stack

No new third-party package is needed for this phase. Everything Phase 24 requires is already an
installed, imported dependency of this codebase:

| Library | Version (measured) | Purpose | Why no new install |
|---------|---------|---------|--------------|
| `jsonschema` | Already a dependency (imported by `aa4_evidence_contract.py`, `demo1a_contracts.py`) | Schema conformance of evidence records / target contracts | Frozen Phase 21 schemas already validate this phase's output shape |
| `referencing` | Already a dependency (imported alongside `jsonschema`) | Cross-`$ref` schema resolution | Same registry pattern `demo1a_contracts.py` already uses |
| stdlib `subprocess`, `hashlib`, `json`, `pathlib`, `datetime`, `ast`, `re` | stdlib | Git invocation, digests, fixture reads, clock, import-closure analysis, refusal-record parsing | Every one of these is already used by the modules this phase's design is copied from |

**Installation:** none. `pip show jsonschema referencing` (or equivalent) is a verification step
only, not an install step; both are already resolvable inside `./.venv`, evidenced by every
existing `demo1a_*` and `aa4_*` module that imports them successfully in the current test suite.

**Version verification:** not applicable — no new package, no new pin.

## Package Legitimacy Audit

**Not applicable.** This phase introduces no new external package. `pip`/`npm` legitimacy
verification (slopcheck, registry lookups) is skipped because there is nothing to verify: every
import this phase's design calls for is already present in `pyproject.toml`'s existing dependency
set and already imported successfully by modules in the current tree (`demo1a_contracts.py`,
`aa4_evidence_contract.py`). If a plan later proposes any package not already imported somewhere in
`src/hayes_verify/`, that proposal must re-trigger the Package Legitimacy Gate before being written
into a plan.

## Architecture Patterns

### System Architecture Diagram

```
                    docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json
                    (reached ONLY through demo1a_profile_approval_gate.load_approved_profile)
                                          |
                                          v
                    profile.evidence_source_classes (6 tokens; 21 controls)
                                          |
                    +---------------------------------------------------+
                    |                                                   |
         EMS_REPOSITORY_EVIDENCE (15 ctrls)                 EMS_PLATFORM_EVIDENCE (2 ctrls)
         [+ 4 ctrls in other classes -- see Open Questions]
                    |                                                   |
                    v                                                   v
    +----------------------------------+          +---------------------------------------+
    | TARGET RESOLUTION (TARGET-01/02) |          | PLATFORM PROVIDER SEAM (ACQUIRE-02/03) |
    | new module, built on             |          | new demo1a_-namespace impure module,   |
    | demo1a_git_reader (4-verb        |          | shaped like aa4_fixture_evidence_       |
    | allowlist, reused not re-built)  |          | provider.py (read ONLY, no import      |
    |                                  |          | of *this* module by the pure entry     |
    | fixture repo (tmp_path throwaway |          | point -- injected zero-arg seam only)  |
    | in tests; committed fixture repo |          |                                         |
    | for the golden/demo case) -------+          | tests/fixtures/demo1a/<platform>/*.json|
    |                                  |          | authored, recorded response fixtures    |
    | refusal chain (D24-04):          |          +---------------------------------------+
    |  TARGET_REF_MOVED                |                          |
    |  TARGET_SHA_TOO_SHORT            |                          |
    |  TARGET_REPOSITORY_SUBSTITUTED   |                          |
    |  TARGET_OBJECT_MISSING           |                          |
    +----------------------------------+                          |
                    |                                              |
                    +--------------------+   +----------------------+
                                         v   v
                          demo1a_evidence_acquisition.py
                          acquire_repository_evidence(...)   [D24-01, FIXED NAME]
                          PURE orchestrator (aa4_real_evidence.py shape):
                          reaches both provider seams only through injected
                          zero-argument callables; never imports either
                          provider module directly (assert_pure-style gate)
                                          |
                                          v
                     evidence_record  (schemas/demo1a_assessment_package.schema.json
                                        $defs/evidence_record, FROZEN Phase 21 shape)
                     { evidence_record_id, evidence_source_class, source: "fixture:...",
                       acquisition_method, recorded_at_utc, content_sha256 (RECOMPUTED) }
                                          |
                                          v
                    (Phase 25 consumes evidence_record objects through this seam only --
                     out of scope here, EVALUATE-01)
```

### Recommended Project Structure

Following the flat `src/hayes_verify/demo1a_*.py` module-per-concern layout every Phase 20-23
plan used (no subpackages are introduced anywhere in this namespace):

```
src/hayes_verify/
├── demo1a_target_resolution.py        # NEW (name is discretion). TARGET-01/02.
│                                       # Built on demo1a_git_reader; refusal chain shape from
│                                       # demo1a_profile_approval_gate._APPROVAL_CHECKS.
├── demo1a_evidence_acquisition.py     # NEW, FIXED NAME (D24-01). acquire_repository_evidence.
│                                       # PURE orchestrator; zero-argument injected seams only.
├── demo1a_platform_evidence_provider.py  # NEW (name is discretion; D24-02: new demo1a_ seam).
│                                       # IMPURE: pathlib/hashlib/datetime/json capability holder,
│                                       # shaped like aa4_fixture_evidence_provider.py.
├── demo1a_profile_ancestry.py         # EDITED (D24-05 guard item 1): widen the composed walk,
│                                       # populate PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS.
tests/
├── test_demo1a_target_resolution.py   # NEW
├── test_demo1a_evidence_acquisition.py # NEW
├── test_demo1a_platform_evidence_provider.py  # NEW
├── test_demo1a_profile_boundaries.py  # EDITED (D24-05 guard item 2): widen _consumes_a_profile
├── test_demo1a_phase23_governance.py or a new test_demo1a_phase24_governance.py  # EDITED/NEW
│                                       # (D24-05 guard item 3): SEC-23-01 module-scope remedy
tests/fixtures/demo1a/
├── target_repositories/               # NEW. Throwaway-shaped committed fixture repos, OR
│                                       # (more likely, see Pattern below) test-time-only tmp_path
│                                       # repos with no committed .git objects at all.
├── platform/                          # NEW. Authored, recorded platform-response JSON fixtures,
│                                       # following the existing tests/fixtures/demo1a/contracts/
│                                       # and .../golden/ sibling layout.
```

### Pattern 1: Reuse the four-verb reader; do not build a fifth git-reading module

**What:** `demo1a_git_reader.py`'s `ALLOWED_GIT_VERBS` (`cat-file`, `rev-parse`, `for-each-ref`,
`merge-base`) is `frozenset`, hardened (env rebuild, `-c` config overrides, `--no-optional-locks`,
full-40-hex-only object names, `refs/`-namespace-only refnames), and reusable against **any**
`repository_root: Path` — it hardcodes no root of its own (unlike `stream_git_object_provider.py`).
It is not one of the three modules TARGET-02 requires proved byte-unchanged.

**When to use:** TARGET-01's resolver needs exactly: `read_commit` (does the SHA resolve to a real
commit object — the missing-object case), `resolve_ref` (does a named ref still point at the
contracted SHA — the moved-ref case, using the existing `REFNAME_PATTERN`-confined `for-each-ref`),
and comparison logic in Python for short-SHA rejection (mirroring `OBJECT_NAME_PATTERN`'s
40-hex-only `_require_object_name`, already present) and repository-substitution detection (see
Pattern 2).

**Example:**
```python
# Source: src/hayes_verify/demo1a_git_reader.py:347-376 (existing, read-only, four verbs)
def read_commit(commit: str, *, repository_root: Path) -> dict:
    """Return {"tree", "parents", "subject"} for a commit addressed by full SHA."""
    _require_object_name(commit)   # rejects short/malformed SHA before subprocess is ever called
    returncode, out, stderr = _run_git("cat-file", "commit", commit, repository_root=repository_root)
    if returncode != 0:
        raise GitReadError(...)    # a missing object -> non-zero returncode -> this raise
    ...
```

**Do not** create `TARGET-02`'s "own verb allowlist" as a brand-new frozenset copied a fifth time.
Every prior "own allowlist" copy in this codebase (Phase 2's `aa4_git_object_provider.py`, Phase 7's
`stream_git_object_provider.py`, Phase 15's `demo0_git_reader.py`, Phase 20's `demo1a_git_reader.py`)
was justified by a **different closed surface / different phase boundary**, each time with an
explicit "KEPT/ADDED/DROPPED, one line each" audit (`demo1a_git_reader.py:16-27`). Phase 24 has no
comparable justification: it is squarely inside the `demo1a_` surface `demo1a_git_reader.py` was
built for. TARGET-02's "its own verb allowlist" is most plausibly satisfied by: the resolver reaches
subprocess **only** through `demo1a_git_reader` (never through any of the three legacy providers,
never through a raw `subprocess.run`), which is itself a verifiable AST/import-closure claim in the
`assert_reach_only_sanctioned_subprocess_readers` shape `tests/test_demo1a_profile_boundaries.py`
already applies to every Phase 23 module. See Open Questions for the residual ambiguity.

### Pattern 2: The refusal chain — one declared tuple, resolved by name at call time

**What:** `demo1a_profile_approval_gate._APPROVAL_CHECKS` is a `tuple[tuple[code, predicate_name]]`
that `approved_profile_refusal` walks first-match-wins, resolving each predicate through
`globals()` at call time (not a closure captured at import time), so a test's `monkeypatch.setattr`
rebinding of either the tuple or a predicate is observed. `APPROVAL_GATE_REFUSAL_CODES` is
*derived* from `_APPROVAL_CHECKS` (`code for code, _predicate in _APPROVAL_CHECKS`), never a second
hand-written literal — this is exactly IN-01's fix and is what keeps the declared order and the
enforced order from drifting.

**When to use:** TARGET-01's four codes (moved ref, short SHA, substituted repository, missing
object; D24-04) should be declared as one such tuple, e.g. `_TARGET_CHECKS`, walked in an order the
planner states a reason for (the Phase 23 gate's docstring at
`demo1a_profile_approval_gate.py:216-222` shows the expected level of "why this order" reasoning).

**Example:**
```python
# Source: src/hayes_verify/demo1a_profile_approval_gate.py:223-254 (existing pattern to copy)
_APPROVAL_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (PROFILE_EMS_PIN_NOT_CONFIRMED, "_pin_confirmed"),
    ...
)
APPROVAL_GATE_REFUSAL_CODES: Final[tuple[str, ...]] = _LOADER_REFUSAL_CODES + tuple(
    code for code, _predicate in _APPROVAL_CHECKS
)

def approved_profile_refusal(profile, *, repository_root, reachable_from) -> str | None:
    ...
    namespace = globals()
    for code, predicate in _APPROVAL_CHECKS:
        if not namespace[predicate](profile, text):
            return code
    return None
```

Each code needs (per D24-04 and CLAUDE.md § Threat models): its own named test, plus a
`*_is_load_bearing` control (`demo1a_profile_approval_gate.py:71-74`'s pattern:
`monkeypatch.setattr` the predicate to a neutral form, observe the module's answer change) proving
the chain reads the tuple at call time rather than at import time.

### Pattern 3: Pure orchestrator / impure provider split, with zero-argument seams

**What:** `aa4_real_evidence.py` (pure: imports only `__future__`/`typing`, proved by
`assert_pure`) decides outcomes from whatever four injected `Protocol` seams report, and never
imports `aa4_fixture_evidence_provider.py` (the impure capability holder for filesystem/clock/hash)
directly — `test_real_evidence_import_closure_is_allowlisted` and
`test_real_evidence_does_not_import_its_providers` are the two enforcing checks. Every seam is a
**zero-argument callable** bound at construction time (`FixtureEvidenceSource.__init__` binds
`fixture_dir`; `__call__` takes only `self`) — the reasoning
(`aa4_fixture_evidence_provider.py:12-20`) is that a seam typed `(path: Path)` calling
`.read_text()` would pass an import-closure check while holding full filesystem capability; only a
zero-argument contract makes the purity claim *true*, not merely *green*.

**When to use:** `demo1a_evidence_acquisition.acquire_repository_evidence` (the D24-01 fixed name)
should follow this shape exactly, but under a **new** `demo1a_`-namespace impure provider (D24-02) —
not an import of `aa4_fixture_evidence_provider.py`.

**Example (digest recomputation, the ACQUIRE-03 "recomputed rather than trusted" pattern):**
```python
# Source: src/hayes_verify/aa4_fixture_evidence_provider.py:131-169 (reference shape to copy, not import)
canonical = json.dumps(observation, sort_keys=True)
digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
source = FIXTURE_SOURCE_PREFIX + _repository_relative(resolved)   # "fixture:" + repo-relative path
```
Phase 24's `content_sha256` field (schema-required, see Code Examples) must be computed this way —
from the bytes/content the record actually carries — never copied from a fixture file's own
pre-declared digest field, which is what "recomputed rather than trusted" (ACQUIRE-03) rules out.

### Pattern 4: Throwaway fixture repositories under `tmp_path`, never committed `.git` objects

**What:** `tests/test_demo1a_profile_consumption_gate.py:83-94`'s `_init_throwaway` /
`_throwaway_git` helpers build a bare git repository under pytest's `tmp_path`
(`git -c init.defaultBranch=main init -q`, then `user.name`/`user.email` config), entirely at test
time, with no network call and no committed `.git` directory anywhere in the tree. Repository
override 3 (carried into every Phase 20-23 plan, cited by `23-01-PLAN.md:218`) names this
explicitly: "no history operations outside a `tmp_path` throwaway through `_throwaway_git`".

**When to use:** every one of TARGET-01's four failure-mode fixtures (moved ref, short SHA,
substituted repository, missing object) is most naturally built this way: create a throwaway repo,
commit a blob, record its SHA as "the contract's SHA", then **for the test to observe the
failure**, either move a ref away from it (`git update-ref` under the throwaway repo, or a
second commit on the branch), pass a truncated SHA string in Python (no git call needed — the
resolver's own object-name guard should reject it before any subprocess call, mirroring
`demo1a_git_reader._require_object_name`), point the resolver at a *second*, unrelated throwaway
repo while keeping the same "declared name" (substituted repository), or reference a SHA that was
never committed anywhere (missing object).

**A committed fixture repository is a different, secondary need**: for the phase's golden/example
case (mirroring `tests/fixtures/aa4_runs/golden_sealed_run_002_FIXTURE_NOT_A_REAL_RUN.json` and
`tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json`) a small, real, throwaway-shaped
git history may need to be *committed* into `tests/fixtures/demo1a/` so a non-tmp_path,
byte-stable positive-path test exists. Whether to commit an actual nested `.git` directory (which
`git ls-files` and most tooling in this repository do not expect) or a serialized/rebuildable form
is unresolved — see Open Questions.

### Anti-Patterns to Avoid

- **Re-declaring `ALLOWED_GIT_VERBS` a fifth time without a KEPT/ADDED/DROPPED audit.** Every prior
  copy in this codebase justified its existence explicitly; an unjustified fifth copy is exactly
  the "prose asserting a control" pattern CLAUDE.md's central rule exists to catch.
- **A refusal-code tuple that is not the single source of the enforced order.** IN-01
  (`demo1a_profile_approval_gate.py:243-249`) is the concrete, already-fixed instance of this class
  of defect; do not reintroduce it in the target-resolution chain.
- **A seam typed to accept a `Path` or any non-`self` argument in the pure orchestrator's provider
  contract.** `aa4_fixture_evidence_provider.py:12-20` documents exactly why this defeats the
  import-closure proof (`assert_pure` cannot see an injected filesystem capability).
- **Trusting a fixture's own pre-declared digest field as `content_sha256`.** ACQUIRE-03 requires
  recomputation; `aa4_fixture_evidence_provider.build_fixture_evidence_record` already demonstrates
  the correct alternative (hash the canonicalized content the record carries).
- **Committing a fixture under `generated/` or `evidence/`.** Both are `.gitignore`d (confirmed
  this session, `.gitignore:1-10`); an untracked-but-not-ignored path under either directory is
  `ignored`, which outranks `not tracked` in git's own classification — `generated-dir-artifacts-
  cannot-classify-candidate` (user memory) — so such a fixture would be invisible to the credential
  sweep (ACQUIRE-04 would be vacuous). Use `tests/fixtures/demo1a/...` instead, which is neither
  ignored nor already excluded.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Read-only, hardened, argument-injection-safe git invocation | A new `subprocess.run` wrapper | `demo1a_git_reader.py` (import and call; do not fork) | Already hardened against `GIT_DIR`/`GIT_WORK_TREE` override, `core.fsmonitor`/`core.hooksPath` injection, abbreviated-SHA/ref-position confusion, and optional-lock writes (CR-01 of Phase 20's own review); a fork would need to re-earn all of that from scratch |
| First-match-wins refusal chain with a declared/enforced order | A hand-written `if/elif` chain plus a separately-typed constant tuple | The `_APPROVAL_CHECKS`-style single derived tuple, predicates resolved by name at call time | IN-01 (`23-REVIEW.md`) is the concrete, already-repaired instance of exactly this hand-rolled defect in this same codebase |
| Import-closure / "no network capability" proof | A new hand-rolled AST walker | `tests/test_aa4_launcher_purity.assert_pure`/`import_closure` (import and reuse, per `tests/test_aa4_real_evidence_purity.py`'s own precedent of importing rather than reimplementing) | A second copy could silently diverge from the one already proved non-vacuous against nine violator fixtures — this codebase's own stated T-1-19/T-1-22 failure class |
| In-process socket blocking for a "no live call" proof | A per-module monkeypatch of `socket` | `tests/aa4_suite_netblock.py`'s `-p tests.aa4_suite_netblock` plugin (opt-in, `pytest_configure`-installed) | Already handles idempotence, restoration, and the two-module-identity hazard `-p` loading creates; documented as *not* covering the subprocess channel, which the import-closure gate covers instead |
| JSON-schema evidence-record validation | A hand-written field checker | `demo1a_contracts.load_schema` + `jsonschema.Draft202012Validator` over the frozen `schemas/demo1a_assessment_package.schema.json` `$defs/evidence_record` | The shape is already frozen (Phase 21, C2-approved) and byte-unchanged for the whole of Phases 22-23; Phase 24 populates it, never edits it |
| Repository-wide credential/secret sweep | A phase-scoped grep | `tests/test_aa4_suite_credential_sweep.py` (already repository-wide, `git ls-files`-derived) | Automatically covers any new fixture directory the moment files exist there; a phase-scoped duplicate would only narrow coverage, never widen it |

**Key insight:** almost nothing about this phase is genuinely novel engineering. The risk is not
"can this be built" — every primitive already exists, proven, in this tree — the risk is copying a
shape that has *already been through a review cycle and had defects found and fixed* (IN-01, CR-01,
D5-11/12, WR-04, WR-07/WR-G08/WR-G09 are all examples of a first attempt that needed a second pass)
versus re-deriving a weaker version of the same shape from first principles and re-discovering the
same defects.

## Runtime State Inventory

Not applicable — this is a greenfield-within-the-milestone phase (new modules, new fixtures), not a
rename/refactor/migration phase. No existing production string, key or identifier is being renamed.

## Common Pitfalls

### Pitfall 1: Treating the target contract schema's absence of a ref field as meaning "no moved-ref case exists"

**What goes wrong:** `schemas/demo1a_target_contract.schema.json` (read this session, in full) has
exactly two identity fields — `repository.repository_name` and `repository.commit_sha` — and its
own description states "no ref, branch, tag or other movable-identity field exists anywhere in this
shape." A planner could read this and conclude TARGET-01's "moved ref" failure mode is vacuous for
this contract shape.

**Why it happens:** the *contract* correctly forbids a ref from ever being the pinned identity. But
the *resolver*, to locate "the current state of the named repository" at read time, necessarily
resolves `repository_name` to a filesystem location and then must confirm that location's state —
and that confirmation path may itself pass through a ref (e.g., confirming the fixture repository's
default branch, or a registry entry, still agrees with the contract) even though the contract text
never carries one.

**How to avoid:** design the resolver's identity-confirmation step explicitly (see Open Questions)
rather than assuming the schema's ref-free shape makes the moved-ref code unreachable. D24-04
requires *per-code reachability* to be provable — an unreachable code would fail that requirement
outright.

**Warning signs:** a `TARGET_REF_MOVED`-shaped code with no test that can actually drive it RED
(the same "declared but unreachable" shape CLAUDE.md's central rule exists to catch).

### Pitfall 2: Assuming ACQUIRE-01/02's two named evidence kinds cover the whole approved profile

**What goes wrong:** building acquisition support for exactly `EMS_REPOSITORY_EVIDENCE` and
`EMS_PLATFORM_EVIDENCE` and believing ACQUIRE-01+02 together satisfy "for exactly the evidence-source
classes the approved profile names" (ROADMAP criterion 3's own wording).

**Why it happens:** ACQUIRE-01 and ACQUIRE-02's requirement text was very plausibly drafted assuming
R2 (17 controls, provably restricted to those two classes by its own membership-rule text) would be
the ruled candidate — but the developer ruled R1 (21 controls) at the Phase 23 checkpoint, and R1
includes four controls in three other classes. See Open Questions — this is not resolved by this
research and needs a planner/developer decision, not a silent narrowing.

**How to avoid:** before writing the acquisition plan, get an explicit ruling (or at minimum, an
explicit, disclosed planner decision recorded the way `demo1a_profile_approval_gate.py`'s own
"orchestrator decision, not a developer ruling" annotations are recorded) on what
`acquire_repository_evidence` does for the four EMS-CTRL-030/052/062/075-shaped controls.

**Warning signs:** ROADMAP criterion 3 says "for exactly the evidence-source classes the approved
profile names" — plural, unscoped to two — while a plan's acceptance criteria only test two classes.

### Pitfall 3: A `demo1a_` provider seam that satisfies `assert_pure` today but still holds filesystem capability

**What goes wrong:** copying the *shape* of `aa4_real_evidence.py`'s pure module without copying the
**zero-argument seam discipline** — e.g., typing a seam `def __call__(self, fixture_path: Path)`.
`assert_pure`'s import-closure check cannot see this; it only inspects imports and forbidden call
names, not argument types (`aa4_fixture_evidence_provider.py:12-20` states this as measured fact,
"probe R1").

**How to avoid:** every seam the pure orchestrator's `Protocol`s declare must take only `self`
(mirroring `test_every_seam_call_signature_is_zero_argument`'s pattern, referenced at
`aa4_fixture_evidence_provider.py:206-211`); bind every argument at `__init__` time instead.

**Warning signs:** a `Protocol.__call__` signature with any parameter beyond `self`.

### Pitfall 4: A byte-unchanged proof using a bare `git diff` instead of a pinned revision

**What goes wrong:** `git diff --quiet -- <paths>` with no revision argument compares the working
tree to the index (or HEAD, depending on staging), which passes vacuously the moment a change to
one of the three pinned files is **committed** — exactly override 28's stated rationale.

**How to avoid:** `git diff --quiet <pinned-revision> -- <paths>`, where `<pinned-revision>` is a
revision from *before* Phase 24 starts. This session's HEAD, `398e70353c52c8a6c10132e655b559b9861d6781`,
is a defensible pin the planner can cite (re-verify at plan-writing time, since further commits may
land before Phase 24's first plan executes).

**Warning signs:** an acceptance criterion reading `git diff --quiet -- <paths>` with no revision.

## Code Examples

### The frozen evidence-record shape Phase 24 must produce (read, not editable)

```json
// Source: schemas/demo1a_assessment_package.schema.json:150-178 (Phase 21, C2-approved, frozen)
{
  "evidence_record_id": "EV-0001",
  "evidence_source_class": "EMS_REPOSITORY_EVIDENCE",
  "source": "fixture:demo1a-fixture-repository/README.md",
  "acquisition_method": "FIXTURE_FILE_READ",
  "recorded_at_utc": "2026-09-20T00:00:00Z",
  "content_sha256": "<sha256 hex, recomputed from the record's own content, never copied>"
}
```
`source` is schema-pinned `^fixture:[^ \t\r\n]+$` — every record this phase produces must carry the
literal `fixture:` prefix (T-21-24's own stated purpose: "so it can never be read as live
evidence"). `acquisition_method` and `evidence_source_class` are both only pattern-constrained
(`^[A-Z][A-Z0-9_]{2,63}$`), not schema-enumerated — the concrete token vocabulary
(`FIXTURE_FILE_READ`, `FIXTURE_RECORDED_RESPONSE` are the two example values already committed in
`tests/fixtures/demo1a/contracts/assessment_package.valid.json`) is this phase's own choice to
make, consistent with existing precedent but not locked by the schema.

### An existing, working committed evidence-record fixture (precedent, not this phase's own output)

```json
// Source: tests/fixtures/demo1a/contracts/assessment_package.valid.json (excerpt, committed Phase 21)
[
  {
    "acquisition_method": "FIXTURE_FILE_READ",
    "content_sha256": "aaaa...(64 hex)",
    "evidence_record_id": "EV-0001",
    "evidence_source_class": "FIXTURE_REPOSITORY_CONTENT",
    "recorded_at_utc": "2026-09-17T00:00:00Z",
    "source": "fixture:demo1a-fixture-repository/README.md"
  },
  {
    "acquisition_method": "FIXTURE_RECORDED_RESPONSE",
    "content_sha256": "bbbb...(64 hex)",
    "evidence_record_id": "EV-0002",
    "evidence_source_class": "FIXTURE_PLATFORM_RESPONSE",
    "recorded_at_utc": "2026-09-17T00:00:00Z",
    "source": "fixture:platform/branch_protection.json"
  }
]
```
This fixture's `evidence_source_class` values (`FIXTURE_REPOSITORY_CONTENT` /
`FIXTURE_PLATFORM_RESPONSE`) are illustrative schema-validity placeholders predating Phase 23's real
six-token vocabulary (`EMS_REPOSITORY_EVIDENCE` etc.) — do not copy these two literal strings into
Phase 24 production code; they demonstrate the *shape*, not the real token set.

### The import-closure analyser signature to reuse

```python
# Source: tests/test_aa4_launcher_purity.py:104-151 (existing, generic over ALLOWED_IMPORTS)
def import_closure(source: Path, module_name: str) -> tuple[set[str], list[tuple[str, str]]]: ...
def assert_pure(source: Path, module_name: str) -> None: ...
```
Note `ALLOWED_IMPORTS = frozenset({"__future__", "typing"})` (module-level, `test_aa4_launcher_
purity.py:50`) is specific to the launcher's own zero-capability claim. A Phase 24 pure orchestrator
module (`demo1a_evidence_acquisition.py`) making the same zero-capability claim can reuse
`assert_pure`/`import_closure` verbatim with the same `ALLOWED_IMPORTS`, since — like
`aa4_real_evidence.py` — its only real need is `typing.Protocol`/`typing.Final` and
`from __future__ import annotations`. Any module that itself needs `pathlib`/`hashlib`/`datetime`
(the impure provider) is a *different* import-closure claim and needs its own, wider allowlist —
copy the *analyser*, not the *constant*.

## State of the Art

| Old Approach (Phase 1-19 era) | Current Approach (Phase 20-23 era, what Phase 24 should extend) | When Changed | Impact |
|--------------------------------|------------------|---------------|--------|
| Hardcoded `REPOSITORY_ROOT` module default (`stream_git_object_provider.py`) | Required keyword-only `repository_root: Path` parameter, no module-level default (`demo1a_git_reader.py`, T-1-11-motivated) | Phase 20 (D20-14) | A Phase 24 module following the old style could not be driven against a `tmp_path` throwaway repository without risking touching this repository |
| A verb allowlist alone as the read-only claim | Verb allowlist **plus** `--no-optional-locks` and `GIT_OPTIONAL_LOCKS=0` (CR-01: `git status` alone can write to `.git/index`) | Phase 20 | A "read-only" claim without this is not actually true, even for allowlisted verbs |
| A hand-declared refusal-code tuple, separately maintained from the enforcement chain | A single tuple `(code, predicate_name)` the chain derives its declared order from (IN-01) | Phase 23 (`23-REVIEW.md`) | Prevents the declared-vs-enforced drift CLAUDE.md's central rule exists to police |
| A proportional/best-effort credential sweep (Phase 1's 13-file, six-pattern sweep) | An exact, repository-wide, `git ls-files`-derived sweep with a pinned exclusion set (`test_aa4_suite_credential_sweep.py`, Phase 5, D5-11/12) | Phase 5 | ACQUIRE-04 is already satisfied structurally for any new fixture path — no new sweep code needed |

**Deprecated/outdated within this repository:** `aa4_fixture_evidence_provider.py`/
`aa4_evidence_contract.py` remain live code (still imported by `aa4_real_evidence.py` and its
tests) but are explicitly **not** to be imported by Phase 24 (D24-02) — read as reference only.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | TARGET-02's "its own verb allowlist" is satisfied by the resolver reaching subprocess only through the existing `demo1a_git_reader` (reused, not re-declared), rather than requiring a brand-new fifth allowlisted-verb module. | Architecture Patterns § Pattern 1; Open Questions | If wrong, the planner under-builds: TARGET-02's named check ("proves the three pinned allowlists stay byte-unchanged") would need a genuinely new, separate allowlist module, and the phase would need a KEPT/ADDED/DROPPED audit the way each of the four prior readers got one. |
| A2 | "Substituted repository" (D24-04) is detectable via a fixture-registry-recorded identity fingerprint (e.g., a pinned root/first commit) distinct from the contracted `commit_sha`, checked against the resolved `repository_root` at read time. | Architecture Patterns § Pattern 2 (implicit); Open Questions | No canonical doc states the mechanism; if the planner picks a different, weaker detection (e.g., comparing `repository_name` strings only), the code may be structurally unreachable, which D24-04 forbids. |
| A3 | The four evidence-source classes the approved profile's R1 rule carries beyond repository/platform (`EMS_SERVICE_EVIDENCE`, `EMS_ORGANIZATIONAL_EVIDENCE`, `EMS_APPLICATION_EVIDENCE`, `EMS_EMS_EVIDENCE`; 4 controls) are intentionally out of Phase 24's acquisition scope, resolving via the existing `outcome_when_authority_absent` fallback to `UNSUPPORTED` rather than through any acquisition path this phase builds. | Summary; Open Questions | This is the single highest-impact assumption in this document. If wrong, `acquire_repository_evidence` needs a third acquisition path (or an explicit refusal shape for these four classes) that neither ACQUIRE-01 nor ACQUIRE-02 currently names, and ROADMAP criterion 3's "for exactly the evidence-source classes the approved profile names" would be unmet by a design that only builds two. |
| A4 | A committed, throwaway-shaped fixture git repository can live under `tests/fixtures/demo1a/` (as a real nested `.git` directory or an equivalent rebuildable form) without breaking `git ls-files`/the credential sweep/other repository-wide tooling that walks this tree. | Architecture Patterns § Pattern 4 | Not verified this session (no such fixture exists yet to test against). If wrong (e.g., a nested `.git` directory is invisible to `git ls-files` the way a real git submodule would be, or breaks `test_aa4_suite_credential_sweep.py`'s traversal), the planner needs a different mechanism — e.g., a serialized bundle format rebuilt at test setup time via `_throwaway_git`-style helpers, never committed as raw git objects. |

**If this table is empty:** not applicable — see rows above.

## Open Questions (RESOLVED)

1. **Do the four EMS-CTRL-030/052/062/075 controls (evidence classes `EMS_SERVICE_EVIDENCE`,
   `EMS_ORGANIZATIONAL_EVIDENCE`, `EMS_APPLICATION_EVIDENCE`, `EMS_EMS_EVIDENCE`) need an
   acquisition path Phase 24 builds, or are they out of scope?** — **RESOLVED by D24-06:** out of scope.
   - What we know: the approved profile (R1, developer-ruled 2026-09-19 at the Phase 23 checkpoint,
     `23-CHECKPOINT-PROFILE-REVIEW.md`, item M2: "R1: 21 controls") includes these four controls
     with these four classes (measured this session, `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_
     CONTROL_PROFILE.json`). All four already carry `when_authority_absent: "UNSUPPORTED"`.
     ACQUIRE-01/02's requirement text and the ROADMAP goal text name only "repository" and
     "platform" evidence, traced (`DEMO_1A_PROFILE_CANDIDATE.json:1314`) to the **rejected** R2
     rule's own membership-restriction text, not to R1's.
   - What's unclear: whether this narrowing was a deliberate, informed scoping decision (i.e., the
     requirements were correctly written assuming these four controls simply never acquire evidence
     and always resolve through the `AUTHORITY_ABSENT` fallback to `UNSUPPORTED` — which the
     profile's own `when_authority_absent` values are consistent with) or an oversight from
     requirements drafted against R2 before the developer ruled R1.
   - Recommendation: this is exactly the class of ambiguity CLAUDE.md's Human checkpoints section
     exists for — the planner should not silently pick either reading. Put it to the developer (or,
     if the milestone's cadence disfavors a new checkpoint mid-phase, have the planner record an
     explicit, disclosed orchestrator decision in the `demo1a_profile_approval_gate.py`-precedent
     style — "orchestrator decision, not a developer ruling" — narrowing `acquire_repository_evidence`
     to exactly the two named classes, with the four other-class controls left to resolve
     `UNSUPPORTED` via the existing fallback with no acquisition attempted, and record that
     narrowing where Phase 25 will need to find it.

2. **What concretely constitutes "the fixture repository's declared identity" that a "moved ref" or
   "substituted repository" can diverge from?** — **RESOLVED by plan 24-03 Task 1** (fixture registry).
   - What we know: `schemas/demo1a_target_contract.schema.json` carries exactly
     `repository.repository_name` (a slug-pattern string) and `repository.commit_sha` (40-hex) —
     no ref field anywhere. `demo1a_git_reader.resolve_ref` exists and is refs/-namespace-confined.
   - What's unclear: how the resolver maps `repository_name` to an actual `repository_root: Path`
     (a registry? a fixed naming convention under `tests/fixtures/demo1a/target_repositories/`?),
     and what identity signal — beyond the pinned `commit_sha` itself — would let a "substituted
     repository" (same declared name, different actual repo) or a "moved ref" (something *inside*
     the resolution path, not the contract, has moved) be distinguished from a straightforwardly
     valid or a straightforwardly missing-object case.
   - Recommendation: the planner should design a small, explicit fixture-registry mapping (name ->
     path, plus a pinned identity fingerprint such as the root/first commit SHA, recorded at
     registration time) and derive the four refusal codes from comparisons against that registry,
     following the `_APPROVAL_CHECKS` declared-tuple shape. This needs to be designed, not
     discovered — no existing module in this tree solves exactly this problem.

3. **Can a real nested `.git` directory be committed under `tests/fixtures/demo1a/` for the
   golden/positive-path case, or must fixture repositories always be built at test time under
   `tmp_path`?** — **RESOLVED by plan 24-03 Task 1:** always `tmp_path`, from a data-only recipe.
   - What we know: every existing "build a git repo" precedent in this tree
     (`_init_throwaway`/`_throwaway_git`) is test-time-only, under `tmp_path`, never committed. No
     nested `.git` directory exists anywhere in this repository today (not verified exhaustively
     this session, but no `**/tests/fixtures/**/.git` path was found in any grep this session).
   - What's unclear: whether committing one would interact badly with this repository's own git
     tooling (`git ls-files` does not descend into a nested repository the way it descends into a
     tracked directory; a nested `.git` would likely need to be committed as files rather than as a
     gitlink, which requires deliberate handling) or with the credential sweep's traversal.
   - Recommendation: default to the always-`tmp_path` pattern for every test (matches existing
     precedent exactly, avoids the nested-repo hazard entirely); if a byte-stable positive-path
     fixture is genuinely needed, prefer a small Python builder script that recreates the throwaway
     repo deterministically at test setup time (a "recipe", not a committed `.git`), rather than
     committing raw git objects.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `git` CLI | Every git-reading module in this phase | Yes (confirmed this session — `demo1a_git_reader`, `demo1a_profile_approval_gate`, etc. all already run against this tree) | Not separately queried this session; already load-bearing for the entire existing suite | — |
| `./.venv/Scripts/python.exe` | All test/build commands | Yes, confirmed this session (used for every command in this research) | Not re-queried; already the pinned interpreter for this repository | — |
| `jsonschema`, `referencing` (Python packages) | Schema validation | Yes, confirmed by successful imports in existing modules this session (`demo1a_contracts.py`, `aa4_evidence_contract.py`) | Not version-pinned or re-queried this session | — |
| Network / GitHub API | Explicitly **not** required and must be **structurally impossible** (CLAUDE.md § Scope, D24-03) | N/A by design | N/A | `tests/aa4_suite_netblock.py` already blocks the in-process socket channel; the import-closure gate (`assert_pure`) is what bounds the module-level capability |

**Missing dependencies with no fallback:** none identified.

**Missing dependencies with fallback:** none identified — this phase needs nothing not already
present and working in this tree.

## Validation Architecture

### Test Framework

| Property | Value |
|----------|-------|
| Framework | `pytest` (already configured; `pyproject.toml` `addopts = "--basetemp=.pytest-temp"` — **never** pass `--basetemp` yourself, it is already fixed and non-ignored per repository memory) |
| Config file | `pyproject.toml` (existing, unmodified by this phase) |
| Quick run command (one new file) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_<new_module>.py` |
| Full DEMO-0 regression (after any `src/hayes_verify/demo1a_*.py` change, per repository override precedent) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py` (background it — measured this session as taking well over 60 seconds historically; **1133 collected** at the last several Phase 22/23 measurements, not re-collected this session to save budget) |
| Full `demo1a_*` glob (plan-end gate, per override 6/36 precedent) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_*.py` — **measured this session: 1140 tests collected across 30 files** (`--collect-only`, 2026-09-20) |

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| TARGET-01 | Each of the four failure modes (moved ref, short SHA, substituted repository, missing object) is a distinct, individually reachable refusal | unit, driven against `tmp_path` throwaway repos | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_<resolver_module>.py -k moved_ref` (and three siblings) | ❌ Wave 2+ (new file) |
| TARGET-02 | The three legacy allowlists are byte-unchanged | structural / named command | `git diff --quiet 398e70353c52c8a6c10132e655b559b9861d6781 -- src/hayes_verify/aa4_git_object_provider.py src/hayes_verify/stream_git_object_provider.py src/hayes_verify/demo0_git_reader.py; echo EXIT=$?` (must print `EXIT=0`) — the planner must re-pin to the actual pre-Phase-24 HEAD at plan-writing time | ❌ Wave 2+ (new named command in a plan's acceptance criteria; no test file strictly required, but a `test_the_three_pinned_allowlists_are_byte_unchanged`-named pytest wrapping this command is the stronger, CLAUDE.md-preferred form) |
| ACQUIRE-01 | Repository evidence acquired for exactly `EMS_REPOSITORY_EVIDENCE`-classed controls, from a fixture repo at the contracted SHA | unit + fixture | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_evidence_acquisition.py` | ❌ Wave 2+ (new file) |
| ACQUIRE-02 | Platform evidence acquired only from authored fixture responses; import-closure + network-block prove no network call possible | unit + structural (`assert_pure`-style + `aa4_suite_netblock`) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_platform_evidence_provider.py` | ❌ Wave 2+ (new file) |
| ACQUIRE-03 | Every evidence record schema-conforms, carries the `fixture:` source marker, and digest is recomputed (not trusted) | unit + schema validation | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_evidence_acquisition.py -k provenance` | ❌ Wave 2+ (new file; schema itself already exists, frozen) |
| ACQUIRE-04 | Credential sweep covers every new fixture directory; no credential material present | repository-wide sweep (already exists) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_credential_sweep.py` (no new test needed if fixtures land under `tests/fixtures/demo1a/`, not `generated/`/`evidence/`) | ✅ Existing |
| D24-05 guard 1 (T-23-105/AR-4) | Widened ancestry walk surfaces the six previously-escaping shapes; declared-set cardinality pin updated | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_profile_ancestry.py` (existing file, to be extended) | ✅ Existing (extend) |
| D24-05 guard 2 (VER-23-01) | `_consumes_a_profile` fires on the candidate path or an unruled rule id | unit + planted leg | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_profile_boundaries.py -k consumes_a_profile` | ✅ Existing (extend) |
| D24-05 guard 3 (SEC-23-01) | Boundary-sweep module scope widened or a declared non-`demo1a_` scope-exemption written | unit / governance | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_phase23_governance.py` or a new `test_demo1a_phase24_governance.py` | ✅/❌ (extend existing or add new, planner's call) |

### Sampling Rate

- **Per task commit:** the single new/edited test file (`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>`)
- **Per wave merge:** the full `tests/test_demo1a_*.py` glob (baseline **1140 collected**, measured
  this session) plus the DEMO-0 regression (baseline **1133 collected**, per Phase 23 close record,
  not re-collected this session)
- **Phase gate:** full suite green (`./.venv/Scripts/python.exe -m pytest -q --tb=short -p
  tests.aa4_suite_netblock`, the project's own configured `test_command`) before `/gsd-verify-work`.
  Full-suite runtime in this tree has been measured (across prior phases, not re-measured this
  session) at 8.5-30 minutes on the same day — budget the wave gate pessimistically and background
  it.

### Wave 0 Gaps

- None. The test framework, the frozen schemas, the credential sweep, the import-closure analyser
  and the network-block plugin all already exist and are already exercised by the current suite.
  Wave 1 (the D24-05 guard plan) extends three *existing* test files; no new framework or fixture
  scaffolding is a precondition for it.

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | No | This milestone performs no live authentication anywhere (CLAUDE.md § Scope); fixture-only |
| V3 Session Management | No | No session concept in this phase |
| V4 Access Control | No | No multi-actor access-control surface; this is a single-process offline tool |
| V5 Input Validation | Yes | Every identity string (commit SHA, repository name, ref name) is validated through a strict, allowlist-style pattern before it reaches `subprocess.run`'s argv — `demo1a_git_reader._require_object_name`/`_require_refname` is the existing, reusable control; the target resolver must apply the same discipline to any new string it accepts |
| V6 Cryptography | Yes (narrow) | `hashlib.sha256` for content-digest recomputation (ACQUIRE-03) — stdlib, never hand-rolled; no key material, no encryption, no signing anywhere in this phase's scope |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| Argument injection into `git` via an unvalidated ref/SHA/path string (e.g., a leading `-` flag) | Tampering | `demo1a_git_reader`'s existing `_require_object_name`/`_require_refname` pattern-match-before-subprocess discipline; reuse, do not re-derive |
| A "read-only" verb that still mutates local state (`git status` writing `.git/index`) | Tampering | `--no-optional-locks` + `GIT_OPTIONAL_LOCKS=0`, already applied by every `_run_git` in this tree; must be inherited by reuse of `demo1a_git_reader`, not re-derived if a new reader is (against this research's recommendation) built |
| Ambient environment/config redirecting a git invocation (`GIT_DIR`, `core.hooksPath`, `core.fsmonitor`) | Elevation of Privilege / Tampering | `ALLOWED_GIT_ENV_NAMES` rebuild-from-allowlist (never inherit-and-filter) + `GIT_CONFIG_OVERRIDES` passed as `-c` before the verb; already implemented, reuse |
| A network call smuggled into a "fixture-only" module through an unnoticed import (`socket`, `http`, `requests`, `urllib`) | Tampering (of the milestone's own no-network invariant) | `assert_pure`/`import_closure`'s transitive first-party-only closure check; a module claiming purity must be proved by this analyser, not by inspection alone |
| A credential or token accidentally authored into a fixture response file | Information Disclosure | `tests/test_aa4_suite_credential_sweep.py`'s repository-wide, pattern-tightened sweep — already covers any new path under `tests/fixtures/`, provided it is not placed under a `.gitignore`d directory |
| A digest field trusted from an external/fixture source rather than recomputed, permitting a substituted-content record to pass unnoticed | Tampering | ACQUIRE-03's explicit "recomputed rather than trusted" requirement; `aa4_fixture_evidence_provider.build_fixture_evidence_record`'s canonicalize-then-hash pattern is the concrete precedent to follow |

## Measured vs. Inherited

### Measured independently this session (command or file:line given)

- Module counts: **46** `src/hayes_verify/*.py` excluding `__init__.py`, **11** matching
  `demo1a_*.py`, **35** outside — `ls src/hayes_verify/*.py | grep -v __init__ | wc -l` and
  `ls src/hayes_verify/demo1a_*.py | wc -l`, run this session. Matches `24-CONTEXT.md`'s figures
  exactly.
- **8** outside-glob modules assign an outcome without routing through the fallback
  (`aa4_github_app_launcher.py`, `aa4_live_runtime.py`, `aa4_real_evidence.py`,
  `aa4_run_orchestration.py`, `cli.py`, `demo0_control_support_matrix.py`, `demo0_report.py`,
  `evaluators.py`), and **0** outside-glob modules consume a profile — reproduced this session by
  importing the real `tests/test_demo1a_profile_boundaries.py` predicates
  (`_assigns_an_outcome`/`_routes_through_the_fallback`/`_consumes_a_profile`) and running them
  against every non-`demo1a_` module in `src/hayes_verify/`. Matches `24-CONTEXT.md`'s SEC-23-01
  figures (8 outside-glob outcome-assigners, 0 outside-glob consumers) exactly.
- `_consumes_a_profile("docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json")`-shaped source returns
  `False` — reproduced this session directly against the real predicate. Confirms VER-23-01's
  finding is currently live, not merely asserted.
- The approved profile's `evidence_source_classes` root list is exactly the six EMS_* tokens, with
  per-control counts `EMS_REPOSITORY_EVIDENCE: 15`, `EMS_PLATFORM_EVIDENCE: 2`,
  `EMS_SERVICE_EVIDENCE: 1`, `EMS_ORGANIZATIONAL_EVIDENCE: 1`, `EMS_APPLICATION_EVIDENCE: 1`,
  `EMS_EMS_EVIDENCE: 1` — measured this session by loading and counting
  `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` directly. This is the basis of the
  new Open Question 1 / Assumption A3, not present in `24-CONTEXT.md` at all.
- The four controls outside `{EMS_REPOSITORY_EVIDENCE, EMS_PLATFORM_EVIDENCE}` are EMS-CTRL-030
  (`EMS_SERVICE_EVIDENCE`), EMS-CTRL-052 (`EMS_ORGANIZATIONAL_EVIDENCE`), EMS-CTRL-062
  (`EMS_APPLICATION_EVIDENCE`), EMS-CTRL-075 (`EMS_EMS_EVIDENCE`), each with
  `when_authority_absent: "UNSUPPORTED"` — measured this session directly against the committed
  JSON.
- `demo1a_git_reader.ALLOWED_GIT_VERBS == {"cat-file", "rev-parse", "for-each-ref", "merge-base"}` —
  read directly from `src/hayes_verify/demo1a_git_reader.py:102-104`.
- `demo0_git_reader.ALLOWED_GIT_VERBS == {"status", "describe", "rev-parse", "cat-file", "ls-files",
  "check-ignore"}` — read directly from `src/hayes_verify/demo0_git_reader.py:111-113`.
- Line counts of the three TARGET-02-pinned files: `aa4_git_object_provider.py` 273,
  `stream_git_object_provider.py` 576, `demo0_git_reader.py` 628 — `wc -l`, run this session.
- `tests/test_demo1a_*.py` glob: **1140 tests collected across 30 files** — `./.venv/Scripts/python.exe -m pytest --collect-only`,
  run this session (2026-09-20). Matches the **1140** figure `STATE.md` records at the Phase 23
  close (that figure was recorded at HEAD `23094e6877`/close time, not re-derived independently
  until this session's re-collection at the current HEAD, `398e70353c`).
- Porcelain baseline: **265** — `git status --porcelain | wc -l`, run this session. Matches
  `STATE.md`'s recorded baseline.
- Current HEAD: `398e70353c52c8a6c10132e655b559b9861d6781` — `git rev-parse HEAD`, run this session.
- `.gitignore` excludes `generated/` and `evidence/` (and `.venv/`, caches, `.pytest-temp/`); does
  **not** exclude `tests/fixtures/` — read directly, this session.
- The `demo1a_*.py` module set's own `_all_module_names()`/`_MODULE_DIR` derivation
  (`tests/test_demo1a_profile_boundaries.py:57-58, 487-489`) — read directly this session; this is
  the exact mechanism behind the module-count figures above, not merely their reported result.
- `_consumes_through_the_gate`/`_CONSUMER_ALLOWLIST`/`_ROUTING_ALLOWLIST` full definitions — read
  directly this session (`tests/test_demo1a_profile_boundaries.py:460-771`).
- `demo1a_profile_approval_gate.py` and `demo1a_git_reader.py` read in full this session
  (787 and 645 lines respectively) — every architectural claim about their shape in this document
  is drawn from that direct reading, not from `24-CONTEXT.md`'s summary of them.
- `aa4_fixture_evidence_provider.py` (363 lines) and `aa4_evidence_contract.py` (180 lines) read in
  full this session.
- `tests/aa4_suite_netblock.py` and `tests/test_aa4_launcher_purity.py` read in full this session —
  the network-block and import-closure mechanisms CLAUDE.md alludes to but does not name; neither
  was named by file in `24-CONTEXT.md`.
- `tests/test_aa4_suite_credential_sweep.py` read in full this session (the ACQUIRE-04 mechanism).
- `_init_throwaway`/`_throwaway_git` idiom located and read this session
  (`tests/test_demo1a_profile_consumption_gate.py:83-94`) — not named anywhere in `24-CONTEXT.md`.

### Inherited from 24-CONTEXT.md / Phase 23 documents, not independently re-checked this session

- Repository override numbering 1-40 and their exact text (from `23-01-PLAN.md`, sampled directly
  this session at lines 209-306, but the claim that "1-18 bind every Phase 23 plan as they bound
  Phases 21 and 22" was not traced back to `21-01-PLAN.md` itself this session).
- The DEMO-0 regression's **1133** collected-test baseline — carried from `STATE.md`'s Phase
  22/23-close records; not re-run this session (a >60s foreground pytest risk this research phase
  deliberately avoided, per the research brief's own instruction to prefer `--collect-only`/single
  files).
- Full-suite runtime "8.5-30 minutes" variance — carried from user memory
  (`full-suite-runtime-varies-8-to-30-min.md`), not re-measured this session.
- `23-VERIFICATION.md`/`23-SECURITY.md`/`23-REVIEW.md` headline figures (GOAL ACHIEVED 4/4, 99/99
  threats closed, 2 Critical/5 Warning/7 Info) — taken from `24-CONTEXT.md`'s own citation and
  `STATE.md`'s close record, not re-opened or re-verified against the underlying documents this
  session (they are read-only governance records per CLAUDE.md and were not re-audited).
- The Phase 23 checkpoint ruling's seven verbatim selections (O6/M1/M2/V1/E1/F1/B1) — taken from
  `STATE.md`'s quoted record and `demo1a_profile_approval_gate.py`'s own docstring citation, not
  re-read from `23-CHECKPOINT-PROFILE-REVIEW.md` directly this session (that file is read-only
  governance record; its content was reached only through second-hand citation, which is
  sufficient for research purposes but is disclosed here as such).

## Sources

### Primary (HIGH confidence — read directly this session)

- `src/hayes_verify/demo1a_git_reader.py` (full file, 645 lines)
- `src/hayes_verify/demo1a_profile_approval_gate.py` (full file, 787 lines)
- `src/hayes_verify/demo1a_profile_ancestry.py` (full file, 258 lines)
- `src/hayes_verify/demo1a_profile_conditions.py` (excerpts: lines 480-530)
- `src/hayes_verify/aa4_fixture_evidence_provider.py` (full file, 363 lines)
- `src/hayes_verify/aa4_evidence_contract.py` (full file, 180 lines)
- `src/hayes_verify/aa4_real_evidence.py` (excerpt, lines 1-140)
- `src/hayes_verify/demo0_git_reader.py` (excerpt: `ALLOWED_GIT_VERBS` and surrounding)
- `tests/test_demo1a_profile_boundaries.py` (full structural read, lines 1-940)
- `tests/test_demo1a_git_reader.py` (excerpt, lines 1-90)
- `tests/test_demo1a_profile_consumption_gate.py` (excerpt, lines 80-95 — the `_init_throwaway` idiom)
- `tests/test_aa4_launcher_purity.py` (full file, 669 lines — `assert_pure`/`import_closure`)
- `tests/test_aa4_real_evidence_purity.py` (excerpt, lines 1-80)
- `tests/aa4_suite_netblock.py` (full file, 261 lines)
- `tests/test_aa4_suite_credential_sweep.py` (full file, 650 lines)
- `schemas/demo1a_target_contract.schema.json` (full file)
- `schemas/demo1a_contract_defs.schema.json` (excerpts: `$defs`, lines 1-161)
- `schemas/demo1a_assessment_package.schema.json` (excerpt, `evidence_record`/`control_result`,
  lines 148-280)
- `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` (loaded and inspected programmatically)
- `docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json` (excerpt, lines 1295-1335 — the R2 rule text)
- `tests/fixtures/demo1a/contracts/assessment_package.valid.json` (loaded and inspected)
- `.planning/phases/24-target-resolution-fixture-acquisition/24-CONTEXT.md` (full)
- `.planning/phases/24-target-resolution-fixture-acquisition/24-DISCUSSION-LOG.md` (full)
- `CLAUDE.md` (full)
- `.planning/REQUIREMENTS.md` (excerpts: lines 85-135, 220-280, 360-372)
- `.planning/ROADMAP.md` (excerpts: Phase 24 details, Phase 20-27 milestone summary)
- `.planning/STATE.md` (frontmatter `stopped_at`, lines 1-8, and Current Position section through
  the Phase 22/23 close entries)
- `.planning/phases/23-supported-control-profile-its-approval-gate/23-01-PLAN.md` (excerpts:
  Repository overrides section, lines 205-335)
- `.planning/config.json` (full — confirms no `nyquist_validation`/`security_enforcement` override)
- `.gitignore` (full)
- Live commands run this session: `git rev-parse HEAD`, `git status --porcelain | wc -l`,
  `ls`/`wc -l` module and fixture-directory counts, `./.venv/Scripts/python.exe -m pytest --collect-only` on the `demo1a_*` glob,
  a scratch Python script importing and exercising the real
  `test_demo1a_profile_boundaries` predicates against the live module set.

### Secondary (MEDIUM confidence)

- None beyond the primary sources above — this research required no external web search; the
  entire domain is internal to this repository.

### Tertiary (LOW confidence)

- None.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH — no new dependency; every import already proven live in this tree.
- Architecture (reuse of `demo1a_git_reader`, the `_APPROVAL_CHECKS` chain shape, the pure/impure
  provider split): HIGH for the shapes to copy (all read directly, in full, this session);
  MEDIUM-LOW for how they compose into Phase 24's own two new modules, since that composition is
  explicitly unresearched Claude's-Discretion territory per `24-CONTEXT.md`.
- Pitfalls: HIGH — every pitfall named is either a defect this exact codebase already found and
  fixed once (IN-01, CR-01, D5-11/12), or a structural gap measured directly this session (the
  four-evidence-class scope gap).
- Security domain: HIGH for the mitigations named (all already implemented and reusable in this
  tree); the ASVS mapping itself is a light touch since this phase has almost no traditional
  web-application attack surface (no auth, no session, no live network).

**Research date:** 2026-09-20
**Valid until:** this phase's own plans are written (this research is tightly coupled to the exact
current-HEAD state of several modules that are still under active phase-to-phase evolution;
treat as stale the moment any of the cited line numbers or module states are edited by an
intervening commit — re-verify the byte-unchanged pin revision and the module/test counts at
plan-writing time in particular).
