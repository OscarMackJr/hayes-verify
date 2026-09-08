"""Behavioural fixture suite for `aa4_real_evidence.acquire_governed_evidence`.

Proves every governed stop D3-10 names has its own test asserting its **own** reason code, with
the codes it must not produce asserted absent alongside it. A suite that only asserted
`state == "BLOCKED"` would pass under a total collapse of every distinct reason code -- this suite
is written so that collapse is not available (T-3-38). It also proves the record properties
EVIDENCE-01 and EVIDENCE-04 require, and pins the envelope structure the module's schema coupling
depends on.

Every test injects the module's four `Protocol` seams directly -- no mocking library, matching
`tests/test_aa4_live_runtime.py`'s convention. The only real (non-fake) seam implementations used
are the ones plan 03-04 shipped in `aa4_fixture_evidence_provider.py`
(`FixtureAuthorizationSource`, `CommittedAuthorizationSource`, `FixtureEvidenceSource`); every
other seam in this file is a small local closure so each test states only what it varies.

No source file is modified by this plan (`src/hayes_verify/` stays byte-unchanged, asserted in
`<verification>`). `tests/test_aa4_real_evidence_purity.py` (plan 03-07) carries the structural
gates -- import closure, network-import confinement, promotion-surface AST sweep -- this file
carries the behavioural half only.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from hayes_verify import aa4_evidence_contract
from hayes_verify import aa4_fixture_evidence_provider as provider
from hayes_verify import aa4_real_evidence as module

REPO_ROOT = Path(__file__).resolve().parents[1]
FIXTURE_DIR = REPO_ROOT / "tests" / "fixtures" / "aa4_evidence"
GOVERNED_SCHEMA_PATH = REPO_ROOT / "schemas" / "aa4_governed_result.schema.json"

_DEFAULT_CLOCK_VALUE = "2026-06-01T00:00:00+00:00"
_DEFAULT_REQUEST_ID = "TEST-REQ-001"
_DEFAULT_COMMIT_SHA = "a" * 40


# ---- Schema helpers ------------------------------------------------------------------------


def _governed_schema() -> dict:
    return json.loads(GOVERNED_SCHEMA_PATH.read_text(encoding="utf-8-sig"))


def _governed_validator() -> Draft202012Validator:
    return Draft202012Validator(_governed_schema())


# ---- The scenario harness (per <interfaces>) -----------------------------------------------


def _fixed_clock(value):
    """Zero-argument callable returning `value` unchanged -- never a `Path`, never parameterised."""

    def _clock():
        return value

    return _clock


def _raising_seam(exc_type):
    """Zero-argument callable that raises `exc_type`."""

    def _seam():
        raise exc_type("synthetic seam failure")

    return _seam


def _counting_evidence_seam():
    """A `(callable, calls)` pair -- `calls` is a list the callable appends to, so a test can
    prove a seam was or was not invoked rather than merely inspecting the output."""
    calls: list[int] = []

    def _seam() -> dict:
        calls.append(1)
        return {
            "fixture_directory": str(FIXTURE_DIR),
            "records": [],
            "record_validation_errors": [],
            "read_error": None,
        }

    return _seam, calls


def _empty_evidence_seam():
    """The four-key `FixtureEvidenceProvider` contract with an empty `records` list, for
    scenarios where the evidence path is irrelevant -- every authorization-governed-stop
    scenario below, since D3-04 means the fixture seam is never called once authorization
    blocks regardless of which tier-1 or tier-2 code fired."""

    def _seam() -> dict:
        return {
            "fixture_directory": str(FIXTURE_DIR),
            "records": [],
            "record_validation_errors": [],
            "read_error": None,
        }

    return _seam


def _governed_provenance():
    """Zero-argument callable returning the five-key `GovernedProvenanceProvider` contract."""

    def _seam() -> dict:
        return {
            "collector": provider.COLLECTOR_NAME,
            "collector_version": provider.COLLECTOR_VERSION,
            "repository_commit_sha": _DEFAULT_COMMIT_SHA,
            "collected_at_utc": _DEFAULT_CLOCK_VALUE,
            "command_or_method": provider.COMMAND_OR_METHOD,
        }

    return _seam


def _active_authorization_provider():
    return provider.FixtureAuthorizationSource(
        FIXTURE_DIR / "authorization_synthetic_active_NOT_A_REAL_GRANT.json"
    )


def _run(**overrides) -> dict:
    """Calls `acquire_governed_evidence` with sensible defaults for the four seams -- the
    active, attributable, in-window synthetic fixture authorization; a fixed clock inside its
    window; the real `FixtureEvidenceSource`; and a fake governed-provenance seam -- so each test
    states only what it varies. Reaches `READY_STATIC` by default (Task 2's `_ready_static_envelope`
    is the non-vacuity control this depends on)."""
    params = {
        "authorization_provider": _active_authorization_provider(),
        "clock_provider": _fixed_clock(_DEFAULT_CLOCK_VALUE),
        "evidence_provider": provider.FixtureEvidenceSource(
            request_id=_DEFAULT_REQUEST_ID,
            collected_at_utc=_DEFAULT_CLOCK_VALUE,
            repository_commit_sha=_DEFAULT_COMMIT_SHA,
        ),
        "provenance_provider": _governed_provenance(),
    }
    params.update(overrides)
    return module.acquire_governed_evidence(**params)


def _codes(envelope: dict) -> set:
    """Every code appearing in `reasons` and in every check's `reason_codes` (D-07: all failures
    are reported), so assertions can be made on the whole reported set rather than on
    `primary_reason` alone."""
    codes = {reason["code"] for reason in envelope["reasons"]}
    for check in envelope["checks"]:
        codes.update(check["reason_codes"])
    return codes


def _contains_key(obj, key: str) -> bool:
    if isinstance(obj, dict):
        if key in obj:
            return True
        return any(_contains_key(value, key) for value in obj.values())
    if isinstance(obj, list):
        return any(_contains_key(item, key) for item in obj)
    return False


def _contains_value(obj, value) -> bool:
    if isinstance(obj, dict):
        return any(_contains_value(v, value) for v in obj.values())
    if isinstance(obj, list):
        return any(_contains_value(item, value) for item in obj)
    return obj == value


def _wrapped_authorization(authorization: dict, *, artifact_path: str = "synthetic") -> dict:
    return {
        "artifact_path": artifact_path,
        "authorization_present": True,
        "authorization": authorization,
        "parse_error": None,
    }


def _load_fixture_authorization(name: str) -> dict:
    return json.loads((FIXTURE_DIR / name).read_text(encoding="utf-8-sig"))


def _absent_authorization_provider():
    def _seam() -> dict:
        return {
            "artifact_path": "does/not/exist.json",
            "authorization_present": False,
            "authorization": None,
            "parse_error": None,
        }

    return _seam


# ==================================================================================================
# Task 1: one dedicated test per authorization governed stop
# ==================================================================================================


def test_absent_authorization_is_a_tier_one_governed_stop():
    """Nothing was presented, so the surface cannot conclude anything about authority --
    reporting it as expired would be a claim it has no basis for."""
    envelope = _run(
        authorization_provider=_absent_authorization_provider(),
        evidence_provider=_empty_evidence_seam(),
    )
    assert envelope["state"] == "BLOCKED"
    assert envelope["primary_reason"] == module.EVIDENCE_AUTHORIZATION_ABSENT
    codes = _codes(envelope)
    assert module.EVIDENCE_AUTHORIZATION_EXPIRED not in codes
    assert module.EVIDENCE_AUTHORIZATION_NOT_ACTIVE not in codes


@pytest.mark.parametrize(
    "fixture_name",
    [
        "authorization_malformed_missing_status_NOT_A_REAL_GRANT.json",
        "authorization_malformed_missing_granted_to_NOT_A_REAL_GRANT.json",
    ],
)
def test_malformed_authorization_is_not_reported_as_expired(fixture_name):
    """The second parametrized case is the D3-07 discriminator: a *missing* `granted_to` key
    must be malformed (tier 1), never verified-unattributable (tier 2)."""
    envelope = _run(
        authorization_provider=provider.FixtureAuthorizationSource(FIXTURE_DIR / fixture_name),
        evidence_provider=_empty_evidence_seam(),
    )
    codes = _codes(envelope)
    assert module.EVIDENCE_AUTHORIZATION_MALFORMED in codes
    assert module.EVIDENCE_AUTHORIZATION_EXPIRED not in codes
    assert module.EVIDENCE_AUTHORIZATION_NOT_ACTIVE not in codes
    assert module.EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE not in codes


def _authorization_with_window_end(window_end_utc: str):
    """A synthetic `AuthorizationProvider` seam over an otherwise-well-formed, active,
    attributable record whose `window_end_utc` is the given (possibly shape-valid but
    calendar-invalid) string."""
    record = {
        "authorization_id": "CR-02-REGRESSION",
        "status": "active",
        "window_start_utc": "2026-01-01T00:00:00+00:00",
        "window_end_utc": window_end_utc,
        "granted_to": "test-operator",
    }

    def _seam() -> dict:
        return {
            "artifact_path": "synthetic",
            "authorization_present": True,
            "authorization": record,
            "parse_error": None,
        }

    return _seam


def test_calendar_invalid_window_end_is_malformed_not_ready_static():
    """CR-02: pre-fix, `_is_canonical_utc_instant` validated character shape only, never real
    calendar/time ranges, so a 25-character, correctly-punctuated `window_end_utc` whose digits
    are out of calendar range (`"9999-99-99T99:99:99+00:00"`) normalized successfully in the pure
    module while the provider's real `datetime.strptime`-backed normalizer correctly rejected it.
    Reproduced verbatim against the pre-fix module (03-REMEDIATION.md records the captured
    output): an otherwise-valid, in-window, active, attributable authorization with this
    `window_end_utc` returned `state: "READY_STATIC"` with `reasons: []` -- no
    `EVIDENCE_AUTHORIZATION_MALFORMED` at all, even though the window boundary could not actually
    be evaluated. The fix must make this a governed malformed stop."""
    envelope = _run(
        authorization_provider=_authorization_with_window_end("9999-99-99T99:99:99+00:00"),
        evidence_provider=_empty_evidence_seam(),
    )
    assert envelope["state"] == "BLOCKED"
    codes = _codes(envelope)
    assert module.EVIDENCE_AUTHORIZATION_MALFORMED in codes
    assert envelope["primary_reason"] == module.EVIDENCE_AUTHORIZATION_MALFORMED
    assert module.EVIDENCE_AUTHORIZATION_EXPIRED not in codes

    # Positive control, in the same test: a real, well-formed window_end_utc on the same
    # otherwise-identical record must not trip EVIDENCE_AUTHORIZATION_MALFORMED.
    clean_envelope = _run(
        authorization_provider=_authorization_with_window_end("2099-01-01T00:00:00+00:00"),
        evidence_provider=_empty_evidence_seam(),
    )
    assert module.EVIDENCE_AUTHORIZATION_MALFORMED not in _codes(clean_envelope)


@pytest.mark.parametrize(
    ("build_clock_provider", "expected_code"),
    [
        (lambda: _raising_seam(RuntimeError), module.EVIDENCE_CLOCK_UNAVAILABLE),
        (lambda: _fixed_clock(12345), module.EVIDENCE_CLOCK_UNAVAILABLE),
        (lambda: _fixed_clock("NOT-A-DATE"), module.EVIDENCE_CLOCK_MALFORMED),
    ],
)
def test_broken_clock_never_reports_unexpired(build_clock_provider, expected_code):
    """Run against the synthetic **active** fixture (the `_run` default), so a naive
    implementation that ignored the clock would return `READY_STATIC` and fail this test.
    Expiry is unknowable when the clock is broken, so the surface must neither claim expiry nor
    claim unexpiry."""
    envelope = _run(
        clock_provider=build_clock_provider(), evidence_provider=_empty_evidence_seam()
    )
    codes = _codes(envelope)
    assert envelope["state"] == "BLOCKED"
    assert expected_code in codes
    assert module.EVIDENCE_AUTHORIZATION_EXPIRED not in codes
    authorization_check = next(
        check for check in envelope["checks"] if check["check"] == "authorization"
    )
    assert authorization_check["verdict"] == "FAIL"


def test_unattributable_authorization_is_named_distinctly():
    """The fixture isolates exactly this one condition, so any extra code means the checks are
    leaking into each other."""
    envelope = _run(
        authorization_provider=provider.FixtureAuthorizationSource(
            FIXTURE_DIR / "authorization_synthetic_unattributable_NOT_A_REAL_GRANT.json"
        ),
        evidence_provider=_empty_evidence_seam(),
    )
    codes = _codes(envelope)
    assert module.EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE in codes
    assert module.EVIDENCE_AUTHORIZATION_MALFORMED not in codes
    assert module.EVIDENCE_AUTHORIZATION_EXPIRED not in codes
    assert module.EVIDENCE_AUTHORIZATION_NOT_ACTIVE not in codes


def test_whitespace_only_grantee_is_unattributable():
    # CR-01 (STATE.md): Phase 2 shipped a bare-truthiness check where a whitespace-only
    # committed field produced a PASS verdict and READY_STATIC while the control was silently
    # defeated, and only an adversarial review caught it. This test is what exists to prevent
    # that defect class recurring here.
    authorization = dict(
        _load_fixture_authorization("authorization_synthetic_active_NOT_A_REAL_GRANT.json"),
        granted_to="   ",
    )
    envelope = _run(
        authorization_provider=lambda: _wrapped_authorization(authorization),
        evidence_provider=_empty_evidence_seam(),
    )
    assert envelope["state"] == "BLOCKED"
    assert module.EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE in _codes(envelope)


def test_revoked_authorization_is_not_active_even_with_an_open_window():
    """D3-06's enforcing behaviour: activity is read from the explicit field, never inferred
    from the window, and an implementation that inferred it would return `READY_STATIC` here."""
    envelope = _run(
        authorization_provider=provider.FixtureAuthorizationSource(
            FIXTURE_DIR / "authorization_synthetic_revoked_NOT_A_REAL_GRANT.json"
        ),
        evidence_provider=_empty_evidence_seam(),
    )
    codes = _codes(envelope)
    assert module.EVIDENCE_AUTHORIZATION_NOT_ACTIVE in codes
    assert module.EVIDENCE_AUTHORIZATION_EXPIRED not in codes


def test_expired_authorization_yields_blocked_never_a_verdict():
    """The ROADMAP criterion 2 test, run against the **committed record of record**. This is
    what turns the milestone's central claim from prose into something a reviewer can run --
    Phase 6 should cite this executed result rather than the requirement text (D3-03)."""
    envelope = _run(
        authorization_provider=provider.CommittedAuthorizationSource(),
        evidence_provider=_empty_evidence_seam(),
    )
    assert envelope["state"] == "BLOCKED"
    assert envelope["primary_reason"] == module.EVIDENCE_AUTHORIZATION_EXPIRED
    codes = _codes(envelope)
    assert module.EVIDENCE_AUTHORIZATION_EXPIRED in codes
    assert module.EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE in codes
    assert not _contains_key(envelope, "result_state")
    assert not _contains_value(envelope, "WARNING")
    assert envelope["state"] not in ("PASS", "FAIL")
    assert envelope["detail"]["authorization"]["authorization_id"] == "AA4-BLUTO-ONE-RUN-002"


def test_absent_and_expired_are_distinct_reason_codes():
    """A suite asserting only `state == "BLOCKED"` would pass under a total collapse of the two;
    this test is what makes that collapse detectable."""
    absent_envelope = _run(
        authorization_provider=_absent_authorization_provider(),
        evidence_provider=_empty_evidence_seam(),
    )
    expired_envelope = _run(
        authorization_provider=provider.CommittedAuthorizationSource(),
        evidence_provider=_empty_evidence_seam(),
    )

    absent_reason = absent_envelope["primary_reason"]
    expired_reason = expired_envelope["primary_reason"]
    assert absent_reason != expired_reason
    assert absent_reason not in _codes(expired_envelope)
    assert expired_reason not in _codes(absent_envelope)
    assert absent_reason in module.PRIMARY_REASON_PRECEDENCE
    assert expired_reason in module.PRIMARY_REASON_PRECEDENCE
    assert module.PRIMARY_REASON_PRECEDENCE.index(
        absent_reason
    ) < module.PRIMARY_REASON_PRECEDENCE.index(expired_reason)


# ==================================================================================================
# Task 2: record properties -- provenance stamp, two distinct shapes, contracts conformance,
# and the timestamp forms
# ==================================================================================================


def _ready_static_envelope() -> dict:
    envelope = _run()
    assert envelope["state"] == "READY_STATIC"
    assert envelope["detail"]["evidence_records"]
    return envelope


_CONTRACTS_PROVENANCE_KEYS = frozenset(
    {
        "collector",
        "collector_version",
        "repository_path_or_url",
        "repository_commit_sha",
        "collected_at_utc",
        "command_or_method",
        "tool_versions",
    }
)


def test_every_record_carries_a_contracts_provenance_stamp():
    envelope = _ready_static_envelope()
    for record in envelope["detail"]["evidence_records"]:
        prov = record["provenance"]
        assert isinstance(prov, dict)
        assert set(prov.keys()) == _CONTRACTS_PROVENANCE_KEYS
        assert isinstance(prov["repository_path_or_url"], str)
        assert prov["repository_path_or_url"] != ""
        assert aa4_evidence_contract.contracts_provenance_errors(prov) == []


def test_evidence_provenance_and_envelope_provenance_are_distinct_shapes():
    """D3-11's enforcing check, non-vacuous by construction because both directions are
    asserted, so one shared shape cannot satisfy it. This incompatibility is already pinned by
    `tests/test_aa4_governed_result_schema.py:131-135` -- a plan that stamped one shared
    provenance object would fail one validator or the other, guaranteed."""
    envelope = _ready_static_envelope()
    record_provenance = envelope["detail"]["evidence_records"][0]["provenance"]
    envelope_provenance = envelope["provenance"]
    governed_provenance_schema = _governed_schema()["$defs"]["provenance"]
    governed_validator = Draft202012Validator(governed_provenance_schema)

    # (a) the record's evidence provenance passes the contracts envelope schema with zero errors.
    assert aa4_evidence_contract.contracts_provenance_errors(record_provenance) == []
    # (b) the same object fails the governed $defs/provenance validator.
    record_errors = list(governed_validator.iter_errors(record_provenance))
    assert record_errors
    assert any(
        "Additional properties are not allowed" in error.message
        and "repository_path_or_url" in error.message
        for error in record_errors
    )
    # (c) the envelope's own provenance passes the governed $defs/provenance validator.
    assert list(governed_validator.iter_errors(envelope_provenance)) == []
    # (d) the same object fails the contracts envelope schema.
    contracts_errors = aa4_evidence_contract.contracts_provenance_errors(envelope_provenance)
    assert any(
        "'repository_path_or_url' is a required property" in message
        for message in contracts_errors
    )


def test_records_validate_against_the_contracts_evidence_schema():
    """This is the positive-path assertion the `$ref` vacuity trap requires (D3-14): a negative
    test alone would pass against a validator structurally broken for every well-formed record."""
    envelope = _ready_static_envelope()
    records = envelope["detail"]["evidence_records"]
    assert records
    for record in records:
        assert aa4_evidence_contract.evidence_record_errors(record) == []


def test_contracts_validator_rejects_malformed_record():
    envelope = _ready_static_envelope()
    base_record = envelope["detail"]["evidence_records"][0]

    bad_control_id = copy.deepcopy(base_record)
    bad_control_id["control_id"] = "CTRL-039"
    errors = aa4_evidence_contract.evidence_record_errors(bad_control_id)
    assert any("does not match '^EMS-CTRL-[0-9]{3}$'" in message for message in errors)

    bad_sha256 = copy.deepcopy(base_record)
    bad_sha256["sha256"] = "short"
    errors = aa4_evidence_contract.evidence_record_errors(bad_sha256)
    assert any("does not match '^[a-fA-F0-9]{64}$'" in message for message in errors)

    extra_key = copy.deepcopy(base_record)
    extra_key["authorization_id"] = "AA4-BLUTO-ONE-RUN-002"
    errors = aa4_evidence_contract.evidence_record_errors(extra_key)
    assert any("Additional properties are not allowed" in message for message in errors)


def test_control_id_uses_the_contracts_prefix():
    """G-8 in one place: `aa4_live_runtime.py:39` holds the bare form and the contracts pattern
    rejects it."""
    envelope = _ready_static_envelope()
    for record in envelope["detail"]["evidence_records"]:
        assert record["control_id"] == "EMS-CTRL-039"
        assert record["control_id"] != "CTRL-039"
        assert record["control_id"] == aa4_evidence_contract.CONTROL_ID_EMS_FORM


def _is_local_fixture_source(source: object) -> bool:
    if not (isinstance(source, str) and source.startswith(provider.FIXTURE_SOURCE_PREFIX)):
        return False
    relative = source[len(provider.FIXTURE_SOURCE_PREFIX) :]
    resolved = (REPO_ROOT / relative).resolve()
    if not resolved.is_file():
        return False
    fixture_dir = FIXTURE_DIR.resolve()
    return resolved == fixture_dir or fixture_dir in resolved.parents


def test_every_record_source_carries_the_fixture_prefix():
    envelope = _ready_static_envelope()
    for record in envelope["detail"]["evidence_records"]:
        source = record["source"]
        assert source.startswith(provider.FIXTURE_SOURCE_PREFIX)
        assert "github:" not in source
        assert "http" not in source
        assert _is_local_fixture_source(source)

    # Inline non-vacuity control: the same predicate must report a synthetic live-source record
    # as an offender.
    assert not _is_local_fixture_source("github:OscarMackJr/bluto")


def _synthetic_authorization(window_start: str, window_end: str) -> dict:
    return {
        "schema_version": "1.0.0",
        "authorization_id": "FIXTURE-NOT-A-GRANT-TS",
        "status": "active",
        "window_start_utc": window_start,
        "window_end_utc": window_end,
        "granted_to": "fixture-operator",
        "granted_by": "fixture-governance",
        "consumed": False,
        "target_id": "REPO-001",
        "control_id": "CTRL-039",
        "record_kind": "FIXTURE_NOT_A_REAL_GRANT",
    }


def test_timestamp_offset_form_does_not_change_the_verdict():
    """D3-09's enforcing check under the name VALIDATION.md assigns it.

    The inside-window trial's clock is pinned digit-for-digit onto the window's own start
    boundary, not merely "somewhere inside" -- that is the one clock value where the `Z`/`+00:00`
    hazard can actually flip a verdict. Everywhere else, a difference in the date-time digits
    (which sit *before* the suffix character) decides the raw comparison outcome before the
    suffix is ever reached, so an implementation that skipped normalization entirely would still
    pass a "somewhere inside the window" trial by accident. Only when the compared strings are
    identical up to the suffix does `'Z' > '+'` (0x5A > 0x2B) get to decide anything -- and at
    that exact instant the two representations denote the *same* moment, so the correct verdict
    is identical regardless of which form is on which side.
    """
    zulu_authorization = _synthetic_authorization("2026-01-01T00:00:00Z", "2026-12-31T23:59:59Z")
    offset_authorization = _synthetic_authorization(
        "2026-01-01T00:00:00+00:00", "2026-12-31T23:59:59+00:00"
    )

    def _envelope_for(authorization: dict, clock_value: str) -> dict:
        return _run(
            authorization_provider=lambda: _wrapped_authorization(authorization),
            clock_provider=_fixed_clock(clock_value),
            evidence_provider=_empty_evidence_seam(),
        )

    # Inside the window: the clock is exactly the window's own start instant, `+00:00`-suffixed
    # -- the boundary-exact value that exposes the hazard against the Zulu-suffixed window. A
    # naive comparison judges "+00:00" as *less than* the identically-timed "Z" start, so it
    # would report the zulu-form authorization as `EXPIRED` here while the offset form (compared
    # against itself) is not -- a divergence this test's equality assertions below would catch.
    # Outside the window: a clock a full year past the end, for the complementary expired case.
    for clock_value in ("2026-01-01T00:00:00+00:00", "2027-06-01T00:00:00+00:00"):
        zulu_envelope = _envelope_for(zulu_authorization, clock_value)
        offset_envelope = _envelope_for(offset_authorization, clock_value)
        assert zulu_envelope["state"] == offset_envelope["state"]
        assert zulu_envelope["primary_reason"] == offset_envelope["primary_reason"]
        assert _codes(zulu_envelope) == _codes(offset_envelope)

    # The counterexample that makes this non-vacuous: the two raw window-end strings differ, and
    # the Z form sorts above the +00:00 form for the identical instant, so a naive lexicographic
    # implementation fails this test by construction (D3-09).
    assert zulu_authorization["window_end_utc"] != offset_authorization["window_end_utc"]
    handoff_zulu_instant = "2026-08-27T17:29:37Z"
    handoff_offset_instant = "2026-08-27T17:29:37+00:00"
    assert handoff_zulu_instant > handoff_offset_instant


@pytest.mark.parametrize(
    "value",
    [
        "2026-01-01T00:00:00+00:00",
        "2026-01-01T00:00:00Z",
        "",
        "   ",
        "NOT-A-DATE",
        "2026-01-01T00:00:00.123456+00:00",
        "2026-01-01T00:00:00+05:00",
        12345,
        # CR-02: shape-valid, calendar-invalid strings -- 25/20 characters, punctuation in the
        # right places, every date/time character a digit, but the digits do not form a real
        # calendar date or time. The character-only predicate accepted these; the provider's real
        # `datetime.strptime` parse rejects them. Without a case like these, this parametrize list
        # cannot expose the exact divergence CR-02 found -- every value above it was already
        # either well-formed or obviously non-numeric.
        "9999-99-99T99:99:99+00:00",
        "2026-13-40T25:99:99+00:00",
        "9999-99-99T99:99:99Z",
        # Calendar-adjacent boundaries that must also agree: month/day/hour/minute in range but
        # one field just outside it, and the Gregorian leap-year rule (2023 is not a leap year;
        # 1900 is divisible by 100 but not 400, so not a leap year either).
        "2026-02-30T00:00:00+00:00",
        "2026-04-31T00:00:00+00:00",
        "2023-02-29T00:00:00+00:00",
        "1900-02-29T00:00:00+00:00",
        "2024-02-29T00:00:00+00:00",
        "2000-02-29T00:00:00+00:00",
        "0000-01-01T00:00:00+00:00",
        "2026-01-01T24:00:00+00:00",
        "2026-01-01T23:60:00+00:00",
        "2026-01-01T23:59:60+00:00",
    ],
)
def test_pure_and_provider_normalizers_agree(value):
    """The Pattern 4 pin: the pure module restates the predicate because it can import neither
    `re` nor `datetime`; this pin is what stops the restatement drifting from the
    implementation, exactly as `test_runtime_value_constraints_match_the_schema` does for
    Phase 2. CR-02: this pin was previously vacuous against character-shape-valid,
    calendar-invalid divergence -- extended with cases that actually exercise it."""
    assert module.normalize_utc_instant(value) == provider.normalize_utc_instant(value)


# ==================================================================================================
# CR-01 remediation: a fixture-read failure reported through the contract's `read_error` key must
# never be silently treated as "zero fixtures, all clear".
# ==================================================================================================


def _read_error_evidence_seam(read_error: str = "JSONDecodeError"):
    """A `FixtureEvidenceProvider` seam returning exactly the shape the real
    `FixtureEvidenceSource` returns on a parse failure (`aa4_fixture_evidence_provider.py:330`):
    `records`/`record_validation_errors` reset to `[]`, `read_error` set to the exception's type
    name."""

    def _seam() -> dict:
        return {
            "fixture_directory": str(FIXTURE_DIR),
            "records": [],
            "record_validation_errors": [],
            "read_error": read_error,
        }

    return _seam


def test_fixture_read_error_is_a_governed_stop_not_an_inferred_pass():
    """CR-01: pre-fix, `_call_fixture_evidence_provider` never read the `read_error` key, so this
    exact input -- a valid, in-window authorization and a fixture seam reporting a genuine read
    failure -- produced `state: "READY_STATIC"` with all five checks `PASS` and `reasons: []`.
    Reproduced verbatim against the pre-fix module (03-REMEDIATION.md records the captured
    output). The fix must flip this to a governed `BLOCKED` stop naming
    `EVIDENCE_FIXTURE_RESULT_MALFORMED`, never an inferred pass over zero records."""
    envelope = _run(evidence_provider=_read_error_evidence_seam())
    assert envelope["state"] == "BLOCKED"
    codes = _codes(envelope)
    assert module.EVIDENCE_FIXTURE_RESULT_MALFORMED in codes
    assert envelope["primary_reason"] == module.EVIDENCE_FIXTURE_RESULT_MALFORMED
    evidence_source_check = next(
        check for check in envelope["checks"] if check["check"] == "evidence_source"
    )
    assert evidence_source_check["verdict"] == "FAIL"

    # Positive control, in the same test: a read_error of None (the real provider's success
    # shape) must not itself trip this code -- proves the check is reading the field's value,
    # not merely its presence.
    clean_envelope = _run(evidence_provider=_read_error_evidence_seam(read_error=None))
    assert module.EVIDENCE_FIXTURE_RESULT_MALFORMED not in _codes(clean_envelope)


# ==================================================================================================
# Task 3: envelope structure, precedence, and the never-invoked seam
# ==================================================================================================


def test_fixture_provider_is_never_invoked_when_authorization_blocks():
    """D3-04's enforcing check, and the mirror of Phase 2's proved
    `test_dispatcher_is_never_invoked`."""
    blocked_seam, blocked_calls = _counting_evidence_seam()
    blocked_envelope = _run(
        authorization_provider=provider.CommittedAuthorizationSource(),
        evidence_provider=blocked_seam,
    )
    assert blocked_calls == []
    assert blocked_envelope["detail"]["evidence_records"] == []
    assert blocked_envelope["detail"]["evidence_record_count"] == 0

    # Positive control, in the same test: with the synthetic active fixture the same counting
    # seam **is** invoked exactly once -- "never invoked" is proved against a case where it is
    # invoked. The list above is empty because no records were ever assembled, not because they
    # were assembled and withheld.
    active_seam, active_calls = _counting_evidence_seam()
    _run(evidence_provider=active_seam)
    assert len(active_calls) == 1


def test_acquisition_not_attempted_never_outranks_its_cause():
    envelope = _run(
        authorization_provider=provider.CommittedAuthorizationSource(),
        evidence_provider=_empty_evidence_seam(),
    )
    codes = _codes(envelope)
    assert module.EVIDENCE_ACQUISITION_NOT_ATTEMPTED in codes
    dependent_checks = {
        "provenance_stamp",
        "contract_conformance",
        "evidence_source",
        "promotion_boundary",
    }
    for check in envelope["checks"]:
        if check["check"] in dependent_checks:
            assert check["verdict"] == "FAIL"
            assert module.EVIDENCE_ACQUISITION_NOT_ATTEMPTED in check["reason_codes"]
    assert envelope["primary_reason"] != module.EVIDENCE_ACQUISITION_NOT_ATTEMPTED
    assert envelope["primary_reason"] == module.EVIDENCE_AUTHORIZATION_EXPIRED
    assert module.PRIMARY_REASON_PRECEDENCE[-1] == module.EVIDENCE_ACQUISITION_NOT_ATTEMPTED


def test_every_check_verdict_is_recorded_including_passes():
    committed_envelope = _run(
        authorization_provider=provider.CommittedAuthorizationSource(),
        evidence_provider=_empty_evidence_seam(),
    )
    active_envelope = _run()
    revoked_envelope = _run(
        authorization_provider=provider.FixtureAuthorizationSource(
            FIXTURE_DIR / "authorization_synthetic_revoked_NOT_A_REAL_GRANT.json"
        ),
        evidence_provider=_empty_evidence_seam(),
    )

    for envelope in (committed_envelope, active_envelope, revoked_envelope):
        assert len(envelope["checks"]) == 5
        assert [check["check"] for check in envelope["checks"]] == list(module.CHECK_NAMES)
        for check in envelope["checks"]:
            assert set(check.keys()) == {"check", "verdict", "reason_codes"}

    def _authorization_verdict(envelope: dict) -> str:
        return next(
            check["verdict"] for check in envelope["checks"] if check["check"] == "authorization"
        )

    verdicts = {
        _authorization_verdict(committed_envelope),
        _authorization_verdict(active_envelope),
        _authorization_verdict(revoked_envelope),
    }
    assert "PASS" in verdicts
    assert "FAIL" in verdicts


def _one_valid_record() -> dict:
    return provider.build_fixture_evidence_record(
        fixture_path=FIXTURE_DIR / "evidence_workflow_ci.json",
        request_id="TEST-REQ-PROMO",
        collected_at_utc=_DEFAULT_CLOCK_VALUE,
        repository_commit_sha=_DEFAULT_COMMIT_SHA,
    )


def _evidence_seam_for(records: list):
    def _seam() -> dict:
        return {
            "fixture_directory": str(FIXTURE_DIR),
            "records": records,
            "record_validation_errors": [],
            "read_error": None,
        }

    return _seam


def test_promotion_marker_in_a_record_is_refused():
    """The non-vacuity control for the `promotion_boundary` check. Without the passing control
    below, the check would be an always-passing check, which is not a check."""
    for marker_key in ("promotion_state", "promoted", "authoritative"):
        record = _one_valid_record()
        record[marker_key] = "MARKER-VALUE"
        envelope = _run(evidence_provider=_evidence_seam_for([record]))
        assert module.EVIDENCE_PROMOTION_MARKER_PRESENT in _codes(envelope)
        assert envelope["state"] == "BLOCKED"

    # Passing control: real fixture records (no promotion-vocabulary keys) produce PASS.
    envelope = _ready_static_envelope()
    promotion_check = next(
        check for check in envelope["checks"] if check["check"] == "promotion_boundary"
    )
    assert promotion_check["verdict"] == "PASS"


def _scenario_absent():
    return _run(
        authorization_provider=_absent_authorization_provider(),
        evidence_provider=_empty_evidence_seam(),
    )


def _scenario_malformed_missing_status():
    return _run(
        authorization_provider=provider.FixtureAuthorizationSource(
            FIXTURE_DIR / "authorization_malformed_missing_status_NOT_A_REAL_GRANT.json"
        ),
        evidence_provider=_empty_evidence_seam(),
    )


def _scenario_malformed_missing_granted_to():
    return _run(
        authorization_provider=provider.FixtureAuthorizationSource(
            FIXTURE_DIR / "authorization_malformed_missing_granted_to_NOT_A_REAL_GRANT.json"
        ),
        evidence_provider=_empty_evidence_seam(),
    )


def _scenario_clock_unavailable():
    return _run(
        clock_provider=_raising_seam(RuntimeError), evidence_provider=_empty_evidence_seam()
    )


def _scenario_clock_malformed():
    return _run(
        clock_provider=_fixed_clock("NOT-A-DATE"), evidence_provider=_empty_evidence_seam()
    )


def _scenario_unattributable():
    return _run(
        authorization_provider=provider.FixtureAuthorizationSource(
            FIXTURE_DIR / "authorization_synthetic_unattributable_NOT_A_REAL_GRANT.json"
        ),
        evidence_provider=_empty_evidence_seam(),
    )


def _scenario_revoked():
    return _run(
        authorization_provider=provider.FixtureAuthorizationSource(
            FIXTURE_DIR / "authorization_synthetic_revoked_NOT_A_REAL_GRANT.json"
        ),
        evidence_provider=_empty_evidence_seam(),
    )


def _scenario_expired_committed():
    return _run(
        authorization_provider=provider.CommittedAuthorizationSource(),
        evidence_provider=_empty_evidence_seam(),
    )


def _scenario_synthetic_active():
    return _run()


def _scenario_promotion_marker():
    record = _one_valid_record()
    record["promotion_state"] = "MARKER-VALUE"
    return _run(evidence_provider=_evidence_seam_for([record]))


_ENVELOPE_SCENARIOS = {
    "absent": _scenario_absent,
    "malformed_missing_status": _scenario_malformed_missing_status,
    "malformed_missing_granted_to": _scenario_malformed_missing_granted_to,
    "clock_unavailable": _scenario_clock_unavailable,
    "clock_malformed": _scenario_clock_malformed,
    "unattributable": _scenario_unattributable,
    "revoked": _scenario_revoked,
    "expired_committed": _scenario_expired_committed,
    "synthetic_active": _scenario_synthetic_active,
    "promotion_marker": _scenario_promotion_marker,
}


@pytest.mark.parametrize("scenario_label", sorted(_ENVELOPE_SCENARIOS))
def test_every_governed_envelope_validates_against_the_shared_schema(scenario_label):
    """Exercises the `allOf`/`if`/`then` coupling on every path: `READY_STATIC` forces
    `reasons` `maxItems` 0 and `primary_reason` `null`, `BLOCKED` forces `reasons` `minItems` 1
    and a string `primary_reason`, so a silent-default record is invalid by construction rather
    than merely unasserted."""
    envelope = _ENVELOPE_SCENARIOS[scenario_label]()
    errors = list(_governed_validator().iter_errors(envelope))
    assert errors == []


_TIER_1_CODES = (
    module.EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE,
    module.EVIDENCE_AUTHORIZATION_ABSENT,
    module.EVIDENCE_AUTHORIZATION_MALFORMED,
    module.EVIDENCE_CLOCK_UNAVAILABLE,
    module.EVIDENCE_CLOCK_MALFORMED,
    module.EVIDENCE_FIXTURE_PROVIDER_UNAVAILABLE,
    module.EVIDENCE_FIXTURE_RESULT_MALFORMED,
    module.EVIDENCE_PROVENANCE_MALFORMED,
)
_TIER_2_CODES = (
    module.EVIDENCE_AUTHORIZATION_EXPIRED,
    module.EVIDENCE_AUTHORIZATION_NOT_ACTIVE,
    module.EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE,
    module.EVIDENCE_PROVENANCE_STAMP_MISSING,
    module.EVIDENCE_RECORD_NOT_CONTRACT_CONFORMANT,
    module.EVIDENCE_SOURCE_NOT_A_LOCAL_FIXTURE,
    module.EVIDENCE_PROMOTION_MARKER_PRESENT,
)
_TIER_3_CODES = (module.EVIDENCE_ACQUISITION_NOT_ATTEMPTED,)


def test_reason_vocabulary_is_internally_consistent():
    """Tier membership is enumerated explicitly here rather than derived from the tuple, so this
    test asserts the intended grouping rather than whatever grouping the tuple currently has."""
    assert len(module.PRIMARY_REASON_PRECEDENCE) == len(set(module.PRIMARY_REASON_PRECEDENCE))
    assert set(module.ALL_REASON_CODES) == set(module.PRIMARY_REASON_PRECEDENCE)
    for code in module.ALL_REASON_CODES:
        assert getattr(module, code) == code

    enumerated = set(_TIER_1_CODES) | set(_TIER_2_CODES) | set(_TIER_3_CODES)
    assert enumerated == set(module.ALL_REASON_CODES)

    precedence = module.PRIMARY_REASON_PRECEDENCE
    tier1_indices = [precedence.index(code) for code in _TIER_1_CODES]
    tier2_indices = [precedence.index(code) for code in _TIER_2_CODES]
    assert max(tier1_indices) < min(tier2_indices)


def test_check_names_are_accepted_by_the_shared_schema_enum():
    """Mirrors `tests/test_aa4_live_runtime.py:171` and closes the loop with plan 03-01: the enum
    was widened before any module emitted a record, and this is the test that would fail if the
    two ever drift."""
    schema = _governed_schema()
    enum = schema["$defs"]["check"]["properties"]["check"]["enum"]
    assert set(module.CHECK_NAMES) <= set(enum)
    assert module.CHECK_NAMES == (
        "authorization",
        "provenance_stamp",
        "contract_conformance",
        "evidence_source",
        "promotion_boundary",
    )


def test_no_envelope_carries_an_evaluation_result_shape():
    """The frozen result schema's `result_state` is required and enumerated
    `PASS`/`WARNING`/`FAIL` -- entering that schema would *force* the inferred verdict
    EVIDENCE-03 forbids, which is why this is a structural boundary rather than a convention
    (D3-16). Plan 03-07's `test_phase_three_emits_no_evaluation_result` is the AST half over the
    whole phase surface; this is the behavioural half over every produced envelope."""
    for build_envelope in _ENVELOPE_SCENARIOS.values():
        envelope = build_envelope()
        assert not _contains_key(envelope, "result_state")
        assert envelope["state"] in ("READY_STATIC", "BLOCKED")
        assert envelope["state"] not in ("PASS", "FAIL", "WARNING", "NOT_EVALUATED")


def test_envelope_by_code_keeps_every_contributing_checks_detail():
    """T-3-37 (`14-DEBT-TRIAGE.md` row V1-16). The audit's own words: *"replacing `_merge_detail`
    with last-write-wins leaves the full suite green -- nothing in tests/ reads
    envelope['detail']['by_code']"*. This test is what makes that mutation loud.

    Part 1 reads `envelope['detail']['by_code']` directly (confirmed at zero references anywhere
    under `tests/` before this test existed) against the real D3-04 path: a committed-and-expired
    authorization blocks before the fixture evidence seam is ever called, so all four dependent
    checks (`provenance_stamp`, `contract_conformance`, `evidence_source`, `promotion_boundary`)
    report `EVIDENCE_ACQUISITION_NOT_ATTEMPTED` from the same envelope, confirming the shared-code
    case `_merge_detail`'s own docstring names is real and not hypothetical.

    Part 2 exercises `_merge_detail` directly -- the same helper `acquire_governed_evidence`
    itself calls -- with two checks contributing distinguishable, non-empty detail under one
    shared code. The real D3-04 path cannot be used for this leg: production hard-codes `{}` as
    every dependent check's detail on that path (`aa4_real_evidence.py:760-763`), so a mutation
    that discards values while keeping keys would be indistinguishable from correct behaviour
    there -- the natural fixture proves the shared-code shape exists (Part 1) but not that its
    values survive (Part 2 is what proves that)."""
    # Part 1: the real envelope, real shared code, real check names -- confirmed present under
    # `by_code` and each key is a code the envelope's own `reasons` list actually carries.
    envelope = _run(
        authorization_provider=provider.CommittedAuthorizationSource(),
        evidence_provider=_empty_evidence_seam(),
    )
    by_code = envelope["detail"]["by_code"]
    assert by_code
    reason_codes_present = {reason["code"] for reason in envelope["reasons"]}
    for code in by_code:
        assert code in reason_codes_present, f"by_code carries a code absent from reasons: {code}"

    shared_code = module.EVIDENCE_ACQUISITION_NOT_ATTEMPTED
    assert shared_code in by_code
    # Literal, not derived from the same call that produced it (the tautology class this repo
    # has already shipped twice).
    assert set(by_code[shared_code]) == {
        "provenance_stamp",
        "contract_conformance",
        "evidence_source",
        "promotion_boundary",
    }

    # Part 2: distinguishable, non-empty detail under a shared code, driven through the actual
    # production helper directly since the real envelope path's own hard-coded `{}` details
    # cannot demonstrate value-survival.
    synthetic_detail_by_code: dict[str, dict] = {}
    module._merge_detail(
        synthetic_detail_by_code, shared_code, "provenance_stamp", {"marker": "PROVENANCE-ONLY"}
    )
    module._merge_detail(
        synthetic_detail_by_code, shared_code, "evidence_source", {"marker": "EVIDENCE-SOURCE-ONLY"}
    )
    assert set(synthetic_detail_by_code[shared_code]) == {"provenance_stamp", "evidence_source"}
    assert synthetic_detail_by_code[shared_code]["provenance_stamp"] == {
        "marker": "PROVENANCE-ONLY"
    }
    assert synthetic_detail_by_code[shared_code]["evidence_source"] == {
        "marker": "EVIDENCE-SOURCE-ONLY"
    }
