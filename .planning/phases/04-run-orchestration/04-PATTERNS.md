# Phase 4: Run Orchestration - Pattern Map

**Mapped:** 2026-08-29
**Files analyzed:** 15 (2-3 new `src/`, 1 new schema, 1 widened schema, 5 new tests, 1 modified test,
2 new fixture directories, 1 new fixture file in an existing directory)
**Analogs found:** 15 / 15

Per D4-01…D4-16, Phase 4's `src/` surface is **additive-only** — no existing `src/` file is modified.
The only shared-schema edit is `schemas/aa4_governed_result.schema.json`'s `checks[].check` enum
widening (13 → N), which must land in the phase's first plan (D3-17 precedent), in the same commit
as the edit to `tests/test_aa4_governed_result_schema.py:201-218`'s equality test (§E of
04-RESEARCH.md). This phase mirrors Phase 3's pattern map exactly in structure, per its own
instructions.

## Two anti-analogs — do not extend these

| File | Why it looks tempting | Why it is forbidden |
|---|---|---|
| `src/hayes_verify/orchestration.py` | 16 lines, name contains "orchestration" — an agent skimming for a file to extend could mistake this for the seed of `aa4_run_orchestration.py` | Pre-existing **Wave 2D** code, not AA4. Calls `bundle.validate_result` and `collect_repository_evidence`, both on Gate B-1's forbidden-call list. **Do not import, extend, or modify.** Confirmed 16 lines, unrelated `run_evaluation` entry point. |
| `contracts/schemas/wave2d_evaluation_result.schema.json` | Already separates `evaluation_state`/`evidence_state` from `result_state` — structurally the closest existing model of ORCH-02's disjointness idea | D3-16: Phase 4 must **never enter** this schema. Its `result_state` is required and enumerated `[PASS, WARNING, FAIL]`, structurally forcing the inferred verdict this project exists to prevent, and `contracts/contract_freeze.json` sha256-pins it. **Read it as a model of the idiom (§A of 04-RESEARCH.md cites it for exactly this), never as code to call into.** |

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/aa4_run_orchestration.py` | service (pure governance/decision module) | request-response (never raises, returns two artifacts: envelope + sealed record) | `src/hayes_verify/aa4_real_evidence.py` | exact |
| `src/hayes_verify/aa4_run_record_sink.py` | service (impure write-capability provider) | file-I/O (writes bytes to `evidence/aa4_runs/`, path-containment guarded) | `src/hayes_verify/aa4_fixture_evidence_provider.py` | exact |
| `RecordValidator` implementation (D4-12; module or function-set, Claude's discretion) | utility/adapter (schema validation wrapper, never raises) | transform (record → `Draft202012Validator.iter_errors` → `{valid, errors}` dict) | `src/hayes_verify/aa4_evidence_contract.py` (pattern only — hard-bound to two other schema names, cannot be imported as-is) | role-match (pattern reuse, new directory constant) |
| `schemas/aa4_sealed_run_record.schema.json` | config / schema (new, standalone artifact schema) | structural constraint | `schemas/aa4_one_run_authorization.schema.json` (flat-object sibling, closer fit than the envelope schema) | role-match |
| `schemas/aa4_governed_result.schema.json` (MODIFY: widen `check` enum 13→N) | config / schema | structural constraint | itself, at its own two prior widenings (`d81c3ea51e` 4-value creation, `85c5796f8d` 4→8, Phase 3's 8→13) | exact (same file, third widening) |
| `tests/test_aa4_run_orchestration.py` | test (behaviour + governed-stop paths, all six ORCH requirements) | request-response | `tests/test_aa4_real_evidence.py` | exact |
| `tests/test_aa4_run_orchestration_purity.py` | test (Gates B-1, F-1, F-2, F-3, plus a new sole-writer sweep) | batch / static-analysis | `tests/test_aa4_real_evidence_purity.py` (itself modeled on `tests/test_aa4_live_runtime_purity.py`) | exact |
| `tests/test_aa4_sealed_run_record_schema.py` | test (schema self-validity, disjointness, const-pin negative controls) | transform | `tests/test_aa4_governed_result_schema.py` | exact |
| `tests/test_aa4_run_record_sink.py` | test (impure sink's own behaviour, `tmp_path`-injected, D4-16's real-root-untouched assertion) | file-I/O | `tests/test_aa4_fixture_evidence_provider.py` | exact |
| `tests/test_aa4_run_orchestration_checkpoint_record.py` | test (D4-15's suite-level checkpoint-state gate) | structural / static-analysis over `.planning/` text | `tests/test_aa4_real_evidence_checkpoint_record.py` | exact (copy, rename two identifiers — see dedicated section below) |
| `tests/test_aa4_governed_result_schema.py` (MODIFY: append Phase 4 check-name test, rewrite the exactly-13 equality test) | test (schema self-validity + fixtures) | transform | itself, `test_phase_three_check_names_validate` (`:171-182`) and `test_phase_three_check_enum_is_exactly_thirteen_values` (`:201-218`, the test that must change) | exact |
| `tests/fixtures/aa4_run_orchestration/*.json` (3 upstream envelope fixtures, clean + blocked variants) | fixture data | file-I/O (static, committed) | the three real modules' own `return {...}` blocks (§C of 04-RESEARCH.md) — **transcribe, do not invent** | exact (source is the real code, not another fixture) |
| `tests/fixtures/aa4_runs/<golden-record>.json` | fixture data (the one committed, byte-compared golden record) | file-I/O (static, committed) | `schemas/aa4_ctrl039_target_binding.json` (committed-artifact-of-record convention) + `tests/fixtures/aa4_evidence/*.json` (fixture-marking convention) | role-match |
| `tests/fixtures/aa4_evidence/authorization_synthetic_consumed_NOT_A_REAL_GRANT.json` | fixture data | file-I/O (static, committed) | the six existing sibling fixtures in the same directory, e.g. `authorization_synthetic_unattributable_NOT_A_REAL_GRANT.json` | exact |

## Pattern Assignments

### `src/hayes_verify/aa4_run_orchestration.py` (pure decision module, request-response)

**Analog:** `src/hayes_verify/aa4_real_evidence.py` (877 lines) — the closer sibling for this phase
specifically, because it (a) already assembles the exact `detail.authorization` sub-object ORCH-03
needs to echo, (b) already owns and evaluates an authorization under its own reason codes (the D4-08
shape), and (c) already demonstrates the "envelope carries structured detail from an injected seam"
pattern D4-06's three-upstream-envelope mapping extends. `aa4_live_runtime.py` remains the secondary
analog for the field-disjoint-types construct (D4-10) — see its own subsection below.

**Module docstring framing — name every non-import explicitly** (`aa4_real_evidence.py:1-36`):
```python
"""AA4 real-evidence acquisition: a pure, capability-free governance decision.
...
Deliberate departures a reviewer must not read as oversights:
    - This module reaches fixtures, the clock, contracts validation, and provenance only through
      the four injected zero-argument `Protocol` seams it defines below. It never imports
      `hayes_verify.aa4_fixture_evidence_provider` or `hayes_verify.aa4_evidence_contract` --
      `test_real_evidence_import_closure_is_allowlisted` (Gate F-1) and
      `test_real_evidence_does_not_import_its_providers` ... are the enforcing checks for that
      non-import.
    - No governance condition raises. Every outcome -- including every provider exception -- is a
      returned dict a downstream sealing step can capture (D-05).
    - The purity claim rests on the zero-argument seam contract *together with* the import
      closure, never on the import closure alone ...
"""
```
Phase 4's docstring must name all seven seams it never imports directly
(`aa4_run_record_sink`, whatever module houses `RecordValidator`, and the three upstream modules
`aa4_github_app_launcher`/`aa4_live_runtime`/`aa4_real_evidence` themselves — D4-06 is explicit that
orchestration never calls these three directly) and cite
`test_orchestration_import_closure_is_allowlisted` as the enforcing check.

**Imports pattern — the exact closure `assert_pure` checks against** (`aa4_real_evidence.py:38-40`):
```python
from __future__ import annotations

from typing import Final, NamedTuple, Protocol
```
`aa4_run_orchestration.py` must match this import block exactly (`ALLOWED_IMPORTS =
frozenset({"__future__", "typing"})`, `tests/test_aa4_launcher_purity.py:50`).

**Reason-code vocabulary and two-tier precedence — copy the shape verbatim with `ORCH_` prefix**
(`aa4_real_evidence.py:56-116`):
```python
# Reason vocabulary (D-16): module-owned, EVIDENCE_-prefixed, frozen. Each value equals its own
# name. Three declared precedence groups (D3-10, D3-04):
#
# Group 1 -- could not verify (tier 1). Every code here outranks every "verified and failed" code
# below it, and every code below the derived-consequence marker further down.
EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE: Final[str] = (...)
EVIDENCE_AUTHORIZATION_ABSENT: Final[str] = "EVIDENCE_AUTHORIZATION_ABSENT"
...
# --- verified-and-failed group (tier 2) begins here; every code below outranked by every code
# above ---
EVIDENCE_AUTHORIZATION_EXPIRED: Final[str] = "EVIDENCE_AUTHORIZATION_EXPIRED"
EVIDENCE_AUTHORIZATION_NOT_ACTIVE: Final[str] = "EVIDENCE_AUTHORIZATION_NOT_ACTIVE"
EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE: Final[str] = "EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE"
...
PRIMARY_REASON_PRECEDENCE: Final[tuple[str, ...]] = (
    EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE,
    EVIDENCE_AUTHORIZATION_ABSENT,
    ...,   # tier 1 in full
    EVIDENCE_AUTHORIZATION_EXPIRED,
    EVIDENCE_AUTHORIZATION_NOT_ACTIVE,
    EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE,
    ...,   # tier 2 in full
)
```
D4-08 requires Phase 4 mint its **own** `ORCH_AUTHORIZATION_EXPIRED` and a **distinct**
`ORCH_AUTHORIZATION_ALREADY_CONSUMED` — never inherit Phase 3's evidence envelope's verdict for the
authorization gate. D4-06's mapping (tier-1 code present → `UNRESOLVED`; tier-2-only → `FAIL`) reuses
this exact tier boundary, applied across the three upstream envelopes' own reason codes rather than
codes minted fresh here — 04-CONTEXT.md's D4-06 rationale is explicit that this is D-11's existing
distinction, not a new one.

**Zero-argument Protocol seam shape, with the contract documented as a `.get()`-only key list**
(`aa4_real_evidence.py:361-417`):
```python
class AuthorizationProvider(Protocol):
    """Zero-argument callable returning the one-run authorization record as a dict.

    Contract (the four keys `hayes_verify.aa4_fixture_evidence_provider`'s
    `CommittedAuthorizationSource`/`FixtureAuthorizationSource` return; read exactly these keys
    with `.get()` and copy nothing else):
        artifact_path: str
        authorization_present: bool
        authorization: dict | None
        parse_error: str | None
    """

    def __call__(self) -> dict:
        ...
```
Phase 4 needs at minimum: `AuthorizationProvider`, `ClockProvider`, three upstream-envelope
providers (launcher/runtime/evidence — D4-06's "arrives as already-read data" contract, **never**
`(path: Path)`), `RecordValidator`, and `RunRecordSink`. Every one of these is zero-argument,
returning already-read data — copy this exact docstring convention ("Contract: the N keys ... read
exactly these keys with `.get()` and copy nothing else") for each.

**Provider-call exception-containment wrapper** (`aa4_real_evidence.py:419-436`):
```python
def _call_authorization_provider(provider: AuthorizationProvider) -> tuple[dict, str | None]:
    """Exception-containing call wrapper (D-05) ... The returned detail dict is this module's own
    synthetic dict -- `provider_exception_type` or `provider_result_type` -- never raw provider
    output (Phase 1 CR-02(a) precedent)."""
    try:
        result = provider()
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return (
            {"provider_exception_type": type(exc).__name__},
            EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE,
        )
    if not isinstance(result, dict):
        return (
            {"provider_result_type": type(result).__name__},
            EVIDENCE_AUTHORIZATION_MALFORMED,
        )
    return result, None
```
Copy verbatim per seam. The three upstream-envelope seams need this wrapper too — a malformed or
missing upstream envelope is itself a tier-1 stop (D4-06's "consequence" clause; exact code is
Claude's discretion).

**Additive per-code detail, never last-write-wins** (`aa4_real_evidence.py:811-822`):
```python
detail_by_code: dict[str, dict] = {}
for code in authorization_outcome.codes:
    _merge_detail(detail_by_code, code, "authorization", authorization_outcome.detail)
for code in provenance_outcome.codes:
    _merge_detail(detail_by_code, code, "provenance_stamp", provenance_outcome.detail)
...
```
Directly reusable for orchestration's own checks (whatever names Phase 4 mints for the widened enum
— avoid the collision-risk `"authorization"` name per 04-RESEARCH.md §E; use e.g.
`run_authorization`).

**Final state derivation and the authorization sub-object ORCH-03 needs** — the single most important
excerpt in this file for Phase 4 (`aa4_real_evidence.py:832-877`):
```python
    # Iterating the frozen precedence tuple is what makes ordering structural rather than
    # incidental (D-11), exactly as aa4_live_runtime.py:735-741 does.
    reasons = [
        {"code": code, "message": _message(code), "detail": detail_by_code[code]}
        for code in PRIMARY_REASON_PRECEDENCE
        if code in present_codes
    ]
    primary_reason = reasons[0]["code"] if reasons else None
    governed_state = "READY_STATIC" if not reasons else "BLOCKED"

    # Authorization metadata lives in the envelope's own detail, never on an evidence record --
    # an evidence record structurally cannot carry it under `additionalProperties: false` (G-9).
    # Phase 4's ORCH-03 reads it from the sealed record.
    authorization_metadata = {
        "authorization_id": authorization_outcome.detail.get("authorization_id"),
        "window_start_utc": authorization_outcome.detail.get("window_start_utc"),
        "window_end_utc": authorization_outcome.detail.get("window_end_utc"),
        "status": authorization_outcome.detail.get("status"),
        "consumed": authorization_outcome.detail.get("consumed"),
        "record_kind": authorization_outcome.detail.get("record_kind"),
    }

    return {
        "schema_version": SCHEMA_VERSION, "module": MODULE_NAME, "mode": MODE,
        "state": governed_state, "reasons": reasons, "primary_reason": primary_reason,
        "checks": checks, "provenance": provenance_detail, "detail": envelope_detail,
    }
```
The comment at `:844-845` is the codebase's own hand-off note to Phase 4: **"Phase 4's ORCH-03 reads
it from the sealed record."** ORCH-03's `authorization_id`/`window_start_utc`/`window_end_utc`/
`consumed` field names are already established here — reuse them on the sealed record's own
`authorization` sub-object rather than inventing parallel names, per D4-08's framing ("reproducing a
shape that already exists one module upstream"). But per D4-08, orchestration must **evaluate the
authorization itself** under `ORCH_` codes, never copy this sub-object verbatim from an injected
evidence envelope — call `normalize_utc_instant` (`aa4_real_evidence.py:337`, **import, never
reimplement**) against Phase 4's own injected `AuthorizationProvider` result.

**`normalize_utc_instant` — the exact function to import** (`aa4_real_evidence.py:337-348`):
```python
def normalize_utc_instant(value: object) -> str | None:
    """Return the canonical 25-character form for either accepted shape, or `None` for anything
    else -- never a plausible-looking fallback (D-11). No bare truthiness anywhere in this
    function: a whitespace-only value fails the length check below and is never treated as
    present."""
    if not isinstance(value, str):
        return None
    if _is_canonical_utc_instant(value):
        return value
    if _is_zulu_utc_instant(value):
        return value[: -len(_ZULU_UTC_SUFFIX)] + _CANONICAL_UTC_SUFFIX
    return None
```
`from hayes_verify.aa4_real_evidence import normalize_utc_instant` is a deliberate, sanctioned
exception to the "no first-party imports in the pure module" habit — D4-08 requires it explicitly,
and it is public/non-underscored for exactly this reuse. Confirm the purity gate's import-closure
allowlist for `aa4_run_orchestration.py` accounts for this one first-party import (it is still
`hayes_verify.*`, so the sole-importer / forbidden-import sweeps must be written to permit this one
named exception rather than treating any `hayes_verify` import as an automatic offender).

### `aa4_run_orchestration.py`'s field-disjoint types (ORCH-02 / D4-10's second enforcement layer)

**Analog:** `src/hayes_verify/aa4_live_runtime.py:256-337` — the `FrozenTargetBinding` /
`LiveEnvironmentSource` / `EvidenceRequest` construct, read in full:
```python
class FrozenTargetBinding(NamedTuple):
    """The committed, immutable CTRL-039 target binding, reconstructed from Git objects.

    Field-disjoint (D2-11) from `LiveEnvironmentSource` and `EvidenceRequest`: no field name here
    appears in either other type, so the three cannot be structurally confused for one another.
    """
    repository_registry_identity: str
    repository_identity: str
    ...

def describe_frozen_target_binding(value: object) -> dict:
    """Never raises. Accepts only exact `FrozenTargetBinding` type identity -- a subclass or a
    same-shaped anonymous tuple is refused."""
    accepted = type(value) is FrozenTargetBinding
    return {
        "accepted": accepted,
        "refusal_code": None if accepted else RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED,
        "received_type": type(value).__name__,
        "fields": FrozenTargetBinding._fields if accepted else (),
    }
```
D4-10 requires ORCH-02 be enforced **twice**: disjoint schema enums (§A below) **and** this
field-disjoint frozen-type construct in the pure module, "so no code path can read one for the other
or silently substitute." 04-RESEARCH.md §I notes the scale mismatch — `execution_state`/
`result_state` are flat string fields, not composite objects like `FrozenTargetBinding` — so either
(a) two `NamedTuple`s each wrapping a single field plus an exact-identity guard (the direct copy of
this pattern), or (b) two distinct frozen `frozenset[str]` vocabularies with a membership-checking
helper (the lighter-weight alternative RESEARCH recommends for this shape) satisfies D4-10. Either
choice must have the same property this analog has: "a shared `str` type alone does not enforce
this" is the explicitly-rejected option in D4-10's own "Considered and rejected: schema-only" note —
whatever is built must be **structurally incapable** of one being assigned into the other's slot, not
merely a naming convention.

**The final-state derivation this generalizes** (`aa4_live_runtime.py:747`, cited by 04-CONTEXT.md's
canonical refs):
```python
state = "READY_STATIC" if not reasons else "BLOCKED"
```
Contrast this single-condition form with `aa4_real_evidence.py`'s `governed_state = "READY_STATIC"
if not reasons else "BLOCKED"` above — both are the same "derived, never a special case" idiom
(D-11's discipline: no `if module == "X": state = ...` branch anywhere).

---

### `src/hayes_verify/aa4_run_record_sink.py` (impure sink, file-I/O — the write capability, D4-01)

**Analog:** `src/hayes_verify/aa4_fixture_evidence_provider.py` (362 lines) — "the single
deliberately-impure Phase 3 module" shape. This is the module 04-CONTEXT.md names explicitly as
D4-02's source for the containment guard.

**Module docstring framing — name the capability being confined, and the measured purity-gate blind
spot** (`aa4_fixture_evidence_provider.py:1-34`):
```python
"""The single deliberately-impure Phase 3 module: fixture reading, the clock, and the two
provenance shapes -- the filesystem-and-clock capability holder for this phase's evidence
acquisition surface.

`src/hayes_verify/aa4_real_evidence.py` (plan 03-05) must never import this module. ...

**The import allowlist bounds the import, not the capability** -- the same defect class
`aa4_git_object_provider.py:16-21` names for Phase 2's verb allowlist, restated here for imports.
`assert_pure`'s import-closure check does not detect an injected `Path` read: a module that
accepts a `Path` argument and calls `.read_text()` on it imports nothing in `FORBIDDEN_CALLS` and
passes `assert_pure` today while holding full filesystem capability (measured, probe R1). ...

This phase's impure modules need no network-capable import at all -- strictly stronger than
Phase 2's sweep could claim. ... this file earns it by containing none of `subprocess`, `socket`,
`http`, `urllib`, `requests`, `httpx`, `ftplib`, `telnetlib`, `smtplib`, or `asyncio`.
"""
```
Phase 4's sink docstring should make the parallel claim explicit: "the write-capability control
D4-01 needs already exists" (`tests/fixtures/aa4_purity/violator_file_write.py`, discriminates on
`open` in `FORBIDDEN_CALLS`), and this sink is the one file in the phase surface permitted to call
it.

**Imports** (`aa4_fixture_evidence_provider.py:36-50`):
```python
from __future__ import annotations

import hashlib
import json
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path
from typing import Final

from hayes_verify.aa4_evidence_contract import (
    CONTRACT_VERSION,
    CONTROL_ID_EMS_FORM,
    WAVE,
    evidence_record_errors,
)
```
Phase 4's sink needs `json`, `hashlib` (for the digest-reference in the envelope, D4-09), `pathlib`,
`typing` — **no `subprocess`, no first-party import of `aa4_evidence_contract`** (D4-12's `Record
Validator` points its own directory constant at `schemas/`, not `contracts/schemas/`, so it does not
reuse this import even by pattern).

**The containment-guard function to copy directly, adapted for a write root instead of a read
root** (`aa4_fixture_evidence_provider.py:52-90`):
```python
REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
EVIDENCE_FIXTURE_DIR: Final[Path] = REPOSITORY_ROOT / "tests" / "fixtures" / "aa4_evidence"
...

class FixturePathOutsideEvidenceDirectoryError(RuntimeError):
    """Raised -- never swallowed -- when a fixture or authorization path resolves outside
    `EVIDENCE_FIXTURE_DIR`.

    Raising here is deliberate, mirroring `UnsupportedGitVerbError`
    (`src/hayes_verify/aa4_git_object_provider.py:118-126`): a path escaping this module's own
    fixture-directory boundary is a programming error at the capability boundary, not a governance
    condition, so D-05's never-raise rule does not apply to it. The consuming seam in the pure
    module converts any provider exception into a governed tier-1 stop, so a refusal here still
    surfaces as a governed stop rather than an ungoverned crash.
    """


def _require_in_fixture_dir(path: Path) -> Path:
    """Resolve `path` and assert it lies inside `EVIDENCE_FIXTURE_DIR`, raising
    `FixturePathOutsideEvidenceDirectoryError` otherwise. Applied at construction time for every
    seam that binds a fixture path, and before every fixture read in `build_fixture_evidence_record`
    (T-3-25)."""
    resolved_dir = EVIDENCE_FIXTURE_DIR.resolve()
    candidate = Path(path).resolve()
    if candidate != resolved_dir and resolved_dir not in candidate.parents:
        raise FixturePathOutsideEvidenceDirectoryError(
            f"fixture path resolved outside the evidence fixture directory: "
            f"{path!r} -> {candidate}"
        )
    return candidate
```
D4-02's sink guard is this pattern with the roles reversed: `EVIDENCE_RUNS_DIR: Final[Path] =
REPOSITORY_ROOT / "evidence" / "aa4_runs"` (not `generated/aa4/` — D4-02's measurement: `generated/`
carries 18 tracked files, 3 modified Wave 2D; `evidence/` is gitignored and holds zero), a
`RunPathOutsideEvidenceRootError`, and a `_require_in_evidence_root(path)` guard called before every
write.

**The exact negative-control shape to copy for the guard's own test** —
`tests/test_aa4_fixture_evidence_provider.py:188-200`:
```python
def test_fixture_path_outside_the_evidence_directory_is_refused():
    outside_path = REPO_ROOT / "schemas" / "aa4_one_run_authorization.json"
    with pytest.raises(aa4_fixture_evidence_provider.FixturePathOutsideEvidenceDirectoryError):
        aa4_fixture_evidence_provider.FixtureAuthorizationSource(outside_path)

    # Reach control: a path inside the fixture directory is accepted, proving the refusal above
    # is not merely "the constructor always raises."
    inside_path = (
        aa4_fixture_evidence_provider.EVIDENCE_FIXTURE_DIR
        / "authorization_synthetic_active_NOT_A_REAL_GRANT.json"
    )
    source = aa4_fixture_evidence_provider.FixtureAuthorizationSource(inside_path)
    assert source()["authorization_present"] is True
```
And the **parametrized traversal-payload form** 04-CONTEXT.md names explicitly as the shape D4-02
must mirror (`tests/test_aa4_evidence_contract.py:251-274`):
```python
@pytest.mark.parametrize(
    "traversal_payload",
    [
        "../pyproject.toml",
        "../../src/hayes_verify/contracts.py",
        str(Path(__file__).resolve()),
    ],
)
def test_schema_path_outside_the_frozen_bundle_is_refused(traversal_payload):
    with pytest.raises(aa4_evidence_contract.SchemaPathOutsideContractsBundleError):
        aa4_evidence_contract._read_schema_bytes(traversal_payload)

    # Positive-reach control: the two legitimate names still return non-empty bytes, so the
    # refusal is proved against a case that reaches rather than against a function that refuses
    # everything.
    assert aa4_evidence_contract._read_schema_bytes(...)
    assert aa4_evidence_contract._read_schema_bytes(...)
```
`aa4_run_record_sink.py`'s own guard test needs **both** shapes: a parametrized set of literal
traversal payloads (`"../evidence/aa4_runs/../../pyproject.toml"`-style strings) asserting refusal,
**and** the reach control proving a legitimate write-target path is still accepted — never a guard
proven only by refusing everything.

**Never-raises write result — the pattern to build (no direct analog writes today; compose from
the two idioms above plus D-05's never-raise rule):** the sink's public `__call__`/`write` function
must **not** propagate `_require_in_evidence_root`'s raise past its own boundary the way
`_call_authorization_provider` contains a provider's exception — catch the containment error
(and any OS-level write failure, e.g. `OSError`) inside the sink's outward-facing entry point and
return a classified dict, since D4-04 requires "a sink failure is a named tier-1 governed stop,"
never a raised exception the pure module has to catch.

---

### The `RecordValidator` implementation (D4-12 — new module or function set inside the sink)

**Analog (pattern only, not importable):** `src/hayes_verify/aa4_evidence_contract.py` (179-180
lines, read in full per 04-RESEARCH.md §B). It is **hard-bound** to `contracts/schemas/` and two
evidence schema names — Phase 4 must copy its *shape*, never import it.

**The exact function to model `RecordValidator.__call__` on** (`aa4_evidence_contract.py:149-159`,
cited directly in 04-RESEARCH.md's Code Examples section):
```python
def evidence_record_errors(record: dict) -> list[str]:
    """... Returns `[]` for a valid record -- never raises."""
    registry = build_registry()
    validator = Draft202012Validator(schema, registry=registry)
    return sorted(error.message for error in validator.iter_errors(record))
```
04-RESEARCH.md's adapted worked form (its Code Examples section, reproduced here as the pattern to
implement — a **simpler** case than the one this loader solves, because the sealed-record schema in
§A's worked shape has no cross-file `$ref`, so **no `referencing.Registry` is required**):
```python
import json
from pathlib import Path
from jsonschema import Draft202012Validator

SCHEMA_DIR = Path(__file__).resolve().parents[2] / "schemas"   # NOT contracts/schemas
SEALED_RECORD_SCHEMA_NAME = "aa4_sealed_run_record.schema.json"


def _load_schema() -> dict:
    raw = (SCHEMA_DIR / SEALED_RECORD_SCHEMA_NAME).read_bytes()
    return json.loads(raw.decode("utf-8-sig"))


def sealed_record_errors(record: dict) -> list[str]:
    """[] for a valid record -- the positive-path assertion this validator's own test requires."""
    schema = _load_schema()
    validator = Draft202012Validator(schema)
    return sorted(error.message for error in validator.iter_errors(record))
```
D4-12 wraps this one layer further: `RecordValidator.__call__(record) -> dict` returning
`{"valid": not errors, "errors": errors}`, matching every other seam's dict-returning contract
(D-04). **`.iter_errors`, never `.validate()`** — `.validate()` raises on the first violation and
stops, which is the exception form this repo reserves for opt-in callers (`aa4_evidence_contract.py`'s
own `validate_evidence_record`, `:162-169`), never for a seam the pure module calls (D-05).

**Freeze-pin analog, adapted:** D3-27's `frozen_schema_sha256`/`pinned_schema_sha256` pair
(`aa4_evidence_contract.py:114-127`) is not directly reusable — freeze-pinning against
`contracts/contract_freeze.json` is only meaningful for the frozen Wave 2D bundle, and
`aa4_sealed_run_record.schema.json` is new and self-owned. The simpler equivalent 04-RESEARCH.md §B
recommends: assert the loader reads from the one committed `schemas/aa4_sealed_run_record.schema.json`
path and no parallel copy exists anywhere else in the tree (a generalization of
`test_no_duplicate_contracts_schema_exists_outside_the_frozen_bundle`).

---

### `schemas/aa4_sealed_run_record.schema.json` (NEW schema)

**Analog:** `schemas/aa4_one_run_authorization.schema.json` (37 lines) — the closer sibling per
04-RESEARCH.md §A, because the sealed record is a **standalone artifact**, not an envelope wrapping
independently-lifecycled sub-objects the way `aa4_governed_result.schema.json` is.

**House-style idioms to copy exactly, drawn from both existing schemas (04-RESEARCH.md §A, verified
by reading both files in full):**
```
$schema: "https://json-schema.org/draft/2020-12/schema"
$id: "https://hayes-verify.local/schemas/{filename}"          -- mirrors filename exactly
Root: "type": "object", "additionalProperties": false immediately after
required: every top-level field, in properties-block order
const for a fixed field: {"const": "1.0.0"} -- no `type` alongside a const
enum field: {"enum": [...]}, values in milestone-introduction order
Nullable-but-required-present: {"type": ["string", "null"]} -- absent key = tier-1 malformed;
    explicit null = tier-2 verified-unattributable (aa4_one_run_authorization.schema.json:28-29)
$defs for repeated shapes, each independently additionalProperties: false
No `format: "date-time"` anywhere -- measured inert in this repository (G-5); use minLength: 20
    instead for informal well-formedness (aa4_one_run_authorization.schema.json:26-27)
```

**A worked illustrative shape** (04-RESEARCH.md §A's full worked example, illustrative only — field
names and enum values beyond ORCH-02/ORCH-03/ORCH-06's locked structure are Claude's discretion):
the schema needs `execution_state`/`result_state` as two **disjoint-enum** required fields (D4-10),
an `authorization` sub-object requiring exactly `authorization_id`/`window_start_utc`/
`window_end_utc`/`consumed` (ORCH-03, D4-09), an `underlying_results` array pinned `minItems: 3,
maxItems: 3` (D4-07's frozen required-set), and a `gate_trail` array (D4-11, ORCH-06) whose entries
carry `gate`, `outcome` (`ENTERED`/`PASSED`/`STOPPED`/`NOT_REACHED`), and `unmet_prerequisite`. See
04-RESEARCH.md §A lines 262-333 for the full worked JSON — reproduced there in detail, not repeated
here for length.

**Cross-field disjointness / const-pinning precedent** (D4-13(2)'s named source, cited but **never
entered**): `contracts/schemas/wave2d_evaluation_result.schema.json`'s `"promotion_state": {"const":
"NOT_PROMOTED"}` against a three-value vocabulary is the pattern `result_state`'s const-pin (or
single-value enum — functionally identical) reuses. Read that schema as a model of the idiom only;
do not `$ref` it, import it, or validate against it (D3-16, the anti-analog above).

**The disjointness test, adapted from the existing rejection-message idiom**
(`tests/test_aa4_governed_result_schema.py:131-135`, `test_schema_rejects_unlisted_provenance_key`):
```python
def test_schema_rejects_unlisted_provenance_key():
    record = copy.deepcopy(_ready_static_record())
    record["provenance"]["repository_path_or_url"] = "C:/repo"
    with pytest.raises(ValidationError, match="Additional properties are not allowed"):
        Draft202012Validator(_schema()).validate(record)
```
Copy this "attempt the forbidden thing, assert the specific rejection message" idiom for
`test_execution_state_and_result_state_enums_are_disjoint` (04-RESEARCH.md gives the full adapted
form) and `test_result_state_rejects_pass` (D4-13(2)'s structural backstop).

---

### `schemas/aa4_governed_result.schema.json` (MODIFY — widen `check` enum, 13 → N)

**Analog:** itself, at its own prior widenings. **Read the current 13-value enum verbatim**
(`schemas/aa4_governed_result.schema.json:84`, measured today):
```
identity, scope, permissions, credential,
tuple_reconstruction, revision_match, request_method, identity_collision,
authorization, provenance_stamp, contract_conformance, evidence_source, promotion_boundary
```
**Naming convention across the three prior widenings** (04-RESEARCH.md §E): noun or noun_noun,
lower_snake, one per verification concern the phase's `checks[]` reports. **Collision hazard,
measured and explicit:** a bare `"authorization"` check name would be schema-legal but collides
semantically with Phase 3's existing check of the same name — name Phase 4's distinctly (e.g.
`run_authorization`), matching the `ORCH_`-vs-`EVIDENCE_`-prefix discipline already used for reason
codes.

**Only the `check.enum` array widens. Nothing else in this file changes** — `state` enum, `module`
pattern, `$defs/provenance` (the 5-key, `repository_path_or_url`-absent shape) are untouched, exactly
as Phase 3's PATTERNS.md recorded for its own widening.

---

### `tests/test_aa4_governed_result_schema.py` (MODIFY — critical two-part edit)

**Part 1 — add, mirroring the existing subset-assertion idiom exactly**
(`tests/test_aa4_governed_result_schema.py:171-198`, `test_phase_three_check_names_validate`, full
function read):
```python
def test_phase_three_check_names_validate():
    phase_three_check_names = [
        "authorization", "provenance_stamp", "contract_conformance",
        "evidence_source", "promotion_boundary",
    ]
    schema = _schema()
    assert set(phase_three_check_names) <= set(
        schema["$defs"]["check"]["properties"]["check"]["enum"]
    )
    record = {
        "schema_version": "1.0.0", "module": "aa4_real_evidence", "mode": "STATIC",
        "state": "READY_STATIC", "reasons": [], "primary_reason": None,
        "checks": [
            {"check": name, "verdict": "PASS", "reason_codes": []}
            for name in phase_three_check_names
        ],
        "provenance": _provenance(), "detail": {},
    }
    Draft202012Validator(schema).validate(record)
```
Copy exactly as `test_phase_four_check_names_validate`, `module: "aa4_run_orchestration"`. The `<=`
(subset, not `==`) assertion is what makes the widening provably non-regressing — **do not tighten
to equality.**

**Part 2 — edit, not merely supplement, in the same commit as the enum widening** (this is the one
pre-existing green test Phase 4's first plan must not leave broken —
`tests/test_aa4_governed_result_schema.py:201-228`, full function read):
```python
def test_phase_three_check_enum_is_exactly_thirteen_values():
    schema = _schema()
    enum = schema["$defs"]["check"]["properties"]["check"]["enum"]
    assert enum == [
        "identity", "scope", "permissions", "credential",
        "tuple_reconstruction", "revision_match", "request_method", "identity_collision",
        "authorization", "provenance_stamp", "contract_conformance",
        "evidence_source", "promotion_boundary",
    ]
    phase_one_check_names = ["identity", "scope", "permissions", "credential"]
    phase_two_check_names = [
        "tuple_reconstruction", "revision_match", "request_method", "identity_collision",
    ]
    assert set(phase_one_check_names) <= set(enum)
    assert set(phase_two_check_names) <= set(enum)
```
This equality assertion (`enum == [...exactly 13...]`) **will fail the instant the enum widens.**
04-RESEARCH.md §E's required edit: rename to something like
`test_phase_three_check_enum_was_exactly_thirteen_values_before_phase_four`, change its assertion
from `==` to the same `<=` subset form the phase-scoped tests already use for phases 1 and 2 (lines
227-228 above are already subset assertions and **survive unchanged**), and add a new
`test_phase_four_check_enum_is_exactly_n_values` carrying the new full equality. **This edit and the
enum widening must land in the same commit** — the phase's literal first task.

---

### `tests/test_aa4_run_orchestration_purity.py` (Gates B-1, F-1, F-2, F-3, plus a new sole-writer sweep)

**Analog:** `tests/test_aa4_real_evidence_purity.py`, itself modeled on
`tests/test_aa4_live_runtime_purity.py` (405 lines) — Phase 3's PATTERNS.md already extracted this
file's structure in detail; the excerpts below are the ones specific to Phase 4's new write-capability
class.

**`ALLOWED_IMPORTS` / `FORBIDDEN_CALLS` — the exact frozensets every purity gate in this repository
checks against** (`tests/test_aa4_launcher_purity.py:50-64`):
```python
ALLOWED_IMPORTS = frozenset({"__future__", "typing"})
FORBIDDEN_CALLS = frozenset(
    {
        "__import__", "import_module", "eval", "exec", "compile",
        "open", "print", "input", "breakpoint",
    }
)
FIRST_PARTY = "hayes_verify"
```
**Import these from `test_aa4_launcher_purity`, never reimplement** — the analyser-identity pin
below is what enforces this.

**The write-capability violator, confirmed to exist and discriminate already**
(`tests/fixtures/aa4_purity/violator_file_write.py`, full file):
```python
from __future__ import annotations
# Forbidden-call violation with no forbidden import: isolates the FORBIDDEN_CALLS branch.

def write_marker_file(path):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("marker")
```
D4-01's claim is confirmed exactly: no new violator fixture needs authoring for the write-capability
class — `open` is already in `FORBIDDEN_CALLS`. **Scope note that matters for Phase 4 specifically**
(04-RESEARCH.md §G): this fixture alone does not prove `aa4_run_orchestration.py` never writes — the
proof is this violator control demonstrating the gate detects `open`, **combined with** the same
import-closure assertion (`ALLOWED_IMPORTS == {"__future__", "typing"}`) applied to
`aa4_run_orchestration.py` itself, which rules out `pathlib`/`io`/`os` entirely. State both halves in
the threat-model mitigation cell, not just one.

**Sole-writer sweep — the new gate Phase 4 needs that Phase 3 did not** (adapt directly from the
sole-importer sweep pattern, `tests/test_aa4_live_runtime_purity.py:141-163`, referenced in
04-RESEARCH.md §G): derive the phase's own file surface from the tree (never hand-enumerated, the
T-2-43 lesson), then assert the **set** of files whose AST contains a call to `open` (or another
write-capable call) equals exactly `{"src/hayes_verify/aa4_run_record_sink.py"}` — or the two impure
files if `RecordValidator` is implemented separately.

**The ten-module network-capable-confinement frozenset, verbatim**
(`tests/test_aa4_real_evidence_purity.py:290-299`, cited in 04-RESEARCH.md §G):
```python
{"subprocess", "socket", "http", "urllib", "requests", "httpx", "ftplib", "telnetlib", "smtplib", "asyncio"}
```
Phase 4 is in the same position Phase 3 was: take the **stronger** claim (no file in the Phase 4
surface imports any of these ten), not the weaker Phase-2-style "confined to one file" claim.

---

### `tests/test_aa4_run_orchestration_checkpoint_record.py` (D4-15's sibling — copy, don't widen)

**Analog:** `tests/test_aa4_real_evidence_checkpoint_record.py` (255 lines, read in full) — this is
explicitly **Phase-3-scoped**, and 04-CONTEXT.md/04-RESEARCH.md §F are precise about what to change.

**What must change — the exact two identifiers, read directly:**
```python
# tests/test_aa4_real_evidence_checkpoint_record.py:36
PHASE_DIR = REPO_ROOT / ".planning" / "phases" / "03-real-evidence-acquisition"
# tests/test_aa4_real_evidence_checkpoint_record.py:39
RULING_HEADING = "## Checkpoint — ROADMAP criterion 3 (blocking human code inspection)"
```
Change to `.../04-run-orchestration` and Phase 4's own checkpoint heading text (must match whatever
the D4-15 task's plan actually titles its ruling section, literally — `_ruling_section` does a
substring search, not a fuzzy match).

**The one hard-coded plan-name string inside the non-vacuity guard**
(`tests/test_aa4_real_evidence_checkpoint_record.py:145-156`, full function read):
```python
def test_phase_contains_at_least_one_checkpoint_plan():
    """Non-vacuity for this entire module. Without this assertion, deleting the checkpoint task
    from every plan in the phase would make `test_every_phase_three_checkpoint_summary_is_in_a_
    permissible_state` pass by iterating nothing -- precisely the T-2-43 shape ...
    """
    plans = _checkpoint_plans()
    assert plans != [], "no checkpoint:human-verify plan found under PHASE_DIR"
    assert any(path.name == "03-08-PLAN.md" for path in plans), (
        f"expected 03-08-PLAN.md among the derived checkpoint plans, found: "
        f"{[p.name for p in plans]}"
    )
```
Change `"03-08-PLAN.md"` to whichever Phase 4 plan number carries the D4-15 checkpoint task — this
is only knowable once plan/wave decomposition is fixed, so this string must be filled in at plan-
writing time, not guessed now.

**Everything else copies unchanged** — `CHECKPOINT_TASK_MARKER`, `VERBATIM_MARKER`,
`NOT_PERFORMED_MARKER`, `PARTIAL_MARKER`, `_APPROVAL_ASSERTION_WORDS`, `_checkpoint_plans()`,
`_ruling_section()`, `_has_nonempty_line_after()` (the CR-03-derived paragraph-scoping — a general
lesson, not Phase-3-specific), `_summary_state()`'s four-state classifier
(RULED/NOT-PERFORMED/PARTIAL/DEFECT), and both test functions' bodies including every non-vacuity
control. **Function names should also be renamed** (`test_every_phase_four_checkpoint_summary_is_in_
a_permissible_state`) so a reader distinguishes Phase 4's gate from Phase 3's at a glance, following
the file's own existing naming convention.

**The checkpoint task's structural template** — `.planning/phases/02-ctrl-039-live-runtime-frozen-
binding/02-06-PLAN.md:302-350` (the `<task type="checkpoint:human-verify" gate="blocking">` block,
read directly):
```xml
<task type="checkpoint:human-verify" gate="blocking">
  <name>Task 2: Human code inspection — distinct constructs, never conflated (ROADMAP success criterion 2)</name>
  <files></files>
  <read_first>
    ...
  </read_first>
  <action>
Pause and present the ten-point inspection below to the developer. This is a blocking gate.

**What structurally prevents auto-approval, stated so it cannot be read past.** Per `CLAUDE.md`
§ Human checkpoints, this checkpoint is **never** auto-approvable regardless of
`workflow.auto_advance`, is **never** satisfied by agent-authored text, and a partial ruling closes
only the part ruled on. Concretely, for the agent executing this plan:

1. You may prepare a recommendation. You may not rule.
2. You may not write, paraphrase, summarise, or predict the developer's response. ...
3. The only permitted contents of the SUMMARY's ruling section are (a) the developer's response,
   copied verbatim, or (b) the literal line `RULING NOT PERFORMED` followed by the reason. ...
4. If the developer rules on some points and not others, record exactly which points were ruled on
   and mark the remainder `RULING NOT PERFORMED`. ...
5. `workflow.auto_advance` does not apply here. If the orchestration would advance without a
   response, stop instead and record option (b).
  </action>
  ...
</task>
```
`autonomous: false` must be set in the D4-15 plan's frontmatter (`02-06-PLAN.md:8`'s convention).
Copy this template exactly, renumbering the five prohibitions and points as needed for D4-15's scope
question (writing to disk, aggregation expressing `PASS`), never inventing a fourth checkpoint
variant.

---

### The three upstream governed-envelope fixtures (`tests/fixtures/aa4_run_orchestration/`)

**No file-analog** — these must be **transcriptions of the real modules' own `return {...}` blocks**,
not invented shapes. 04-RESEARCH.md §C measured all three directly; do not hand-type from imagination
(an explicitly named anti-pattern). **Open Question 3** in 04-RESEARCH.md recommends **generating**
these by actually running each of the three real modules against known-good fixture-shaped seam
inputs and capturing the output — well within the read-only/no-live-run scope fence, since these are
pure modules with no network, no persistence beyond what's captured as a fixture.

**`aa4_github_app_launcher.py:505-514`** — 4 checks (`identity`, `scope`, `permissions`,
`credential`), `detail.binding`/`.scope`/`.permissions`/`.credential` sub-objects.

**`aa4_live_runtime.py:784-793`** — 4 checks (`tuple_reconstruction`, `revision_match`,
`request_method`, `identity_collision`), `detail.binding`/`.revision_match`/`.request_method`/
`.identity_collision`/`.live_source` sub-objects.

**`aa4_real_evidence.py:867-877`**, with `detail.authorization` assembled at `:846-853` (already
quoted in full above) — 5 checks (`authorization`, `provenance_stamp`, `contract_conformance`,
`evidence_source`, `promotion_boundary`). Building this module's all-clean `READY_STATIC` positive
control is more work than the other two, because it requires an active, unexpired, attributable
authorization — the existing synthetic fixture
`tests/fixtures/aa4_evidence/authorization_synthetic_active_NOT_A_REAL_GRANT.json` [confirmed to
exist] is exactly the input that drives this module to `READY_STATIC`; the fixture-to-author is
**the resulting envelope**, produced by running the module against that input, not hand-typed.

**Marking convention** (D4-14, extending D3-26): place under a new
`tests/fixtures/aa4_run_orchestration/` directory, name each so origin is unmistakable (e.g.
`launcher_envelope_ready_static_FIXTURE_NOT_A_REAL_RUN.json`), and extend
`RESERVED_FIXTURE_ID_PREFIX`/`_contains_reserved_prefix` (below) to any `run_id`/`authorization_id`
values embedded inside them.

---

### `tests/fixtures/aa4_evidence/authorization_synthetic_consumed_NOT_A_REAL_GRANT.json`

**Analog:** the six existing sibling fixtures in the same directory (confirmed to exist:
`authorization_synthetic_active_...`, `authorization_synthetic_unattributable_...`,
`authorization_malformed_missing_granted_to_...`, `authorization_malformed_missing_status_...`, plus
two more — `test_fixture_authorizations_use_the_reserved_prefix_and_never_a_real_grant_id` asserts
`len(fixtures) >= 6`). Must carry `authorization_id` starting with
`RESERVED_FIXTURE_ID_PREFIX = "FIXTURE-NOT-A-GRANT-"`, `record_kind: "FIXTURE_NOT_A_REAL_GRANT"`, and
must never mention `AA4-BLUTO-ONE-RUN-` (`REAL_GRANT_ID_PREFIX`) anywhere in its raw text
(`_fixture_is_offending`, `tests/test_aa4_one_run_authorization_artifact.py:51-61`). This is the
**only** fixture that can exercise ORCH-05's "refuses consumed reuse" path distinctly from expiry —
the committed `AA4-BLUTO-ONE-RUN-002` record is `consumed: false`, so it can never exercise consumed
reuse (confirmed by reading `schemas/aa4_one_run_authorization.json` directly).

---

## The reserved-prefix / self-describing `record_kind` machinery (D4-14, extending D3-26)

**Source, read in full** — `tests/test_aa4_one_run_authorization_artifact.py:1-32, 51-67`:
```python
RESERVED_FIXTURE_ID_PREFIX = "FIXTURE-NOT-A-GRANT-"
REAL_GRANT_ID_PREFIX = "AA4-BLUTO-ONE-RUN-"

def _fixture_is_offending(record: dict, raw_text: str) -> bool:
    """D3-26 direction one: a fixture must carry the reserved prefix, the fixture record kind,
    and must never mention a real-grant id anywhere in its raw text."""
    authorization_id = record.get("authorization_id", "")
    if not isinstance(authorization_id, str) or not authorization_id.startswith(
        RESERVED_FIXTURE_ID_PREFIX
    ):
        return True
    if record.get("record_kind") != "FIXTURE_NOT_A_REAL_GRANT":
        return True
    return REAL_GRANT_ID_PREFIX in raw_text


def _contains_reserved_prefix(text: str) -> bool:
    """D3-26 direction two: no committed artifact outside the fixture directory may carry the
    reserved prefix -- a sealed record carries the authorization id, not the path it came from."""
    return RESERVED_FIXTURE_ID_PREFIX in text
```
**Both guard directions, read in full** (`:134-151` and `:154-170`):
- Direction one (`test_fixture_authorizations_use_the_reserved_prefix_and_never_a_real_grant_id`):
  every fixture under `tests/fixtures/aa4_evidence/authorization_*.json` (derived by glob, `len >=
  6`) passes `_fixture_is_offending`, plus a synthetic offender control
  (`{"authorization_id": "AA4-BLUTO-ONE-RUN-999", "record_kind": "FIXTURE_NOT_A_REAL_GRANT"}` must
  be flagged).
- Direction two (`test_no_committed_artifact_outside_the_fixture_directory_uses_the_reserved_prefix`):
  sweeps `("schemas", "src", "contracts", "tests")` excluding `_IGNORED_DIRS = frozenset({
  "__pycache__", ".pytest-temp", ".venv", ".git"})` and the fixture directory itself, asserting no
  `*.json` outside it contains the reserved prefix.

D3-26's own stated reason this matters **more** in Phase 4 than in Phase 3 (quoted directly in
04-CONTEXT.md's D4-14): *"Phase 4 seals these records, and a sealed record carries the authorization
id, not the path the fixture came from. Directory separation alone does not survive sealing."*
D4-14 extends both `RESERVED_FIXTURE_ID_PREFIX` and `_contains_reserved_prefix` to sealed `run_id`s
and the three upstream-envelope fixture ids — **reuse these two names by import from
`test_aa4_one_run_authorization_artifact`, do not redeclare the string constant**, and add the
sealed record's own `record_kind` field (D4-14's second, independent marker) so a record separated
from its directory still self-describes.

---

## Shared Patterns

### Never-raises governed dict (D-05)
**Source:** `aa4_real_evidence.py:19-20` (docstring), `:419-436` (`except Exception` wrapper).
**Apply to:** `aa4_run_orchestration.py` — every path returns a dict; only the impure sink/validator
may raise for a genuine programming error at their own capability boundary (precedent:
`FixturePathOutsideEvidenceDirectoryError`, `aa4_fixture_evidence_provider.py:65-75`), and even then
the consuming seam in the pure module converts any such exception into a governed tier-1 stop.

### Capability-by-absence, proved by import closure (D-02, D3-20, D3-24)
**Source:** `tests/test_aa4_launcher_purity.py:50-64` (`ALLOWED_IMPORTS`, `FORBIDDEN_CALLS`,
`import_closure`, `assert_pure`).
**Apply to:** `aa4_run_orchestration.py`'s Gate F-1, **plus** the new sole-writer sweep proving the
sink is the only file in the phase surface calling `open`. **Import `assert_pure` and
`import_closure` — never reimplement.** Pin with a Phase 4 copy of
`test_purity_analyser_is_the_launcher_gates_analyser`.

### Zero-argument Protocol seams returning already-read data (D-04/D2-05/D3-18)
**Source:** `aa4_real_evidence.py:361-417`, `aa4_live_runtime.py:207-254`.
**Apply to:** all seven of Phase 4's seams — `AuthorizationProvider`, `ClockProvider`, the three
upstream-envelope providers, `RecordValidator`, `RunRecordSink`. **Never `(path: Path)`** — the
purity gate's measured blind spot makes a `Path`-accepting seam pass `assert_pure` while holding
full filesystem capability.

### Additive per-code detail, never last-write-wins (CR-02(b))
**Source:** `aa4_real_evidence.py:811-822`, `aa4_live_runtime.py:705-727`, both using
`detail_by_code.setdefault(code, {}).setdefault(check_name, ...)`.
**Apply to:** `aa4_run_orchestration.py`'s per-code detail assembly across whatever checks Phase 4
mints for the widened enum.

### The error-list validator that never raises (D4-12's shape)
**Source:** `aa4_evidence_contract.py:149-159`, `evidence_record_errors`, wrapping
`Draft202012Validator(...).iter_errors(record)` into a plain `list[str]`, empty on success.
**Apply to:** the `RecordValidator` implementation's `sealed_record_errors`/`__call__`. **`.iter_
errors`, never `.validate()`** — the raising form is reserved for opt-in callers, never for a seam
the pure module calls (D-05).

### Path-containment guard with parametrized traversal negative controls
**Source:** `aa4_fixture_evidence_provider.py:78-90` (`_require_in_fixture_dir`), tested at
`tests/test_aa4_fixture_evidence_provider.py:188-200` (reach control) and
`tests/test_aa4_evidence_contract.py:251-274` (`traversal_payload` parametrize:
`"../pyproject.toml"`, `"../../src/hayes_verify/contracts.py"`, an absolute path outside the root).
**Apply to:** `aa4_run_record_sink.py`'s own `_require_in_evidence_root` guard (D4-02) — needs both
the parametrized-traversal-refusal form and the inside-the-root reach control, never a guard proven
only by refusing everything.

### Field-disjoint frozen types with exact-identity guards (D2-11)
**Source:** `aa4_live_runtime.py:256-337` (`FrozenTargetBinding`/`LiveEnvironmentSource`, each with
a `type(value) is X` guard function).
**Apply to:** D4-10's second enforcement layer for `execution_state`/`result_state` — or the lighter
frozenset-membership alternative 04-RESEARCH.md §I recommends for this flatter shape (Claude's
discretion, A6 in the Assumptions Log).

### Derivation over enumeration for any file-surface scan (T-2-43 lesson)
**Source:** `tests/test_aa4_live_runtime_purity.py:230-310`
(`test_phase_two_file_surface_is_derived_from_the_tree`).
**Apply to:** Phase 4's own tree-derived file-surface gate, name-marker search over `("schemas",
"src/hayes_verify", "tests", "contracts")`, excluding `{"__pycache__", ".pytest-temp", ".venv"}`
(and, per 04-RESEARCH.md §G, any *future* derivation must also exclude `evidence/` even though the
current search roots never reach it).

### Reserved id prefix + self-describing kind, double-marking (D3-26, extended by D4-14)
**Source:** `tests/test_aa4_one_run_authorization_artifact.py:24, 51-67, 134-170` — see the dedicated
section above for the full excerpt and both guard directions.
**Apply to:** sealed `run_id`s, the three upstream-envelope fixture ids, and the sealed record's own
`record_kind` field.

### Human-checkpoint task structure (D3-29/D4-15, structural template — copy Phase 2's)
**Source:** `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-PLAN.md:302-350` (the
`checkpoint:human-verify gate="blocking"` task) — see the dedicated checkpoint section above for the
full excerpt.
**Apply to:** D4-15's task. `autonomous: false` in the plan frontmatter; the five numbered
prohibitions against agent-authored rulings; the checkpoint-state gate test
(`tests/test_aa4_run_orchestration_checkpoint_record.py`) as its own separate structural mitigation.

### Contract-freeze immutability as a named command (Gate B-2, D3-28 extended)
**Source:** `scripts/validate_contract_bundle.py --root .` → exit 0 [VERIFIED today, 04-RESEARCH.md
§H]. Extend the byte-unchanged proof with `git diff --quiet -- pyproject.toml
src/hayes_verify/contracts.py src/hayes_verify/aa4_evidence_contract.py` (D3-28's named command,
extended to any file Phase 4 must prove unchanged — `aa4_evidence_contract.py` is read-only this
phase too, since D4-12 copies its pattern rather than importing or modifying it).

## No Analog Found

None. Every file Phase 4 creates or modifies has a direct structural analog from Phase 2 or Phase
3's tooling, or an existing measured record shape (the three upstream modules' own `return {...}`
blocks, §C) to transcribe from without importing. The `RecordValidator`'s freeze-pin proof is the one
place a Phase 3 mechanism (`frozen_schema_sha256`/`pinned_schema_sha256` against
`contract_freeze.json`) does **not** transfer directly — 04-RESEARCH.md §B gives the simpler
self-pin/no-duplicate-copy substitute in its place, which is itself modeled on an existing idiom
rather than invented fresh.

## Metadata

**Analog search scope:** `src/hayes_verify/*.py` (top-level modules), `tests/test_aa4_*.py`,
`schemas/*.json`, `tests/fixtures/aa4_evidence/`, `tests/fixtures/aa4_purity/`,
`.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-PLAN.md` (checkpoint template),
`.planning/phases/03-real-evidence-acquisition/03-PATTERNS.md` (structure and section-naming
sibling for this document).
**Files read in full or by targeted, non-overlapping range this session:**
`04-CONTEXT.md` (617 lines, full), `04-RESEARCH.md` (1570 lines, full),
`03-PATTERNS.md` (893 lines, full, structural sibling), `aa4_real_evidence.py` (lines 1-135, 320-460,
800-877 — ~370 of 877), `aa4_fixture_evidence_provider.py` (lines 1-120 — module docstring, imports,
containment guard), `aa4_live_runtime.py` (lines 256-345 — field-disjoint types, exact-identity
guards), `test_aa4_launcher_purity.py` (lines 1-65 — analyser docstring, `ALLOWED_IMPORTS`/
`FORBIDDEN_CALLS`), `test_aa4_governed_result_schema.py` (lines 130-228 — the two check-name tests
and the exactly-13 equality test to edit), `test_aa4_one_run_authorization_artifact.py` (lines
1-170 — full reserved-prefix machinery and both guard directions), `test_aa4_real_evidence_
checkpoint_record.py` (lines 28-70, 140-170 — `PHASE_DIR`/`RULING_HEADING`, the non-vacuity guard),
`test_aa4_fixture_evidence_provider.py` (lines 175-245 — the containment-guard negative/reach
controls), `test_aa4_evidence_contract.py` (lines 245-275 — the parametrized traversal-payload
form), `02-06-PLAN.md` (lines 270-359 — the checkpoint task block, preservation-attestation
command).
**Pattern extraction date:** 2026-08-29
