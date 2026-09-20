# Phase 24: Target Resolution & Fixture Acquisition - Pattern Map

**Mapped:** 2026-09-20
**Files analyzed:** 10 new/modified (3 new `src/`, 3 new `tests/`, 3 edited `tests/`+`src/` guard-wave
files, plus 2 new fixture directories)
**Analogs found:** 10 / 10 (every planned file has a strong, directly-read analog; none of the nine
named citations in 24-RESEARCH.md diverged from the tree)

**Verification method:** every analog file/line-range 24-RESEARCH.md cited was independently read
this session (not taken on trust). Zero divergences found — every cited line range, function name,
tuple name and figure (module counts, line counts, verb sets) matches the tree exactly as measured.
This is recorded explicitly because the planner's own instructions require checking, not assuming,
research citations.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/demo1a_target_resolution.py` (NEW, name is discretion; TARGET-01/02) | service (read-only resolver) | request-response (identity check → refusal code \| None), read-only git object I/O | `src/hayes_verify/demo1a_git_reader.py` (verb reader, reused not forked) + `src/hayes_verify/demo1a_profile_approval_gate.py` (refusal-chain shape) | exact (two-part: reuse + chain-shape) |
| `src/hayes_verify/demo1a_evidence_acquisition.py` (NEW, FIXED NAME D24-01; ACQUIRE-01/02/03) | service (pure orchestrator) | request-response, zero-argument injected seams | `src/hayes_verify/aa4_real_evidence.py` | exact |
| `src/hayes_verify/demo1a_platform_evidence_provider.py` (NEW, name is discretion, D24-02) | provider / utility (impure capability holder) | file-I/O (fixture reads only, no network) | `src/hayes_verify/aa4_fixture_evidence_provider.py` | exact (shape to copy, not import — D24-02 forbids importing it) |
| `src/hayes_verify/demo1a_profile_ancestry.py` (EDITED — D24-05 guard item 1) | service / utility (ancestry walker) | batch (walks commit history, unions findings) | itself (extend in place) — supplementary walk pattern from `demo1a_git_reader.read_commit`/`diff_tree_blobs`/`is_ancestor` | exact (same file, additive) |
| `tests/test_demo1a_target_resolution.py` (NEW) | test | unit, driven against `tmp_path` throwaway repos | `tests/test_demo1a_profile_consumption_gate.py` (`_init_throwaway`/`_throwaway_git`, lines 83-94) + `tests/test_demo1a_profile_approval_gate.py` (refusal-chain test shape, `*_is_load_bearing` legs) | exact |
| `tests/test_demo1a_evidence_acquisition.py` (NEW) | test | unit + schema validation | `tests/test_aa4_real_evidence_purity.py` (excerpt) + `tests/test_aa4_launcher_purity.py` (import-closure reuse) | strong (role-match) |
| `tests/test_demo1a_platform_evidence_provider.py` (NEW) | test | unit + structural (purity/netblock) | `tests/test_aa4_fixture_evidence_provider.py`-shape (zero-argument seam check) + `tests/aa4_suite_netblock.py` (network-block plugin) | strong (role-match) |
| `tests/test_demo1a_profile_boundaries.py` (EDITED — D24-05 guard item 2, VER-23-01) | test | governance / structural (AST sweep) | itself (extend `_consumes_a_profile`, lines 722-735, and `_CONSUMER_ALLOWLIST`, lines 677-691) | exact (same file, additive) |
| `tests/test_demo1a_phase23_governance.py` or new `tests/test_demo1a_phase24_governance.py` (EDITED/NEW — D24-05 guard item 3, SEC-23-01) | test | governance / structural (module-scope sweep) | `tests/test_demo1a_profile_boundaries.py` (`_all_module_names`, lines 487-489; `_MODULE_DIR`, line 58) | exact |
| `tests/fixtures/demo1a/target_repositories/` and `tests/fixtures/demo1a/platform/` (NEW fixture dirs) | fixture data | file-I/O | `tests/fixtures/demo1a/contracts/`, `tests/fixtures/aa4_evidence/` (existing sibling layouts) | exact (layout precedent) |

## Pattern Assignments

### `src/hayes_verify/demo1a_target_resolution.py` (service, request-response, read-only)

**Analog 1 (reuse, not fork):** `src/hayes_verify/demo1a_git_reader.py` — verified in full (645
lines). TARGET-02's "own verb allowlist" is satisfied by the resolver reaching subprocess **only**
through this module (per research's Assumption A1); no fifth allowlist should be declared without a
KEPT/ADDED/DROPPED audit matching the docstring pattern at lines 16-27.

**Verb allowlist and hardening** (lines 100-183, verified verbatim):
```python
ALLOWED_GIT_VERBS: Final[frozenset[str]] = frozenset(
    {"cat-file", "rev-parse", "for-each-ref", "merge-base"}
)
ALLOWED_GIT_ENV_NAMES: Final[frozenset[str]] = frozenset({...17 names...})
GIT_CONFIG_OVERRIDES: Final[tuple[str, ...]] = (
    "core.fsmonitor=false",
    "core.hooksPath=hayes-verify-hooks-intentionally-absent",
    "core.pager=cat",
    "core.askPass=",
    "core.sshCommand=false",
    "credential.helper=",
    "protocol.ext.allow=never",
)
# Full 40-hex SHA-1 object names only — no abbreviation window admitted.
OBJECT_NAME_PATTERN: Final[str] = r"^[0-9a-f]{40}$"
# refs/-namespace-confined refname, never a shorthand.
REFNAME_PATTERN: Final[str] = r"^refs/[A-Za-z0-9._/-]+$"
```

**Validate-before-subprocess discipline** (lines 233-248):
```python
def _require_object_name(candidate: str) -> str:
    """Refuse a caller-supplied object name before it reaches `_run_git`'s argv."""
    if not isinstance(candidate, str) or not _OBJECT_NAME_RE.fullmatch(candidate):
        raise MalformedObjectNameError(...)
    return candidate

def _require_refname(candidate: str) -> str:
    """Refuse a caller-supplied refname before it reaches `_run_git`'s argv."""
    if not isinstance(candidate, str) or not _REFNAME_RE.fullmatch(candidate):
        raise MalformedObjectNameError(...)
    return candidate
```

**`--no-optional-locks` / `GIT_OPTIONAL_LOCKS=0`** (lines 251-292, CR-01's "a verb allowlist alone
is not read-only"):
```python
def _git_env() -> dict[str, str]:
    env = {name: value for name, value in os.environ.items() if name in ALLOWED_GIT_ENV_NAMES}
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_OPTIONAL_LOCKS"] = "0"
    env["LC_ALL"] = "C"
    return env

def _run_git(verb: str, *args: str, repository_root: Path) -> tuple[int, bytes, str]:
    if verb not in ALLOWED_GIT_VERBS:
        raise UnsupportedGitVerbError(...)
    config_args: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        config_args += ["-c", override]
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(repository_root), *config_args, verb, *args],
        capture_output=True, check=False, env=_git_env(), timeout=GIT_SUBPROCESS_TIMEOUT_SECONDS,
    )
    ...
```

**The functions the resolver needs directly** (verified present, lines 347-644):
- `read_commit(commit, *, repository_root) -> dict` (lines 347-376) — missing-object detection
  (`cat-file commit` fails → `GitReadError`).
- `resolve_ref(refname, *, repository_root) -> str | None` (lines 530-558) — moved-ref detection via
  `for-each-ref`, requires exactly one match or raises on ambiguity.
- `walk_blobs`, `read_blob_bytes`, `diff_tree_blobs` (lines 403-527) — the repository-evidence
  acquisition primitives (also needed by `demo1a_evidence_acquisition.py`).
- `is_ancestor(ancestor, descendant, *, repository_root) -> bool` (lines 561-581) — `merge-base
  --is-ancestor`, return-code-derived true/false/error.

**Analog 2 (refusal-chain shape to copy):** `src/hayes_verify/demo1a_profile_approval_gate.py`,
`_APPROVAL_CHECKS` (lines 223-233) and its derivation of `APPROVAL_GATE_REFUSAL_CODES` (lines
243-254) — verified verbatim, exactly matches 24-RESEARCH.md's citation:
```python
_APPROVAL_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (PROFILE_EMS_PIN_NOT_CONFIRMED, "_pin_confirmed"),
    (PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE, "_record_path_is_phase_twenty_three"),
    ... # 9 entries total, first-match-wins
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
D24-04's four codes (`TARGET_REF_MOVED`, `TARGET_SHA_TOO_SHORT`, `TARGET_REPOSITORY_SUBSTITUTED`,
`TARGET_OBJECT_MISSING`) should be declared as one such tuple (e.g. `_TARGET_CHECKS`), resolved by
name at call time (`namespace[predicate]`) so a `monkeypatch.setattr` rebinding is observed —
never a hand-written `if/elif` chain plus a separately-typed code tuple (IN-01's already-repaired
defect class).

**Open design question this module must resolve (not answered by any existing analog — flagged by
research as Open Question 2, Assumption A2):** how `repository_name` maps to a `repository_root:
Path`, and what identity fingerprint (beyond the pinned `commit_sha`) distinguishes a "substituted
repository" from a valid one. No canonical file states this mechanism; the planner must design a
small fixture-registry mapping (name → path, plus a pinned identity fingerprint such as the root or
first-commit SHA recorded at registration time).

### `src/hayes_verify/demo1a_evidence_acquisition.py` (service, pure orchestrator, FIXED NAME D24-01)

**Analog:** `src/hayes_verify/aa4_real_evidence.py` — verified in full (882 lines read across two
passes this session and the prior research session; header + core logic confirmed).

**Import closure / capability claim** (lines 1-44):
```python
"""AA4 real-evidence acquisition: a pure, capability-free governance decision.
...
This module reaches fixtures, the clock, contracts validation, and provenance only through
the four injected zero-argument `Protocol` seams it defines below. It never imports
`hayes_verify.aa4_fixture_evidence_provider` or `hayes_verify.aa4_evidence_contract` --
`test_real_evidence_import_closure_is_allowlisted` (Gate F-1) and
`test_real_evidence_does_not_import_its_providers` are the enforcing checks for that non-import.
"""
from __future__ import annotations
from typing import Final, NamedTuple, Protocol
```
`demo1a_evidence_acquisition.py`'s equivalent claim must similarly avoid importing
`demo1a_platform_evidence_provider.py` directly — reach it only through an injected zero-argument
seam — and needs its own paired `test_..._import_closure_is_allowlisted` /
`test_..._does_not_import_its_providers` checks (`tests/test_aa4_launcher_purity.py`'s
`assert_pure`/`import_closure` is reusable verbatim for the import-closure half, per Code Examples
below).

**Zero-argument `Protocol` seam pattern** (lines 355-421):
```python
class AuthorizationProvider(Protocol):
    """Zero-argument callable returning the one-run authorization record as a dict. ..."""
    def __call__(self) -> dict: ...

class FixtureEvidenceProvider(Protocol):
    """Zero-argument callable returning assembled fixture evidence as a dict. ..."""
    def __call__(self) -> dict: ...
```
`acquire_repository_evidence` should declare an analogous `Protocol` per seam it needs (a repository
evidence seam over `demo1a_git_reader`, and — per D24-02 — a platform evidence seam over the new
`demo1a_platform_evidence_provider.py`), each `__call__(self)` only, no other argument.

**Never-raise / classify-not-propagate wrapper** (lines 423-441, `_call_authorization_provider`):
```python
def _call_authorization_provider(provider: AuthorizationProvider) -> tuple[dict, str | None]:
    try:
        result = provider()
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return ({"provider_exception_type": type(exc).__name__}, EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE)
    if not isinstance(result, dict):
        return ({"provider_result_type": type(result).__name__}, EVIDENCE_AUTHORIZATION_MALFORMED)
    return result, None
```
Copy this exception-containing wrapper shape for each seam `acquire_repository_evidence` calls.

**Single public entry point, keyword-only seams, never raises** (lines 727-747, 871-881):
```python
def acquire_governed_evidence(
    *,
    authorization_provider: AuthorizationProvider,
    clock_provider: ClockProvider,
    evidence_provider: FixtureEvidenceProvider,
    provenance_provider: GovernedProvenanceProvider,
) -> dict:
    ...
    return {
        "schema_version": SCHEMA_VERSION, "module": MODULE_NAME, "mode": MODE,
        "state": governed_state, "reasons": reasons, "primary_reason": primary_reason,
        "checks": checks, "provenance": provenance_detail, "detail": envelope_detail,
    }
```
`acquire_repository_evidence` (D24-01's fixed name) should mirror this shape: keyword-only injected
seams, one dict return, never a raise for a governance-relevant condition.

**Digest recomputation (ACQUIRE-03 "recomputed, never trusted"):** copy the shape from
`aa4_fixture_evidence_provider.py:148-150` (verified):
```python
canonical = json.dumps(observation, sort_keys=True)
digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
source = FIXTURE_SOURCE_PREFIX + _repository_relative(resolved)   # "fixture:" + repo-relative path
```
This lives in the **impure** provider (`demo1a_platform_evidence_provider.py`), not in the pure
orchestrator, since `hashlib`/`json`/`pathlib` are outside the pure module's import allowlist
(`{"__future__", "typing"}` — see Code Examples below).

### `src/hayes_verify/demo1a_platform_evidence_provider.py` (provider/utility, impure, D24-02 NEW seam)

**Analog (shape to copy, D24-02 forbids importing this file directly):**
`src/hayes_verify/aa4_fixture_evidence_provider.py` — verified in full (363 lines).

**Purity-boundary docstring warning to restate** (lines 12-20, verified verbatim — this is the
single most load-bearing paragraph for D24-03's "prove no network call is possible"):
```python
"""**The import allowlist bounds the import, not the capability** -- the same defect class
`aa4_git_object_provider.py:16-21` names for Phase 2's verb allowlist, restated here for imports.
`assert_pure`'s import-closure check does not detect an injected `Path` read: a module that
accepts a `Path` argument and calls `.read_text()` on it imports nothing in `FORBIDDEN_CALLS` and
passes `assert_pure` today while holding full filesystem capability (measured, probe R1). That is
why every seam this module exposes is a zero-argument callable returning already-read data, never
one typed `(path: Path)` -- the zero-argument contract is what makes the purity claim about
`aa4_real_evidence.py` *true*, not merely *green*."""
```

**Path-confinement guard, applied at construction time** (lines 65-90):
```python
class FixturePathOutsideEvidenceDirectoryError(RuntimeError):
    """Raised -- never swallowed -- when a fixture or authorization path resolves outside
    `EVIDENCE_FIXTURE_DIR`. ..."""

def _require_in_fixture_dir(path: Path) -> Path:
    resolved_dir = EVIDENCE_FIXTURE_DIR.resolve()
    candidate = Path(path).resolve()
    if candidate != resolved_dir and resolved_dir not in candidate.parents:
        raise FixturePathOutsideEvidenceDirectoryError(...)
    return candidate
```
`demo1a_platform_evidence_provider.py` needs its own `EVIDENCE_FIXTURE_DIR`-equivalent constant
pointed at `tests/fixtures/demo1a/platform/` and this identical resolve-and-contain guard.

**Zero-argument seam class, capability bound at `__init__`** (lines 284-346,
`FixtureEvidenceSource`):
```python
class FixtureEvidenceSource:
    def __init__(self, *, request_id, collected_at_utc, repository_commit_sha,
                 fixture_dir: Path = EVIDENCE_FIXTURE_DIR) -> None:
        self._request_id = request_id
        ...
        self._fixture_dir = fixture_dir

    def __call__(self) -> dict:
        # glob for a fixed pattern, sorted order (never a hard-coded filename list)
        # classify read/parse failure via a `read_error` key, never an exception (D-05)
        ...
```
Every fixture file list must be derived by `sorted(dir.glob(<pattern>))`, never a hard-coded name
list (D3-22 precedent — avoids the "T-2-43" defect class named in the source docstring).

### `src/hayes_verify/demo1a_profile_ancestry.py` (EDIT — D24-05 guard item 1, T-23-105/AR-4)

**File verified in full (258 lines).** The widening this phase must perform is explicit in the
module's own docstring (lines 46-58, 116-169) and is the *only* file this guard item touches in
`src/`:

```python
# Line 169 — the declared set this phase must populate, currently:
PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS: Final[frozenset[str]] = frozenset()

# Lines 118-126, 131-150 — the precedent shape to extend it with (one entry per Phase 24 path):
PHASE_TWENTY_TWO_DEMO1A_PATHS: Final[frozenset[str]] = frozenset({...4 paths...})
_require_cardinality("PHASE_TWENTY_TWO_DEMO1A_PATHS", PHASE_TWENTY_TWO_DEMO1A_PATHS, 4)
```
`_require_cardinality` (lines 96-105) raises `PathSetCardinalityError` rather than using a bare
`assert` (IN-06: an `assert` is stripped under an optimised interpreter and these pins are
load-bearing) — every new declared-path constant this phase adds must be paired with its own
`_require_cardinality(...)` call, matching this shape exactly.

**The supplementary first-parent walk D24-05 item 1 requires** is not yet present in this file (the
docstring at lines 51-58 explicitly states the composed walk currently *cannot* surface these
paths — "declaring a path is necessary and not sufficient"). It must be built from `read_commit`,
`diff_tree_blobs`, `is_ancestor` — all confirmed present in `demo1a_git_reader.ALLOWED_GIT_VERBS`
above — unioned with `pre_profile_ruling_phase_artifact_commits`'s existing composed findings (lines
227-257), leaving `demo1a_checkpoint_ancestry.py` untouched per override 28.

### `tests/test_demo1a_target_resolution.py` (NEW test)

**Analog 1 (throwaway-repo idiom):** `tests/test_demo1a_profile_consumption_gate.py:83-94`,
verified verbatim:
```python
def _init_throwaway(tmp_path: Path, name: str) -> Path:
    """A bare throwaway repository under `tmp_path`, initialised with plumbing-friendly identity
    config -- the shared setup every throwaway-history test in this module starts from."""
    repo = Path(tmp_path) / name
    repo.mkdir()
    _throwaway_git(repo, "-c", "init.defaultBranch=main", "init", "-q", tmp_path=tmp_path)
    for setting, value in (
        ("user.name", "Throwaway Author"), ("user.email", "throwaway@example.invalid"),
    ):
        _throwaway_git(repo, "config", setting, value, tmp_path=tmp_path)
    return repo
```
Every one of TARGET-01's four failure-mode fixtures (moved ref, short SHA, substituted repository,
missing object) should be built this way, per repository override 3 ("no history operations outside
a `tmp_path` throwaway through `_throwaway_git`").

**Analog 2 (refusal-chain test shape, incl. load-bearing legs):**
`tests/test_demo1a_profile_approval_gate.py` — the `_APPROVING_SELECTIONS`/`_NON_APPROVING_SELECTIONS`
dict-driven test shape (lines 60-90, verified) and the `*_is_load_bearing` monkeypatch pattern the
module docstring cross-references at `demo1a_profile_approval_gate.py:71-74` ("`monkeypatch.setattr`
the predicate to a neutral form, observe the module's answer change"). Each of D24-04's four codes
needs its own named test plus its own `*_is_load_bearing` control.

### `tests/test_demo1a_evidence_acquisition.py` (NEW test)

**Analog:** `tests/test_aa4_real_evidence_purity.py` (excerpt, lines 1-80 per research; the purity
gate wrapping `aa4_real_evidence.py`) and `tests/test_aa4_launcher_purity.py`'s `assert_pure`
(reused directly, not reimplemented — see Code Examples below). Schema conformance assertions should
use `demo1a_contracts.load_schema` + `jsonschema.Draft202012Validator` over
`schemas/demo1a_assessment_package.schema.json`'s `$defs/evidence_record` (frozen; see below).

### `tests/test_demo1a_platform_evidence_provider.py` (NEW test)

**Analog:** the zero-argument-seam structural check pattern implied by
`aa4_fixture_evidence_provider.py:206-211`'s own cross-reference to
`test_every_seam_call_signature_is_zero_argument`, plus `tests/aa4_suite_netblock.py` (network-block
plugin, verified in full, 261 lines) run via `-p tests.aa4_suite_netblock` for the "no network call
possible" proof (D24-03).

### `tests/test_demo1a_profile_boundaries.py` (EDIT — D24-05 guard item 2, VER-23-01)

**File verified: `_all_module_names`, `_consumes_a_profile`, `_CONSUMER_ALLOWLIST`,
`_ROUTING_ALLOWLIST` all read directly.**

```python
# Lines 58, 487-489 — the glob-derivation SEC-23-01 and this VER-23-01 guard both key on:
_MODULE_DIR: Final[Path] = REPO_ROOT / "src" / "hayes_verify"
def _all_module_names(directory: Path = _MODULE_DIR) -> tuple[str, ...]:
    """Every `demo1a_*.py` module under `directory`, sorted."""
    return tuple(sorted(path.name for path in directory.glob("demo1a_*.py")))

# Lines 722-735 — the predicate VER-23-01 requires widening:
def _consumes_a_profile(source: str) -> bool:
    """Whether `source` carries a consumer name, attribute or import alias, or a non-docstring
    string constant naming the approved-profile document or the profile schema."""
    tree = ast.parse(source)
    if _named_tokens(tree) & _CONSUMER_NAMES:
        return True
    docstrings = _docstring_nodes(tree)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if id(node) in docstrings:
                continue
            if _APPROVED_PROFILE_TOKEN in node.value or node.value == _PROFILE_SCHEMA_NAME:
                return True
    return False

# Lines 677-691 — the allowlist a widened predicate must not vacuously match every module against:
_CONSUMER_ALLOWLIST: Final[frozenset[str]] = frozenset({
    "demo1a_contracts.py", "demo1a_profile_consumption_gate.py",
    "demo1a_profile_approval_gate.py", "demo1a_profile_ancestry.py",
})
```
D24-CONTEXT's ruled remedy: widen `_consumes_a_profile` to treat the candidate path
`docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json`, or an unruled rule id, as consumption — add a token or
constant this predicate checks against, plus a named test with a planted leg proving it fires
(matching the `_gate_bypassing_consumers`/`test_...` structural-sweep idiom already in this file).

### `tests/test_demo1a_phase23_governance.py` or new `tests/test_demo1a_phase24_governance.py` (EDIT/NEW — D24-05 guard item 3, SEC-23-01)

**Analog:** `tests/test_demo1a_profile_boundaries.py`'s own `_all_module_names()` /
`_MODULE_DIR.glob("demo1a_*.py")` derivation (lines 58, 487-489, same excerpt as above). SEC-23-01's
remedy is about later-phase and **non**-`demo1a_`-prefixed modules being invisible to this glob
(measured: 46 modules total, 11 in the glob, 35 outside, 8 outside-glob modules assigning an outcome
without routing through the fallback, 0 outside-glob profile consumers — figures independently
reproduced and confirmed identical to `24-CONTEXT.md`'s). Since D24-02 keeps this phase's own new
modules `demo1a_`-prefixed, the remedy here targets the boundary sweep's *declared scope*/exemption
list for modules outside the phase's own control, not Phase 24's own three new files.

### Fixture directories: `tests/fixtures/demo1a/target_repositories/`, `tests/fixtures/demo1a/platform/`

**Analog (layout precedent):** `tests/fixtures/demo1a/contracts/` (sibling directory, existing) and
`tests/fixtures/aa4_evidence/` (existing, read by `aa4_fixture_evidence_provider.EVIDENCE_FIXTURE_DIR`,
globbed via `EVIDENCE_FIXTURE_GLOB: Final[str] = "evidence_*.json"`). Neither `generated/` nor
`evidence/` may be used — both are `.gitignore`d and an untracked-but-not-ignored path under either
is invisible to the credential sweep (confirmed: `.gitignore` excludes `generated/`/`evidence/`, does
**not** exclude `tests/fixtures/`).

## Shared Patterns

### Read-only, hardened git access
**Source:** `src/hayes_verify/demo1a_git_reader.py` (verified in full, 645 lines; `ALLOWED_GIT_VERBS
== {"cat-file", "rev-parse", "for-each-ref", "merge-base"}`, confirmed identical to 24-RESEARCH.md's
citation).
**Apply to:** `demo1a_target_resolution.py` (new resolver), `demo1a_evidence_acquisition.py`'s
repository-evidence seam, and the widened walk in `demo1a_profile_ancestry.py`. Never build a fifth
verb-allowlisted reader without a KEPT/ADDED/DROPPED audit (the docstring pattern at lines 16-27).

### First-match-wins refusal chain, declared tuple == enforced order
**Source:** `src/hayes_verify/demo1a_profile_approval_gate.py:223-254` (`_APPROVAL_CHECKS`,
`APPROVAL_GATE_REFUSAL_CODES`).
**Apply to:** `demo1a_target_resolution.py`'s four D24-04 codes. Each code needs its own named test
plus a `*_is_load_bearing` control (rebind the tuple or a predicate via `monkeypatch.setattr`,
observe the answer change — proves resolution happens at call time, not import time).

### Pure orchestrator / impure provider split, zero-argument seams
**Source:** `src/hayes_verify/aa4_real_evidence.py` (pure; import closure `{__future__, typing}`
only) + `src/hayes_verify/aa4_fixture_evidence_provider.py` (impure; read, do not import — D24-02).
**Apply to:** `demo1a_evidence_acquisition.py` (pure) and `demo1a_platform_evidence_provider.py`
(impure). Every `Protocol.__call__` takes only `self`; every capability (paths, request ids) is
bound at `__init__` time on the provider side.

### Import-closure / purity proof
**Source:** `tests/test_aa4_launcher_purity.py` — verified: `ALLOWED_IMPORTS =
frozenset({"__future__", "typing"})` (line 50), `FORBIDDEN_CALLS` (line 51), `def
import_closure(source: Path, module_name: str) -> tuple[set[str], list[tuple[str, str]]]` (line
104), `def assert_pure(source: Path, module_name: str) -> None` (line 144).
**Apply to:** `demo1a_evidence_acquisition.py`'s own purity test (reuse `assert_pure`/
`import_closure` verbatim with the launcher's same `ALLOWED_IMPORTS`, per the module's own need for
only `typing.Protocol`/`typing.Final` and `from __future__ import annotations`). Do not reimplement
this analyser — a second copy could silently diverge from the one already proved non-vacuous
(CLAUDE.md's own T-1-19/T-1-22 failure class this repository has already suffered).

### No-network proof
**Source:** `tests/aa4_suite_netblock.py` — verified in full (261 lines). Blocks
`socket.socket.connect`/`connect_ex`/`sendto`/`bind`, `socket.create_connection`,
`socket.getaddrinfo`, `socket.socketpair`; installed only via `pytest_configure`, opt-in via `-p
tests.aa4_suite_netblock`; does **not** cover the subprocess channel (irrelevant here since the
platform provider must not shell out at all).
**Apply to:** `tests/test_demo1a_platform_evidence_provider.py` — run with `-p
tests.aa4_suite_netblock` alongside the import-closure check, since neither proof alone is
sufficient (the import-closure check does not catch an injected `Path`-typed seam; the netblock does
not catch a subprocess channel).

### Credential sweep coverage
**Source:** `tests/test_aa4_suite_credential_sweep.py` — verified: surface derived from `git
ls-files` (tracked) ∪ `git ls-files --others --exclude-standard` (untracked-but-not-ignored),
confirmed at lines 9, 47, 86, 164, 181-211, 214, 300, 561.
**Apply to:** every new fixture directory under `tests/fixtures/demo1a/`. No new sweep code is
needed — placement outside `.gitignore`'s `generated/`/`evidence/` entries is the entire
requirement (ACQUIRE-04).

### Frozen evidence-record shape (schema, read-only — do not edit)
**Source:** `schemas/demo1a_assessment_package.schema.json:150-178` (`$defs/evidence_record`) —
verified verbatim, byte-identical to 24-RESEARCH.md's citation:
```json
"evidence_record": {
  "type": "object", "additionalProperties": false,
  "required": ["evidence_record_id", "evidence_source_class", "source", "acquisition_method",
               "recorded_at_utc", "content_sha256"],
  "properties": {
    "evidence_record_id": { "$ref": "demo1a_contract_defs.schema.json#/$defs/evidence_record_id" },
    "evidence_source_class": { "$ref": "demo1a_contract_defs.schema.json#/$defs/evidence_source_class" },
    "source": {
      "type": "string", "maxLength": 400, "pattern": "^fixture:[^ \\t\\r\\n]+$",
      "allOf": [ { "$ref": "demo1a_contract_defs.schema.json#/$defs/no_control_characters" } ]
    },
    "acquisition_method": { "$ref": "demo1a_contract_defs.schema.json#/$defs/condition_code" },
    "recorded_at_utc": { "$ref": "demo1a_contract_defs.schema.json#/$defs/utc_timestamp" },
    "content_sha256": { "$ref": "demo1a_contract_defs.schema.json#/$defs/sha256_hex" }
  }
}
```
**Apply to:** every evidence record `demo1a_evidence_acquisition.acquire_repository_evidence`
produces. `source` MUST carry the literal `fixture:` prefix. `content_sha256` MUST be recomputed
from the record's own content (never copied from a fixture's pre-declared digest field — see the
digest-recomputation excerpt above). Phase 24 populates this shape; it does not touch the schema
file.

**Existing precedent fixture (shape only, not this phase's tokens):**
`tests/fixtures/demo1a/contracts/assessment_package.valid.json` — verified: its
`evidence_source_class` values are `"FIXTURE_REPOSITORY_CONTENT"` / `"FIXTURE_PLATFORM_RESPONSE"`
(illustrative Phase 21-era placeholders), not the real Phase 23 six-token vocabulary
(`EMS_REPOSITORY_EVIDENCE` etc. — confirmed present in
`docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` per research's direct measurement).
**Do not copy the two literal placeholder strings into Phase 24 production code.**

## Pinned Modules — Must Not Be Edited (TARGET-02, byte-unchanged proof)

Verified this session; line counts match 24-RESEARCH.md exactly:

| File | Verified line count | Verb allowlist (for contrast — not to be copied a fifth time) |
|---|---|---|
| `src/hayes_verify/aa4_git_object_provider.py` | 273 | (not re-inspected this pass; cited as the origin of the four-verb shape `demo1a_git_reader.py` and `stream_git_object_provider.py` both descend from) |
| `src/hayes_verify/stream_git_object_provider.py` | 576 | `{"cat-file", "rev-parse", "for-each-ref", "merge-base"}` (the same four verbs `demo1a_git_reader.py` copied — but this module hardcodes its own repository root, which `demo1a_git_reader.py` deliberately does not) |
| `src/hayes_verify/demo0_git_reader.py` | 628 | `{"status", "describe", "rev-parse", "cat-file", "ls-files", "check-ignore"}` (verified lines 111-113) |

**Proof shape (override 28's pattern, do not use a bare `git diff`):**
```
git diff --quiet <pre-Phase-24-HEAD> -- \
  src/hayes_verify/aa4_git_object_provider.py \
  src/hayes_verify/stream_git_object_provider.py \
  src/hayes_verify/demo0_git_reader.py
echo EXIT=$?
```
A bare `git diff --quiet -- <paths>` (no revision argument) passes vacuously the moment a change is
**committed** — pin to a revision from before Phase 24's first plan executes, re-verified at
plan-writing time (research's HEAD pin, `398e70353c52c8a6c10132e655b559b9861d6781`, is stale by the
time this document is read and must be re-measured).

## No Analog Found

None. Every file this phase is expected to create or edit has a directly-read, verified analog in
the tree. The two genuinely novel design decisions (how "declared identity" maps to a filesystem
root and identity fingerprint for the target resolver's registry, and the concrete shape of
`demo1a_platform_evidence_provider.py`'s internal decomposition) are flagged as Open Questions in
24-RESEARCH.md and are Claude's Discretion per 24-CONTEXT.md — they are not analog gaps, they are
deliberately unresearched design surface the planner must design fresh, following the *shapes*
verified above.

## Metadata

**Analog search scope:** `src/hayes_verify/*.py` (11 `demo1a_*` + 3 pinned legacy readers + 2
`aa4_*` evidence modules), `tests/*.py` (purity, netblock, credential sweep, profile-boundary,
profile-approval-gate, profile-consumption-gate test files), `schemas/demo1a_*.json`,
`tests/fixtures/demo1a/**`, `tests/fixtures/aa4_evidence/**`.
**Files independently read this session (not relayed from 24-RESEARCH.md):**
`src/hayes_verify/demo1a_git_reader.py` (full, 645 lines), `src/hayes_verify/demo1a_profile_approval_gate.py`
(full, 787 lines), `src/hayes_verify/demo1a_profile_ancestry.py` (full, 258 lines),
`src/hayes_verify/aa4_fixture_evidence_provider.py` (full, 363 lines), `src/hayes_verify/aa4_real_evidence.py`
(full, 882 lines), `src/hayes_verify/demo0_git_reader.py` (excerpt, `ALLOWED_GIT_VERBS` + surrounding),
`tests/test_demo1a_profile_consumption_gate.py` (excerpt, lines 70-108), `tests/aa4_suite_netblock.py`
(full, 261 lines), `tests/test_demo1a_profile_approval_gate.py` (excerpt, lines 1-90),
`tests/test_demo1a_profile_boundaries.py` (excerpts: lines 474-513, 677-760), `tests/test_aa4_launcher_purity.py`
(grep-confirmed function/constant line numbers), `tests/test_aa4_suite_credential_sweep.py`
(grep-confirmed derivation lines), `schemas/demo1a_assessment_package.schema.json` (lines 145-184),
`schemas/demo1a_target_contract.schema.json` (full), `tests/fixtures/demo1a/contracts/assessment_package.valid.json`
(full).
**Pattern extraction date:** 2026-09-20
