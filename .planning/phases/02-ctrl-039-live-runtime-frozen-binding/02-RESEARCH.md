# Phase 2: CTRL-039 Live Runtime & Frozen Binding - Research

**Researched:** 2026-08-28
**Domain:** Static Python module design — Git plumbing reconstruction, capability-free provider
seams, governed-result envelopes. No new libraries; entirely a pattern-reuse and mechanics problem.
**Confidence:** HIGH for Phase 1 machinery and Git command mechanics (all measured directly against
this repository); MEDIUM for the committed-artifact placement recommendation (a design choice, not
a fact); LOW/flagged where CONTEXT.md itself left something open (criterion 2 checkpoint handling).

## Summary

Phase 2 has no new dependencies, no new frameworks, and no unresolved library questions — every
mechanism it needs (`Protocol` seams, `Final` constants, the shared governed-result envelope, the
AST purity analyser, `jsonschema` validation) already exists in this repository and was proved
against Phase 1. The work is entirely: (1) write a new capability-free `aa4_live_runtime.py` module
following the launcher's exact shape, (2) write one new impure module
`aa4_git_object_provider.py` that shells `git` through a read-only verb allowlist, (3) commit a new
JSON data artifact plus schema carrying the frozen target tuple and reviewer identity, and (4) prove
all of it with fixture tests mirroring Phase 1's non-vacuity discipline.

The single most important fact this research surfaced, not visible from CONTEXT.md alone: **an
artifact carrying the exact target tuple, operator, and reviewer identity already exists on disk**
(`generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json`,
schema at `schemas/aa4_release_approver_authority.schema.json`) — but it is untracked, and it sits
under `generated/`, which is **entirely gitignored** (`.gitignore:11`). `git cat-file blob
HEAD:generated/aa4/...` fails today (`fatal: ... exists on disk, but not in 'HEAD'`), and — more
dangerously for D2-03's dirty-check design — `git status --porcelain` **never reports an ignored
path as dirty at all**, silently defeating the mismatch-detection mechanism if a Phase 2 artifact
were ever placed there. Phase 2's committed artifact must live in a non-ignored location (`schemas/`
is confirmed safe and is the location D2-02 already names) and must be a **new**, Phase-2-owned file
— reusing the existing candidate JSON wholesale is not recommended (see Open Questions).

**Primary recommendation:** Build `aa4_live_runtime.py` as a structural clone of
`aa4_github_app_launcher.py`'s shape (imports only `__future__`/`typing`, `Final` constants, zero-
argument `Protocol` seams, never raises, returns the shared governed envelope), reading the frozen
tuple from a **new** committed `schemas/aa4_ctrl039_target_binding.json` (or similar Phase-2-owned
name) validated against a **new** schema, through an injected `GitObjectProvider` Protocol whose
only real implementation lives in the separately-impure `aa4_git_object_provider.py`.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Frozen target-tuple reconstruction (RUNTIME-01/03) | Runtime module (pure) | Git object provider (impure, injected) | The runtime module owns the *governance logic* (compare/report); the provider owns the *capability* (subprocess `git`). Same split as Phase 1's launcher/credential-provider seam. |
| Live environment source identity (RUNTIME-02) | Runtime module (pure) | — | A data-shape distinction (frozen type vs. live type), not a capability — stays entirely in the pure module. |
| Request-method validation (RUNTIME-05) | Runtime module (pure) | Dispatch seam (injected, unimplemented) | Validation is on a field the module owns (D2-10); the module never needs the dispatcher to validate, so it stays pure. Dispatch itself, if it existed, would be an external/API tier concern — out of scope this milestone. |
| Revision-mismatch comparison (RUNTIME-04) | Runtime module (pure) | — | Pure comparison against the frozen binding; no capability needed. |
| Operator/reviewer identity collision (RUNTIME-06) | Runtime module (pure) | Operator identity provider (injected, capability-free per D2-13) | Reviewer identity is frozen data (in the binding artifact); operator identity arrives through an injected seam that itself reads a named key only — no `os.environ` capability inside the pure module. |
| Git object access (`cat-file`, `rev-parse`, `status --porcelain`) | `aa4_git_object_provider.py` (impure, sole `subprocess` importer) | — | D2-07: isolated to one auditable file so the runtime module's purity gate can assert non-import of it. |

There is no browser, frontend-server, or CDN tier in this codebase — everything here is a single
Python package (`hayes_verify`) with flat modules and flat tests, evaluated offline.

## Standard Stack

### Core
No new packages. Everything below is already a project dependency or stdlib.

| Library | Version (verified) | Purpose | Why Standard (here) |
|---------|---------|---------|--------------|
| `jsonschema` | 4.26.0 (`./.venv/Scripts/python.exe -c "import jsonschema; ..."`, project pin `>=4.23,<5`) | Validate governed envelope + new binding-artifact schema | Already the project's only schema-validation dependency; D-01/D2-02 forbid adding another |
| `typing` (stdlib) | Python 3.12.10 (`./.venv/Scripts/python.exe --version`) | `Final`, `Protocol` | Phase 1's established purity-compatible seam mechanism |
| `subprocess` (stdlib) | — | `aa4_git_object_provider.py`'s sole capability | The established `git -C <repo> <verb>` shape, per `provenance.py:9` — but in its **own** module (D2-07), never in the runtime module |
| `pytest` | project pin `>=8,<9` | Fixture tests | Existing test runner |
| `ruff` | 0.16.3 (`./.venv/Scripts/python.exe -m ruff --version`) | Lint | Existing project pin `>=0.12,<1`; line-length 100 (`pyproject.toml:30`) |

### Supporting
None. No new supporting libraries are needed — the entire phase is stdlib + `jsonschema`.

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Hand-rolled `git cat-file`/`rev-parse` subprocess calls | `GitPython` or `pygit2` | Both are new dependencies, violating D-01's zero-new-dependencies rule and CONTEXT's `D2-06`/`D2-08` read-only-verb-allowlist design, which is specifically about controlling *which git verbs* run — a library wraps and often hides that surface. Not recommended. |
| `jsonschema` Draft 2020-12 | Draft 7 / other validators | The shared envelope schema (`aa4_governed_result.schema.json`) is already Draft 2020-12; a new binding-artifact schema should match for consistency, though it's a standalone file so this is a style choice, not a hard requirement. |

**Installation:** none required — all packages already present in `.venv` per the checks above.

## Package Legitimacy Audit

Not applicable. This phase installs zero new packages (`pyproject.toml` stays byte-unchanged per
carried-forward D-01, verified with `git diff --quiet -- pyproject.toml` → exit 0 today). No
`slopcheck` run was needed or performed.

**Packages removed due to slopcheck [SLOP] verdict:** none (n/a — no packages evaluated)
**Packages flagged as suspicious [SUS]:** none (n/a)

## Architecture Patterns

### System Architecture Diagram

```
                         ┌─────────────────────────────┐
                         │   Committed Git objects      │
                         │   (THIS repo, at HEAD)        │
                         │   schemas/aa4_ctrl039_...json │  <- new, Phase-2-owned artifact
                         └──────────────┬───────────────┘
                                        │ git cat-file blob HEAD:<path>
                                        │ git rev-parse HEAD
                                        │ git status --porcelain -- <path>
                                        ▼
                    ┌───────────────────────────────────────┐
                    │ aa4_git_object_provider.py (IMPURE)     │
                    │  - sole `subprocess` importer this phase│
                    │  - read-only verb allowlist (D2-08)     │
                    │  - implements GitObjectProvider Protocol│
                    └──────────────────┬──────────────────────┘
                                        │ injected (zero-arg Protocol call)
                                        ▼
     caller-supplied           ┌───────────────────────────────┐        injected
     revision, evidence  ────► │  aa4_live_runtime.py (PURE)     │ ◄──── OperatorIdentityProvider
     request (method+path)     │  imports only __future__/typing │        (D2-13)
                                │                                 │
                                │  - reconstruct frozen binding   │ ◄──── injected dispatch seam
                                │    from provider (RUNTIME-01/03)│        (D2-09, unimplemented
                                │  - expose distinct live-source  │        this milestone)
                                │    type (RUNTIME-02)            │
                                │  - compare revision vs binding  │
                                │    (RUNTIME-04)                 │
                                │  - reject non-GET requests      │
                                │    (RUNTIME-05)                 │
                                │  - compare operator vs reviewer │
                                │    (RUNTIME-06, case-insensitive│
                                │    whitespace-trimmed, D2-14)   │
                                └──────────────┬───────────────────┘
                                                │ always returns a dict, never raises (D-05)
                                                ▼
                              ┌─────────────────────────────────┐
                              │ schemas/aa4_governed_result       │
                              │ .schema.json (shared envelope,    │
                              │ D-15) — state/reasons/primary_    │
                              │ reason/checks/provenance/detail   │
                              └─────────────────────────────────┘
```

Trace the primary use case: a caller supplies a revision and/or an evidence request → the runtime
asks the injected `GitObjectProvider` for `HEAD`'s committed artifact blob → compares the caller's
revision against the reconstructed binding → validates the evidence request's method → checks
operator identity against the frozen reviewer → emits one governed dict, `READY_STATIC` or
`BLOCKED` with named reasons, following exactly Phase 1's `build_github_app_binding` return shape.

### Recommended Project Structure
```
src/hayes_verify/
├── aa4_live_runtime.py            # NEW — pure, capability-free (per D2-05/D2-07)
├── aa4_git_object_provider.py     # NEW — impure, sole subprocess importer this phase (D2-07)
├── aa4_github_app_launcher.py     # Phase 1 — reference shape, not modified
└── provenance.py                  # existing — NOT extended (D2-07 explicit)

schemas/
├── aa4_governed_result.schema.json         # existing — reused, not modified (D-15)
├── aa4_ctrl039_target_binding.schema.json  # NEW — schema for the committed data artifact
└── aa4_ctrl039_target_binding.json         # NEW — the committed DATA artifact itself (D2-02)
                                              # naming/exact path is Claude's discretion; keep
                                              # both files under schemas/, confirmed non-ignored

tests/
├── test_aa4_live_runtime_purity.py         # NEW — mirrors test_aa4_launcher_purity.py structure
├── test_aa4_live_runtime.py                # NEW — behavioural governed-stop paths
├── test_aa4_ctrl039_target_binding_schema.py  # NEW — schema self-validity + malformation controls
├── test_aa4_git_object_provider.py         # NEW — the read-only allowlist enforcement test
└── fixtures/aa4_purity/                    # existing dir — extend if new violator fixtures needed
```

### Pattern 1: Capability-free module with injected Protocol seams
**What:** The runtime module imports only `__future__` and `typing`; every external capability
(git reads, operator identity, request dispatch) arrives as a zero-argument `Protocol.__call__(self)
-> dict` seam, exactly like Phase 1's `InstallationStateProvider`/`CredentialProvider`.
**When to use:** Any module whose purity a test must assert via `assert_pure`/`import_closure`.
**Example (from `aa4_github_app_launcher.py:150-179`):**
```python
class InstallationStateProvider(Protocol):
    def __call__(self) -> dict:
        ...

class CredentialProvider(Protocol):
    def __call__(self) -> dict:
        ...
```
Phase 2 should mirror this exactly for `GitObjectProvider` and `OperatorIdentityProvider`. Note the
seam signature is *zero-argument* — the provider itself knows what to fetch and returns a dict; the
pure module reads only named keys out of that dict (never re-derives, never stores extra fields),
which is what keeps the "reads exactly the named keys" invariant testable by inspection.

### Pattern 2: Never raise, always return the governed envelope (D-05)
**What:** Every check runs unconditionally; provider exceptions are caught and converted to a
named "could not verify" reason code (`_call_state_provider`/`_call_credential_provider` at
`aa4_github_app_launcher.py:370-390` is the reference implementation — `except Exception as exc: #
noqa: BLE001`). The function body never has a bare `raise`.
**When to use:** Every top-level `build_*` function in this codebase's AA4 modules.
**Example (source: `aa4_github_app_launcher.py:399-403`):**
```python
def _call_state_provider(provider: InstallationStateProvider) -> tuple[dict, str | None]:
    try:
        result = provider()
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return {"provider_exception_type": type(exc).__name__}, LAUNCH_INSTALLATION_STATE_UNAVAILABLE
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}, LAUNCH_INSTALLATION_STATE_MALFORMED
    return result, None
```
Phase 2's `GitObjectProvider`/`OperatorIdentityProvider` call-sites should be written identically
— catch, classify, never propagate. The **precedence tuple** at `aa4_github_app_launcher.py:73-89`
(`PRIMARY_REASON_PRECEDENCE`) is the pattern for D-11's "could-not-verify outranks verified-and-
failed" — Phase 2's own tuple must put its "provider raised" / "provider returned malformed data" /
"absent-or-empty operator identity" (D2-14's explicit could-not-verify code) codes first, ahead of
"revision mismatch" / "non-GET rejected" / "reviewer collision confirmed" codes.

### Pattern 3: Additive per-code detail, never last-write-wins (CR-02(b))
**What:** When more than one check can produce the same reason code, `detail_by_code` accumulates
each contributing check's evidence keyed by check name rather than overwriting.
**Example (source: `aa4_github_app_launcher.py:457-477`):**
```python
detail_by_code: dict[str, dict] = {}

def _merge_detail(code: str, check_name: str, check_detail: dict) -> None:
    detail_by_code.setdefault(code, {}).setdefault(check_name, check_detail)
```
Relevant to Phase 2 if, e.g., both the git-provider-unavailable code and a later check happen to
collide on a shared "could not verify" code — unlikely given Phase 2's smaller check set, but the
pattern should still be followed for consistency and because D-11 requires it project-wide.

### Pattern 4: The shared governed-result envelope (D-15)
**What:** All four AA4 modules return the identical top-level shape validated by
`schemas/aa4_governed_result.schema.json`: `schema_version` (const `"1.0.0"`), `module` (pattern
`^aa4_[a-z0-9_]+$` — so `"aa4_live_runtime"` is a valid value), `mode` (const `"STATIC"`), `state`
(enum `READY_STATIC`/`BLOCKED`), `reasons[]`, `primary_reason`, `checks[]`, `provenance`, `detail`.
**Constraint to know:** the `checks` schema `$def` currently enums `check` as exactly `["identity",
"scope", "permissions", "credential"]` (`aa4_governed_result.schema.json:84`) — **Phase 2's check
names will not be any of those four.** Either the shared schema's `check` enum must be extended to
include Phase 2's check names (e.g. `"tuple_reconstruction"`, `"revision_match"`, `"method"`,
`"identity_collision"`), or Phase 2's `checks[].check` values must be chosen from the existing enum
(which would misdescribe them). **This is a concrete task the plan must include**: widen
`$defs/check/properties/check/enum` in the shared schema, with the plan naming the added values and
the existing `test_aa4_governed_result_schema.py` tests re-run to confirm the widening does not
break Phase 1's records (it won't — enum-widening is backward compatible for validation of existing
values, but `tests/test_aa4_governed_result_schema.py` should get one new
positive-control test asserting a Phase-2 check name validates).
**Example (source: `aa4_governed_result.schema.json:79-91`):**
```json
"check": {
  "type": "object",
  "additionalProperties": false,
  "required": ["check", "verdict", "reason_codes"],
  "properties": {
    "check": { "enum": ["identity", "scope", "permissions", "credential"] },
    "verdict": { "enum": ["PASS", "FAIL"] },
    "reason_codes": { "type": "array", "items": { "type": "string" } }
  }
}
```

### Pattern 5: The T-1-19-style literal-material gate, applied to the NEW artifact's owner file
**What:** `tests/test_aa4_launcher_purity.py:562-593` proves the launcher module never carries
Phase-2 target material. Phase 2 will do the *inverse*: prove the **runtime module** never carries
it either (mirroring the launcher's discipline — the tuple lives only in the committed data file
and the one pinning test, never duplicated into `aa4_live_runtime.py`'s source as a literal). This
is a **new** gate this phase must write; it does not yet exist for the runtime module.
**Non-vacuity requirement (per this repo's convention and CLAUDE.md):** any such gate needs a
synthetic positive control (proving the needle-list is individually detectable) mirroring
`test_no_phase_two_target_material_in_launcher`'s own synthetic control
(`tests/test_aa4_launcher_purity.py:583-592`).

### Anti-Patterns to Avoid
- **Reusing `provenance.git_commit_sha()` or importing `provenance.py` from the runtime module.**
  Explicitly forbidden by D2-07/CONTEXT's canonical refs — it imports `subprocess`, which the
  purity gate must assert is absent from the runtime module's closure. `provenance.py` remains "the
  module Phase 1's purity analyser uses as its transitive-violation fixture"
  (`test_purity_assertion_rejects_known_violation` parametrization: `"violator_transitive_first_
  party"` — a copy of `provenance.py`'s subprocess-import shape, per
  `tests/test_aa4_launcher_purity.py:160,192-200`).
- **Placing the committed target-tuple artifact under `generated/`.** That directory is entirely
  gitignored (`.gitignore:11`). A file there can never be reached by `git cat-file blob HEAD:...`
  without a forced add, and — critically — `git status --porcelain` never reports it as dirty at
  all, silently defeating D2-03's whole "only a governed stop when the artifact itself differs"
  mechanism. Use `schemas/` (confirmed non-ignored, confirmed the existing convention for AA4
  schema+data pairs per `schemas/aa4_release_approver_authority.schema.json`).
- **Treating `git status --porcelain -- <path>` as an existence check.** It returns exit 0 and
  empty output identically for "clean tracked file," "path does not exist anywhere," and — as
  discovered above — "ignored untracked file." A missing/misnamed artifact path will silently look
  "clean." Existence must be checked separately, e.g. with `git cat-file -e HEAD:<path>` (returns
  rc 128 with a `fatal: path '<path>' does not exist in 'HEAD'` stderr message when absent).

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| JSON Schema validation | A custom field-by-field validator | `jsonschema.Draft202012Validator` (already a dependency, already the project's exclusive validation library) | Consistent with every existing AA4/contracts schema test; zero new dependencies |
| AST-based purity assertion | A new from-scratch import-graph walker for the runtime module | The **existing** `import_closure`/`assert_pure` functions in `tests/test_aa4_launcher_purity.py:104-151` — call them directly against the new module and module name | CONTEXT.md's own canonical-refs explicitly says this is "a few lines, not new machinery" — proved against nine fixtures already |
| Detecting narrative-sourced literal duplication | A new grep utility | The same case-insensitive-substring pattern as `_contains_phase_two_target_material` (`tests/test_aa4_launcher_purity.py:553-559`), adapted for whichever literals Phase 2's own gate must forbid in `aa4_live_runtime.py` | Proven pattern, proven non-vacuity technique in this repo |
| Secret/log-leak canary | A new logging interceptor | The `emitted_records` fixture (`tests/test_aa4_launcher_purity.py:383-401`) and `_scan_records` helper, IF Phase 2 ever handles anything log-worthy — likely N/A here since Phase 2 handles no secret material, but the harness exists if needed |

**Key insight:** This phase's entire "don't hand-roll" surface is "don't re-derive Phase 1's
machinery" — everything genuinely reusable (the AST analyser, the envelope schema, the
provider-seam shape, the never-raise/governed-dict convention) is already written, tested, and
proved non-vacuous in this repository. The only genuinely new code is the runtime module's own
governance logic (tuple comparison, method check, identity-collision check) and the one impure git
provider module.

## Runtime State Inventory

Not applicable — Phase 2 is a greenfield build (new module + new artifact), not a rename, refactor,
or migration. No existing runtime state (stored data, live service config, OS-registered state,
secrets, or build artifacts) is being renamed or moved.

## Common Pitfalls

### Pitfall 1: The shared envelope's `check` enum does not yet include Phase 2's check names
**What goes wrong:** Validating a Phase 2 governed record against the existing
`aa4_governed_result.schema.json` fails with `'<name>' is not one of ['identity', 'scope',
'permissions', 'credential']` for every `checks[].check` entry.
**Why it happens:** The enum was written narrowly for Phase 1's four checks and never revisited
for reuse (D-15 says the envelope is shared, but this one field wasn't designed generically).
**How to avoid:** A task in the plan must widen `$defs/check/properties/check/enum` in
`schemas/aa4_governed_result.schema.json` to include Phase 2's check names, and add a positive
schema test proving the widened enum still validates a Phase-1-shaped record (regression control)
and accepts a Phase-2-shaped one.
**Warning signs:** `jsonschema.exceptions.ValidationError: '<name>' is not one of [...]` the moment
the first behavioural test tries to validate a Phase 2 record.

### Pitfall 2: `git status --porcelain` false-negatives on ignored or nonexistent paths
**What goes wrong:** A dirty-check implementation that treats empty `git status --porcelain --
<path>` output as "clean, no mismatch" will silently pass even when the path does not exist, is
misspelled, or lives under a gitignored directory.
**Why it happens:** `git status --porcelain` only reports paths git is actually tracking-or-could-
track; ignored and nonexistent paths produce identical (empty, exit-0) output to a genuinely clean
tracked file. Measured directly in this repository (see Sources).
**How to avoid:** Pair the dirty-check with an explicit existence check
(`git cat-file -e HEAD:<path>`, rc 0 = exists at HEAD, rc 128 = does not) before trusting an empty
`status --porcelain` result as "clean."
**Warning signs:** A "committed artifact" whose path was typo'd or which lives under `generated/`
passes every dirty-check silently.

### Pitfall 3: CRLF/`core.autocrlf` does NOT affect blob content read via `cat-file`
**What goes wrong:** A developer worried that this Windows repo (`core.autocrlf=true`, confirmed
via `git config --get core.autocrlf`) will hand back CRLF-mangled JSON when reading the committed
artifact through `git cat-file blob HEAD:<path>`, and adds unnecessary `.replace("\r\n", "\n")`
normalization.
**Why it happens (and why it's actually fine):** `core.autocrlf` only affects the **working-tree
checkout**/staging conversion; `git cat-file blob` reads the blob **as stored in the object
database**, which is always the repository's committed bytes. Measured directly:
`git cat-file blob HEAD:pyproject.toml | head -c 200 | xxd` shows `0a` (bare LF) line endings
throughout, with `core.autocrlf=true` set. `json.loads()` handles either line ending transparently
regardless, so this is a non-issue for JSON specifically — noted only because a plan or reviewer
might otherwise "fix" a problem that does not exist.
**How to avoid:** No special handling needed for `.json` artifacts. If a future artifact were
line-ending-sensitive (it won't be, for JSON), decode with `.decode("utf-8")` on the raw blob bytes
and do not second-guess `autocrlf`.
**Warning signs:** N/A — flagged proactively since it's the kind of "obvious" landmine that turns
out not to be one.

### Pitfall 4: The existing D2-reviewer-authority artifact looks reusable but is untracked, ignored, and shaped for a different governance object
**What goes wrong:** A planner or executor, discovering
`generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json`
and its schema `schemas/aa4_release_approver_authority.schema.json` — which already carry the exact
target tuple, operator, and reviewer identity — is tempted to "just commit this existing file" to
satisfy D2-02, saving a design step.
**Why it happens:** The file is a genuinely well-formed match for the tuple values, and appears (by
name) to be the AA4-D2 governance artifact this whole milestone descends from.
**How to avoid:** Do not adopt it wholesale. Three concrete problems: (1) it lives under
`generated/`, which is fully gitignored — committing it as-is requires `git add -f` and creates a
gitignore-fighting precedent; (2) its schema requires an `operator` object with `github_login`/
`github_node_id` as **frozen required fields** — but D2-13 requires operator identity to arrive
through an **injected** `OperatorIdentityProvider`, not be baked into the frozen artifact, so the
shapes conflict; (3) it is a different governance object entirely (`artifact_id: "EMS-AA4-RELEASE-
APPROVER-AUTHORITY-1.0.0"`, carrying `approval`/`operational_effect`/`separation_of_duty` status
fields with `approval_record: "NOT_YET_SUPPLIED"`) — RUNTIME-01 asks for "a frozen local binding
object," which is a narrower, purely-descriptive record, not an approval-workflow artifact. Build a
new, minimal, Phase-2-owned artifact instead (target tuple + reviewer identity only, per D2-15),
under `schemas/`, and treat the existing D2 artifact purely as **confirmatory evidence** that the
tuple values are correct (see Sources) — never as the thing Phase 2 reads at runtime.
**Warning signs:** A schema mismatch when validating; or, if force-added, an untracked-directory
precedent that makes `.gitignore` inconsistent going forward.

## Code Examples

### Full end-to-end Git plumbing sequence, verified against this repository today
```bash
# Existence check — rc 0 if the path exists in HEAD's tree, rc 128 with a named fatal: if not.
git cat-file -e HEAD:schemas/aa4_governed_result.schema.json   # rc 0
git cat-file -e HEAD:schemas/does_not_exist.json               # rc 128, stderr:
  # fatal: path 'schemas/does_not_exist.json' does not exist in 'HEAD'

# Content read — blob bytes as committed, LF-normalized regardless of core.autocrlf.
git cat-file blob HEAD:schemas/aa4_governed_result.schema.json  # 111 lines, bare LF

# Current commit
git rev-parse HEAD   # a74a84a80bb7584915cac5f9fe457d020cecc3d5 (measured 2026-08-28)

# Dirty-check for one path, three real behaviours:
git status --porcelain -- examples/pilot_request.json                  # " M examples/pilot_request.json" (modified)
git status --porcelain -- schemas/aa4_governed_result.schema.json      # "" exit 0 (clean, tracked)
git status --porcelain -- schemas/does_not_exist.json                  # "" exit 0 (SAME as clean!)
git status --porcelain -- generated/aa4/d2-.../*.candidate.json        # "" exit 0 (SAME — it's gitignored)
```

### Invoking Python via subprocess the way `aa4_git_object_provider.py` should
```python
# Source: src/hayes_verify/provenance.py:8-15 (the established pattern; DO NOT import this module
# from the runtime module — see D2-07). Copy the *shape*, not the import.
import subprocess

def _cat_file_blob(repository: Path, ref_and_path: str) -> tuple[int, bytes, str]:
    cp = subprocess.run(
        ["git", "-C", str(repository), "cat-file", "blob", ref_and_path],
        capture_output=True,
        check=False,  # never let git's non-zero exit raise — the caller classifies it
    )
    return cp.returncode, cp.stdout, cp.stderr.decode("utf-8", errors="replace")
```
Per D2-08, this must sit behind a verb allowlist (`cat-file`, `rev-parse`, `status --porcelain`)
that refuses any other verb by name — this is the load-bearing control T-1-11-adjacent, since a
`reset`/`checkout`/`clean`/`stash` verb reaching `subprocess.run` in this worktree would be
destructive to the 248 untracked Wave 2D paths it carries.

### Exact pytest / lint invocation this phase must use (interpreter-bound, per CLAUDE.md)
```bash
# Full suite (146 tests pass today, measured 2026-08-28, before any Phase 2 file exists):
./.venv/Scripts/python.exe -m pytest -q

# Scoped lint — NEVER repo-wide, NEVER --fix (T-1-11). Phase 1's precedent
# (.planning/phases/01-github-app-launcher/01-06-PLAN.md, Task 1 step 2):
./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_live_runtime.py \
  src/hayes_verify/aa4_git_object_provider.py tests/test_aa4_live_runtime*.py \
  tests/test_aa4_git_object_provider.py tests/test_aa4_ctrl039_target_binding_schema.py

# Config-drift check (D-01 byte-unchanged pyproject.toml):
git diff --quiet -- pyproject.toml    # exit 0, confirmed today
```
`pyproject.toml` (`pyproject.toml:29-30`): `[tool.ruff]` `line-length = 100`; no `[tool.ruff.lint]`
rule-selection block present (defaults apply). `[tool.pytest.ini_options]` sets `testpaths =
["tests"]` and `addopts = "--basetemp=.pytest-temp"` (`pyproject.toml:25-28`).

## State of the Art

Not applicable in the usual sense (no external framework to track upstream changes for) — the only
"state of the art" question is internal precedent, and Phase 1 (28 hours old at research time) is
the entire precedent. No deprecated/outdated approach exists yet to contrast against.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The new committed binding artifact should live under `schemas/` rather than a new top-level directory | Architecture Patterns / Recommended Project Structure | Low — this is a naming/placement recommendation (Claude's Discretion per CONTEXT.md), not a fact; the planner can choose otherwise as long as the location is not gitignored (`generated/`, `.venv/`, etc.) |
| A2 | The existing `generated/aa4/d2-reviewer-authority-preparation/*` artifact should NOT be reused wholesale for D2-02 | Common Pitfalls / Pitfall 4 | Medium — this is a design recommendation based on observed schema-shape conflict (frozen operator fields vs. D2-13's injected-operator requirement) and the gitignore hazard; a planner could still choose to adapt it, but should do so knowingly, not by default |
| A3 | The `checks[].check` enum in the shared envelope schema needs widening for Phase 2's check names | Common Pitfalls / Pitfall 1 | High if unaddressed — every Phase 2 behavioural test that validates against the schema will fail immediately with a concrete, easily-misdiagnosed `ValidationError` unless a task explicitly widens the enum |

All three are design/placement recommendations grounded in directly-measured facts (git commands
run against this repository), not speculative library claims — flagged `[ASSUMED]` only insofar as
they are *design choices* the planner is free to revisit, not claims about how the tools behave.

## Open Questions (RESOLVED)

All three were resolved by the Phase 2 plan set (commit `b955622e0b`, revised 2026-08-28). Each
question below carries a **Resolved:** line naming the plan and task that settled it.

1. **Should the shared `aa4_governed_result.schema.json` `check` enum be widened in Phase 2, or
   should Phase 2 define its own local schema for its `checks[].check` field?**
   - What we know: D-15 (carried forward, locked) says the envelope is explicitly shared across all
     four AA4 modules — this argues for widening the shared schema rather than forking it.
   - What's unclear: whether "shared envelope" was intended to mean "identical schema file,
     including the `check` enum" or "identical top-level shape, per-module check vocabularies."
   - Recommendation: widen the shared schema's enum (it is additive/backward-compatible; Phase 1's
     existing four values remain valid) — this is the reading consistent with D-15's stated
     rationale ("not four per-module schemas... they drift").
   - **Resolved:** widen the shared schema. Plan `02-01` Task 1 widens `checks[].check`
     backward-compatibly to admit `tuple_reconstruction`, `revision_match`, `request_method`, and
     `identity_collision`, and adds one positive-control test to
     `tests/test_aa4_governed_result_schema.py`. Phase 1's four values remain valid (threat T-2-02
     covers the invalidation risk). This is the phase's hard prerequisite — every schema-validating
     task in Waves 1–5 depends on it.

2. **What is the reviewer identity comparison's exact "resolves to the same value" semantics beyond
   case-fold and trim (D2-14)?**
   - What we know: D2-14 locks case-insensitive, whitespace-trimmed string comparison; an absent/
     empty/non-string operator identity is its own could-not-verify code, ranked above every
     verified-and-failed code.
   - What's unclear: whether `jo2082` should be compared against a GitHub login field specifically,
     or any of several possible identity representations (email vs. login) — CONTEXT.md's deferred
     section explicitly rejects an alias set for this milestone, so the operator-identity provider
     presumably yields a single string in the same namespace as `jo2082` (a GitHub login). This
     should be stated explicitly in the `OperatorIdentityProvider` Protocol docstring's contract,
     mirroring how `CredentialProvider`'s docstring states its contract.
   - Recommendation: constrain the Protocol contract to a single named key (e.g. `github_login:
     str`) in its docstring, matching `jo2082`'s namespace, and let the planner make this explicit
     in a task rather than leaving it implicit.
   - **Resolved:** plan `02-03` Task 1 pins the `OperatorIdentityProvider` Protocol contract to a
     single named key in its docstring, in `jo2082`'s namespace, matching how Phase 1's
     `CredentialProvider` docstring states its contract. No alias set — CONTEXT.md's Deferred
     section rejects one for this milestone.

3. **Criterion 2's code-inspection checkpoint — process only, not a technical question.**
   - What we know: CONTEXT.md's own Deferred section already states this is unsettled and assigns
     it to the planner, and CLAUDE.md's Human checkpoints section states the governing rules
     verbatim (never agent-authored, never auto-approvable, partial ruling closes only what it
     covers).
   - What's unclear: nothing technical — this is purely "the planner must write a
     `checkpoint:human-verify gate="blocking"` task," exactly as Phase 1's `01-06-PLAN.md` Task 2
     did for its own criterion 4. That task is the direct template (structure, `<how-to-verify>`
     numbered inspection points, `<resume-signal>`).
   - Recommendation: copy `01-06-PLAN.md`'s Task 2 structure, substituting Phase 2's specific
     "distinct constructs, never conflated" inspection points (no shared mutable state; passing a
     binding where a live source is expected fails by name; and vice versa) for Phase 1's eight.
   - **Resolved:** plan `02-06` Task 2 is `type="checkpoint:human-verify" gate="blocking"`,
     `autonomous: false`, with ten inspection points — eight code properties plus D2-03's scoped
     dirty-check and D2-04's single pinning test as explicit governance judgements. It carries five
     numbered prohibitions on agent-authored rulings, states that `workflow.auto_advance` does not
     apply, and permits exactly two SUMMARY states: the human's verbatim response, or the literal
     line `RULING NOT PERFORMED` with its reason. A SUMMARY carrying neither is itself the defect.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| Git | `aa4_git_object_provider.py`'s subprocess calls, plus all research commands above | ✓ | 2.54.0.windows.1 (`git --version`) | — |
| `./.venv/Scripts/python.exe` | Interpreter binding (CLAUDE.md, T-1-28) | ✓ | Python 3.12.10 | — |
| `jsonschema` | Schema validation | ✓ | 4.26.0, satisfies project pin `>=4.23,<5` | — |
| `pytest` | Test execution | ✓ | project pin `>=8,<9` (146 tests pass today) | — |
| `ruff` | Lint gate | ✓ | 0.16.3, satisfies project pin `>=0.12,<1` | — |
| Local clone of `OscarMackJr/bluto` | Would be needed only if RUNTIME-03 meant bluto's own objects | ✗ (confirmed absent; not authorized) | — | N/A — CONTEXT.md's D2-01 already resolves "committed Git objects" to mean **this** repository's objects, precisely because this dependency is unavailable and unauthorized. No fallback needed because the design doesn't require it. |

**Missing dependencies with no fallback:** none — the one genuinely missing dependency (a bluto
clone) is out of scope by design, not by fallback.

**Missing dependencies with fallback:** none.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest, project pin `>=8,<9` (existing `pyproject.toml` unmodified) |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime.py -x` (or the specific new test file under work) |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q` (146 pass today; Phase 2 adds to this count) |

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| RUNTIME-01 | Frozen binding reconstructed from committed Git blob equals the target tuple | unit + pinning | `pytest tests/test_aa4_live_runtime.py::test_frozen_binding_matches_target_tuple -x` — the **one** permitted pinning test naming the literal tuple, per D2-04 | ❌ Wave 0 |
| RUNTIME-01 | Reconstruction reads from Git objects, not a caller parameter or narrative doc | structural (AST purity) | `pytest tests/test_aa4_live_runtime_purity.py::test_runtime_import_closure_is_allowlisted -x` — asserts the module imports only `__future__`/`typing` and does not import `aa4_git_object_provider` directly by literal path bypass (i.e. only through the injected Protocol) | ❌ Wave 0 |
| RUNTIME-02 | Live source and frozen binding are distinct, never conflated | unit | `pytest tests/test_aa4_live_runtime.py::test_binding_and_live_source_are_not_interchangeable -x` — asserts passing a binding object where a live-source type is expected raises/fails by name, and vice versa; asserts no shared mutable attribute/object identity between the two constructed values in one call | ❌ Wave 0 |
| RUNTIME-02 | Code inspection of the "distinct constructs, no shared mutable state" claim | manual | `checkpoint:human-verify` — see Validation Architecture § Manual-Only Verifications below | N/A (record, not code) |
| RUNTIME-03 | Tuple is never accepted from a caller parameter (structural absence) | structural | `pytest tests/test_aa4_live_runtime.py::test_build_function_signature_has_no_tuple_parameter -x` — AST/inspect-based signature check, or simply an integration test proving no parameter of the public build function accepts the tuple; combine with the purity gate above | ❌ Wave 0 |
| RUNTIME-04 | Revision mismatch emits a named governed stop | unit | `pytest tests/test_aa4_live_runtime.py::test_revision_mismatch_blocks_with_named_reason -x` | ❌ Wave 0 |
| RUNTIME-05 | Non-GET evidence request rejected by name | unit | `pytest tests/test_aa4_live_runtime.py::test_non_get_request_rejected -x` — parametrize over `POST`/`PUT`/`DELETE`/`PATCH`/lowercase `"get"` (case-sensitivity control) | ❌ Wave 0 |
| RUNTIME-06 | Operator/reviewer identity collision blocks with a named reason | unit | `pytest tests/test_aa4_live_runtime.py::test_operator_reviewer_collision_blocks -x` — parametrize over exact match, case-differs, whitespace-differs (per D2-14), and absent/empty/non-string operator identity (must be its own could-not-verify code, never a pass) | ❌ Wave 0 |
| — | Shared envelope validates Phase 2 records | schema | `pytest tests/test_aa4_governed_result_schema.py -x` after the `check` enum widening task lands (Pitfall 1) | ✅ exists, needs extension |
| — | Committed artifact's schema self-validity + malformation controls | schema | `pytest tests/test_aa4_ctrl039_target_binding_schema.py -x` (mirrors `test_aa4_governed_result_schema.py`'s structure: `test_schema_is_itself_valid`, positive record, N malformation parametrized negatives) | ❌ Wave 0 |
| D2-08 | Read-only verb allowlist refuses non-allowlisted verbs by name | unit | `pytest tests/test_aa4_git_object_provider.py::test_verb_allowlist_refuses_mutating_verbs -x` — parametrize over `checkout`, `reset`, `clean`, `stash`, asserting each is refused before `subprocess.run` is ever invoked (monkeypatch `subprocess.run` to a sentinel that fails the test if called, per this repo's existing negative-assertion idiom at `tests/test_github_api_invocation.py`) | ❌ Wave 0 |
| T-1-19-style gate (new, Phase-2-scoped) | Runtime module source never carries the target literal outside the one pinning test | structural | `pytest tests/test_aa4_live_runtime_purity.py::test_no_target_literal_in_runtime_module -x` — mirrors `test_no_phase_two_target_material_in_launcher` with its own non-vacuity synthetic control | ❌ Wave 0 |

### Sampling Rate
- **Per task commit:** `./.venv/Scripts/python.exe -m pytest tests/test_aa4_live_runtime*.py tests/test_aa4_git_object_provider.py -x`
- **Per wave merge:** `./.venv/Scripts/python.exe -m pytest -q` (full suite, offline)
- **Phase gate:** Full suite green, scoped `ruff check` over Phase 2's new files exit 0, plus the
  `git diff --quiet -- pyproject.toml` config-drift check — before `/gsd:verify-work`

### Wave 0 Gaps
- [ ] `tests/test_aa4_live_runtime.py` — covers RUNTIME-01 (pinning), RUNTIME-02, RUNTIME-04,
      RUNTIME-05, RUNTIME-06
- [ ] `tests/test_aa4_live_runtime_purity.py` — covers RUNTIME-01/03 (structural), the new
      Phase-2-scoped T-1-19-style literal gate
- [ ] `tests/test_aa4_git_object_provider.py` — covers D2-08's read-only verb allowlist
- [ ] `tests/test_aa4_ctrl039_target_binding_schema.py` — covers D2-02's schema self-validity
- [ ] Extension of `tests/test_aa4_governed_result_schema.py` — one new positive-control test for a
      Phase-2-shaped `checks[].check` value, after the enum-widening task
- [ ] The `checks[].check` enum widening itself in `schemas/aa4_governed_result.schema.json` (a
      code/schema task, not a test file, but a hard prerequisite for every Phase 2 schema-validation
      test above)
- [ ] Framework install: none — pytest/ruff/jsonschema already present

## Security Domain

No `security_enforcement` key is set to `false` in `.planning/config.json` (the file contains only
`workflow.use_worktrees` and `workflow._auto_chain_active`), so this section is included per the
"absent = enabled" default.

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | No | No authentication mechanism in this phase — identity comparison (RUNTIME-06) is a governance check on caller-supplied strings, not an auth system |
| V3 Session Management | No | Stateless, single-call functions; no session concept anywhere in this codebase |
| V4 Access Control | Partial | The read-only verb allowlist (D2-08) is an access-control-shaped control on which `git` subcommands may execute — enforce via a named allowlist test (`test_verb_allowlist_refuses_mutating_verbs`), never via a denylist |
| V5 Input Validation | Yes | Evidence-request method/path validation (RUNTIME-05) and caller-supplied revision comparison (RUNTIME-04) — validate on fields Phase 2 defines itself (D2-10), never on parsed CLI arguments or unvalidated caller objects; `jsonschema` for the committed artifact's own shape |
| V6 Cryptography | No | Nothing in this phase touches secrets or cryptographic material — RUNTIME-06 compares plain identity strings, not credentials |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| Mutating git verb reaching `subprocess.run` (destroys T-1-11's 248 untracked Wave 2D paths) | Tampering | D2-08's read-only verb allowlist, enforced by a named test that proves `checkout`/`reset`/`clean`/`stash` are refused *before* `subprocess.run` executes (monkeypatch-based negative control, this repo's established idiom) |
| Silent conflation of frozen binding and live source (a caller substitutes one for the other) | Spoofing / Tampering | D2-11's distinct-types-plus-substitution-test — name the check explicitly; do not rely on naming discipline alone |
| Wrong interpreter silently testing a foreign checkout (T-1-28) | Spoofing (of the test environment itself) | Interpreter-binding preflight, exactly as Phase 1's `01-06-PLAN.md` Task 1 step 0 — resolve `hayes_verify`'s origin and assert it is under this repo root before running anything |
| Committed-artifact path silently gitignored, defeating the dirty-check (D2-03) | Repudiation (a tamper event goes undetected) | Place the artifact under `schemas/` (confirmed non-ignored); pair `git status --porcelain` with an explicit `git cat-file -e HEAD:<path>` existence check, since an ignored or nonexistent path produces identical empty output to a clean tracked file (measured, this Research § Pitfall 2) |
| A "could not verify" condition recorded as a verified pass/fail (D-11's core concern, echoed by D2-14) | Repudiation | Absent/empty/non-string operator identity gets its own reason code, ranked first in the precedence tuple — never silently treated as "no collision" |

## Sources

### Primary (HIGH confidence — measured directly against this repository, 2026-08-28)
- `git --version` → `git version 2.54.0.windows.1`
- `git config --get core.autocrlf` → `true`
- `git rev-parse HEAD` → `a74a84a80bb7584915cac5f9fe457d020cecc3d5`
- `git cat-file blob HEAD:pyproject.toml | head -c 200 | xxd` → confirms bare-LF blob content
  despite `core.autocrlf=true`
- `git cat-file -e HEAD:<nonexistent path>` → rc 128, `fatal: path '<path>' does not exist in 'HEAD'`
- `git status --porcelain -- <clean tracked / modified / untracked / nonexistent / gitignored path>`
  → five distinct real-command runs, tabulated in Pitfall 2 / Code Examples
- `git check-ignore -v generated/aa4/.../ems_aa4_release_approver_authority_1.0.0.candidate.json`
  → `.gitignore:11:generated/` confirms the whole `generated/` tree is ignored
- `./.venv/Scripts/python.exe -m pytest -q` → `146 passed in 0.73s`
- `./.venv/Scripts/python.exe -m ruff --version` → `ruff 0.16.3`
- `./.venv/Scripts/python.exe -c "import jsonschema; print(jsonschema.__version__)"` → `4.26.0`
- `src/hayes_verify/aa4_github_app_launcher.py` (full read) — the module shape to clone
- `tests/test_aa4_launcher_purity.py` (full read) — `assert_pure`/`import_closure`, T-1-19, T-1-22,
  the secret canary, the key-material sweep
- `schemas/aa4_governed_result.schema.json` (full read) — the shared envelope, including its
  narrow `check` enum (Pitfall 1)
- `src/hayes_verify/provenance.py` (full read) — the `subprocess`-based git-reading reference shape
- `src/hayes_verify/pilots/github_collectors.py` (full read) — `_run_gh()`, `_DEFAULT_BRANCH_CACHE`
  at line 12; confirms GET-only is implicit (never passes `-X`), not structurally enforced anywhere
  in this file
- `tests/test_aa4_governed_result_schema.py` (full read) — the `jsonschema` validation test idiom
  to mirror for the new artifact schema
- `.planning/phases/01-github-app-launcher/01-06-PLAN.md` (full read) — the scoped-lint invocation,
  the byte-unchanged `pyproject.toml` check, and the `checkpoint:human-verify gate="blocking"` task
  template for criterion 2's handling
- `pyproject.toml` (full read) — `line-length = 100`, no explicit rule-selection block, dependency
  pins, `testpaths`
- `schemas/aa4_release_approver_authority.schema.json` and
  `generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json`
  (both fully read) — the pre-existing but untracked/ignored artifact carrying the exact target
  tuple, operator, and reviewer identity (Pitfall 4)
- `AUTHORITY.md` (full read) — confirms nothing in this phase's scope touches EMS authority boundary

### Secondary (MEDIUM confidence)
- The recommendation to widen `schemas/aa4_governed_result.schema.json`'s `check` enum rather than
  fork it — grounded in D-15's stated rationale, but the actual choice is the planner's per
  CONTEXT.md's Claude's Discretion.

### Tertiary (LOW confidence)
None — every claim above traces to a file read or a command run in this session.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH — zero new dependencies; every version verified against the live `.venv`
- Architecture: HIGH — Phase 1's exact patterns, read in full and quoted with line numbers
- Pitfalls: HIGH for the four documented (all directly measured); the `check`-enum and
  gitignore/untracked-artifact findings were not visible from CONTEXT.md alone and required direct
  investigation

**Research date:** 2026-08-28
**Valid until:** 2026-09-27 (30 days — stable, dependency-free internal codebase; re-verify sooner
if Phase 1's files are modified before Phase 2 executes)
