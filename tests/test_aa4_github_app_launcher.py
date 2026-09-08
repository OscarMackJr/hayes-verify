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

from hayes_verify import aa4_github_app_launcher as module
from hayes_verify.aa4_github_app_launcher import (
    LAUNCH_CREDENTIAL_PROVIDER_UNAVAILABLE,
    LAUNCH_CREDENTIAL_PROVISIONING_FAILED,
    LAUNCH_CREDENTIAL_VERDICT_MALFORMED,
    LAUNCH_IDENTITY_APP_MISMATCH,
    LAUNCH_IDENTITY_INSTALLATION_MISMATCH,
    LAUNCH_INSTALLATION_STATE_MALFORMED,
    LAUNCH_INSTALLATION_STATE_UNAVAILABLE,
    LAUNCH_PERMISSION_LEVEL_ESCALATED,
    LAUNCH_PERMISSION_MISMATCH,
    LAUNCH_PERMISSION_OVER_GRANT,
    LAUNCH_PERMISSION_SHORTFALL,
    LAUNCH_PERMISSION_UNRECOGNIZED,
    LAUNCH_PROVENANCE_MALFORMED,
    LAUNCH_SCOPE_NOT_TARGET_LIMITED,
    LAUNCH_SCOPE_UNBOUNDED,
    PRIMARY_REASON_PRECEDENCE,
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


def _governed_schema() -> dict:
    return json.loads(SCHEMA.read_text(encoding="utf-8-sig"))


def _validator() -> Draft202012Validator:
    return Draft202012Validator(_governed_schema())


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


@pytest.mark.parametrize(
    "state_override",
    [
        # An unhashable permission level: `level not in RECOGNIZED_PERMISSION_LEVELS` raises
        # TypeError on a list value if consumed by a bare hash lookup.
        {
            "permissions": {
                "actions": "read",
                "administration": "read",
                "contents": ["read"],
                "metadata": "read",
                "security_events": "read",
            }
        },
        # Heterogeneous element types inside a well-typed `repositories` list: `sorted()` raises
        # TypeError comparing str to int if consumed by a bare sort.
        {"repositories": [1, "REPO-001"]},
        # The same unsortable list, but on the repository_selection != "selected" branch, where
        # the sort previously ran BEFORE the isinstance guard.
        {"repository_selection": "all", "repositories": [1, "x"]},
        # A heterogeneous-key permissions dict: `over_grant` sorts provider-supplied dict keys.
        {"permissions": {1: "read", "actions": "read"}},
    ],
)
def test_malformed_installation_state_elements_never_raise(state_override):
    """CR-01 regression (D-05): malformed *elements* inside an otherwise well-typed container --
    an unhashable permission level, heterogeneous dict keys, or unsortable repository entries --
    must never raise. Every one of these previously propagated a bare TypeError straight out of
    build_github_app_binding; each must now route to a governed BLOCKED record instead."""
    result = _build(installation_state_provider=state_provider(**state_override))
    assert isinstance(result, dict)
    assert result["state"] == "BLOCKED"
    assert LAUNCH_INSTALLATION_STATE_MALFORMED in _codes(result)


# ---- Task 3: credential, provider-failure, and precedence proofs (LAUNCH-06, D-05/D-07/D-11) --


def test_dpapi_failure_blocks():
    """Simulated DPAPI 0x8009000B (handoff.md:26) blocks with a named reason and no
    unauthenticated fallback. No live secure-edit helper is invoked -- this is fixture input."""
    result = _build(
        credential_provider=credential_provider(available=False, failure_code="0x8009000B")
    )
    assert result["state"] == "BLOCKED"
    assert result["primary_reason"] == LAUNCH_CREDENTIAL_PROVISIONING_FAILED
    assert _check(result, "credential")["verdict"] == "FAIL"
    credential_detail = result["detail"]["credential"]
    assert credential_detail["provider_failure_code"] == "0x8009000B"
    assert credential_detail["recognized_failure"] is True
    assert credential_detail["available"] is False

    # Record-level half of "governed BLOCKED rather than falling back to an unauthenticated
    # client" (the capability-level half is the import allowlist proved in plan 01-05).
    forbidden_keys = {"client", "token", "jwt", "private_key", "credential_path"}
    assert _all_keys(result) & forbidden_keys == set()


@pytest.mark.parametrize(
    "failure_code",
    ["0x8009000B", "HELPER_NOT_CONFIGURED", "E_UNEXPECTED", None, ""],
)
def test_all_failure_codes_block_identically(failure_code):
    """D-13: no DPAPI-specific control flow -- recognition affects only the `recognized_failure`
    naming flag, never the blocking behavior itself."""
    result = _build(
        credential_provider=credential_provider(available=False, failure_code=failure_code)
    )
    assert result["state"] == "BLOCKED"
    assert result["primary_reason"] == LAUNCH_CREDENTIAL_PROVISIONING_FAILED
    assert result["checks"] == [
        {"check": "identity", "verdict": "PASS", "reason_codes": []},
        {"check": "scope", "verdict": "PASS", "reason_codes": []},
        {"check": "permissions", "verdict": "PASS", "reason_codes": []},
        {
            "check": "credential",
            "verdict": "FAIL",
            "reason_codes": [LAUNCH_CREDENTIAL_PROVISIONING_FAILED],
        },
    ]
    credential_detail = result["detail"]["credential"]
    assert credential_detail["recognized_failure"] is (failure_code == "0x8009000B")
    if isinstance(failure_code, str):
        assert credential_detail["provider_failure_code"] == failure_code
    else:
        assert credential_detail["provider_failure_code"] is None


def test_credential_extra_fields_are_never_copied():
    """D-12: the launcher reads exactly `available` and `failure_code`; a provider dict carrying
    extra keys must never be wholesale-copied into the record."""
    result = _build(
        credential_provider=credential_provider(
            available=True,
            private_key_pem="SECRET-pem",
            secret_path="SECRET-path",
            token="SECRET-token",
            client_secret="SECRET-client",
        )
    )
    assert "SECRET-" not in json.dumps(result)


@pytest.mark.parametrize("seam", ["installation_state_provider", "credential_provider"])
def test_provider_exception_is_converted(seam):
    """D-05: a provider exception must never propagate -- it converts to a governed BLOCKED dict.
    D-11: "we couldn't verify" (a raising provider) must never be recorded as "it was
    under-granted"/"provider answered unavailable" -- each is distinctly named."""
    if seam == "installation_state_provider":
        result = _build(
            installation_state_provider=raising_provider(RuntimeError("SECRET-state-exc"))
        )
        assert isinstance(result, dict)
        assert result["primary_reason"] == LAUNCH_INSTALLATION_STATE_UNAVAILABLE
        assert LAUNCH_PERMISSION_SHORTFALL not in _codes(result)
        for name in ("identity", "scope", "permissions"):
            assert _check(result, name)["verdict"] == "FAIL"
        assert "SECRET-" not in json.dumps(result)
    else:
        result = _build(credential_provider=raising_provider(RuntimeError("SECRET-cred-exc")))
        codes = _codes(result)
        assert LAUNCH_CREDENTIAL_PROVIDER_UNAVAILABLE in codes
        assert LAUNCH_CREDENTIAL_PROVISIONING_FAILED not in codes
        assert "SECRET-" not in json.dumps(result)


def test_all_failures_reported():
    """D-07 / D-17: no short-circuit, and every check's verdict is recorded -- a compound
    failure across identity, scope, permissions, and credential reports all applicable codes."""
    permissions = {
        name: level for name, level in _state()["permissions"].items() if name != "actions"
    }
    result = _build(
        installation_state_provider=state_provider(
            app_id="9999999",
            repository_selection="all",
            permissions=permissions,
        ),
        credential_provider=credential_provider(available=False, failure_code="0x8009000B"),
    )
    codes = _codes(result)
    assert LAUNCH_IDENTITY_APP_MISMATCH in codes
    assert LAUNCH_SCOPE_UNBOUNDED in codes
    assert LAUNCH_PERMISSION_SHORTFALL in codes
    assert LAUNCH_CREDENTIAL_PROVISIONING_FAILED in codes
    assert len(result["checks"]) == 4
    assert all(check["verdict"] == "FAIL" for check in result["checks"])


def test_primary_reason_precedence_is_frozen():
    """D-07 / D-11: "we could not verify" outranks "we verified and it failed" -- a stated
    governance choice, not an accident of set-iteration order."""
    assert PRIMARY_REASON_PRECEDENCE == (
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

    result = _build(
        installation_state_provider=raising_provider(RuntimeError("boom")),
        credential_provider=credential_provider(available=False, failure_code="0x8009000B"),
    )
    assert result["primary_reason"] == LAUNCH_INSTALLATION_STATE_UNAVAILABLE


def test_credential_provider_non_dict_uses_credential_seam_code():
    """CR-02(a) regression: a credential provider that returns a non-dict must be named with a
    credential-seam code (LAUNCH_CREDENTIAL_VERDICT_MALFORMED), never the installation-state
    seam's LAUNCH_INSTALLATION_STATE_MALFORMED -- D-11 requires each "could not verify" to be
    distinctly named after the seam that actually misbehaved."""
    result = _build(credential_provider=lambda: "not-a-dict")
    assert result["state"] == "BLOCKED"
    codes = _codes(result)
    assert LAUNCH_CREDENTIAL_VERDICT_MALFORMED in codes
    assert LAUNCH_INSTALLATION_STATE_MALFORMED not in codes
    assert _check(result, "credential")["verdict"] == "FAIL"
    assert result["primary_reason"] == LAUNCH_CREDENTIAL_VERDICT_MALFORMED


@pytest.mark.parametrize(
    "verdict",
    [
        {},
        {"failure_code": "0x8009000B"},
        {"available": None},
        {"available": "yes"},
        {"available": "false"},
        {"available": 1},
        {"available": 0},
    ],
    ids=[
        "empty_dict",
        "failure_code_without_available",
        "available_none",
        "available_truthy_string",
        "available_falsy_string",
        "available_int_one",
        "available_int_zero",
    ],
)
def test_malformed_credential_verdict_is_named_distinctly(verdict):
    """Finding A regression (01-INSPECTION-RECOMMENDATION.md): a credential provider returning a
    *dict* whose `available` is not a genuine bool has not reported a verdict this module can act
    on. That is a "could not verify" condition and must be named LAUNCH_CREDENTIAL_VERDICT_MALFORMED
    -- never LAUNCH_CREDENTIAL_PROVISIONING_FAILED, which asserts the provider affirmatively
    reported unavailability.

    Before this fix, LAUNCH_CREDENTIAL_VERDICT_MALFORMED was reachable only for a non-dict result
    (CR-02(a)); every case above fell through to PROVISIONING_FAILED. Note `1`/`0` are included
    deliberately: a truthiness test would have accepted `1` as available and rejected `0` as a
    verified failure, so `isinstance(..., bool)` is the load-bearing part of the fix.
    """
    result = _build(credential_provider=lambda: verdict)
    assert result["state"] == "BLOCKED"
    codes = _codes(result)
    assert LAUNCH_CREDENTIAL_VERDICT_MALFORMED in codes
    assert LAUNCH_CREDENTIAL_PROVISIONING_FAILED not in codes
    assert LAUNCH_INSTALLATION_STATE_MALFORMED not in codes
    assert _check(result, "credential")["verdict"] == "FAIL"

    detail = result["detail"]["credential"]
    assert detail["available"] is None
    assert detail["provider_failure_code"] is None
    assert detail["recognized_failure"] is False


def test_malformed_credential_verdict_outranks_a_verified_failure():
    """D-11 precedence, the substantive half of Finding A: a "could not verify" credential verdict
    must outrank a verified-and-failed code from another seam. LAUNCH_CREDENTIAL_VERDICT_MALFORMED
    ranks 3rd in PRIMARY_REASON_PRECEDENCE while LAUNCH_CREDENTIAL_PROVISIONING_FAILED ranks last,
    so the old misattribution silently demoted the condition below a mere permission shortfall.
    """
    result = _build(
        installation_state_provider=state_provider(permissions={"metadata": "read"}),
        credential_provider=lambda: {"available": "yes"},
    )
    codes = _codes(result)
    assert LAUNCH_CREDENTIAL_VERDICT_MALFORMED in codes
    assert LAUNCH_PERMISSION_SHORTFALL in codes
    assert result["primary_reason"] == LAUNCH_CREDENTIAL_VERDICT_MALFORMED


def test_genuine_unavailability_is_still_a_provisioning_failure():
    """The fix must not over-reach: `available: False` is a real bool, so the provider *did* report
    unavailability. That stays LAUNCH_CREDENTIAL_PROVISIONING_FAILED, and an unusable
    `failure_code` does not demote it -- the decisive field parsed."""
    for failure_code in ("0x8009000B", None, "", 42, ["not-a-string"]):
        result = _build(
            credential_provider=lambda fc=failure_code: {"available": False, "failure_code": fc}
        )
        codes = _codes(result)
        assert LAUNCH_CREDENTIAL_PROVISIONING_FAILED in codes, failure_code
        assert LAUNCH_CREDENTIAL_VERDICT_MALFORMED not in codes, failure_code
        detail = result["detail"]["credential"]
        assert detail["available"] is False
        expected = failure_code if isinstance(failure_code, str) else None
        assert detail["provider_failure_code"] == expected


def test_scope_and_permissions_malformed_details_both_survive():
    """CR-02(b) regression: when scope and permissions independently emit the same
    LAUNCH_INSTALLATION_STATE_MALFORMED code, the shared reason's detail must retain both
    checks' evidence -- additive, never last-write-wins destroying the first check's detail."""
    result = _build(
        installation_state_provider=state_provider(repositories="REPO-001", permissions=[])
    )
    codes = _codes(result)
    assert codes.count(LAUNCH_INSTALLATION_STATE_MALFORMED) == 1
    reason = next(r for r in result["reasons"] if r["code"] == LAUNCH_INSTALLATION_STATE_MALFORMED)
    assert "scope" in reason["detail"]
    assert "permissions" in reason["detail"]


@pytest.mark.parametrize(
    "provenance",
    [
        None,
        "not-a-dict",
        ["a", "list"],
        {
            "collector": 1,
            "collector_version": 5,
            "repository_commit_sha": "0" * 40,
            "collected_at_utc": {"a": 1},
            "command_or_method": ["x"],
        },
    ],
)
def test_malformed_provenance_never_raises_and_blocks(provenance):
    """CR-03 regression (D-05): a non-dict `provenance`, or a dict whose values are not
    string/null, must never raise -- and must never be copied verbatim into a record that fails
    schemas/aa4_governed_result.schema.json. It must instead yield a governed BLOCKED record
    whose provenance block is schema-conformant (`_build` validates every record it returns)."""
    result = _build(provenance=provenance)
    assert isinstance(result, dict)
    assert result["state"] == "BLOCKED"
    assert LAUNCH_PROVENANCE_MALFORMED in _codes(result)
    for value in result["provenance"].values():
        assert value is None or isinstance(value, str)


def test_well_formed_provenance_is_preserved_and_never_blocks():
    """Non-vacuity pairing for CR-03: a well-formed provenance dict must still be copied through
    verbatim and must never itself trigger LAUNCH_PROVENANCE_MALFORMED."""
    result = _build()
    assert result["state"] == "READY_STATIC"
    assert LAUNCH_PROVENANCE_MALFORMED not in _codes(result)
    assert result["provenance"] == _provenance()


# ---- V1-03 (W2), first half: Phase 1's own forward correspondence gate ------------------------


def test_the_launcher_emits_check_names_in_order_and_each_is_in_the_schema_enum():
    """Closes V1-03 (W2)'s first half (`14-DEBT-TRIAGE.md` row V1-03): Phase 1 is the only one of
    the four governed modules whose emitted check names had nothing tying them to the schema.
    This is the gate that would fail if the constant and the emission ever drift, the same
    sentence `tests/test_aa4_real_evidence.py::test_check_names_are_accepted_by_the_shared_
    schema_enum` uses for its own sibling.

    Three legs:
    1. Constant leg -- `CHECK_NAMES` equals a literal spelled here, not derived from the module.
       Deriving the expected value from the module under test would be the tautology class this
       repo has already shipped twice (T-1-19, T-1-22).
    2. Schema leg -- every member of `CHECK_NAMES` is in the governed-result schema's own check
       enum, read from `schemas/aa4_governed_result.schema.json` as an independent oracle.
    3. Emission leg -- the names `build_github_app_binding` actually emits, in order, equal
       `list(module.CHECK_NAMES)`.
    """
    # Leg 1: the constant, spelled as a literal -- not read from the module.
    assert module.CHECK_NAMES == ("identity", "scope", "permissions", "credential")

    # Leg 2: every member is in the schema's own check enum.
    schema_enum = _governed_schema()["$defs"]["check"]["properties"]["check"]["enum"]
    assert set(module.CHECK_NAMES) <= set(schema_enum)

    # Leg 3: the emitted order matches CHECK_NAMES's order, and each emitted name is in the enum.
    result = _build()
    emitted = [entry["check"] for entry in result["checks"]]
    assert emitted == list(module.CHECK_NAMES)
    for name in emitted:
        assert name in schema_enum
