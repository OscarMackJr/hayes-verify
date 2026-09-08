"""AA4 GitHub App launcher: a pure, frozen, network-incapable binding constructor.

Builds a governed binding-readiness record for GitHub App APP_ID / INSTALLATION_ID against
REPOSITORY_REGISTRY_IDENTITY. The record is a descriptor, never a client: there is no HTTP
capability in this module to construct a client with (D-01/D-02). `READY_STATIC` is an
explicitly non-authorizing verdict -- it means the binding is constructible and every
precondition verified under static mode, never an authorization to connect (D-06).

Deliberate departures a reviewer must not read as oversights:
    - No helper reaches GitHub. Every other GitHub-touching module in this repository shells
      out to the `gh` CLI (see `pilots/github_collectors.py`); this module has no equivalent,
      by design.
    - No governance condition raises. Unlike other modules in this engine, every outcome --
      including every failure -- is a returned dict so a downstream sealing step can capture
      it (D-05).
    - `Protocol`, `Final`, and `frozenset` module constants are first used in this codebase
      here. They are a deliberate strengthening over the mutable module-level constant table
      elsewhere in the engine, not an inconsistency.
"""

from __future__ import annotations

from typing import Final, Protocol

MODULE_NAME: Final[str] = "aa4_github_app_launcher"
SCHEMA_VERSION: Final[str] = "1.0.0"
MODE: Final[str] = "STATIC"

# The four check names, in the order build_github_app_binding emits them. Each is a member of
# schemas/aa4_governed_result.schema.json's $defs.check.properties.check.enum. Plan 14-05 (V1-03 /
# W2) added this constant so Phase 1's emitted names are derived rather than hand-listed, matching
# aa4_real_evidence.py:48 and aa4_run_orchestration.py:60 (the same discipline, aliased there
# instead of a fresh literal).
CHECK_NAMES: Final[tuple[str, ...]] = (
    "identity",
    "scope",
    "permissions",
    "credential",
)

APP_ID: Final[str] = "4738698"
INSTALLATION_ID: Final[str] = "157004879"
REPOSITORY_REGISTRY_IDENTITY: Final[str] = "REPO-001"

REQUIRED_PERMISSIONS: Final[frozenset[tuple[str, str]]] = frozenset(
    {
        ("actions", "read"),
        ("administration", "read"),
        ("contents", "read"),
        ("metadata", "read"),
        ("security_events", "read"),
    }
)
REQUIRED_PERMISSION_KEYS: Final[frozenset[str]] = frozenset(
    name for name, _level in REQUIRED_PERMISSIONS
)
REQUIRED_PERMISSION_NAMES: Final[tuple[str, ...]] = tuple(
    sorted(f"{name}:{level}" for name, level in REQUIRED_PERMISSIONS)
)
RECOGNIZED_PERMISSION_LEVELS: Final[frozenset[str]] = frozenset({"read", "write", "admin"})
DPAPI_BAD_KEY_STATE_CODE: Final[str] = "0x8009000B"

# Reason vocabulary (D-16): module-owned, LAUNCH_-prefixed, frozen. Each value equals its name.
LAUNCH_IDENTITY_APP_MISMATCH: Final[str] = "LAUNCH_IDENTITY_APP_MISMATCH"
LAUNCH_IDENTITY_INSTALLATION_MISMATCH: Final[str] = "LAUNCH_IDENTITY_INSTALLATION_MISMATCH"
LAUNCH_SCOPE_UNBOUNDED: Final[str] = "LAUNCH_SCOPE_UNBOUNDED"
LAUNCH_SCOPE_NOT_TARGET_LIMITED: Final[str] = "LAUNCH_SCOPE_NOT_TARGET_LIMITED"
LAUNCH_PERMISSION_MISMATCH: Final[str] = "LAUNCH_PERMISSION_MISMATCH"
LAUNCH_PERMISSION_SHORTFALL: Final[str] = "LAUNCH_PERMISSION_SHORTFALL"
LAUNCH_PERMISSION_OVER_GRANT: Final[str] = "LAUNCH_PERMISSION_OVER_GRANT"
LAUNCH_PERMISSION_LEVEL_ESCALATED: Final[str] = "LAUNCH_PERMISSION_LEVEL_ESCALATED"
LAUNCH_PERMISSION_UNRECOGNIZED: Final[str] = "LAUNCH_PERMISSION_UNRECOGNIZED"
LAUNCH_INSTALLATION_STATE_UNAVAILABLE: Final[str] = "LAUNCH_INSTALLATION_STATE_UNAVAILABLE"
LAUNCH_INSTALLATION_STATE_MALFORMED: Final[str] = "LAUNCH_INSTALLATION_STATE_MALFORMED"
LAUNCH_CREDENTIAL_PROVIDER_UNAVAILABLE: Final[str] = "LAUNCH_CREDENTIAL_PROVIDER_UNAVAILABLE"
# CR-02: the credential seam's own "returned a malformed verdict" code -- distinct from
# LAUNCH_INSTALLATION_STATE_MALFORMED (D-11: distinctly name each "could not verify" seam).
LAUNCH_CREDENTIAL_VERDICT_MALFORMED: Final[str] = "LAUNCH_CREDENTIAL_VERDICT_MALFORMED"
LAUNCH_CREDENTIAL_PROVISIONING_FAILED: Final[str] = "LAUNCH_CREDENTIAL_PROVISIONING_FAILED"
# CR-03: the caller-supplied `provenance` argument's own "could not be trusted as given" code --
# a non-dict, or a dict whose values are not string/null, must never raise and must never be
# copied verbatim into a record that fails this phase's own schema.
LAUNCH_PROVENANCE_MALFORMED: Final[str] = "LAUNCH_PROVENANCE_MALFORMED"

# Precedence for `primary_reason` (D-07). The first three entries are "we could not verify" and
# outrank every "we verified and it failed" code below them (D-11). Within the remainder the
# order is identity, scope, permissions, credential -- broadest binding error first.
PRIMARY_REASON_PRECEDENCE: Final[tuple[str, ...]] = (
    LAUNCH_INSTALLATION_STATE_UNAVAILABLE,
    LAUNCH_CREDENTIAL_PROVIDER_UNAVAILABLE,
    LAUNCH_CREDENTIAL_VERDICT_MALFORMED,
    LAUNCH_INSTALLATION_STATE_MALFORMED,
    LAUNCH_PROVENANCE_MALFORMED,
    LAUNCH_IDENTITY_APP_MISMATCH,
    LAUNCH_IDENTITY_INSTALLATION_MISMATCH,
    LAUNCH_SCOPE_UNBOUNDED,
    LAUNCH_SCOPE_NOT_TARGET_LIMITED,
    LAUNCH_PERMISSION_MISMATCH,
    LAUNCH_PERMISSION_SHORTFALL,
    LAUNCH_PERMISSION_OVER_GRANT,
    LAUNCH_PERMISSION_LEVEL_ESCALATED,
    LAUNCH_PERMISSION_UNRECOGNIZED,
    LAUNCH_CREDENTIAL_PROVISIONING_FAILED,
)

_MESSAGES: Final[tuple[tuple[str, str], ...]] = (
    (LAUNCH_IDENTITY_APP_MISMATCH, "Reported app_id does not match the frozen APP_ID."),
    (
        LAUNCH_IDENTITY_INSTALLATION_MISMATCH,
        "Reported installation_id does not match the frozen INSTALLATION_ID.",
    ),
    (LAUNCH_SCOPE_UNBOUNDED, "repository_selection is not limited to selected repositories."),
    (
        LAUNCH_SCOPE_NOT_TARGET_LIMITED,
        "repositories is not limited to exactly REPOSITORY_REGISTRY_IDENTITY.",
    ),
    (LAUNCH_PERMISSION_MISMATCH, "Granted permissions deviate from REQUIRED_PERMISSIONS."),
    (LAUNCH_PERMISSION_SHORTFALL, "One or more required permissions are missing."),
    (
        LAUNCH_PERMISSION_OVER_GRANT,
        "One or more permissions are granted beyond the required set.",
    ),
    (
        LAUNCH_PERMISSION_LEVEL_ESCALATED,
        "One or more required permissions are granted at a higher level than required.",
    ),
    (
        LAUNCH_PERMISSION_UNRECOGNIZED,
        "One or more granted permission levels are not recognized.",
    ),
    (
        LAUNCH_INSTALLATION_STATE_UNAVAILABLE,
        "installation_state_provider raised instead of returning a state dict.",
    ),
    (
        LAUNCH_INSTALLATION_STATE_MALFORMED,
        "installation_state_provider returned a malformed state dict.",
    ),
    (
        LAUNCH_CREDENTIAL_PROVIDER_UNAVAILABLE,
        "credential_provider raised instead of returning a verdict dict.",
    ),
    (
        LAUNCH_CREDENTIAL_VERDICT_MALFORMED,
        "credential_provider returned a malformed verdict dict.",
    ),
    (
        LAUNCH_CREDENTIAL_PROVISIONING_FAILED,
        "credential_provider reported the credential is not available.",
    ),
    (
        LAUNCH_PROVENANCE_MALFORMED,
        "provenance is not a dict of string/null fields.",
    ),
)


def _message(code: str) -> str:
    for known_code, text in _MESSAGES:
        if known_code == code:
            return text
    return code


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


_LEVEL_RANK: Final[dict[str, int]] = {"read": 0, "write": 1, "admin": 2}


def _classify_permissions(granted: dict) -> dict[str, list[str]] | None:
    # CR-01/D-05: validate element shapes before any hash lookup or sort -- a provider-supplied
    # unhashable level (e.g. a list) or a heterogeneous key type would otherwise raise TypeError
    # straight out of this function, breaking the never-raise invariant.
    if not all(isinstance(key, str) and isinstance(value, str) for key, value in granted.items()):
        return None

    required = dict(REQUIRED_PERMISSIONS)

    shortfall = [name for name in REQUIRED_PERMISSION_KEYS if name not in granted]
    over_grant = [name for name in granted if name not in REQUIRED_PERMISSION_KEYS]

    level_escalated = []
    unrecognized = []
    for name in REQUIRED_PERMISSION_KEYS:
        if name not in granted:
            continue
        level = granted[name]
        if level not in RECOGNIZED_PERMISSION_LEVELS:
            unrecognized.append(name)
        elif _LEVEL_RANK[level] > _LEVEL_RANK[required[name]]:
            level_escalated.append(name)

    return {
        LAUNCH_PERMISSION_SHORTFALL: sorted(shortfall),
        LAUNCH_PERMISSION_OVER_GRANT: sorted(over_grant),
        LAUNCH_PERMISSION_LEVEL_ESCALATED: sorted(level_escalated),
        LAUNCH_PERMISSION_UNRECOGNIZED: sorted(unrecognized),
    }


def _permissions_detail(
    shortfall: list[str],
    over_grant: list[str],
    level_escalated: list[str],
    unrecognized: list[str],
) -> dict:
    return {
        "required_permissions": list(REQUIRED_PERMISSION_NAMES),
        "shortfall": shortfall,
        "over_grant": over_grant,
        "level_escalated": level_escalated,
        "unrecognized": unrecognized,
    }


def _check_identity(state: dict) -> tuple[list[str], dict]:
    app_matches = state.get("app_id") == APP_ID
    installation_matches = state.get("installation_id") == INSTALLATION_ID

    codes = []
    if not app_matches:
        codes.append(LAUNCH_IDENTITY_APP_MISMATCH)
    if not installation_matches:
        codes.append(LAUNCH_IDENTITY_INSTALLATION_MISMATCH)

    detail = {
        "expected_app_id": APP_ID,
        "app_id_matches": app_matches,
        "expected_installation_id": INSTALLATION_ID,
        "installation_id_matches": installation_matches,
    }
    return codes, detail


def _check_scope(state: dict) -> tuple[list[str], dict]:
    repository_selection = state.get("repository_selection")
    repositories = state.get("repositories")

    # CR-01/D-05: element types must be validated before any sort, on EVERY branch -- including
    # the repository_selection != "selected" branch, which previously sorted `repositories`
    # before the isinstance guard below ever ran, raising on heterogeneous element types.
    repositories_valid = isinstance(repositories, list) and all(
        isinstance(entry, str) for entry in repositories
    )
    if not repositories_valid:
        detail = {
            "repository_selection": (
                repository_selection if isinstance(repository_selection, str) else None
            ),
            "repositories": [],
        }
        return [LAUNCH_INSTALLATION_STATE_MALFORMED], detail

    if repository_selection != "selected":
        detail = {
            "repository_selection": repository_selection,
            "repositories": sorted(repositories),
        }
        return [LAUNCH_SCOPE_UNBOUNDED], detail

    sorted_repositories = sorted(repositories)
    detail = {"repository_selection": repository_selection, "repositories": sorted_repositories}

    if sorted_repositories != [REPOSITORY_REGISTRY_IDENTITY]:
        return [LAUNCH_SCOPE_NOT_TARGET_LIMITED], detail
    return [], detail


def _check_permissions(state: dict) -> tuple[list[str], dict]:
    permissions = state.get("permissions")

    if not isinstance(permissions, dict):
        return [LAUNCH_INSTALLATION_STATE_MALFORMED], _permissions_detail([], [], [], [])

    classified = _classify_permissions(permissions)
    if classified is None:
        return [LAUNCH_INSTALLATION_STATE_MALFORMED], _permissions_detail([], [], [], [])

    detail = _permissions_detail(
        classified[LAUNCH_PERMISSION_SHORTFALL],
        classified[LAUNCH_PERMISSION_OVER_GRANT],
        classified[LAUNCH_PERMISSION_LEVEL_ESCALATED],
        classified[LAUNCH_PERMISSION_UNRECOGNIZED],
    )

    if not any(classified.values()):
        return [], detail

    codes = [LAUNCH_PERMISSION_MISMATCH]
    codes.extend(code for code in PRIMARY_REASON_PRECEDENCE if classified.get(code))
    return codes, detail


def _check_credential(verdict: dict) -> tuple[list[str], dict]:
    available = verdict.get("available")

    # Finding A (01-INSPECTION-RECOMMENDATION.md) / D-11: `available` is the decisive field, and
    # anything that is not a genuine bool means the provider did not report a verdict this module
    # can act on. That is a "could not verify" condition, not a verified provisioning failure.
    # Recording it as the latter stated a falsehood in the record ("credential_provider reported
    # the credential is not available" when it reported something unparseable) AND demoted the
    # condition to the last entry of PRIMARY_REASON_PRECEDENCE, below every verified-and-failed
    # code -- inverting the ordering D-11 exists to guarantee. `isinstance(..., bool)` is required
    # rather than a truthiness test: `1`/`"yes"` are not verdicts.
    if not isinstance(available, bool):
        detail = {
            "available": None,
            "provider_failure_code": None,
            "recognized_failure": False,
            "provider_available_type": type(available).__name__,
        }
        return [LAUNCH_CREDENTIAL_VERDICT_MALFORMED], detail

    if available:
        return [], {"available": True}

    # `available is False` is a genuine, verified provisioning failure. An unusable `failure_code`
    # does not demote it -- the decisive field parsed, so the failure is known; only the code is
    # missing, which `provider_failure_code: None` records honestly.
    failure_code = verdict.get("failure_code")
    provider_failure_code = failure_code if isinstance(failure_code, str) else None
    detail = {
        "available": False,
        "provider_failure_code": provider_failure_code,
        "recognized_failure": provider_failure_code == DPAPI_BAD_KEY_STATE_CODE,
    }
    return [LAUNCH_CREDENTIAL_PROVISIONING_FAILED], detail


_PROVENANCE_KEYS: Final[tuple[str, ...]] = (
    "collector",
    "collector_version",
    "repository_commit_sha",
    "collected_at_utc",
    "command_or_method",
)


def _validate_provenance(provenance: object) -> tuple[dict, str | None]:
    """Coerce `provenance` into a schema-conformant detail dict; never raise regardless of its
    shape (D-05/CR-03), and never let a non-string, non-null value survive into the envelope --
    `schemas/aa4_governed_result.schema.json` types every provenance field as ["string", "null"].
    """
    if not isinstance(provenance, dict):
        return {key: None for key in _PROVENANCE_KEYS}, LAUNCH_PROVENANCE_MALFORMED

    raw = {key: provenance.get(key) for key in _PROVENANCE_KEYS}
    if all(value is None or isinstance(value, str) for value in raw.values()):
        return raw, None

    coerced = {key: value if isinstance(value, str) else None for key, value in raw.items()}
    return coerced, LAUNCH_PROVENANCE_MALFORMED


def _call_state_provider(provider: InstallationStateProvider) -> tuple[dict, str | None]:
    try:
        result = provider()
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return (
            {"provider_exception_type": type(exc).__name__},
            LAUNCH_INSTALLATION_STATE_UNAVAILABLE,
        )
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}, LAUNCH_INSTALLATION_STATE_MALFORMED
    return result, None


def _call_credential_provider(provider: CredentialProvider) -> tuple[dict, str | None]:
    try:
        result = provider()
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return (
            {"provider_exception_type": type(exc).__name__},
            LAUNCH_CREDENTIAL_PROVIDER_UNAVAILABLE,
        )
    if not isinstance(result, dict):
        # CR-02(a): this is the credential seam, not the installation-state seam -- name it with
        # the credential-specific code so a "could not verify" record never misattributes which
        # provider misbehaved (D-11).
        return {"provider_result_type": type(result).__name__}, LAUNCH_CREDENTIAL_VERDICT_MALFORMED
    return result, None


def build_github_app_binding(
    *,
    installation_state_provider: InstallationStateProvider,
    credential_provider: CredentialProvider,
    provenance: object,
) -> dict:
    state_result, state_failure_code = _call_state_provider(installation_state_provider)
    credential_result, credential_failure_code = _call_credential_provider(credential_provider)
    provenance_detail, provenance_failure_code = _validate_provenance(provenance)

    if state_failure_code is not None:
        identity_codes: list[str] = [state_failure_code]
        identity_detail: dict = {
            "expected_app_id": APP_ID,
            "app_id_matches": False,
            "expected_installation_id": INSTALLATION_ID,
            "installation_id_matches": False,
        }
        scope_codes: list[str] = [state_failure_code]
        scope_detail: dict = {"repository_selection": None, "repositories": []}
        permissions_codes: list[str] = [state_failure_code]
        permissions_detail: dict = _permissions_detail([], [], [], [])
    else:
        identity_codes, identity_detail = _check_identity(state_result)
        scope_codes, scope_detail = _check_scope(state_result)
        permissions_codes, permissions_detail = _check_permissions(state_result)

    if credential_failure_code is not None:
        credential_codes: list[str] = [credential_failure_code]
        credential_detail: dict = {
            "available": False,
            "provider_failure_code": None,
            "recognized_failure": False,
        }
    else:
        credential_codes, credential_detail = _check_credential(credential_result)

    checks = [
        {
            "check": check_name,
            "verdict": "PASS" if not codes else "FAIL",
            "reason_codes": codes,
        }
        for check_name, codes in zip(
            CHECK_NAMES,
            (identity_codes, scope_codes, permissions_codes, credential_codes),
            strict=True,
        )
    ]

    # CR-02(b)/D-11: reason detail is additive, never last-write-wins. A code shared by more than
    # one seam (e.g. scope and permissions both malformed) keeps every contributing check's
    # evidence, keyed by the check name that produced it, instead of the second detail silently
    # replacing the first.
    detail_by_code: dict[str, dict] = {}

    def _merge_detail(code: str, check_name: str, check_detail: dict) -> None:
        detail_by_code.setdefault(code, {}).setdefault(check_name, check_detail)

    for code in identity_codes:
        _merge_detail(code, "identity", identity_detail)
    for code in scope_codes:
        _merge_detail(code, "scope", scope_detail)
    for code in permissions_codes:
        _merge_detail(code, "permissions", permissions_detail)
    for code in credential_codes:
        _merge_detail(code, "credential", credential_detail)
    # A provider failure/malformation is additionally evidenced by the raw exception/result-type
    # detail, kept alongside -- never instead of -- the per-check placeholders above (D-11).
    if state_failure_code is not None:
        _merge_detail(state_failure_code, "provider", state_result)
    if credential_failure_code is not None:
        _merge_detail(credential_failure_code, "provider", credential_result)
    if provenance_failure_code is not None:
        _merge_detail(provenance_failure_code, "provenance", provenance_detail)

    present_codes = (
        set(identity_codes) | set(scope_codes) | set(permissions_codes) | set(credential_codes)
    )
    if provenance_failure_code is not None:
        present_codes = present_codes | {provenance_failure_code}
    reasons = [
        {"code": code, "message": _message(code), "detail": detail_by_code[code]}
        for code in PRIMARY_REASON_PRECEDENCE
        if code in present_codes
    ]

    primary_reason = reasons[0]["code"] if reasons else None
    # READY_STATIC means the binding is constructible and all preconditions verified under
    # static mode -- it is explicitly not an authorization to connect (D-06).
    governed_state = "READY_STATIC" if not reasons else "BLOCKED"

    envelope_detail = {
        "binding": {
            "app_id": APP_ID,
            "installation_id": INSTALLATION_ID,
            "repository_registry_identity": REPOSITORY_REGISTRY_IDENTITY,
            "required_permissions": list(REQUIRED_PERMISSION_NAMES),
        },
        "scope": scope_detail,
        "permissions": permissions_detail,
        "credential": credential_detail,
    }

    return {
        "schema_version": SCHEMA_VERSION,
        "module": MODULE_NAME,
        "mode": MODE,
        "state": governed_state,
        "reasons": reasons,
        "primary_reason": primary_reason,
        "checks": checks,
        "provenance": provenance_detail,
        "detail": envelope_detail,
    }
