# Phase 3: Real Evidence Acquisition - Pattern Map

**Mapped:** 2026-08-28
**Files analyzed:** 10 (3 new `src/`, ~4 new `tests/`, 1 modified schema, N fixture JSON files, 0 modified `src/` files per D3-13's reversal)
**Analogs found:** 10 / 10

Every file below is additive except `schemas/aa4_governed_result.schema.json` (widened, not
restructured) and `tests/test_aa4_governed_result_schema.py` (new test appended). Per D3-13's
reversal, **no existing `src/` file is modified** — `src/hayes_verify/contracts.py` is read-only,
pinned byte-unchanged by `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` (D3-28).

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/aa4_real_evidence.py` | service (pure governance/decision module) | request-response (never raises, returns one governed dict) | `src/hayes_verify/aa4_live_runtime.py` | exact |
| `src/hayes_verify/aa4_fixture_evidence_provider.py` | service (impure capability provider) | file-I/O + transform (reads fixtures, computes sha256, builds provenance, calls the clock) | `src/hayes_verify/aa4_git_object_provider.py` | exact |
| `src/hayes_verify/aa4_evidence_contract.py` | utility / adapter (schema validation wrapper) | transform (record → `Draft202012Validator` with `referencing.Registry` → raise/pass) | `src/hayes_verify/contracts.py` (shape reference only — **do not import or modify**) | role-match (same validator idiom, new home per D3-13) |
| `schemas/aa4_governed_result.schema.json` (MODIFY: widen `check` enum) | config / schema | structural constraint | itself, prior widening `85c5796f8d` (4→8) | exact (precedent widening in same file) |
| `tests/test_aa4_real_evidence.py` | test (behavior + governed-stop paths) | request-response | `tests/test_aa4_live_runtime.py` | exact |
| `tests/test_aa4_real_evidence_purity.py` | test (Gates B-1, F-1, F-2, F-3 — structural/AST) | batch / static-analysis | `tests/test_aa4_live_runtime_purity.py` | exact |
| `tests/test_aa4_fixture_evidence_provider.py` | test (impure module's own behavior) | file-I/O | `tests/test_aa4_git_object_provider.py` | exact |
| `tests/test_aa4_governed_result_schema.py` (MODIFY: append check-name test) | test (schema self-validity + fixtures) | transform | itself, `test_phase_two_check_names_validate` (:138-168) | exact |
| `tests/fixtures/aa4_evidence/authorization_*.json`, `evidence_*.json` | fixture data | file-I/O (static, committed) | `tests/fixtures/aa4_purity/*.py` (violator-fixture directory convention) + `schemas/aa4_ctrl039_target_binding.json` (committed data-artifact convention) | role-match |
| `src/hayes_verify/aa4_authorization_record.schema.json` (or under `schemas/`, filename Claude's discretion, D3-05) | config / schema | structural constraint | `schemas/aa4_governed_result.schema.json` shape/style; `contracts/schemas/wave2d_evidence_record.schema.json` for `additionalProperties: false` discipline | role-match |

## Pattern Assignments

### `src/hayes_verify/aa4_real_evidence.py` (pure decision module, request-response)

**Analog:** `src/hayes_verify/aa4_live_runtime.py` (794 lines) — copy this file's shape wholesale;
it is the direct Phase 2 precedent for exactly this module's role.

**Module docstring / purity contract framing** (`aa4_live_runtime.py:1-30`):
```python
"""AA4 CTRL-039 live runtime: a pure, capability-free frozen-binding reconstructor.
...
Deliberate departures a reviewer must not read as oversights:
    - This module reaches Git only through the injected `GitObjectProvider` Protocol it defines
      below. It never imports `subprocess`. The real implementation lives in the separate,
      deliberately impure `src/hayes_verify/aa4_git_object_provider.py` (D2-07) and is injected,
      never imported here -- plan 02-05's `test_runtime_import_closure_is_allowlisted` asserts
      exactly that non-import.
    ...
    - No governance condition raises. Every outcome -- including every failure -- is a returned
      dict so a downstream sealing step can capture it (D-05).
"""
```
Phase 3 equivalent: name the three seams it never imports (`aa4_fixture_evidence_provider`,
whatever module houses `AuthorizationProvider`/`ClockProvider`, `aa4_evidence_contract`), and name
`test_real_evidence_import_closure_is_allowlisted` as the enforcing check (Gate F-1).

**Imports pattern** (`aa4_live_runtime.py:32-34`) — the entire import block, nothing more:
```python
from __future__ import annotations

from typing import Final, NamedTuple, Protocol
```
This is not a style choice to imitate loosely — it is the literal closure `assert_pure` checks
against (`ALLOWED_IMPORTS = frozenset({"__future__", "typing"})`,
`tests/test_aa4_launcher_purity.py:50`). `aa4_real_evidence.py` must match this import block
exactly.

**Reason-code vocabulary, tier boundary, and precedence tuple** (`aa4_live_runtime.py:83-134`):
```python
# Reason vocabulary (D-16): module-owned, RUNTIME_-prefixed, frozen. Each value equals its name.
# Entries 1-10 (through RUNTIME_PROVENANCE_MALFORMED) are "could not verify" and outrank every
# "verified and failed" code below them (D-11).
RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE: Final[str] = "RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE"
...
# --- verified-and-failed group begins here; every code below outranked by every code above ---
RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT: Final[str] = "RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT"
...
# Precedence for `primary_reason` (D-11). Entries 1-10 are "could not verify" and outrank every
# "verified and failed" code below them.
PRIMARY_REASON_PRECEDENCE: Final[tuple[str, ...]] = (
    RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE,
    ...
)
ALL_REASON_CODES: Final[tuple[str, ...]] = PRIMARY_REASON_PRECEDENCE + (
    RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED,
)
```
Phase 3 copies this shape exactly with `EVIDENCE_`-prefixed names and D3-10's fixed two-tier set:
Tier 1 — `EVIDENCE_AUTHORIZATION_ABSENT`, `EVIDENCE_AUTHORIZATION_MALFORMED`,
`EVIDENCE_CLOCK_UNAVAILABLE`, `EVIDENCE_CLOCK_MALFORMED`; Tier 2 —
`EVIDENCE_AUTHORIZATION_EXPIRED`, `EVIDENCE_AUTHORIZATION_NOT_ACTIVE`,
`EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE` (plus `EVIDENCE_ACQUISITION_NOT_ATTEMPTED` per D3-04).

**Character-predicate pattern for restated schema constraints** (`aa4_live_runtime.py:58-72,
363-402`):
```python
def _all_chars_in(value: str, allowed: str) -> bool:
    return all(character in allowed for character in value)

def _is_well_formed_revision(value: str) -> bool:
    """Schema: `^[0-9a-f]{40}$`."""
    return len(value) == _REVISION_LENGTH and _all_chars_in(value, _HEX_LOWER)
```
Copy this exact predicate idiom for D3-08/D3-09's ISO-8601 timestamp shape check (the pure module
cannot import `re` or `datetime`) and pin it with a test that mirrors
`test_runtime_value_constraints_match_the_schema`.

**Protocol seam shape — zero-argument callables returning a dict** (`aa4_live_runtime.py:207-254`):
```python
class GitObjectProvider(Protocol):
    """Zero-argument callable returning a Git object snapshot as a dict.

    Contract (the seven keys ...; read exactly these keys with `.get()` and copy nothing else):
        artifact_path: str
        ...
    """

    def __call__(self) -> dict:
        ...
```
Phase 3 defines four Protocols this way (`FixtureEvidenceProvider`, `AuthorizationProvider`,
`ClockProvider`, provenance) — **critically, per D3-18/§E's probe R1, never `def __call__(self,
path: Path) -> dict`.** An injected `Path` with `.read_text()` passes `assert_pure` while holding
full filesystem capability; only a zero-argument callable returning already-read data makes the
purity claim true rather than merely passing.

**The provider-call wrapper — exception containment** (`aa4_live_runtime.py:340-360`):
```python
def _call_git_object_provider(provider: GitObjectProvider) -> tuple[dict, str | None]:
    try:
        result = provider()
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return {"provider_exception_type": type(exc).__name__}, RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}, RUNTIME_GIT_OBJECT_RESULT_MALFORMED
    return result, None
```
Copy verbatim for each of the four Phase 3 seams: catch `Exception`, classify non-dict results,
never let a provider's own exception escape (D-05).

**Additive per-code detail merge — never last-write-wins** (`aa4_live_runtime.py:705-727`):
```python
# CR-02(b)/D-11: reason detail is additive, never last-write-wins. A code shared by more than
# one check ... keeps every contributing check's own evidence, keyed by the check name that
# produced it, instead of the second detail silently replacing the first.
detail_by_code: dict[str, dict] = {}

def _merge_detail(code: str, check_name: str, check_detail: dict) -> None:
    detail_by_code.setdefault(code, {}).setdefault(check_name, check_detail)
```
Directly reusable: D3-04 notes an authorization failure will plausibly surface in `authorization`,
`contract_conformance`, and `evidence_source` at once.

**Final state derivation — never a special case** (`aa4_live_runtime.py:735-747`):
```python
# Iterating the frozen precedence tuple is what makes ordering structural rather than
# incidental (D-11).
reasons = [
    {"code": code, "message": _message(code), "detail": detail_by_code[code]}
    for code in PRIMARY_REASON_PRECEDENCE
    if code in present_codes
]

primary_reason = reasons[0]["code"] if reasons else None
governed_state = "READY_STATIC" if not reasons else "BLOCKED"
```
Copy exactly. D3-04's precondition (fixture provider never invoked when authorization blocks)
is expressed as: `evidence_provider` is called only after the authorization checks resolve to no
tier-1/tier-2 code, and `detail.evidence_records` stays `[]` on any authorization stop.

**Message table / lookup, never raising on unknown code** (`aa4_live_runtime.py:136-197, 200-204`
— read this range if a message table is built; not reproduced here for length, but the pattern is
`_MESSAGES: tuple[tuple[str,str], ...]` + `_message(code)` returning `code` itself as fallback).

---

### `src/hayes_verify/aa4_fixture_evidence_provider.py` (impure provider, file-I/O)

**Analog:** `src/hayes_verify/aa4_git_object_provider.py` (273 lines) — "the single
deliberately-impure module" shape, docstring framing, and capability-confinement discipline.

**Module docstring framing — naming exactly what capability is confined here**
(`aa4_git_object_provider.py:1-45`, excerpt):
```python
"""The single deliberately-impure Phase 2 module: a read-only git object provider.

This is the only module in Phase 2 permitted to import `subprocess` (D2-07).
`src/hayes_verify/aa4_live_runtime.py` must never import it -- that module reaches git only
through the injected `GitObjectProvider` Protocol it defines, and plan 02-05's purity gate
asserts exactly that non-import. Isolating the capability here keeps the impure surface to one
auditable file a reviewer can read in full.
...
**The verb allowlist bounds the verb, not the capability.** That distinction was an unstated gap
until the phase 02 code review measured it (CR-03) ...
"""
```
Phase 3's mirror docstring should name the D3-18 finding explicitly: *"the import allowlist bounds
the import, not the capability"* — a `Path.read_text()` call on an injected path would pass
`assert_pure`, so this module's own seam implementations (not the pure module) hold the fixture
read, and the pure module never receives a `Path`.

**Imports** (`aa4_git_object_provider.py:47-53`):
```python
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path
from typing import Final
```
Phase 3's provider imports `pathlib`, `json`, `datetime`, `hashlib` — **no `subprocess`, no
`jsonschema`/`referencing`** (those belong in `aa4_evidence_contract.py` per D3-13/D3-20). Confirmed
by Gate F-2's stronger claim: this phase's impure modules need zero network-capable imports at all.

**Provider class implementing the Protocol, construction-time binding of arguments**
(`aa4_git_object_provider.py:214-230`):
```python
class GitObjectSnapshotProvider:
    """Implements the `GitObjectProvider` Protocol `aa4_live_runtime.py` consumes.

    `__init__` takes the artifact path and repository root as construction arguments -- the
    Protocol contract itself is zero-argument, so anything the provider needs to know must be
    bound at construction time, not passed at call time.
    """

    def __init__(
        self,
        artifact_path: str = DEFAULT_BINDING_ARTIFACT_PATH,
        repository_root: Path = REPOSITORY_ROOT,
    ) -> None:
        self._artifact_path = artifact_path
        self._repository_root = repository_root

    def __call__(self) -> dict:
        ...
```
Copy this construction-time-binding idiom exactly for `FixtureEvidenceProvider.__init__(self,
fixture_dir: Path = ...)` and `.__call__(self) -> dict`. This is what keeps the Protocol contract
zero-argument while still being configurable — the `Path` lives on `self`, never in the call
signature the pure module sees.

**Parse-error containment, never propagating** (`aa4_git_object_provider.py:254-261`):
```python
committed_parsed: dict | None = None
committed_parse_error: str | None = None
if blob_bytes is not None:
    try:
        committed_parsed = json.loads(blob_bytes.decode("utf-8"))
    except Exception as exc:  # noqa: BLE001 -- classify, never propagate (D-05)
        committed_parse_error = type(exc).__name__
        committed_parsed = None
```
Copy for fixture JSON parsing — malformed fixture JSON becomes a classified error field on the
returned dict, never a raised exception (D-05 extends to the impure seam's *reporting* even though
the impure module itself is permitted to raise on programming errors per the `UnsupportedGitVerbError`
precedent below).

**The one documented raise-is-OK exception** (`aa4_git_object_provider.py:118-126`):
```python
class UnsupportedGitVerbError(RuntimeError):
    """Raised -- never swallowed -- when a verb outside `ALLOWED_GIT_VERBS` is requested.

    Raising here is deliberate: this is a programming error at the capability boundary, not a
    governance condition, so D-05's "never raise" rule does not apply to it. The consuming seam
    in `aa4_live_runtime.py` catches every provider exception and converts it to
    `RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE`, so a refusal still surfaces as a governed stop
    rather than an ungoverned crash.
    """
```
Cite this precedent if `aa4_fixture_evidence_provider.py` needs an analogous internal refusal (e.g.
a fixture path escaping `tests/fixtures/aa4_evidence/`).

**Deterministic sha256 over canonical JSON — copy from `github_collectors.py`, not
`aa4_git_object_provider.py`** (`src/hayes_verify/pilots/github_collectors.py:58-82`, the `_evidence()`
function — probe-verified contract-valid record shape, D3-21):
```python
def _evidence(
    request: dict,
    repository_path: Path,
    evidence_id: str,
    evidence_type: str,
    source: str,
    observation: dict[str, Any],
) -> dict:
    raw = json.dumps(observation, sort_keys=True).encode("utf-8")
    provenance = build_provenance(repository_path, "hayes-verify", "0.1.0")
    return {
        "contract_version": "1.0",
        "wave": "2D",
        "evidence_id": evidence_id,
        "request_id": request["request_id"],
        "control_id": request["control_id"],
        "target_id": request["target_id"],
        "evidence_type": evidence_type,
        "source": source,
        "collected_at_utc": provenance["collected_at_utc"],
        "sha256": hashlib.sha256(raw).hexdigest(),
        "observation": json.dumps(observation, sort_keys=True),
        "provenance": provenance,
        "sensitive": False,
    }
```
**Do not import this module or call this function.** Per D3-21, copy only the record shape and the
`sha256(json.dumps(observation, sort_keys=True).encode("utf-8"))` determinism idiom into
`aa4_fixture_evidence_provider.py`. Remember G-8: translate `control_id` to the `EMS-CTRL-039` form
(`^EMS-CTRL-[0-9]{3}$`), not the bare `CTRL-039` `aa4_live_runtime.CONTROL_IDENTITY` holds.

**Contracts-shaped provenance — copy the shape, never the import** (`src/hayes_verify/provenance.py`,
full file, 27 lines):
```python
from __future__ import annotations

import subprocess
from datetime import UTC, datetime
from pathlib import Path


def git_commit_sha(repository: Path) -> str:
    cp = subprocess.run(
        ["git", "-C", str(repository), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=True,
    )
    return cp.stdout.strip()


def build_provenance(repository: Path, collector: str, version: str) -> dict:
    return {
        "collector": collector,
        "collector_version": version,
        "repository_path_or_url": str(repository.resolve()),
        "repository_commit_sha": git_commit_sha(repository),
        "collected_at_utc": datetime.now(UTC).isoformat(),
        "command_or_method": "repository inspection",
        "tool_versions": {},
    }
```
**Never import `hayes_verify.provenance`** — it imports `subprocess` (D-14, and it is literally
used as a purity-violator fixture at
`tests/fixtures/aa4_purity/violator_transitive_first_party.py:4-8`). Reproduce the seven-key dict
shape in the fixture provider without shelling to git; the repository commit sha and path can come
from the injected provenance seam or be fixture-supplied. Note `datetime.now(UTC).isoformat()`
produces `+00:00` suffix — this is the canonical form D3-08/D3-09 requires the clock seam to
normalize to (never the handoff.md `Z`-suffixed form) unless the character predicate is written to
accept both.

---

### `src/hayes_verify/aa4_evidence_contract.py` (utility/adapter, transform — schema validation)

**Analog (shape only, do not import or modify):** `src/hayes_verify/contracts.py` (31 lines, full
file) — copy its validator idiom, not its class.

```python
from __future__ import annotations

import json
from pathlib import Path

from jsonschema import Draft202012Validator


class ContractBundle:
    def __init__(self, root: Path):
        self.root = root
        self.contract_root = root / "contracts"
        self.schemas = self.contract_root / "schemas"
        self.freeze = json.loads(
            (self.contract_root / "contract_freeze.json").read_text(encoding="utf-8-sig")
        )

    @classmethod
    def discover(cls) -> ContractBundle:
        return cls(Path(__file__).resolve().parents[2])

    def _load_schema(self, name: str) -> dict:
        return json.loads((self.schemas / name).read_text(encoding="utf-8-sig"))

    def validate_request(self, payload: dict) -> None:
        schema = self._load_schema("wave2d_evaluation_request.schema.json")
        Draft202012Validator(schema).validate(payload)

    def validate_result(self, payload: dict) -> None:
        schema = self._load_schema("wave2d_evaluation_result.schema.json")
        Draft202012Validator(schema).validate(payload)
```

**The load-bearing difference:** `validate_request`/`validate_result` call
`Draft202012Validator(schema).validate(payload)` with **no registry** — this works only because
neither `wave2d_evaluation_request.schema.json` nor `wave2d_evaluation_result.schema.json` carries a
cross-file `$ref`. `wave2d_evidence_record.schema.json` **does** (line 62, `$ref:
"wave2d_provenance_envelope.schema.json"`), so the naive form raises `_WrappedReferencingError`
(G-6/D3-14). The new module must build a `referencing.Registry` explicitly:

```python
# Measured working form (RESEARCH.md §A, probe2 A1/A2), reproduced here as the pattern to copy —
# do not add this to contracts.py (D3-13 reversal; D3-28 pins contracts.py byte-unchanged).
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

registry = Registry().with_resources([
    ("wave2d_provenance_envelope.schema.json", Resource.from_contents(provenance_schema)),
    ("wave2d_evidence_record.schema.json", Resource.from_contents(evidence_schema)),
])
Draft202012Validator(evidence_schema, registry=registry).validate(record)
```

**Never accessed via `ContractBundle`** — D3-13's reversal means `aa4_evidence_contract.py` loads
`contracts/schemas/wave2d_evidence_record.schema.json` and
`contracts/schemas/wave2d_provenance_envelope.schema.json` directly (or via its own small loader),
never through a `ContractBundle` instance, because that object also carries `validate_result`
(the schema D3-16 forbids Phase 3 from entering) one attribute access away.

**The `$ref` vacuity trap — write the positive-path assertion, not just a negative one** (G-6, D3-14):
a record missing `provenance` is rejected by *both* the buggy no-registry form and the correct
registry form — that similarity is exactly what makes the naive test misleading. The enforcing test
must assert the **positive path returns zero errors** for a well-formed record (mirroring
`test_ready_static_record_validates` below), not merely that some malformed record raises.

**Freeze-pin assertion pattern (D3-27)** — no direct existing analog; construct from
`scripts/validate_contract_bundle.py`'s hashing idiom (read that script's `:30-37` if this pattern
needs a Read pass during planning) plus `contracts/contract_freeze.json`'s stored sha256 per file
name, asserting `hashlib.sha256(schema_bytes).hexdigest()` equals the freeze's pinned value for
`wave2d_evidence_record.schema.json`.

---

### `schemas/aa4_governed_result.schema.json` (MODIFY — widen `check` enum only)

**Analog:** itself, at its own prior widening. Read the full current file
(`schemas/aa4_governed_result.schema.json`, 111 lines) before editing — reproduced here in full
since it is short and every field matters:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://hayes-verify.local/schemas/aa4_governed_result.schema.json",
  "title": "AA4 governed result envelope",
  ...
  "$defs": {
    "reason": { ... },
    "check": {
      "type": "object",
      "additionalProperties": false,
      "required": ["check", "verdict", "reason_codes"],
      "properties": {
        "check": { "enum": ["identity", "scope", "permissions", "credential", "tuple_reconstruction", "revision_match", "request_method", "identity_collision"] },
        "verdict": { "enum": ["PASS", "FAIL"] },
        "reason_codes": { "type": "array", "items": { "type": "string" } }
      }
    },
    "provenance": {
      "type": "object",
      "additionalProperties": false,
      "required": ["collector", "collector_version", "repository_commit_sha", "collected_at_utc", "command_or_method"],
      "properties": {
        "collector": { "type": ["string", "null"] },
        "collector_version": { "type": ["string", "null"] },
        "repository_commit_sha": { "type": ["string", "null"] },
        "collected_at_utc": { "type": ["string", "null"] },
        "command_or_method": { "type": ["string", "null"] }
      }
    }
  }
}
```

**Only line 84's `check.enum` array widens** — add the 4-5 Phase 3 names (`authorization`,
`provenance_stamp`, `contract_conformance`, `evidence_source`, and optionally `promotion_boundary`
per D3-17). **Nothing else in this file changes.** `state` enum (line 23), `module` pattern (line
21), and `$defs/provenance` (lines 92-109, the **5-key, `repository_path_or_url`-absent** shape —
D3-11's second provenance object) are untouched.

**Git history precedent for the widening** (`git log -p --follow --
schemas/aa4_governed_result.schema.json`): `d81c3ea51e` created 4 values, `85c5796f8d` widened
4→8. Phase 3 continues the pattern 8→12/13, in its **first** plan (D3-17), because Phase 2's
`test_schema_rejects_unlisted_provenance_key` and this enum couple record emission to schema
validity from the first record onward.

---

### `tests/test_aa4_real_evidence.py` (behavior tests)

**Analog:** `tests/test_aa4_live_runtime.py` — not fully read in this pass (RESEARCH.md already
cites its shape at `:171` for the `CHECK_NAMES` pin), but structurally: one governed-stop test per
reason code, each paired with a passing control, plus the phase's designated pinning test(s). Mirror
that per-code coverage discipline for the six/seven `EVIDENCE_*` stops.

---

### `tests/test_aa4_real_evidence_purity.py` (Gates B-1, F-1, F-2, F-3 — structural gates)

**Analog:** `tests/test_aa4_live_runtime_purity.py` (405 lines) — copy this file's structure
directly; it is the exact template for every one of Phase 3's four gates.

**Module docstring — why the analyser is imported, never reimplemented**
(`tests/test_aa4_live_runtime_purity.py:1-27`):
```python
"""Phase 2's structural gates: the checks every threat model in plans 02-01 through 02-04 named
as the enforcing mechanism, before this plan existed to write them.

The AST analyser used below (`assert_pure` / `import_closure`) is **imported** from
`tests/test_aa4_launcher_purity.py`, not reimplemented. A second copy of that analyser could
silently diverge from the one Phase 1 proved non-vacuous against nine violator fixtures
... while `test_runtime_import_closure_is_allowlisted` below still passed under this file's name
-- ceasing to be the check its name, and every Phase 2 threat model, claims it to be. That is
precisely the T-1-19/T-1-22 failure mode `CLAUDE.md` exists to police.
"""

import ast
from pathlib import Path

from test_aa4_launcher_purity import (
    _KEY_MATERIAL_PATTERNS,
    _PHASE_TWO_TARGET_LITERALS,
    ALLOWED_IMPORTS,
    FIRST_PARTY,
    REPO_ROOT,
    _contains_key_material,
    _require_in_repo,
    assert_pure,
    import_closure,
)

RUNTIME_MODULE = REPO_ROOT / "src" / "hayes_verify" / "aa4_live_runtime.py"
GIT_PROVIDER_MODULE = REPO_ROOT / "src" / "hayes_verify" / "aa4_git_object_provider.py"
```
Phase 3's file imports the same names (minus `_PHASE_TWO_TARGET_LITERALS`, which is Phase-2-specific)
from `test_aa4_launcher_purity` — **never a local copy** — plus defines its own module-path
constants for `aa4_real_evidence.py`, `aa4_fixture_evidence_provider.py`, and
`aa4_evidence_contract.py`.

**The analyser-identity pin — required, Gate F-1's companion** (`:51-59`):
```python
def test_purity_analyser_is_the_launcher_gates_analyser():
    """Guards against the exact failure mode this file's module docstring describes: a future
    "fix" that replaces the cross-file import with a pasted local copy must fail this named test
    loudly, rather than silently substituting an unproved analyser for the one Phase 1 proved
    non-vacuous against nine violator fixtures.
    """
    assert assert_pure.__module__ == "test_aa4_launcher_purity"
    assert import_closure.__module__ == "test_aa4_launcher_purity"
    assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})
```
Copy verbatim, renamed. This is what D3-24's Gate F-1 explicitly requires ("plus the copy of
`test_purity_analyser_is_the_launcher_gates_analyser`").

**Import-closure gate (Gate F-1's core assertion)** (`:65-85`):
```python
def test_runtime_import_closure_is_allowlisted():
    """...
    Non-vacuous by construction: `assert_pure` is the same function
    `tests/test_aa4_launcher_purity.py` proves rejects eight distinct violation mechanisms and
    accepts a known-clean control ...
    """
    assert_pure(RUNTIME_MODULE, "hayes_verify.aa4_live_runtime")
```
Rename to `test_real_evidence_import_closure_is_allowlisted` and point at
`aa4_real_evidence.py` / `"hayes_verify.aa4_real_evidence"`.

**AST target-extraction helper — the base of every custom sweep** (`:88-107`):
```python
def _import_targets(source_text: str) -> set[str]:
    """Parse `source_text` and return every `Import`/`ImportFrom` target string.
    ...
    """
    tree = ast.parse(source_text)
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                targets.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            targets.add(node.module)
            for alias in node.names:
                if alias.name != "*":
                    targets.add(f"{node.module}.{alias.name}")
    return targets
```
Reuse directly for Gate B-1 (forbidden import targets: `hayes_verify.orchestration`,
`hayes_verify.evaluators`, `hayes_verify.evaluator_registry`) and Gate F-2 (network-capable import
sweep: `subprocess`, `socket`, `http`, `urllib`, `requests`, `httpx`, `ftplib`, `telnetlib`,
`smtplib`, `asyncio`).

**Non-import direct-statement test with inline synthetic control** (`:110-131`):
```python
def test_runtime_does_not_import_the_git_provider():
    """... The assertion is AST-based -- no import target of `RUNTIME_MODULE` is or starts with
    `hayes_verify` -- rather than a raw substring scan of the module's source ...
    """
    source = RUNTIME_MODULE.read_text(encoding="utf-8")
    targets = _import_targets(source)
    offenders = {t for t in targets if t == FIRST_PARTY or t.startswith(FIRST_PARTY + ".")}
    assert offenders == set(), f"runtime module imports first-party targets: {offenders}"

    # Non-vacuity, mandatory: a synthetic source containing the forbidden import must be reported.
    synthetic_source = "import hayes_verify.aa4_git_object_provider\n"
    assert "hayes_verify.aa4_git_object_provider" in _import_targets(synthetic_source)
```
This is the direct template for Gate B-1's "no import of `hayes_verify.orchestration`/
`hayes_verify.evaluators`/`hayes_verify.evaluator_registry`" assertion — same shape, wider
forbidden set, plus (per RESEARCH.md §B) an added `ast.Call`/`ast.Attribute` walk for forbidden
call names and string literals.

**Derived-not-enumerated file surface — the T-2-43 lesson, mandatory for Gates B-1/F-2/F-3**
(`:230-310`, key excerpts):
```python
# T-2-43 MATERIALISED: `tests/test_aa4_governed_result_schema.py` was absent from every
# enumeration in this file ... The declared T-2-43 mitigation -- set-equality against
# PHASE_TWO_FILES_OWNED plus `assert len(...) == 8` -- compares the enumeration to itself and is
# structurally incapable of detecting an omission. That is why
# `test_phase_two_file_surface_is_derived_from_the_tree` below derives the surface independently.

_PHASE_TWO_NAME_MARKERS: tuple[str, ...] = (
    "aa4_ctrl039", "aa4_live_runtime", "aa4_git_object_provider", "aa4_governed_result",
)
_PHASE_TWO_SEARCH_DIRS: tuple[str, ...] = ("schemas", "src/hayes_verify", "tests")
_PHASE_TWO_SOURCE_SUFFIXES: frozenset[str] = frozenset({".py", ".json"})
_PHASE_TWO_IGNORED_DIRS: frozenset[str] = frozenset({"__pycache__", ".pytest-temp", ".venv"})


def test_phase_two_file_surface_is_derived_from_the_tree():
    discovered = set()
    for directory in _PHASE_TWO_SEARCH_DIRS:
        for path in sorted((REPO_ROOT / directory).rglob("*")):
            if not path.is_file() or path.suffix not in _PHASE_TWO_SOURCE_SUFFIXES:
                continue
            entry = path.resolve().relative_to(REPO_ROOT).as_posix()
            if any(part in _PHASE_TWO_IGNORED_DIRS for part in path.parts):
                continue
            if any(marker in path.name for marker in _PHASE_TWO_NAME_MARKERS):
                discovered.add(entry)

    assert discovered == set(PHASE_TWO_FILE_SURFACE), (
        "phase 2 file surface disagrees with the tree -- "
        f"missing from enumeration: {sorted(discovered - set(PHASE_TWO_FILE_SURFACE))}; "
        f"enumerated but absent from tree: {sorted(set(PHASE_TWO_FILE_SURFACE) - discovered)}"
    )

    # Non-vacuity: the markers must actually match something in each searched directory, or the
    # derivation could agree with the enumeration by discovering nothing at all.
    for directory in _PHASE_TWO_SEARCH_DIRS:
        assert any(entry.startswith(directory + "/") for entry in discovered), (
            f"no phase 2 file discovered under {directory} -- derivation is vacuous"
        )
```
Copy this **exactly**, substituting `_PHASE_TWO_NAME_MARKERS` → Phase 3's markers
(`aa4_real_evidence`, `aa4_fixture_evidence`, `aa4_evidence_contract`) and adding `contracts` to
`_PHASE_TWO_SEARCH_DIRS` if the fixture directory needs scanning too. **`.pytest-temp` must stay in
the ignored-dirs set** — it has already bitten this exact construct once (G-4).

**Note what Phase 3 does NOT need from this file:** `PHASE_TWO_FILES_TOUCHED_SHARED` (`:241-248`)
— the "touched but not owned" construct — is not needed. D3-13's reversal makes Phase 3's `src/`
surface purely additive; there is no shared file Phase 3 modifies without owning (the schema-enum
widening is the sole exception and is a single, explicitly-named touch, not a scan-detected one).

**Key-material sweep, reusing the imported detector** (`:379-396`):
```python
def test_phase_two_files_exist_and_carry_no_key_material():
    """Mirrors `test_no_key_material_in_repository`. Sweeps ... with the imported
    `_contains_key_material` detector, reusing it rather than redeclaring the six patterns ...
    """
    for entry in PHASE_TWO_FILES_OWNED:
        assert (REPO_ROOT / entry).is_file(), f"phase-two owned file missing: {entry}"

    for entry in PHASE_TWO_FILES_OWNED:
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        assert not _contains_key_material(text), f"key material pattern found in {entry}"

    # Non-vacuity, mandatory: the imported detector must find its own patterns.
    synthetic_control = "\n".join(_KEY_MATERIAL_PATTERNS)
    assert _contains_key_material(synthetic_control) is True
```
D3-25's `granted_to`-null sweep is a variant of this pattern: import `_contains_key_material`-style
discipline but sweep for `jo2082`, `O'Meara`, and an @-handle/email shape instead, with the same
non-vacuity control (a synthetic artifact carrying a name reported as an offender).

---

### `tests/test_aa4_fixture_evidence_provider.py` (impure module's own tests)

**Analog:** `tests/test_aa4_git_object_provider.py` — not read in this pass (RESEARCH.md cites
`:141-163` cross-reference only), but per D3-20/RESEARCH §E, structure it around one test per
provider capability (fixture-read success, fixture-read missing/malformed, clock call, sha256
determinism, contracts-shaped provenance construction), each with its own governed-classification
assertion, mirroring how `aa4_git_object_provider.py`'s ten mutating-verb-refused tests pair with
three read-only-verb-reaches tests.

---

### `tests/test_aa4_governed_result_schema.py` (MODIFY — append Phase 3 check-name test)

**Analog:** itself — full file read (168 lines). The exact pattern to mirror is
`test_phase_two_check_names_validate` (`:138-168`):

```python
def test_phase_two_check_names_validate():
    phase_two_check_names = [
        "tuple_reconstruction",
        "revision_match",
        "request_method",
        "identity_collision",
    ]
    schema = _schema()
    assert set(phase_two_check_names) <= set(schema["$defs"]["check"]["properties"]["check"]["enum"])

    record = {
        "schema_version": "1.0.0",
        "module": "aa4_live_runtime",
        "mode": "STATIC",
        "state": "READY_STATIC",
        "reasons": [],
        "primary_reason": None,
        "checks": [
            {"check": name, "verdict": "PASS", "reason_codes": []}
            for name in phase_two_check_names
        ],
        "provenance": {
            "collector": None,
            "collector_version": None,
            "repository_commit_sha": None,
            "collected_at_utc": None,
            "command_or_method": None,
        },
        "detail": {},
    }
    Draft202012Validator(schema).validate(record)
```
Copy exactly as `test_phase_three_check_names_validate`, with `phase_three_check_names` set to the
5 (or 4) new names, `module: "aa4_real_evidence"`, and a full `checks` array built the same way.
The `<=` (subset, not `==`) assertion is what makes the enum widening provably
non-regressing — do not tighten it to equality.

**Also mirror `test_schema_rejects_unlisted_provenance_key`** (`:131-135`) for D3-11's two-shape
proof:
```python
def test_schema_rejects_unlisted_provenance_key():
    record = copy.deepcopy(_ready_static_record())
    record["provenance"]["repository_path_or_url"] = "C:/repo"
    with pytest.raises(ValidationError, match="Additional properties are not allowed"):
        Draft202012Validator(_schema()).validate(record)
```
Phase 3's `test_evidence_provenance_and_envelope_provenance_are_distinct_shapes` extends this idea
in both directions: the same produced record's contracts-shaped provenance must pass the contracts
envelope schema and must fail `$defs/provenance` here with exactly this
"Additional properties are not allowed" message (because `repository_path_or_url` is present), and
the mirror (governed provenance missing `repository_path_or_url` fails the contracts schema with
"'repository_path_or_url' is a required property").

**Provenance builder fixture, for constructing valid records in tests** (`:17-24`):
```python
def _provenance() -> dict:
    return {
        "collector": "aa4_github_app_launcher",
        "collector_version": "1.0.0",
        "repository_commit_sha": "0" * 40,
        "collected_at_utc": "2026-08-28T00:00:00+00:00",
        "command_or_method": "static_binding_check",
    }
```
Note the `+00:00` suffix here versus `handoff.md`'s `Z` suffix (D3-09) — this is the existing
codebase's canonical form; Phase 3's clock-normalization tests should use both forms deliberately
to prove the `Z`/`+00:00` hazard is handled.

---

## Shared Patterns

### Never-raises governed dict (D-05)
**Source:** `aa4_live_runtime.py:20-21` (docstring), `:341-347` / `:350-360` (`except Exception`
wrappers).
**Apply to:** `aa4_real_evidence.py` — every path returns a dict; only the impure
`aa4_fixture_evidence_provider.py` may raise for a genuine programming error at its own capability
boundary (precedent: `UnsupportedGitVerbError`, `aa4_git_object_provider.py:118-126`), and even then
the consuming seam in the pure module converts any provider exception to a governed tier-1 stop.

### Capability-by-absence, proved by import closure (D-02, D3-20, D3-24)
**Source:** `tests/test_aa4_launcher_purity.py:50-151` (`ALLOWED_IMPORTS`, `FORBIDDEN_CALLS`,
`import_closure`, `assert_pure`).
**Apply to:** `aa4_real_evidence.py`'s Gate F-1. **Import `assert_pure` and `import_closure` from
`test_aa4_launcher_purity` — never reimplement.** Pin the import with
`test_purity_analyser_is_the_launcher_gates_analyser`.

### Additive per-code detail, never last-write-wins (CR-02(b))
**Source:** `aa4_live_runtime.py:705-727`, `_merge_detail` using
`setdefault(code, {}).setdefault(check_name, ...)`.
**Apply to:** `aa4_real_evidence.py`'s detail assembly across `authorization`,
`provenance_stamp`, `contract_conformance`, `evidence_source` checks.

### Derivation over enumeration for any file-surface scan (T-2-43 lesson)
**Source:** `tests/test_aa4_live_runtime_purity.py:277-310`
(`test_phase_two_file_surface_is_derived_from_the_tree`).
**Apply to:** Gate B-1's promotion-surface scan, Gate F-2's network-import scan, Gate F-3's fixture
derivation — every one of these must derive its scan set from the tree (by name marker or by
directory listing) and assert non-vacuity, never compare a hand-written enumeration to itself.
**Exclude `.pytest-temp/`, `__pycache__/`, `.venv/` from every such derivation (G-4).**

### Every gate ships with an inline synthetic non-vacuity control
**Source:** every gate in `tests/test_aa4_live_runtime_purity.py` (`:129-131`, `:162-163`,
`:367-377`) and `tests/test_aa4_launcher_purity.py:154-179` (the 8-fixture parametrized negative
plus the clean-control positive).
**Apply to:** every new Phase 3 gate — Gate B-1 (synthetic source with forbidden import/call/
literal), D3-25's null-attribution sweep (synthetic artifact with a name), D3-26's reserved-prefix
guard, Gate F-3 (synthetic record with `source: "github:OscarMackJr/bluto"`).

### Committed schema + injected provider Protocol split (D3-05, mirrors D2-01/D2-02 + D2-13)
**Source:** `aa4_git_object_provider.py`'s `GitObjectSnapshotProvider` (impure, reads committed
data) paired with `aa4_live_runtime.py`'s `GitObjectProvider` Protocol (pure, injected). Applies
identically to the authorization record: a committed JSON artifact + schema is the authorization
**of record**; the pure module reads it only through an injected `AuthorizationProvider`.

### Contracts-shaped provenance record — copy from `github_collectors._evidence()`, never import it
**Source:** `src/hayes_verify/pilots/github_collectors.py:58-82`, `src/hayes_verify/provenance.py`
(full file, 27 lines).
**Apply to:** `aa4_fixture_evidence_provider.py` — copy the record shape and the deterministic
`sha256(json.dumps(observation, sort_keys=True).encode("utf-8"))` idiom. **Do not import
`hayes_verify.pilots.github_collectors` or `hayes_verify.provenance`** (D3-21, D-14) — both pull
`subprocess` into a closure Gate F-2 must prove clean.

### Human-checkpoint task structure (D3-29, structural template — copy Phase 2's, not Phase 1's)
**Source:** `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-PLAN.md:302-350` (the
`<task type="checkpoint:human-verify" gate="blocking">` block) and `:454-480` (its
`<acceptance_criteria>`), with `autonomous: false` in the plan frontmatter (`:8`).
**Apply to:** Phase 3's criterion-3 checkpoint task. Key excerpt — the five numbered prohibitions
(`:328-338`):
```
1. You may prepare a recommendation. You may not rule.
2. You may not write, paraphrase, summarise, or predict the developer's response. If you find
   yourself composing the reviewer's words, you have already violated this gate.
3. The only permitted contents of the SUMMARY's ruling section are (a) the developer's response,
   copied verbatim, or (b) the literal line `RULING NOT PERFORMED` followed by the reason. There is
   no third option, and "the code looks correct" is not one of them.
4. If the developer rules on some points and not others, record exactly which points were ruled on
   and mark the remainder `RULING NOT PERFORMED`. Do not infer approval of the remainder from
   approval of a part.
5. `workflow.auto_advance` does not apply here. If the orchestration would advance without a
   response, stop instead and record option (b).
```
And the machine-checkable two-state acceptance criterion (`:465-472`):
```
- If the checkpoint was not performed, the SUMMARY records the literal line
  `RULING NOT PERFORMED` in that section, followed by the reason, and the phase is not closed on
  criterion 2/3. A partial ruling records which points were ruled on and marks the remainder
  `RULING NOT PERFORMED`.
- The record is machine-checkable either way:
  `./.venv/Scripts/python.exe -c "import pathlib,sys; t=pathlib.Path('<SUMMARY path>').read_text(encoding='utf-8'); ruled='RULING NOT PERFORMED' not in t; print('ruled' if ruled else 'not performed'); sys.exit(0)"`
  runs and its output matches what actually happened. A SUMMARY that neither carries a verbatim
  response nor the `RULING NOT PERFORMED` marker is itself the defect.
```
D3-29 requires one addition beyond this Phase 2 template: a suite-level test asserting every
`checkpoint:human-verify` SUMMARY in the phase is in one of the two permissible states, so the check
runs on every test invocation rather than only when the reporting command is remembered.

A genuinely-discharged checkpoint is recorded this way (`02-06-SUMMARY.md:16-19`, key-decisions
frontmatter):
```
key-decisions:
  - "Task 1 (the automated gate sweep) executed and recorded in full. Task 2 (the blocking human
    code-inspection checkpoint) was genuinely performed interactively on 2026-08-28; the developer's
    verbatim single-word response ('approved') closes all ten inspection points under the explicit
    framing presented to them, per CLAUDE.md § Human checkpoints."
```

### Contract-freeze immutability as a named command (Gate B-2, D3-23(3), D3-28)
**Source:** RESEARCH.md §B — `scripts/validate_contract_bundle.py --root .` → `{"status": "PASS",
"contract_count": 5, "errors": []}`, exit 0 (verified live in the research pass). Extend with
`git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` (D3-28) as the second half of
the byte-unchanged proof.

## No Analog Found

None. Every file Phase 3 creates or modifies has a direct structural analog from Phase 1 or Phase
2's tooling, or an existing verified record shape (`github_collectors._evidence()`) to copy from
without importing.

## Metadata

**Analog search scope:** `src/hayes_verify/*.py` (top-level modules), `src/hayes_verify/pilots/`,
`tests/test_aa4_*.py`, `schemas/aa4_governed_result.schema.json`, `contracts/schemas/*.json`,
`.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-PLAN.md` and
`02-06-SUMMARY.md` (checkpoint template).
**Files read in full or by targeted range:** `aa4_live_runtime.py` (imports, reason vocabulary,
Protocols, provider-call wrappers, predicate idiom, merge_detail, envelope assembly — ~370 of 794
lines), `aa4_git_object_provider.py` (full, 273 lines), `contracts.py` (full, 31 lines),
`tests/test_aa4_launcher_purity.py` (analyser + non-vacuity fixtures, ~185 of 668 lines),
`tests/test_aa4_live_runtime_purity.py` (analyser-identity, import-closure gates, derivation
pattern — ~370 of 405 lines), `tests/test_aa4_governed_result_schema.py` (full, 168 lines),
`pilots/github_collectors.py` (`_evidence()` and helpers, 85 of 279 lines), `provenance.py` (full,
27 lines), `schemas/aa4_governed_result.schema.json` (full, 111 lines),
`contracts/schemas/wave2d_evidence_record.schema.json` (full, 70 lines),
`contracts/schemas/wave2d_provenance_envelope.schema.json` (full, 48 lines),
`02-06-PLAN.md` (checkpoint task block, ~130 lines), `02-06-SUMMARY.md` (checkpoint discharge
record, ~80 lines).
**Pattern extraction date:** 2026-08-28
