# Phase 2: CTRL-039 Live Runtime & Frozen Binding - Pattern Map

**Mapped:** 2026-08-28
**Files analyzed:** 9 (2 new source, 2 new schema/data, 1 modified schema, 4 new tests)
**Analogs found:** 9 / 9 (all have a strong same-repo analog; none are "no analog")

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/aa4_live_runtime.py` | service (pure governance/verifier module) | request-response (governed dict, never raises) | `src/hayes_verify/aa4_github_app_launcher.py` | exact |
| `src/hayes_verify/aa4_git_object_provider.py` | provider/adapter (impure, sole `subprocess` importer) | request-response (subprocess invoke → parsed result) | `src/hayes_verify/provenance.py` (shape to imitate); `src/hayes_verify/pilots/github_collectors.py` (shape to avoid: cache) | role-match (no exact prior "provider Protocol implementation" module exists yet — Phase 1 shipped no real implementation of its own seams) |
| `schemas/aa4_ctrl039_target_binding.json` (data artifact) | config/data (committed record) | CRUD (read-only, committed) | `generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json` (field-shape reference only — NOT to be reused wholesale, see RESEARCH Pitfall 4) | partial (confirmatory reference, not a structural template — a new minimal shape is required) |
| `schemas/aa4_ctrl039_target_binding.schema.json` | config (JSON Schema) | CRUD (validated on read) | `schemas/aa4_release_approver_authority.schema.json` | role-match (same directory convention, same target-tuple field naming, wrong overall shape — see below) |
| `schemas/aa4_governed_result.schema.json` (MODIFIED — widen `check` enum) | config (JSON Schema, shared) | CRUD | itself (in-place edit); test analog `tests/test_aa4_governed_result_schema.py` | exact (editing the file in place; no separate analog needed) |
| `tests/test_aa4_live_runtime.py` | test (behavioural fixture suite) | request-response | `tests/test_aa4_github_app_launcher.py` | exact |
| `tests/test_aa4_live_runtime_purity.py` | test (AST structural purity + literal gate) | transform (static analysis) | `tests/test_aa4_launcher_purity.py` | exact |
| `tests/test_aa4_git_object_provider.py` | test (impure-module allowlist enforcement) | request-response (monkeypatched subprocess) | `tests/test_github_api_invocation.py` | role-match (closest existing "assert subprocess invoked correctly via monkeypatch" test in this repo) |
| `tests/test_aa4_ctrl039_target_binding_schema.py` | test (jsonschema self-validity + malformation negatives) | CRUD | `tests/test_aa4_governed_result_schema.py` | exact |

## Pattern Assignments

### `src/hayes_verify/aa4_live_runtime.py` (service, request-response)

**Analog:** `src/hayes_verify/aa4_github_app_launcher.py` (full file read, 516 lines)

**Module docstring / deliberate-departures framing** (lines 1-19): the launcher opens with a
docstring explaining *why* it looks unusual (no HTTP capability, never raises, `Protocol`/`Final`
used for the first time in the codebase). Copy this shape verbatim for the runtime module — state
plainly that it reaches Git only through an injected `GitObjectProvider`, never through
`subprocess`, and that `aa4_git_object_provider.py` is a deliberately separate, impure module
(D2-07), not an oversight.

**Imports — the entire allowlist** (lines 21-23):
```python
from __future__ import annotations

from typing import Final, Protocol
```
This is the exact, only-two-lines import block `assert_pure`/`import_closure` will check against.
Nothing else may appear in `aa4_live_runtime.py`'s import block — no `pathlib`, no `hayes_verify.provenance`,
no `hayes_verify.aa4_git_object_provider` (the purity gate must assert non-import of that module
too, per RESEARCH's test map row for `test_runtime_import_closure_is_allowlisted`).

**`Final` constant declarations** (lines 25-46): `MODULE_NAME`, `SCHEMA_VERSION`, `MODE`, and
frozen identity/scope constants are declared as `Final[str]` / `Final[frozenset[...]]` /
`Final[tuple[...]]` at module top, before any function. Reproduce this shape for Phase 2's own
frozen constants (`MODULE_NAME: Final[str] = "aa4_live_runtime"`, `SCHEMA_VERSION`, `MODE`, and
whatever frozen shape the target tuple's *schema-level* constants take — note per D2-01/D2-04 the
actual tuple values must NOT be hardcoded as literals in this module; they are read from the
committed artifact through the provider. Only the module's own identity constants (`MODULE_NAME`,
`SCHEMA_VERSION`, `MODE`) and the read-only verb list reference belong here as literals).

**Reason vocabulary — each value equals its own name** (lines 48-68):
```python
LAUNCH_IDENTITY_APP_MISMATCH: Final[str] = "LAUNCH_IDENTITY_APP_MISMATCH"
LAUNCH_IDENTITY_INSTALLATION_MISMATCH: Final[str] = "LAUNCH_IDENTITY_INSTALLATION_MISMATCH"
...
LAUNCH_PROVENANCE_MALFORMED: Final[str] = "LAUNCH_PROVENANCE_MALFORMED"
```
Copy the pattern exactly, substituting a Phase-2 prefix (e.g. `RUNTIME_` or `CTRL039_` — naming is
Claude's Discretion per CONTEXT.md) for `LAUNCH_`. Each `Final[str]` constant's value string must
equal its own Python name — this is what lets both the reason-message lookup (`_message`) and the
non-vacuity gates work by simple string comparison.

**Precedence tuple — could-not-verify ranks first (D-11)** (lines 70-89):
```python
PRIMARY_REASON_PRECEDENCE: Final[tuple[str, ...]] = (
    LAUNCH_INSTALLATION_STATE_UNAVAILABLE,
    LAUNCH_CREDENTIAL_PROVIDER_UNAVAILABLE,
    LAUNCH_CREDENTIAL_VERDICT_MALFORMED,
    LAUNCH_INSTALLATION_STATE_MALFORMED,
    LAUNCH_PROVENANCE_MALFORMED,
    LAUNCH_IDENTITY_APP_MISMATCH,
    ...
)
```
Phase 2's own tuple must put its provider-raised / provider-malformed / absent-or-empty-operator
codes (D2-14's explicit could-not-verify code) first, ahead of revision-mismatch / non-GET-rejected
/ reviewer-collision-confirmed codes — mirroring exactly this ordering discipline.

**Message lookup helper** (lines 143-147):
```python
def _message(code: str) -> str:
    for known_code, text in _MESSAGES:
        if known_code == code:
            return text
    return code
```
Reuse verbatim (rename if desired); `_MESSAGES` is a `Final[tuple[tuple[str, str], ...]]` at
lines 91-140, one `(code, human_text)` pair per reason code — same idiom to copy.

**Zero-argument `Protocol` seams with a docstring contract** (lines 150-179):
```python
class InstallationStateProvider(Protocol):
    """Zero-argument callable returning the installation state as a dict.

    Contract (never fetched by this module -- D-09):
        app_id: str
        installation_id: str
        repository_selection: str  # "selected" or "all"
        repositories: list[str]  # registry identities, e.g. "REPO-001" -- NOT owner/name slugs
        permissions: dict[str, str]  # permission name -> granted level

    No live implementation of this Protocol is written in this milestone.
    """

    def __call__(self) -> dict:
        ...


class CredentialProvider(Protocol):
    """Zero-argument callable returning a credential provisioning verdict as a dict.

    Contract:
        available: bool
        failure_code: str | None

    This provider must never return the secret value or its path. The launcher reads exactly
    these two keys and copies nothing else into any returned record (D-12).
    """

    def __call__(self) -> dict:
        ...
```
This is the exact shape for both `GitObjectProvider` and `OperatorIdentityProvider` (D2-05, D2-13).
**Divergence from Phase 1's `CredentialProvider` docstring note**: unlike Phase 1 (where "no live
implementation of this Protocol is written in this milestone" is literally true for both seams),
D2-06 requires `GitObjectProvider` to ship a *real* implementation (`aa4_git_object_provider.py`)
this phase — so `GitObjectProvider`'s docstring must say the opposite: a live implementation exists,
lives in a named separate impure module, and is injected, never imported directly. State the
contract explicitly per RESEARCH's Open Question 2 recommendation — e.g. `OperatorIdentityProvider`
should document a single named key (`github_login: str`) matching `jo2082`'s namespace, exactly as
`CredentialProvider`'s docstring names `available`/`failure_code`.

**Never raise, always classify — provider call-site pattern (D-05)** (lines 370-390):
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
Copy this exact `try/except Exception as exc: # noqa: BLE001` + `isinstance(result, dict)` shape
for both `_call_git_object_provider` and `_call_operator_identity_provider`. This is the single
most load-bearing idiom in the whole module — it is what makes D-05 ("never raises") true.

**Additive per-code detail merge — never last-write-wins (CR-02(b))** (lines 453-477):
```python
detail_by_code: dict[str, dict] = {}

def _merge_detail(code: str, check_name: str, check_detail: dict) -> None:
    detail_by_code.setdefault(code, {}).setdefault(check_name, check_detail)

for code in identity_codes:
    _merge_detail(code, "identity", identity_detail)
...
```
Copy verbatim, keyed by Phase 2's own check names (e.g. `"tuple_reconstruction"`,
`"revision_match"`, `"method"`, `"identity_collision"` — RESEARCH's suggested names).

**Governed-envelope assembly (final return)** (lines 393-515, especially 430-515): the `checks`
list is a list of `{"check": <name>, "verdict": "PASS"|"FAIL", "reason_codes": [...]}` dicts (one
per Phase 2 check name — RESEARCH flags this as the exact point where the shared schema's `check`
enum must be widened, see below); `reasons` is built by iterating `PRIMARY_REASON_PRECEDENCE` and
keeping only codes actually present, each with its merged detail; `primary_reason` is `reasons[0]["code"]`
or `None`; `governed_state` is `"READY_STATIC" if not reasons else "BLOCKED"`. The final `return`
dict has exactly the eight top-level keys the shared schema requires — copy this dict-literal shape
exactly, including key order for readability (schema does not require order, but the file convention
uses `schema_version, module, mode, state, reasons, primary_reason, checks, provenance, detail`).

**What must differ from the analog, explicitly:**
- Phase 1 has exactly four checks (`identity`, `scope`, `permissions`, `credential`); Phase 2 has a
  different, smaller check set per RESEARCH (`tuple_reconstruction`/`revision_match`/`method`/
  `identity_collision` or similar — Claude's Discretion on exact names, but they must be distinct
  from Phase 1's four and must be added to the shared schema's `check` enum, not reused).
- Phase 1's seams are `InstallationStateProvider`/`CredentialProvider`; Phase 2's are
  `GitObjectProvider`/`OperatorIdentityProvider` — different names, same zero-argument `Protocol`
  shape.
- Phase 1 takes a caller-supplied `provenance: object` parameter that is validated but never a
  governance signal; Phase 2's `build_*` function additionally takes a caller-supplied **revision**
  (compared against the frozen binding, RUNTIME-04/D2-12) and an **evidence request** (structured
  method+path object, D2-10) as real governance inputs — these are new parameter shapes with no
  Phase 1 equivalent; model them as plain dict/dataclass-free structures the module itself defines
  (per D2-10, "a structured request object the phase defines," not a `Protocol` — it's caller-supplied
  data, not an injected capability).
- Phase 1 has no equivalent of RUNTIME-02's "two distinct frozen types with no shared mutable state."
  This is new: define the binding type and the live-source type as separate, minimal structures
  (e.g. two distinct `Final`-free plain functions/namedtuples-per-Protocol-contract — avoid classes
  with mutable `__dict__` state; a `frozen=True` dataclass would need `dataclasses` import, which is
  NOT in `ALLOWED_IMPORTS = {"__future__", "typing"}`, so prefer plain `dict` construction with
  distinct, non-overlapping key sets, or `typing.NamedTuple` — verify `typing.NamedTuple` does not
  pull in disallowed transitive imports before choosing it; a returned `dict` literal is the
  zero-risk choice consistent with everything else in this module).
- The target tuple itself (owner/repo/SHA/scope) must never appear as a literal in this module —
  unlike Phase 1's launcher, which *does* hardcode its own frozen constants (`APP_ID`,
  `INSTALLATION_ID`, `REPOSITORY_REGISTRY_IDENTITY`) as `Final[str]` literals. Phase 2's equivalent
  values are read at call time from the provider's returned dict, never declared as constants in
  this module (D2-01/D2-04's single-pinning-test discipline; see the T-1-19-style gate below).

---

### `src/hayes_verify/aa4_git_object_provider.py` (provider/adapter, impure, request-response)

**Analog for invocation shape:** `src/hayes_verify/provenance.py` (full file, 27 lines) — **explicitly
not to be imported or extended** (D2-07), copy only the *shape*.

**The `subprocess.run` invocation idiom to imitate** (`provenance.py:8-15`):
```python
def git_commit_sha(repository: Path) -> str:
    cp = subprocess.run(
        ["git", "-C", str(repository), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=True,
    )
    return cp.stdout.strip()
```
RESEARCH's own worked example (RESEARCH.md "Code Examples" section) already adapts this for
`cat-file blob`, using `check=False` instead so the caller — not `subprocess` — classifies a
non-zero exit:
```python
def _cat_file_blob(repository: Path, ref_and_path: str) -> tuple[int, bytes, str]:
    cp = subprocess.run(
        ["git", "-C", str(repository), "cat-file", "blob", ref_and_path],
        capture_output=True,
        check=False,  # never let git's non-zero exit raise -- the caller classifies it
    )
    return cp.returncode, cp.stdout, cp.stderr.decode("utf-8", errors="replace")
```
Use `check=False` (not `provenance.py`'s `check=True`) for every verb this module runs, since
`aa4_git_object_provider.py` sits behind a `Protocol` whose contract is "return a dict, never raise"
(D-05 applies here too, at the provider layer) — the runtime module's `_call_git_object_provider`
will catch genuine exceptions, but a non-zero git exit (e.g. path-does-not-exist) is an expected,
classifiable outcome, not an exceptional one, so raising for it would misuse the exception channel.

**The read-only verb allowlist (D2-08) — no direct analog exists yet in this repo; must be newly
authored.** The closest structural precedent for "refuse anything not on a named list" is Phase 1's
`RECOGNIZED_PERMISSION_LEVELS: Final[frozenset[str]] = frozenset({"read", "write", "admin"})`
(`aa4_github_app_launcher.py:45`) and `REQUIRED_PERMISSIONS` (lines 32-40) — both are `frozenset`
constants checked with `in`/`not in`, never a denylist. Model the verb allowlist the same way:
```python
_ALLOWED_VERBS: Final[frozenset[str]] = frozenset({"cat-file", "rev-parse", "status"})
```
and refuse any verb not in that set *before* calling `subprocess.run` at all — the negative-control
test (`test_aa4_git_object_provider.py`) must prove `checkout`/`reset`/`clean`/`stash` are refused
by name prior to any `subprocess.run` call (monkeypatch it to a sentinel that fails the test if
invoked — see the test-analog section below).

**Pattern to deliberately NOT imitate:** `_DEFAULT_BRANCH_CACHE` module-level mutable dict at
`src/hayes_verify/pilots/github_collectors.py:12`:
```python
_DEFAULT_BRANCH_CACHE: dict[str, tuple[bool, str, str]] = {}
```
used at lines 35-51 (`_discover_default_branch`) to memoize a `gh api` call keyed by repo slug. This
is the one pattern Phase 1's own code-inspection checkpoint (`01-06-PLAN.md:349-350`, inspection
point 6) explicitly calls out as *absent* from the launcher and cites as the anti-pattern. Phase 2's
`aa4_git_object_provider.py` must not introduce an equivalent cache — every call re-invokes `git`
fresh. This matters doubly here: caching a `status --porcelain` result across calls would be actively
wrong for D2-03's dirty-check, since the whole point is to observe current state, not a memoized one.

**What must differ from `provenance.py`:**
- `provenance.py` is a *helper function library imported by other modules* (`github_collectors.py`
  imports `build_provenance` from it); `aa4_git_object_provider.py` must instead *implement the
  `GitObjectProvider` Protocol* — i.e. expose a zero-argument callable (a module-level function or a
  small class with `__call__(self) -> dict`) matching the seam signature `aa4_live_runtime.py`
  expects, not a general-purpose utility with a `repository: Path` parameter. Wrap the `-C <repo>`
  path resolution internally (e.g. resolve `Path(__file__).resolve().parents[2]` or an injected
  constructor argument) rather than exposing it as a call-time argument, since the Protocol contract
  is zero-argument.
- `provenance.py` runs exactly one verb (`rev-parse HEAD`); `aa4_git_object_provider.py` must run
  three (`cat-file`, `rev-parse`, `status --porcelain`) behind the allowlist, and combine their
  results into the single dict the `GitObjectProvider.__call__` contract promises.
- `provenance.py` is never asserted "impure" by any purity gate (it isn't tested against
  `assert_pure` because nothing needs it to be pure); `aa4_git_object_provider.py`'s impurity is
  itself an asserted fact — `aa4_live_runtime.py`'s purity gate must assert *non*-import of
  `aa4_git_object_provider`, and `test_aa4_git_object_provider.py` is free to import `subprocess`
  and monkeypatch it directly (no purity constraint applies to this file at all — it is the one
  deliberately impure module, per D2-07).

---

### `schemas/aa4_ctrl039_target_binding.schema.json` (config, new JSON Schema)

**Analog:** `schemas/aa4_release_approver_authority.schema.json` (full file, 58 lines) — field-naming
convention only, not overall shape (RESEARCH Pitfall 4 explicitly warns against wholesale reuse).

**Field-naming convention to copy** (lines 22-31):
```json
"target": {
  "type": "object",
  "additionalProperties": false,
  "required": ["repository_registry_identity", "repository_identity", "immutable_repository_revision", "scope"],
  "properties": {
    "repository_registry_identity": { "const": "REPO-001" },
    "repository_identity": { "const": "OscarMackJr/bluto" },
    "immutable_repository_revision": { "type": "string", "pattern": "^[0-9a-f]{40}$" },
    "scope": { "const": "CONTROLLED_NON_PRODUCTION" }
  }
}
```
This is the existing, already-proven field-naming convention for "the target tuple" in this
repository: `repository_registry_identity`, `repository_identity`, `immutable_repository_revision`
(40-hex-char pattern), `scope`. Reuse these exact field names for the new artifact's `target` object
so the new artifact reads as the same governance concept, not a competing vocabulary. Use `const`
for each (not `enum`/`type`-only) since D2-04 treats this as a single frozen tuple, matching this
analog's own use of `const` for fixed values.

**Reviewer field — new, per D2-15.** The analog's separate `reviewer` object
(`aa4_release_approver_authority.schema.json:42-53`) requires `email`, `github_login`,
`github_node_id`, `repository_permission`, `identity_binding_basis` — heavier than what D2-15 asks
for (only "the reviewer identity `jo2082`" alongside the target tuple). Do not copy this whole
sub-object; add a minimal field (e.g. `"reviewer_identity": { "type": "string" }` or similar,
Claude's Discretion on exact key name) holding only the identity string, consistent with D2-13's
requirement that operator identity — the thing compared against this reviewer field — arrives
through an injected provider and is never itself baked into the frozen artifact as a *matching*
structure (only the reviewer's own reference value is frozen data; the operator's value is runtime
input).

**Top-level shape convention** (`additionalProperties: false` at the schema root, `$schema`/`$id`/
`title` header) — copy from either analog file's opening 6 lines
(`aa4_release_approver_authority.schema.json:1-6` or `aa4_governed_result.schema.json:1-7`); both
use Draft 2020-12 and `additionalProperties: false` at the object root, which is this repo's
established convention.

**What must differ:** the analog's overall document is an *approval-workflow* artifact (`status`,
`approval`, `operational_effect`, `separation_of_duty` fields, `artifact_id` const
`"EMS-AA4-RELEASE-APPROVER-AUTHORITY-1.0.0"`). RUNTIME-01 asks for a narrower, purely descriptive
binding record — do not include `status`/`approval`/`operational_effect`/`separation_of_duty`.
Design a minimal object: `target` (as above) + a reviewer-identity field, nothing else, per D2-02's
"the tuple lives in a committed JSON data file with a schema" and D2-15's "recorded in the committed
binding artifact alongside the target tuple."

### `schemas/aa4_ctrl039_target_binding.json` (data, new committed artifact)

No direct structural analog to copy verbatim — this is new Phase-2-owned data (RESEARCH Pitfall 4
is explicit that the existing candidate JSON at `generated/aa4/d2-reviewer-authority-preparation/
ems_aa4_release_approver_authority_1.0.0.candidate.json` must NOT be adopted wholesale, both because
it lives in the fully-gitignored `generated/` tree (`.gitignore:11`) and because its schema bakes in
an `operator` object that conflicts with D2-13's injected-operator-identity design). Treat that file
purely as **confirmatory evidence** that the tuple values (`7d3e12a2f7804041efd2840268f4d3d46f4266f9`,
`OscarMackJr/bluto`, `REPO-001`, `CONTROLLED_NON_PRODUCTION`, reviewer `jo2082`) are correct — read
it to confirm values, never as a template to copy or extend. Place the new artifact under `schemas/`
(confirmed non-ignored, per RESEARCH's directly-measured `git check-ignore -v` result), validated
against the sibling schema above.

---

### `schemas/aa4_governed_result.schema.json` (MODIFIED — widen `check` enum)

**Exact location of the one-line change** (lines 79-91, specifically line 84):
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
Widen line 84's `enum` array to append Phase 2's check names, e.g.:
```json
"check": { "enum": ["identity", "scope", "permissions", "credential", "tuple_reconstruction", "revision_match", "method", "identity_collision"] }
```
(exact Phase-2 names are Claude's Discretion in `aa4_live_runtime.py`; whatever four (or however
many) names that module's `checks` list uses must appear here verbatim). This is additive/backward-
compatible — Phase 1's four existing values remain valid, confirmed by RESEARCH.

**Required companion test change**: `tests/test_aa4_governed_result_schema.py` needs one new
positive-control test proving a Phase-2-shaped `checks[].check` value validates, following the exact
`test_ready_static_record_validates`/`test_blocked_dpapi_record_validates` idiom (source at
`tests/test_aa4_governed_result_schema.py:82-87`) — build a minimal Phase-2-shaped record (module
`"aa4_live_runtime"`, at least one `checks[]` entry using a newly-added enum value) and assert
`Draft202012Validator(_schema()).validate(record)` does not raise. Do not remove or weaken any
existing Phase 1 regression test in this file.

---

### `tests/test_aa4_live_runtime.py` (test, behavioural fixture suite, request-response)

**Analog:** `tests/test_aa4_github_app_launcher.py` (610 lines; header + first 70 lines + full
`def test_` name list read)

**Module docstring framing** (lines 1-12):
```python
"""Behavioural fixture suite for `aa4_github_app_launcher.build_github_app_binding`.

Proves every governed-stop path the launcher must take (LAUNCH-01 .. LAUNCH-04, LAUNCH-06):
...
Every asserted record is validated against `schemas/aa4_governed_result.schema.json` before field
assertions (`_build`, below), reproducing the existing idiom at `tests/test_pilot_semantics.py:71`.

No live secure-edit helper, network call, or subprocess is invoked anywhere in this file. Every
provider is a module-local closure returning a plain dict literal -- no mocking library is used.
"""
```
Copy this framing exactly, restating for Phase 2's requirement IDs (RUNTIME-01 .. RUNTIME-06) and
explicitly stating no real `aa4_git_object_provider` (the impure module) is imported or invoked
anywhere in this file — every `GitObjectProvider`/`OperatorIdentityProvider` in these tests is a
module-local closure returning a plain dict, exactly like Phase 1's `installation_state_provider`/
`credential_provider` closures.

**Imports** (lines 14-41): imports `json`, `pathlib.Path`, `pytest`, `jsonschema.Draft202012Validator`,
and every public `LAUNCH_*` reason constant plus `PRIMARY_REASON_PRECEDENCE` and
`build_github_app_binding` by name from the module under test. Mirror exactly — import every Phase-2
reason constant, the Phase-2 precedence tuple, and `build_*` function by name (never `import *`,
never a bare module import with attribute access — this repo's established convention is explicit
symbol imports for test readability and for the schema/constant-name coupling used throughout).

**Schema-validate-before-field-assert idiom**: the docstring states every asserted record is run
through `Draft202012Validator(_schema()).validate(record)` first, then individual field assertions
follow. `_validator()` helper (line 53-55):
```python
def _validator() -> Draft202012Validator:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8-sig"))
    return Draft202012Validator(schema)
```
Reuse verbatim (note the `encoding="utf-8-sig"` — handles a possible BOM; keep it).

**Test function naming convention** (from the full `def test_` list): `test_<condition>_<outcome>`
— e.g. `test_compliant_state_yields_ready_static`, `test_identity_mismatch_blocks`,
`test_permission_deviation_classes` (parametrized), `test_provider_exception_is_converted`,
`test_primary_reason_precedence_is_frozen`, `test_malformed_provenance_never_raises_and_blocks`.
Follow this exact naming style for Phase 2: e.g. `test_revision_mismatch_blocks_with_named_reason`,
`test_non_get_request_rejected` (parametrized over `POST/PUT/DELETE/PATCH/lowercase-get`),
`test_operator_reviewer_collision_blocks` (parametrized per D2-14: exact match, case-differs,
whitespace-differs, absent/empty/non-string), `test_binding_and_live_source_are_not_interchangeable`
— these exact names are already specified in RESEARCH's Phase Requirements → Test Map table; use
them as written there.

**What must differ:** Phase 1's fixtures build one `_state(**overrides)` dict; Phase 2 needs
separate fixture builders for (a) the git-object-provider stub, (b) the operator-identity-provider
stub, (c) a caller-supplied revision string, and (d) a caller-supplied evidence request (method +
path) — four independent inputs versus Phase 1's `installation_state_provider` + `credential_provider`
+ `provenance` (three). Model each new fixture builder the same way Phase 1 built `_state`/`_provenance`
(module-level `_xxx(**overrides) -> dict` functions returning compliant defaults, overridable per test).

---

### `tests/test_aa4_live_runtime_purity.py` (test, AST structural purity + literal gate)

**Analog:** `tests/test_aa4_launcher_purity.py` (full file, 668 lines — already read in full, this
is the single most important analog in the whole phase)

**`import_closure` / `assert_pure` — reuse the functions themselves, don't reimplement them.**
Source at `tests/test_aa4_launcher_purity.py:104-151` (`import_closure`) and `144-151` (`assert_pure`).
Per RESEARCH's "Don't Hand-Roll" table: call these functions directly against the new module,
e.g.:
```python
def test_runtime_import_closure_is_allowlisted():
    assert_pure(RUNTIME_MODULE, "hayes_verify.aa4_live_runtime")
```
where `RUNTIME_MODULE = REPO_ROOT / "src" / "hayes_verify" / "aa4_live_runtime.py"`. Either import
`assert_pure`/`import_closure` from `test_aa4_launcher_purity` as a test-helper module (if the repo
convention allows cross-test-file imports — check current test-file import graph before doing this)
or, more likely given this repo's flat, self-contained test-file convention (each test file defines
its own `REPO_ROOT`/`LAUNCHER`-equivalent constants and reuses no cross-file imports observed
anywhere in the 610-668 line files read), **copy** `import_closure`/`assert_pure`/`_targets`/
`_spec_path`/`_require_in_repo` (lines 27-151) into the new file with `LAUNCHER` renamed to
`RUNTIME_MODULE`. The launcher's own file explicitly does not import from any other test file, so
duplication (not a shared helper module) is this repo's established idiom for this analyser.

**The extra assertion this gate needs beyond the launcher's**: RESEARCH's test map names
`test_runtime_import_closure_is_allowlisted` as also asserting the runtime module "does not import
`aa4_git_object_provider` directly by literal path bypass (i.e. only through the injected
Protocol)." Since `aa4_git_object_provider` is first-party (`hayes_verify.aa4_git_object_provider`),
`import_closure`'s existing recursion behavior already treats any first-party import as walkable —
if `aa4_live_runtime.py` ever did `import hayes_verify.aa4_git_object_provider`, that name would
appear in `tops` and immediately fail `tops <= ALLOWED_IMPORTS` (since `hayes_verify` itself is not
in `{"__future__", "typing"}`) — so `assert_pure` alone already proves this; no separate assertion
mechanism is needed, but the test's docstring should say so explicitly (mirroring the launcher gate's
own "one assertion, four requirements" framing at lines 233-249).

**Non-vacuity fixtures — reuse the existing eight, add none unless needed.** `FIXTURES =
tests/fixtures/aa4_purity/` (line 48) already has 8 violator fixtures + 1 clean control, parametrized
at lines 155-174. These are generic AST-purity fixtures (`violator_toplevel_network.py`,
`violator_function_local_subprocess.py`, `violator_transitive_first_party.py` — literally a copy of
`provenance.py`'s subprocess-import shape per line 160/192-200 — `violator_aliased_from_import.py`,
`violator_dynamic_import.py`, `violator_logging.py`, `violator_file_write.py`,
`violator_uninstalled_package.py`, `clean_control.py`). They are not launcher-specific; the same
`assert_pure` non-vacuity proof (`test_purity_assertion_rejects_known_violation` /
`test_purity_assertion_accepts_clean_control`) does **not** need re-proving in the new file — that
proof already exists and is not per-module. If the new test file calls `assert_pure` against these
same fixtures again, that is redundant coverage, not new coverage; the new file's job is applying
`assert_pure` to the *new* module, not re-proving the analyser.

**Origin guard test** (`test_first_party_origin_outside_repo_is_rejected`, lines 182-203) —
copy/adapt if this file duplicates `_require_in_repo`; otherwise this coverage already exists in
`test_aa4_launcher_purity.py` and does not need duplication (the guard function itself, not a
per-module property, is what it tests).

**The T-1-19-style literal gate — this phase's own new gate, RUNTIME-03's inverse of Phase 1's**
(pattern source: `tests/test_aa4_launcher_purity.py:533-593`, `_PHASE_TWO_TARGET_LITERALS` /
`_contains_phase_two_target_material` / `test_no_phase_two_target_material_in_launcher`):
```python
_PHASE_TWO_TARGET_LITERALS: tuple[str, ...] = (
    "oscarmackjr",
    "bluto",
    "controlled_non_production",
    "7d3e12a2",
)

def _contains_phase_two_target_material(text: str) -> list[str]:
    lowered = text.lower()
    return [needle for needle in _PHASE_TWO_TARGET_LITERALS if needle in lowered]

def test_no_phase_two_target_material_in_launcher():
    source = LAUNCHER.read_text(encoding="utf-8")
    found = _contains_phase_two_target_material(source)
    assert found == [], f"Phase-2 target material found in launcher source: {found}"

    # Non-vacuity, mandatory: synthetic control, each needle uppercased.
    synthetic_control = "\n".join(
        f"FAKE_ASSIGNMENT_{i} = \"{needle.upper()}\""
        for i, needle in enumerate(_PHASE_TWO_TARGET_LITERALS)
    )
    assert _contains_phase_two_target_material(synthetic_control) == list(
        _PHASE_TWO_TARGET_LITERALS
    )
```
Write `test_no_target_literal_in_runtime_module` in the new file, reading `RUNTIME_MODULE` instead
of `LAUNCHER`, checking for the same needle strings (this module legitimately owns them in the
*data artifact*, but must never carry them as source literals — D2-04's single-pinning-test
discipline). **Must ship with the same synthetic-control non-vacuity proof** — per CLAUDE.md, a gate
with no proof it can actually detect a violation does not satisfy the mitigation-enforcement rule.
Raw source (not comment-stripped), same rationale as the launcher's own gate (lines 574-577):
a comment occurrence is exactly the narrative-sourced duplicate RUNTIME-03 forbids.

**Where the single permitted pinning test lives**: per D2-04, exactly one test (in
`tests/test_aa4_live_runtime.py`, not this purity file) is allowed to assert the literal tuple —
document that boundary in this file's docstring, mirroring how the launcher gate's docstring
explains the *test file* exception at lines 566-577 (`tests/test_aa4_github_app_launcher.py:264` is
the one permitted launcher-adjacent literal occurrence for Phase 1's analogous case).

---

### `tests/test_aa4_git_object_provider.py` (test, impure-module allowlist enforcement)

**Analog:** `tests/test_github_api_invocation.py` (55 lines, full file read)

**The monkeypatch-`subprocess.run` negative/positive-assertion idiom** (lines 1-40):
```python
import subprocess
from hayes_verify.pilots import github_collectors

class DummyCompleted:
    def __init__(self):
        self.returncode = 0
        self.stdout = "{}"
        self.stderr = ""

def test_run_gh_never_appends_repo(monkeypatch):
    captured = {}

    def fake_run(cmd, capture_output, text, check):
        captured["cmd"] = cmd
        captured["capture_output"] = capture_output
        captured["text"] = text
        captured["check"] = check
        return DummyCompleted()

    monkeypatch.setattr(subprocess, "run", fake_run)

    rc, out, err = github_collectors._run_gh(["api", "repos/OscarMackJr/bluto"])

    assert rc == 0
    assert out == "{}"
    assert err == ""
    assert captured["cmd"] == ["gh", "api", "repos/OscarMackJr/bluto"]
    assert "--repo" not in captured["cmd"]
    assert captured["check"] is False
```
This is the exact idiom RESEARCH's test map cites for `test_verb_allowlist_refuses_mutating_verbs`:
"monkeypatch `subprocess.run` to a sentinel that fails the test if called." Write the allowlist
refusal test as:
```python
@pytest.mark.parametrize("verb", ["checkout", "reset", "clean", "stash"])
def test_verb_allowlist_refuses_mutating_verbs(monkeypatch, verb):
    def _fail_if_called(*args, **kwargs):
        pytest.fail(f"subprocess.run must not be invoked for a refused verb: {verb}")

    monkeypatch.setattr(subprocess, "run", _fail_if_called)
    # call the provider's internal verb-dispatch function with `verb` and assert it refuses
    # by name (e.g. raises/returns a named refusal) BEFORE subprocess.run would ever run.
```
Use `DummyCompleted`-style stub objects (`cp.returncode`/`cp.stdout`/`cp.stderr`) for the *positive*
allowlisted-verb tests (`cat-file`, `rev-parse`, `status --porcelain` each succeed and are correctly
shaped), and the `pytest.fail`-inside-fake sentinel for the *negative* mutating-verb tests — both
patterns are visible in this one small analog file (the second test,
`test_repository_metadata_endpoint_does_not_use_repo_flag`, lines 43-55, shows the abbreviated
positive-capture variant).

**What must differ:** `github_collectors._run_gh` shells `gh` (the GitHub CLI); the new provider
shells `git` directly (three args form: `["git", "-C", str(repo), <verb>, ...]`, per
`provenance.py`'s shape). Adjust `captured["cmd"]` assertions accordingly — assert the allowlisted
verb appears in position 2 (`cmd[2]`) and that no other verb string appears anywhere in `cmd`.

---

### `tests/test_aa4_ctrl039_target_binding_schema.py` (test, jsonschema self-validity + malformation negatives)

**Analog:** `tests/test_aa4_governed_result_schema.py` (full file, 135 lines — already read in full)

**Structure to mirror exactly:**
```python
import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA = REPO_ROOT / "schemas" / "aa4_ctrl039_target_binding.schema.json"


def _schema() -> dict:
    return json.loads(SCHEMA.read_text(encoding="utf-8-sig"))


def _valid_record() -> dict:
    # load or construct the committed artifact's expected shape
    ...


def test_schema_is_itself_valid():
    Draft202012Validator.check_schema(_schema())


def test_valid_record_validates():
    Draft202012Validator(_schema()).validate(_valid_record())


@pytest.mark.parametrize(
    ("mutate", "expected_match"),
    [
        (_mutate_missing_revision, "..."),
        (_mutate_wrong_sha_shape, "does not match"),
        (_mutate_stray_key, "Additional properties are not allowed"),
        (_mutate_wrong_scope, "is not one of|was expected"),
    ],
)
def test_schema_rejects_malformed_record(mutate, expected_match):
    record = mutate(copy.deepcopy(_valid_record()))
    with pytest.raises(ValidationError, match=expected_match):
        Draft202012Validator(_schema()).validate(record)
```
`test_schema_is_itself_valid` (analog line 78-79) — `Draft202012Validator.check_schema(_schema())`
— is a schema-self-conformance check (proves the schema document itself is valid Draft 2020-12, not
that any record validates against it). Copy verbatim.

**The `_mutate_*` builder pattern for malformation negatives** (analog lines 90-128): each malformed
variant is a small function that takes a fresh `copy.deepcopy` of a valid record and corrupts exactly
one field, paired with an `expected_match` regex asserting `jsonschema`'s own error text (e.g. `"is
expected to be empty"`, `"'STATIC' was expected"`, `"Additional properties are not allowed"`, `"is
not one of"`). Mirror this exactly for the new schema's own required-field/const/pattern/
additionalProperties violations — at minimum: a missing required field, a `repository_identity`
value that doesn't match `OscarMackJr/bluto`'s const, an `immutable_repository_revision` that fails
the `^[0-9a-f]{40}$` pattern (wrong length or non-hex char), and a stray top-level key
(`additionalProperties: false` rejection).

**One extra positive-control test needed in `tests/test_aa4_governed_result_schema.py` itself**
(not this new file) — see the "MODIFIED — widen `check` enum" section above; do not conflate the two
files' responsibilities: this new file tests the *new* schema; the existing file gets one new test
proving the *widened enum* accepts a Phase-2 check name.

---

## Shared Patterns

### Never raise; always return the governed dict (D-05)
**Source:** `src/hayes_verify/aa4_github_app_launcher.py:370-390` (`_call_state_provider`,
`_call_credential_provider`)
**Apply to:** `aa4_live_runtime.py`'s `_call_git_object_provider` and
`_call_operator_identity_provider` — identical `try/except Exception as exc: # noqa: BLE001` +
`isinstance(result, dict)` shape, each producing its own distinctly-named "could not verify" reason
code.

### Zero-argument Protocol seam with documented contract
**Source:** `src/hayes_verify/aa4_github_app_launcher.py:150-179`
**Apply to:** `GitObjectProvider` and `OperatorIdentityProvider` in `aa4_live_runtime.py`. Both must
state their contract (named keys, types) in the class docstring, exactly as `InstallationStateProvider`
and `CredentialProvider` do.

### The shared AA4 envelope (D-15)
**Source:** `schemas/aa4_governed_result.schema.json` (widened per this phase, not forked)
**Apply to:** every governed dict `aa4_live_runtime.py` returns, and every behavioural test in
`tests/test_aa4_live_runtime.py` that validates a built record with
`Draft202012Validator(_schema()).validate(record)` before asserting individual fields — the idiom at
`tests/test_aa4_github_app_launcher.py:53-55` (`_validator()`).

### AST purity analyser (`assert_pure`/`import_closure`)
**Source:** `tests/test_aa4_launcher_purity.py:104-151`
**Apply to:** `aa4_live_runtime.py` only — never to `aa4_git_object_provider.py`, which is
deliberately impure and outside this analyser's scope entirely (D2-07).

### Monkeypatched-`subprocess.run` negative assertion
**Source:** `tests/test_github_api_invocation.py:15-40`
**Apply to:** `tests/test_aa4_git_object_provider.py`'s verb-allowlist refusal tests — the sentinel
`fake_run`/`_fail_if_called` pattern that fails the test if `subprocess.run` is ever reached for a
refused verb.

### Additive per-code detail (CR-02(b), never last-write-wins)
**Source:** `src/hayes_verify/aa4_github_app_launcher.py:457-477`
**Apply to:** `aa4_live_runtime.py`'s `detail_by_code` assembly, keyed by Phase 2's own check names.

### No mutable module-level state
**Source (anti-pattern to avoid):** `src/hayes_verify/pilots/github_collectors.py:12`
(`_DEFAULT_BRANCH_CACHE`)
**Apply to:** both new source files — `aa4_live_runtime.py` (all module-level names `Final`,
already required by the purity gate since `import_closure` doesn't check mutability but the D-05/D-11
discipline and Phase 1's own inspection checkpoint precedent do) and `aa4_git_object_provider.py`
(no memoization of any git command result — every provider call re-executes fresh, both for
correctness of the dirty-check and to avoid reproducing the one pattern Phase 1's human reviewer was
asked to confirm is absent).

## No Analog Found

None. Every file in this phase has at least a role-match analog within this repository; the weakest
matches (the impure provider module, the `test_github_api_invocation.py` allowlist-test analog) are
still same-repo, same-language, structurally close precedents, documented above with explicit notes
on what must differ.

## Metadata

**Analog search scope:** `src/hayes_verify/` (all `.py` files), `tests/` (all `test_aa4_*.py` and
`test_github_api_invocation.py`), `schemas/` (all `.json` schema files), `generated/aa4/d2-reviewer-
authority-preparation/` (one candidate JSON, read for confirmatory value only), `.planning/phases/01-
github-app-launcher/01-06-PLAN.md` (checkpoint-task template).
**Files scanned (full reads):** `aa4_github_app_launcher.py` (516 lines), `test_aa4_launcher_purity.py`
(668 lines), `test_aa4_governed_result_schema.py` (135 lines), `provenance.py` (27 lines),
`aa4_governed_result.schema.json` (111 lines), `aa4_release_approver_authority.schema.json`
(58 lines), `test_github_api_invocation.py` (55 lines); partial/targeted reads:
`pilots/github_collectors.py` (lines 1-60), `test_aa4_github_app_launcher.py` (lines 1-70 + full
`def test_` name grep), `01-06-PLAN.md` (lines 270-384).
**Pattern extraction date:** 2026-08-28
