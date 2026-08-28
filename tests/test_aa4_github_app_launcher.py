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
    build_github_app_binding,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA = REPO_ROOT / "schemas" / "aa4_governed_result.schema.json"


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
