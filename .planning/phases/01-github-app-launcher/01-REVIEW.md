---
phase: 01-github-app-launcher
reviewed: 2026-08-28T00:00:00Z
depth: standard
files_reviewed: 13
files_reviewed_list:
  - schemas/aa4_governed_result.schema.json
  - src/hayes_verify/aa4_github_app_launcher.py
  - tests/fixtures/aa4_purity/clean_control.py
  - tests/fixtures/aa4_purity/violator_aliased_from_import.py
  - tests/fixtures/aa4_purity/violator_dynamic_import.py
  - tests/fixtures/aa4_purity/violator_file_write.py
  - tests/fixtures/aa4_purity/violator_function_local_subprocess.py
  - tests/fixtures/aa4_purity/violator_logging.py
  - tests/fixtures/aa4_purity/violator_toplevel_network.py
  - tests/fixtures/aa4_purity/violator_transitive_first_party.py
  - tests/test_aa4_github_app_launcher.py
  - tests/test_aa4_governed_result_schema.py
  - tests/test_aa4_launcher_purity.py
findings:
  critical: 4
  warning: 8
  info: 5
  total: 17
status: issues_found
---

# Phase 1: Code Review Report

**Reviewed:** 2026-08-28T00:00:00Z
**Depth:** standard
**Files Reviewed:** 13
**Status:** issues_found

## Summary

All 49 tests in the phase suite pass (`./.venv/Scripts/python.exe -m pytest tests/test_aa4_github_app_launcher.py tests/test_aa4_governed_result_schema.py tests/test_aa4_launcher_purity.py -q` → `49 passed`). That is the problem: the defects below all live in states the suite does not construct, and two of them break the phase's two headline invariants.

Every finding in this report was **executed and reproduced**, not inferred by reading. Reproduction was done against `./.venv/Scripts/python.exe`; the driver scripts were written to the session scratchpad and no repository file was modified.

The four BLOCKERs, in order of governance impact:

1. **D-05's never-raise invariant is not actually held.** Three call sites in the launcher raise `TypeError` on installation-state shapes a hostile or merely buggy provider can produce. A raising launcher means the downstream sealing step D-05 exists to feed gets nothing at all.
2. **The credential seam emits an installation-state reason code**, and that shared code then collides in `detail_by_code`, silently destroying the scope/permissions failure detail. This is the exact "we couldn't verify X conflated with we couldn't verify Y" that D-11 forbids, one layer below where D-11 was checked.
3. **`provenance` is copied into the envelope with no validation**, so a non-dict raises and non-string values produce a record that fails this phase's own schema (4 validation errors, reproduced).
4. **The purity analyser — the sole proof of LAUNCH-05 and D-02 — is blind to any import whose top-level package is not installed in the running interpreter.** A module that does `import requests`, `import httpx`, and `from aiohttp import ClientSession` passes `assert_pure` cleanly. None of those three are installed in `.venv`, so the analyser is blind to precisely the network libraries it exists to forbid. The seven violator fixtures do not catch this because all seven use stdlib or first-party modules that *are* installed.

The design constraints called out as ratified (never-raise, no network capability, `_check_permissions` extra strictness, the negative-control fixtures, the self-path exclusion in `test_no_key_material_in_repository`) were treated as ground truth and are not reported. The findings below are failures *in this design's own terms* — cases where the code does not deliver the invariant it claims.

## Critical Issues

### CR-01: Launcher raises `TypeError` on malformed provider state, violating the never-raise invariant (D-05)

**File:** `src/hayes_verify/aa4_github_app_launcher.py:180`, `:186-189`, `:234`, `:242`

**Issue:** The module docstring and D-05 state that "every outcome -- including every failure -- is a returned dict so a downstream sealing step can capture it." Three sites break that. The providers are explicitly untrusted (their non-dict return and their exceptions are both handled), yet the *contents* of a returned dict are consumed with operations that raise on ordinary type variation:

- **`:180`** — `if level not in RECOGNIZED_PERMISSION_LEVELS:` performs a hash lookup on a provider-supplied value. An unhashable level raises.
- **`:186-189`** — `sorted(over_grant)` sorts provider-supplied dict *keys*. Heterogeneous key types raise.
- **`:234` and `:242`** — `sorted(repositories)` sorts a provider-supplied list. Heterogeneous element types raise. Note `:234` is on the `repository_selection != "selected"` path, where the list is not validated at all before sorting; `:238` guards `isinstance(repositories, list)` but only *after* `:234` has already sorted it on the other branch.

Reproduced:

```
--- unhashable perm level:        RAISED TypeError: unhashable type: 'list'
      state permissions = {"contents": ["read"], "actions": "read"}
--- unsortable repositories:      RAISED TypeError: '<' not supported between instances of 'str' and 'int'
      state repositories  = [1, "REPO-001"]
--- unbounded + unsortable repos: RAISED TypeError: '<' not supported between instances of 'str' and 'int'
      state repository_selection = "all", repositories = [1, "x"]
```

The exception propagates straight out of `build_github_app_binding`. No governed record is produced, so there is nothing for the sealing step to capture — a strictly worse outcome than `LAUNCH_INSTALLATION_STATE_MALFORMED`, which is the code this state should produce.

`tests/test_aa4_github_app_launcher.py:272-286` (`test_malformed_installation_state_is_named_distinctly`) covers only two malformed shapes — `repositories` as a `str` and `permissions` as a `list` — both of which happen to hit the `isinstance` guards. It does not cover malformed *elements* inside well-typed containers.

**Fix:** Validate element types before any hash or sort, and route failures to `LAUNCH_INSTALLATION_STATE_MALFORMED`:

```python
def _classify_permissions(granted: dict) -> dict[str, list[str]] | None:
    if not all(isinstance(k, str) and isinstance(v, str) for k, v in granted.items()):
        return None  # caller emits LAUNCH_INSTALLATION_STATE_MALFORMED
    ...

def _check_scope(state: dict) -> tuple[list[str], dict]:
    repository_selection = state.get("repository_selection")
    repositories = state.get("repositories")

    if not isinstance(repositories, list) or not all(isinstance(r, str) for r in repositories):
        return [LAUNCH_INSTALLATION_STATE_MALFORMED], {
            "repository_selection": repository_selection if isinstance(repository_selection, str) else None,
            "repositories": [],
        }
    sorted_repositories = sorted(repositories)
    ...
```

Add a regression test asserting `build_github_app_binding` returns a dict (never raises) for a matrix of malformed element types.

---

### CR-02: Credential-provider seam emits `LAUNCH_INSTALLATION_STATE_MALFORMED`, and the shared code destroys the state-side reason detail

**File:** `src/hayes_verify/aa4_github_app_launcher.py:304`, `:379-382`

**Issue:** Two coupled defects.

**(a) Wrong reason code for the wrong seam.** `_call_credential_provider` returns `LAUNCH_INSTALLATION_STATE_MALFORMED` when the *credential* provider returns a non-dict:

```python
if not isinstance(result, dict):
    return {"provider_result_type": type(result).__name__}, LAUNCH_INSTALLATION_STATE_MALFORMED
```

The resulting record has the `credential` check FAIL carrying an installation-state code, with the message `"installation_state_provider returned a malformed state dict."` — naming a provider that behaved perfectly. Reproduced:

```
--- cred provider non-dict: state=BLOCKED primary=LAUNCH_INSTALLATION_STATE_MALFORMED
    checks: identity PASS, scope PASS, permissions PASS,
            credential FAIL reason_codes=["LAUNCH_INSTALLATION_STATE_MALFORMED"]
```

D-11 requires each "we couldn't verify" to be distinctly named. Here two distinct seams share one name, and the shared name identifies the wrong one.

**(b) Detail collision destroys evidence.** Because the code is now shared, `:379-382` unconditionally overwrites `detail_by_code`, and the credential write at `:382` runs *last*:

```python
if state_failure_code is not None:
    detail_by_code[state_failure_code] = state_result
if credential_failure_code is not None:
    detail_by_code[credential_failure_code] = credential_result   # clobbers the above
```

`reasons` is then built as one entry per distinct code (`:385-389`), so two independent failures collapse into a single reason whose detail describes only the credential seam. Reproduced:

```
--- malformed scope + cred non-dict:
    codes: ['LAUNCH_INSTALLATION_STATE_MALFORMED']            # one reason for two failures
    detail: {"provider_result_type": "object"}                # credential's; scope's is gone
    checks: scope FAIL, credential FAIL  (both cite the same code)

--- both providers non-dict:
    codes: ['LAUNCH_INSTALLATION_STATE_MALFORMED']
    detail: {"provider_result_type": "int"}                   # credential's
    # the state provider's {"provider_result_type": "str"} is destroyed
```

Note the collision is not confined to (a): `_check_scope:240` and `_check_permissions:254` also emit `LAUNCH_INSTALLATION_STATE_MALFORMED`, so even after fixing (a), scope-malformed and permissions-malformed collapse to whichever `setdefault` ran first (`:371` before `:373`), silently discarding the second detail. Reproduced as `scope+perm malformed` → one reason, scope's detail only.

No test exercises either path: every `credential_provider` in `tests/test_aa4_github_app_launcher.py` returns a dict or raises (`:88-96`).

**Fix:** Introduce a distinct credential-seam code and make reason details additive rather than last-write-wins:

```python
LAUNCH_CREDENTIAL_VERDICT_MALFORMED: Final[str] = "LAUNCH_CREDENTIAL_VERDICT_MALFORMED"
# ... add to _MESSAGES and to PRIMARY_REASON_PRECEDENCE beside
#     LAUNCH_CREDENTIAL_PROVIDER_UNAVAILABLE (it is a "could not verify" code)

def _call_credential_provider(provider: CredentialProvider) -> tuple[dict, str | None]:
    ...
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}, LAUNCH_CREDENTIAL_VERDICT_MALFORMED
```

And, for the residual scope/permissions sharing of `LAUNCH_INSTALLATION_STATE_MALFORMED`, key the detail by originating check instead of overwriting:

```python
detail_by_code.setdefault(code, {})           # {"identity": ..., "scope": ..., ...}
detail_by_code[code].setdefault(check_name, check_detail)
```

Add tests for: credential provider returning a non-dict; and scope-malformed plus permissions-malformed simultaneously, asserting both details survive.

---

### CR-03: `provenance` is unvalidated — raises on a non-dict, and emits a record that fails this phase's own schema

**File:** `src/hayes_verify/aa4_github_app_launcher.py:408-414`

**Issue:** `provenance` is a required keyword argument consumed with five bare `.get()` calls and no validation of the container or the values.

**(a) Non-dict raises**, violating the same D-05 invariant as CR-01:

```
--- provenance None: RAISED AttributeError: 'NoneType' object has no attribute 'get'
```

**(b) Non-string values produce an invalid envelope.** `schemas/aa4_governed_result.schema.json:102-108` types every provenance field as `["string", "null"]`. The launcher copies whatever the caller passed, verbatim. Reproduced — the call *succeeds*, returns `state=READY_STATIC`, and the record then fails validation against the phase's own schema:

```
PROVENANCE TYPE ERRORS: 4
   ['provenance','collector']          1 is not of type 'string', 'null'
   ['provenance','command_or_method']  5 is not of type 'string', 'null'
   ['provenance','collector_version']  ['x'] is not of type 'string', 'null'
   ['provenance','collected_at_utc']   {'a': 1} is not of type 'string', 'null'
```

This is the "envelope construction that could emit a record failing the schema" case exactly. It escapes detection because `_build` in `tests/test_aa4_github_app_launcher.py:99-108` validates every record it produces but only ever supplies the well-formed `_provenance()` fixture at `:56-63`; no test supplies a hostile provenance dict.

**Fix:** Coerce at the boundary — the launcher owns the record's schema-conformance, not its caller:

```python
_PROVENANCE_KEYS: Final[tuple[str, ...]] = (
    "collector", "collector_version", "repository_commit_sha",
    "collected_at_utc", "command_or_method",
)

def _provenance_detail(provenance: object) -> dict:
    source = provenance if isinstance(provenance, dict) else {}
    return {
        key: value if isinstance(value := source.get(key), str) else None
        for key in _PROVENANCE_KEYS
    }
```

Add tests for `provenance=None`, `provenance="x"`, and a provenance dict whose values are `int`/`list`/`dict`, each asserting the returned record still validates against the schema.

---

### CR-04: The purity analyser silently ignores any import whose top-level package is not installed — including `requests`, `httpx`, and `aiohttp`

**File:** `tests/test_aa4_launcher_purity.py:121`

**Issue:** `import_closure` drops any import target whose top-level package cannot be resolved on the running interpreter:

```python
top = target.split(".")[0]
if top != "__future__" and importlib.util.find_spec(top) is None:
    continue  # `from X import some_name` where some_name is an attribute
tops.add(top)
```

The stated rationale does not hold. `top` is always the *first* dotted component, so for `from typing import Final` both emitted targets (`typing`, `typing.Final`) reduce to `top == "typing"`, which resolves. The attribute-vs-submodule ambiguity the comment describes lives in the *tail*, never in `top`, so this guard never filters the case it was written for. What it does instead is skip every module that is not installed — turning "I cannot resolve this" into "this import does not exist."

Reproduced against a synthetic module containing three network clients:

```python
from __future__ import annotations
import requests
import httpx
from aiohttp import ClientSession
def fetch(u):
    return requests.get(u)
```
```
find_spec('requests') -> False    find_spec('httpx') -> False    find_spec('aiohttp') -> False
BYPASS tops: ['__future__']  dynamic: []
BYPASS: assert_pure PASSED
```

`assert_pure` — described at `:220-237` as the single assertion that carries LAUNCH-05 (no network call), D-02 (no subprocess), LAUNCH-01 (no key file read), and LAUNCH-02 (no logging) — returns cleanly on a module that imports three HTTP clients. The docstring's claim that "socket/urllib/http/httpx/requests are outside ALLOWED_IMPORTS, so no network capability can exist" is true of `socket`/`urllib`/`http` (stdlib, always installed) and false of `httpx`/`requests` in this venv.

The seven violator fixtures cannot detect this: `socket`, `subprocess`, `http`, `importlib`, `logging` and `hayes_verify` are all installed, so all seven exercise only the resolvable branch. The non-vacuity suite is genuinely non-vacuous for the mechanisms it covers and completely silent about this one.

**Fix:** Treat unresolvable imports as *present*, never as absent — an allowlist must fail closed:

```python
for target in _targets(node, name):
    top = target.split(".")[0]
    if not top:
        continue
    tops.add(top)  # unconditional: unresolvable != absent
    if target == FIRST_PARTY or target.startswith(FIRST_PARTY + "."):
        child = _spec_path(target)
        if child is not None:
            pending.append((target, child))
```

Then, if the attribute-vs-submodule distinction is still needed, apply it to `_spec_path(target)` (which already handles it via its `ImportError` guard) rather than to `top`. Add an eighth violator fixture importing a deliberately uninstalled third-party name (`import requests`) so this branch is covered by the non-vacuity parametrize list at `:146-157`.

## Warnings

### WR-01: `_require_in_repo` uses string-prefix matching, so a sibling directory sharing the repo-name prefix passes the origin guard

**File:** `tests/test_aa4_launcher_purity.py:70-72`

**Issue:** `assert str(resolved).startswith(str(REPO_ROOT))` is a lexical prefix test, not a path-containment test. Any sibling directory whose name begins with the repository directory's name satisfies it. Reproduced:

```
PREFIX BYPASS: accepted foreign path C:\temp\standars\hayes-verify-foreign\src\hayes_verify\provenance.py
```

The specific hazard named in the docstring (`hayes-aa4-runtime-promotion`) happens not to share the prefix, so `test_first_party_origin_outside_repo_is_rejected` at `:169-190` passes — but it passes on the one sibling name that would be caught either way. `hayes-verify-foreign`, `hayes-verify.bak`, `hayes-verify2` all defeat the guard.

**Fix:**

```python
resolved = path.resolve()
assert resolved.is_relative_to(REPO_ROOT), (
    f"{name} resolved outside the repository root: {path}"
)
```

Extend the existing test with a prefix-sharing sibling (`REPO_ROOT.parent / (REPO_ROOT.name + "-foreign")`) as a second negative case.

---

### WR-02: `_targets` resolves relative imports off by one inside package `__init__.py`, silently dropping or mis-resolving them

**File:** `tests/test_aa4_launcher_purity.py:92-101`

**Issue:** `_targets` always strips `node.level` components from `module_name`. That is correct when `module_name` names a regular module (`pkg.mod`, where `from . import x` means `pkg.x`) and off by one when it names a package's `__init__.py` — which is exactly what `_spec_path` returns for `hayes_verify` and for any first-party subpackage. Reproduced:

```
module_name='hayes_verify'         from . import provenance   -> []                    # dropped
module_name='hayes_verify'         from .. import cli         -> []                    # dropped
module_name='hayes_verify'         from .sub import thing     -> ['.sub', '.sub.thing']
                                     -> top='' -> find_spec('') returns None -> dropped
module_name='hayes_verify.pilots'  from .sub import thing     -> ['hayes_verify.sub', ...]
                                     # wrong module: should be hayes_verify.pilots.sub
module_name='hayes_verify.pilots'  from .. import cli         -> []                    # dropped
```

Latent today — `src/hayes_verify/__init__.py` is `__all__ = []` and the launcher imports nothing first-party — but the closure is described as the transitive proof over `hayes_verify.*`, and the moment a first-party package uses a relative import the closure walks past it without a sound.

**Fix:** Pass an explicit `is_package` flag (derivable from `spec.origin.endswith("__init__.py")`) and strip `level - 1` for packages; guard the empty-`head` case loudly rather than returning `[]`:

```python
def _targets(node, module_name: str, is_package: bool = False) -> list[str]:
    ...
    if node.level:
        strip = node.level - 1 if is_package else node.level
        base = ".".join(parts[: len(parts) - strip]) if strip <= len(parts) else ""
        assert base, f"relative import escapes the analysed root in {module_name}"
```

---

### WR-03: Schema's `if`/`then` coupling leaves three state/reason combinations unconstrained

**File:** `schemas/aa4_governed_result.schema.json:34-38`, `:42-67`

**Issue:** The schema description at `:5` claims the `allOf`/`if`/`then` coupling makes "a silent-default record invalid by construction rather than merely unasserted." It couples `state` to `reasons` and `primary_reason` only. Three gaps, all reproduced as **valid**:

1. **`state` is not coupled to `checks` verdicts.** A `READY_STATIC` record carrying `{"check": "credential", "verdict": "FAIL", "reason_codes": ["LAUNCH_CREDENTIAL_PROVISIONING_FAILED"]}` validates. That is precisely a silent-default record: a passing state over a failing check.
   → `INCOHERENT READY_STATIC+FAIL check valid: True`
2. **`primary_reason` need not appear in `reasons`.** A `BLOCKED` record with `reasons: [{"code": "LAUNCH_SCOPE_UNBOUNDED", ...}]` and `primary_reason: "TOTALLY_UNRELATED_CODE"` validates. The precedence contract (D-07) has no schema-level expression.
   → `primary_reason-not-in-reasons valid: True`
3. **`checks` has `minItems: 1` with no uniqueness or completeness constraint.** A record with one check, or two identical checks, validates. D-17's "every check's verdict is recorded" is asserted only in `test_all_failures_reported` (`tests/test_aa4_github_app_launcher.py:399`), never in the schema.
   → `duplicate/partial checks valid: True`

**Fix:** Add a third `allOf` branch coupling `READY_STATIC` to all-PASS checks, and tighten `checks`:

```json
"checks": {
  "type": "array", "minItems": 4, "maxItems": 4, "uniqueItems": true,
  "items": { "$ref": "#/$defs/check" }
}
```
```json
{
  "if": { "required": ["state"], "properties": { "state": { "const": "READY_STATIC" } } },
  "then": {
    "properties": {
      "checks": { "items": { "properties": {
        "verdict": { "const": "PASS" },
        "reason_codes": { "maxItems": 0 }
      } } }
    }
  }
}
```

`primary_reason ∈ reasons[].code` is not expressible in JSON Schema — assert it in `tests/test_aa4_governed_result_schema.py` instead, and add rejection cases for each of the three shapes above.

---

### WR-04: `detail` objects are unconstrained, so the "second, independent rejection" of token-shaped keys does not hold below the root

**File:** `schemas/aa4_governed_result.schema.json:40`, `:76`

**Issue:** `tests/test_aa4_launcher_purity.py:256-262` documents the schema's root `additionalProperties: false` as an independent second line of defence, concluding that an unauthenticated fallback client has "nowhere in a valid record to live." Root-level, that is true (`test_schema_rejects_malformed_record` proves it for `record["token"]`). Nested, it is not — both `detail` (`:40`) and `$defs/reason.detail` (`:76`) are bare `{"type": "object"}`. Reproduced as **valid**:

```
nested token in detail valid:        True   # detail.credential = {"token": "ghs_...", "private_key": "..."}
nested token in reason detail valid: True   # reasons[0].detail = {"token": "ghs_..."}
```

The record-level key sweeps in `test_no_token_artifacts` (`:286-287`) and `test_dpapi_failure_blocks` (`:308-309`) do walk nested keys, so the *current* launcher output is covered — but the schema is the artifact D-15 says all four AA4 modules share, and for the other three it provides no nested protection.

**Fix:** Either constrain the detail shapes with `propertyNames` (`{"not": {"pattern": "(?i)(token|jwt|private_key|secret|credential_path|client_secret)"}}`), or amend the two docstrings to state accurately that root `additionalProperties: false` covers the root only and nested protection comes solely from the record-level key sweeps.

---

### WR-05: Provider-supplied `failure_code` is copied into the sealed record with no format or length validation

**File:** `src/hayes_verify/aa4_github_app_launcher.py:279-283`

**Issue:** `_check_credential` copies `failure_code` verbatim into `detail["credential"]["provider_failure_code"]` on the sole condition that it is a `str`. The module knows exactly one legitimate value (`DPAPI_BAD_KEY_STATE_CODE`) and uses it only to set `recognized_failure`. Any other string — of any length, any content — lands in the record that D-05 says will be sealed downstream. Reproduced:

```
--- failure_code leak vector:
    detail: {"available": false,
             "provider_failure_code": "-----BEGIN RSA PRIVATE KEY-----abc",
             "recognized_failure": false}
```

D-12 is honoured for every *other* key (`test_credential_extra_fields_are_never_copied` proves extras are dropped), and `test_secret_sentinel_never_surfaces:441` deliberately ratifies `failure_code` as the one legitimate pass-through — so this is not an unratified channel. But it is the *only* unvalidated caller-controlled string in the record, and `test_all_failure_codes_block_identically:314` explicitly admits arbitrary values (`"HELPER_NOT_CONFIGURED"`, `"E_UNEXPECTED"`). A misbehaving provider that packs a DPAPI error *payload* rather than a code into this field seals key material.

**Fix:** Constrain the pass-through to a code-shaped token and bound its length:

```python
_FAILURE_CODE_MAX_LEN: Final[int] = 64

def _sanitize_failure_code(value: object) -> str | None:
    if not isinstance(value, str) or not value:
        return None
    if len(value) > _FAILURE_CODE_MAX_LEN or not value.replace("_", "").isalnum():
        return "LAUNCH_FAILURE_CODE_UNPARSEABLE"
    return value
```

Add a test asserting a PEM-shaped `failure_code` does not appear in the record.

---

### WR-06: "Could not verify" is recorded as a verified negative in the `detail` block, the conflation D-11 forbids

**File:** `src/hayes_verify/aa4_github_app_launcher.py:319-326`, `:336-340`

**Issue:** When a provider fails, the launcher fabricates check details asserting positive negatives about facts it never observed:

```python
identity_detail = {"app_id_matches": False, "installation_id_matches": False, ...}  # :321-323
scope_detail    = {"repository_selection": None, "repositories": []}                # :326
credential_detail = {"available": False, ...}                                       # :336-340
```

The state provider raised — the launcher does not know whether the app id matches; it knows it could not look. The `reasons` array names the distinction correctly (`LAUNCH_INSTALLATION_STATE_UNAVAILABLE`), but `detail["credential"]["available"] == False` and `app_id_matches == False` are unqualified false claims that a downstream consumer reading `detail` (rather than reconstructing intent from `reasons`) will take at face value. That is the conflation D-11 exists to prevent, one layer below where D-11 was verified.

The FAIL *verdicts* on those checks are ratified by `test_provider_exception_is_converted:369-370` and are not in question here — only the detail fields.

**Fix:** Use `None` for unobserved facts, so "unknown" is distinguishable from "observed false":

```python
identity_detail = {
    "expected_app_id": APP_ID, "app_id_matches": None,
    "expected_installation_id": INSTALLATION_ID, "installation_id_matches": None,
}
credential_detail = {"available": None, "provider_failure_code": None, "recognized_failure": None}
```

Assert the `None` (not `False`) shape in `test_provider_exception_is_converted`.

---

### WR-07: `assert len(emitted_records) == 0` makes the secret-canary test fail on any unrelated log record

**File:** `tests/test_aa4_launcher_purity.py:456`, `:470`

**Issue:** The `emitted_records` fixture patches `logging.Logger.handle` **process-wide** (`:384`). The two assertions then require that *zero* log records are emitted by *anything* for the duration of the test. The assertions that actually prove the property — `_scan_records(emitted_records, secret) is False` at `:453-454` and `:469` — already hold regardless. The count assertion adds a failure mode with no proof value: a `DeprecationWarning` routed through `logging`, a jsonschema or pytest-plugin debug record, or any future import-time logger inside the call graph fails a LAUNCH-02 governance test for a reason unrelated to LAUNCH-02.

**Fix:** Assert on origin rather than on the global count:

```python
launcher_records = [r for r in emitted_records if "aa4_github_app_launcher" in r.name]
assert launcher_records == []
```

---

### WR-08: Test suite has no coverage for the three states CR-01/CR-02/CR-03 break

**File:** `tests/test_aa4_github_app_launcher.py:88-96`, `:56-63`, `:272-286`

**Issue:** The suite is thorough over the reason vocabulary — all thirteen `PRIMARY_REASON_PRECEDENCE` codes are reachable from at least one test — but three seams are entirely unexercised, and those three are exactly where the BLOCKERs live:

1. **`credential_provider` never returns a non-dict.** The factory at `:88-89` always returns a dict literal; `raising_provider` at `:92-96` always raises. The `not isinstance(result, dict)` branch at `aa4_github_app_launcher.py:303-304` — the CR-02 defect — has zero coverage.
2. **`provenance` is never hostile.** `_build` at `:99-108` always injects `_provenance()`. The CR-03 defect has zero coverage, and the per-record schema validation at `:107` therefore never sees an invalid provenance block.
3. **Malformed state is only ever container-shaped.** `test_malformed_installation_state_is_named_distinctly:272-286` covers `repositories` as `str` and `permissions` as `list`, both caught by `isinstance`. No case has a well-typed container with malformed *elements* — the CR-01 defect.

Separately, `PHASE_FILES_OWNED` (`tests/test_aa4_launcher_purity.py:290-303`) plus the set-equality check at `:349` guarantees no *unlisted* fixture file exists on disk, but nothing ties a fixture to the `test_purity_assertion_rejects_known_violation` parametrize list at `:146-157`. A fixture added to both the directory and `PHASE_FILES_OWNED` but not to the parametrize list would be dead weight that the suite reports as fully accounted for.

**Fix:** Add the three missing cases (see CR-01/CR-02/CR-03 fixes), and close the fixture-reachability gap:

```python
def test_every_violator_fixture_is_exercised():
    exercised = {"clean_control"} | {
        case.values[0] for case in
        test_purity_assertion_rejects_known_violation.pytestmark[0].args[1]
    }
    on_disk = {p.stem for p in FIXTURES.glob("*.py")}
    assert on_disk == exercised
```

## Info

### IN-01: `identity` detail is absent from the envelope while the other three checks are present

**File:** `src/hayes_verify/aa4_github_app_launcher.py:396-406`

**Issue:** `envelope_detail` carries `scope`, `permissions`, and `credential` but no `identity`, even though `identity_detail` is computed at `:330`. On a `READY_STATIC` record the identity evidence therefore never appears — a consumer can see what scope and permissions were verified against but not what identity was. `binding` at `:397-402` carries the frozen constants, not the observed comparison.

**Fix:** Add `"identity": identity_detail` to `envelope_detail` for symmetry with the other three checks.

---

### IN-02: `_message` degrades silently when a code has no message

**File:** `src/hayes_verify/aa4_github_app_launcher.py:126-130`

**Issue:** A linear scan over a 13-entry tuple with a fallback returning the code itself. All thirteen precedence codes currently have messages, but a fourteenth code added to `PRIMARY_REASON_PRECEDENCE` without a `_MESSAGES` entry produces `{"code": "LAUNCH_X", "message": "LAUNCH_X"}` — schema-valid, test-passing, and useless to a human reading the sealed record.

**Fix:** Make `_MESSAGES` a `dict` and add a coverage test:

```python
def test_every_precedence_code_has_a_message():
    assert set(PRIMARY_REASON_PRECEDENCE) <= set(_MESSAGES)
```

---

### IN-03: `FORBIDDEN_CALLS` matches on bare name/attr — false positives, and one real dynamic-import mechanism uncovered

**File:** `tests/test_aa4_launcher_purity.py:128-131`

**Issue:** `fn = getattr(node.func, "id", None) or getattr(node.func, "attr", None)` matches on the final identifier only. Any method named `compile`, `open`, or `print` on any object is flagged (`re.compile(...)`, `path.open()`, `printer.print()`), and conversely `importlib.util.spec_from_file_location(...)` + `loader.exec_module(...)` — a genuine dynamic-import mechanism — is not in the set. The import allowlist catches the latter for `importlib` specifically, so this is a robustness gap rather than a live hole.

**Fix:** Add `spec_from_file_location` and `exec_module` to `FORBIDDEN_CALLS`, and note the attribute-name-only matching limitation in the module docstring.

---

### IN-04: Source reads use `utf-8` where the rest of the phase uses `utf-8-sig`

**File:** `tests/test_aa4_launcher_purity.py:116`, `:264`, `:354`

**Issue:** `import_closure`, `test_no_token_artifacts`, and `test_no_key_material_in_repository` read with `encoding="utf-8"`, while both schema loaders in the same phase (`tests/test_aa4_governed_result_schema.py:14`, `tests/test_aa4_github_app_launcher.py:52`) use `utf-8-sig` — the deliberate accommodation for BOM-prefixed files this repository's PowerShell tooling produces. No phase file currently carries a BOM (verified: launcher, purity test, and schema all start with non-BOM bytes), so this is latent, but a BOM introduced by `scripts/*.ps1` into any phase file would make `ast.parse` at `:116` raise a `SyntaxError`.

**Fix:** Use `encoding="utf-8-sig"` consistently across all three read sites.

---

### IN-05: `violator_dynamic_import.py` trips two analyser branches, not one

**File:** `tests/fixtures/aa4_purity/violator_dynamic_import.py:4`

**Issue:** The fixture set is otherwise well isolated — `violator_file_write.py` is a clean `FORBIDDEN_CALLS`-only isolate with no import at all, and `clean_control.py` is genuinely clean (imports only `__future__` and `typing`, no forbidden call sites). `violator_dynamic_import.py` differs: `import importlib` at `:4` is itself outside `ALLOWED_IMPORTS`, so the fixture produces *both* problem strings (`disallowed imports: ['importlib']; dynamic/IO call sites: [...import_module]`). The parametrized regex `"dynamic/IO call sites.*import_module"` at `tests/test_aa4_launcher_purity.py:153` still localizes correctly — deleting the `FORBIDDEN_CALLS` branch would break the match — so the non-vacuity proof holds. Noting it only because single-mechanism isolation is the stated design of this fixture set; `violator_transitive_first_party.py` is unavoidably two-mechanism (`hayes_verify` + `subprocess`) for the same reason.

**Fix:** No change required. If strict isolation is wanted, use `from importlib import import_module` in a `typing`-only module — though that still adds `importlib` to `tops`, so `violator_file_write.py` remains the only achievable pure-call isolate.

---

_Reviewed: 2026-08-28T00:00:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
