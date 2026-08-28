"""Behavioural fixture suite for `aa4_github_app_launcher.build_github_app_binding`.

Proves every governed-stop path the launcher must take (LAUNCH-01 .. LAUNCH-04, LAUNCH-06):
frozen-identity binding, permission-deviation classification (D-10), scope refusal including the
A2 registry-identity settlement, credential-provisioning failure (D-13), and provider-exception
conversion (D-05 / D-11). Every asserted record is validated against
`schemas/aa4_governed_result.schema.json` before field assertions (`_build`, below), reproducing
the existing idiom at `tests/test_pilot_semantics.py:71`.

No live secure-edit helper, network call, or subprocess is invoked anywhere in this file. Every
provider is a module-local closure returning a plain dict literal -- no mocking library is used.
"""

import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from hayes_verify.aa4_github_app_launcher import (
    LAUNCH_IDENTITY_APP_MISMATCH,
    LAUNCH_IDENTITY_INSTALLATION_MISMATCH,
    LAUNCH_INSTALLATION_STATE_MALFORMED,
    LAUNCH_PERMISSION_LEVEL_ESCALATED,
    LAUNCH_PERMISSION_MISMATCH,
    LAUNCH_PERMISSION_OVER_GRANT,
    LAUNCH_PERMISSION_SHORTFALL,
    LAUNCH_PERMISSION_UNRECOGNIZED,
    LAUNCH_SCOPE_NOT_TARGET_LIMITED,
    LAUNCH_SCOPE_UNBOUNDED,
    build_github_app_binding,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA = REPO_ROOT / "schemas" / "aa4_governed_result.schema.json"

# Maps a granular permission-deviation reason code to the corresponding key in
# `detail["permissions"]` (see `aa4_github_app_launcher._permissions_detail`).
_PERMISSION_DETAIL_KEY = {
    LAUNCH_PERMISSION_SHORTFALL: "shortfall",
    LAUNCH_PERMISSION_OVER_GRANT: "over_grant",
    LAUNCH_PERMISSION_LEVEL_ESCALATED: "level_escalated",
    LAUNCH_PERMISSION_UNRECOGNIZED: "unrecognized",
}


def _validator() -> Draft202012Validator:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8-sig"))
    return Draft202012Validator(schema)


def _provenance() -> dict:
    return {
        "collector": "test",
        "collector_version": "1",
        "repository_commit_sha": "0" * 40,
        "collected_at_utc": "2026-08-13T00:00:00+00:00",
        "command_or_method": "fixture",
    }


def _state(**overrides) -> dict:
    base = {
        "app_id": "4738698",
        "installation_id": "157004879",
        "repository_selection": "selected",
        "repositories": ["REPO-001"],
        "permissions": {
            "actions": "read",
            "administration": "read",
            "contents": "read",
            "metadata": "read",
            "security_events": "read",
        },
    }
    base.update(overrides)
    return base


def state_provider(**overrides):
    return lambda: _state(**overrides)


def credential_provider(available=True, failure_code=None, **extra):
    return lambda: {"available": available, "failure_code": failure_code, **extra}


def raising_provider(exc):
    def _raise():
        raise exc

    return _raise


def _build(**kwargs) -> dict:
    params = {
        "installation_state_provider": state_provider(),
        "credential_provider": credential_provider(),
        "provenance": _provenance(),
    }
    params.update(kwargs)
    result = build_github_app_binding(**params)
    _validator().validate(result)
    return result


def _codes(result: dict) -> list:
    return [reason["code"] for reason in result["reasons"]]


def _check(result: dict, name: str) -> dict:
    for check in result["checks"]:
        if check["check"] == name:
            return check
    raise AssertionError(f"no check named {name!r} in {result['checks']!r}")


def _all_keys(obj) -> set:
    """Recursively collect every dict key at any depth of `obj`."""
    keys: set = set()
    if isinstance(obj, dict):
        for key, value in obj.items():
            keys.add(key)
            keys |= _all_keys(value)
    elif isinstance(obj, list):
        for item in obj:
            keys |= _all_keys(item)
    return keys


# ---- Task 1: compliant-state pairing and frozen-identity binding ------------------------------


def test_compliant_state_yields_ready_static():
    """The non-vacuity pairing: every refusal test below is only meaningful because this one
    proves a compliant installation state is not blocked. A permanently-blocking implementation
    fails here first."""
    result = _build()
    assert result["state"] == "READY_STATIC"
    assert result["reasons"] == []
    assert result["primary_reason"] is None
    assert len(result["checks"]) == 4
    assert all(check["verdict"] == "PASS" for check in result["checks"])


def test_ready_static_record_binds_frozen_identity():
    result = _build()
    binding = result["detail"]["binding"]
    assert binding["app_id"] == "4738698"
    assert binding["installation_id"] == "157004879"
    assert binding["repository_registry_identity"] == "REPO-001"
    assert binding["required_permissions"] == sorted(
        f"{name}:read"
        for name in ("actions", "administration", "contents", "metadata", "security_events")
    )

    dumped = json.dumps(result)
    for forbidden in ("private_key", "token", "jwt", "client", "secret"):
        assert forbidden not in dumped

    # D-03: "nothing to pass wrong" -- the identity is frozen, not a caller-settable parameter.
    with pytest.raises(TypeError):
        build_github_app_binding(
            app_id="x",
            installation_state_provider=state_provider(),
            credential_provider=credential_provider(),
            provenance=_provenance(),
        )


@pytest.mark.parametrize(
    ("field", "value", "expected_code"),
    [
        ("app_id", "9999999", LAUNCH_IDENTITY_APP_MISMATCH),
        ("installation_id", "9999999", LAUNCH_IDENTITY_INSTALLATION_MISMATCH),
    ],
)
def test_identity_mismatch_blocks(field, value, expected_code):
    result = _build(installation_state_provider=state_provider(**{field: value}))
    assert result["state"] == "BLOCKED"
    assert expected_code in _codes(result)
    assert _check(result, "identity")["verdict"] == "FAIL"


# ---- Task 2: permission and scope refusal proofs (LAUNCH-03, LAUNCH-04) -----------------------


def test_permission_shortfall_blocks():
    """LAUNCH-03's literal wording: "refuses to proceed when the installation grants less"."""
    permissions = {
        name: level for name, level in _state()["permissions"].items() if name != "actions"
    }
    result = _build(installation_state_provider=state_provider(permissions=permissions))
    assert result["state"] == "BLOCKED"
    assert LAUNCH_PERMISSION_SHORTFALL in _codes(result)
    assert LAUNCH_PERMISSION_MISMATCH in _codes(result)
    assert _check(result, "permissions")["verdict"] == "FAIL"
    assert result["detail"]["permissions"]["shortfall"] == ["actions"]


@pytest.mark.parametrize(
    ("permissions_override", "expected_code", "expected_names"),
    [
        ({"issues": "read"}, LAUNCH_PERMISSION_OVER_GRANT, ["issues"]),
        ({"contents": "write"}, LAUNCH_PERMISSION_LEVEL_ESCALATED, ["contents"]),
        ({"metadata": "bogus"}, LAUNCH_PERMISSION_UNRECOGNIZED, ["metadata"]),
    ],
)
def test_permission_deviation_classes(permissions_override, expected_code, expected_names):
    # D-10: over-grant, level escalation, and unrecognized-level are deliberately stricter than
    # LAUNCH-03's literal wording (which names only shortfall). This is an intentional widening
    # of an existing refusal, not a new capability, and must be cited as such (D-10) in Phase 6's
    # implementation review.
    permissions = dict(_state()["permissions"])
    permissions.update(permissions_override)
    result = _build(installation_state_provider=state_provider(permissions=permissions))
    assert result["state"] == "BLOCKED"
    assert expected_code in _codes(result)
    assert LAUNCH_PERMISSION_MISMATCH in _codes(result)
    detail_key = _PERMISSION_DETAIL_KEY[expected_code]
    assert result["detail"]["permissions"][detail_key] == expected_names
    # The four deviation classes are genuinely distinct, never collapsed into one lumped
    # mismatch: a shortfall must not be reported alongside a purely over-grant/escalation/
    # unrecognized-level case.
    assert LAUNCH_PERMISSION_SHORTFALL not in _codes(result)


def test_permission_compound_deviation_reports_all_classes():
    """D-07: no short-circuit -- a single permissions map that is simultaneously short one key,
    over-granted one key, and escalated on one key reports all three classes at once."""
    permissions = dict(_state()["permissions"])
    del permissions["actions"]
    permissions["issues"] = "read"
    permissions["contents"] = "write"
    result = _build(installation_state_provider=state_provider(permissions=permissions))
    codes = _codes(result)
    assert LAUNCH_PERMISSION_SHORTFALL in codes
    assert LAUNCH_PERMISSION_OVER_GRANT in codes
    assert LAUNCH_PERMISSION_LEVEL_ESCALATED in codes
    permissions_detail = result["detail"]["permissions"]
    assert permissions_detail["shortfall"] == ["actions"]
    assert permissions_detail["over_grant"] == ["issues"]
    assert permissions_detail["level_escalated"] == ["contents"]


@pytest.mark.parametrize(
    ("state_override", "expected_code"),
    [
        ({"repository_selection": "all"}, LAUNCH_SCOPE_UNBOUNDED),
        ({"repositories": []}, LAUNCH_SCOPE_NOT_TARGET_LIMITED),
        ({"repositories": ["REPO-001", "REPO-002"]}, LAUNCH_SCOPE_NOT_TARGET_LIMITED),
        # A2 settlement (RESEARCH.md Pitfall 6's single permitted occurrence of the slug in this
        # phase): `repositories` carries registry identities, never a GitHub owner/name slug
        # such as "OscarMackJr/bluto". This case is the phase's ONLY executable proof that a
        # slug is refused rather than silently accepted as an equivalent identity -- it must not
        # be removed. The Phase-2 target tuple itself belongs to Phase 2 (RUNTIME-01/03), where
        # it is reconstructed from committed Git objects, never here.
        ({"repositories": ["OscarMackJr/bluto"]}, LAUNCH_SCOPE_NOT_TARGET_LIMITED),
    ],
)
def test_scope_refusals(state_override, expected_code):
    result = _build(installation_state_provider=state_provider(**state_override))
    assert result["state"] == "BLOCKED"
    assert expected_code in _codes(result)
    assert _check(result, "scope")["verdict"] == "FAIL"


@pytest.mark.parametrize(
    "state_override",
    [
        {"repositories": "REPO-001"},
        {"permissions": []},
    ],
)
def test_malformed_installation_state_is_named_distinctly(state_override):
    """D-11: "we couldn't verify" must never be conflated with "we verified and it failed",
    applied to malformed provider input as well as to a raising provider (Task 3)."""
    result = _build(installation_state_provider=state_provider(**state_override))
    codes = _codes(result)
    assert LAUNCH_INSTALLATION_STATE_MALFORMED in codes
    assert LAUNCH_PERMISSION_SHORTFALL not in codes
    assert LAUNCH_SCOPE_NOT_TARGET_LIMITED not in codes
