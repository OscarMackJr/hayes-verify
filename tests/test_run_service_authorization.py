"""SVC-04: the run-authorization stage refuses with five distinct defect codes (D41-05..D41-08).

* SVC-04 and D41-07: an authorization that is absent, malformed, expired, out of scope or already
  consumed is refused with its own code; the window is start-inclusive and end-exclusive against
  the injected `now`, which is never read from a clock.
* P41-03: an unparseable `now` is refused `SVC_CLOCK_INSTANT_INVALID` first, outside the five
  defect codes; a record for another request's id is refused absent.
* D41-08: the consumed set is a `frozenset` argument; any other ledger type is a `TypeError`.
* SC3: EMS applicability authority supplied in place of a run authorization is refused.
* D41-14: the hand checks agree with `schemas/run_service_authorization.schema.json` under
  `Draft202012Validator`, except the declared calendar-invalid window cases.
* D41-06: each stage-3 code has exactly one load-bearing leg, disarmed in memory by rebinding the
  predicate on the module object; the three stages run in the ruled order.
"""

from __future__ import annotations

import ast
import builtins
import copy
import hashlib
import io
import json
import re
from pathlib import Path
from typing import Final

import pytest
from demo3_schema_checks import (
    canonical_text as schema_canonical_text,
)
from demo3_schema_checks import (
    discovery_id_problems,
    name_shape_problems,
    open_object_problems,
    unconstrained_string_pointers,
)
from jsonschema import Draft202012Validator

import hayes_verify.run_service_request as request_module
from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES
from hayes_verify.run_service_request import (
    APPROVED_CONTROL_IDS,
    APPROVED_PROFILE_DIGEST,
    AUTHORITY_PATH,
    AUTHORIZATION_DEFECT_CODES,
    AUTHORIZATION_FIELDS,
    AUTHORIZATION_ID_PATTERN,
    AUTHORIZATION_RECORD_KIND,
    AUTHORIZATION_REFUSAL_CODES,
    CONFIRMED_AUTHORITY_BLOB,
    CONFIRMED_EMS_COMMIT,
    PROFILE_REFUSAL_CODES,
    REFUSAL_CODES,
    REQUEST_REFUSAL_CODES,
    SCOPE_FIELDS,
    SUPERSEDED_EMS_COMMIT,
    SVC_AUTHORIZATION_ABSENT,
    SVC_AUTHORIZATION_ALREADY_CONSUMED,
    SVC_AUTHORIZATION_EXPIRED,
    SVC_AUTHORIZATION_MALFORMED,
    SVC_AUTHORIZATION_OUT_OF_SCOPE,
    SVC_CLOCK_INSTANT_INVALID,
    SVC_COMMIT_SHA_INVALID,
    SVC_PROFILE_DIGEST_MISMATCH,
    SVC_RUN_AUTHORIZATION_ID_INVALID,
    check_authorization,
    evaluate_request,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "schemas" / "run_service_authorization.schema.json"
SCHEMA_TEXT = SCHEMA_PATH.read_text(encoding="utf-8")
SCHEMA: Final[dict] = json.loads(SCHEMA_TEXT)
SCOPE_SCHEMA: Final[dict] = SCHEMA["properties"]["scope"]
SCHEMA_ID: Final[str] = "https://hayes-verify.local/schemas/run_service_authorization.schema.json"
COUNTS_PATH = REPO_ROOT / "docs" / "demo3" / "EXPECTED_COUNTS_POST_CRITERIA.json"
MODULE_PATH = Path(request_module.__file__)

TARGET: Final[str] = "https://github.com/oscarmackjr-twg/RiskMVP"
TARGET_COMMIT: Final[str] = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
AUTHORIZATION_ID: Final[str] = "RSA-PHASE41-TEST-01"
OTHER_AUTHORIZATION_ID: Final[str] = "RSA-PHASE41-TEST-02"
WINDOW_START: Final[str] = "2026-10-01T00:00:00Z"
WINDOW_END: Final[str] = "2026-11-01T00:00:00Z"
NOW: Final[str] = "2026-10-17T12:00:00Z"
OTHER_COMMIT: Final[str] = hashlib.sha256(b"not the target commit").hexdigest()[:40]
OTHER_DIGEST: Final[str] = hashlib.sha256(b"not the approved profile").hexdigest()

VALID_REQUEST: Final[dict] = {
    "target_repository": TARGET,
    "commit_sha": TARGET_COMMIT,
    "profile_digest": APPROVED_PROFILE_DIGEST,
    "control_ids": list(APPROVED_CONTROL_IDS),
    "ems_authority_pin": {
        "ems_commit": CONFIRMED_EMS_COMMIT,
        "authority_path": AUTHORITY_PATH,
        "authority_blob": CONFIRMED_AUTHORITY_BLOB,
    },
    "run_authorization_id": AUTHORIZATION_ID,
}

VALID_AUTHORIZATION: Final[dict] = {
    "record_kind": "RUN_SERVICE_AUTHORIZATION",
    "authorization_id": AUTHORIZATION_ID,
    "window_start_utc": WINDOW_START,
    "window_end_utc": WINDOW_END,
    "scope": {
        "target_repository": TARGET,
        "commit_sha": TARGET_COMMIT,
        "profile_digest": APPROVED_PROFILE_DIGEST,
    },
}

# WR41-03 (developer ruling, 41-RULINGS-WR.md, "Declare all seven"): every window value the hand
# check refuses and the schema's pattern admits, February 30 and the six the review found.
OUT_OF_RANGE_INSTANTS: Final[tuple[tuple[str, str], ...]] = (
    ("leap_second", "2026-06-30T23:59:60Z"),
    ("hour_24", "2026-10-01T24:00:00Z"),
    ("second_61", "2026-10-01T00:00:61Z"),
    ("year_zero", "0000-10-01T00:00:00Z"),
    ("month_zero", "2026-00-01T00:00:00Z"),
    ("day_91", "2026-10-91T00:00:00Z"),
)
HAND_STRICTER_THAN_SCHEMA: Final[frozenset[str]] = frozenset(
    {"window_start_utc:calendar_invalid", "window_end_utc:calendar_invalid"}
    | {
        field + ":" + label
        for field in ("window_start_utc", "window_end_utc")
        for label, _value in OUT_OF_RANGE_INSTANTS
    }
)

UNICODE_ONE: Final[str] = chr(0x0661)
NON_ASCII_E: Final[str] = chr(0x00E9)
CALENDAR_INVALID: Final[str] = "2026-02-30T00:00:00Z"


class _Absent:
    def __repr__(self) -> str:
        return "<absent>"


ABSENT: Final[_Absent] = _Absent()

COMMON_DEGENERATE: Final[tuple[tuple[str, object], ...]] = (
    ("absent", ABSENT),
    ("none", None),
    ("empty", ""),
    ("blank", "   "),
    ("empty_list", []),
    ("empty_object", {}),
    ("zero", 0),
    ("true", True),
    ("one", 1),
)

WINDOW_DEFECTS: Final[tuple[tuple[str, object], ...]] = (
    ("absent", ABSENT),
    ("none", None),
    ("empty", ""),
    ("date_only", "2026-10-01"),
    ("plus_offset", "2026-10-01T00:00:00+00:00"),
    ("calendar_invalid", CALENDAR_INVALID),
)


def _request() -> dict:
    return copy.deepcopy(VALID_REQUEST)


def _authorization() -> dict:
    return copy.deepcopy(VALID_AUTHORIZATION)


def _string_variants(valid: str) -> tuple[tuple[str, object], ...]:
    return (
        ("trailing_newline", valid + "\n"),
        ("leading_space", " " + valid),
        ("trailing_space", valid + " "),
    )


def _hex_variants(valid: str) -> tuple[tuple[str, object], ...]:
    return (
        *_string_variants(valid),
        ("short", valid[:-1]),
        ("long", valid + "a"),
        ("uppercase", valid.upper()),
        ("unicode_digit", valid[:-1] + UNICODE_ONE),
    )


def _degenerate_values(path: tuple[str, ...]) -> tuple[tuple[str, object], ...]:
    """Every degenerate value planted for the field at `path`, beyond the common nine."""
    field = path[-1]
    if field == "record_kind":
        return (
            *_string_variants(AUTHORIZATION_RECORD_KIND),
            ("lowercase", AUTHORIZATION_RECORD_KIND.lower()),
            ("aa4_record_kind", "AUTHORIZATION_OF_" + "RECORD"),
            ("false", False),
        )
    if field == "authorization_id":
        return (
            *_string_variants(AUTHORIZATION_ID),
            ("lowercase", AUTHORIZATION_ID.lower()),
            ("prefix_only", "RSA-"),
            ("too_short", "RSA-AB"),
            ("too_long", "RSA-" + "A" * 64),
            ("ems_commit_as_id", CONFIRMED_EMS_COMMIT),
            ("unicode_digit", "RSA-PHASE" + UNICODE_ONE),
            ("false", False),
        )
    if field in ("window_start_utc", "window_end_utc"):
        valid = VALID_AUTHORIZATION[field]
        return (
            *_string_variants(valid),
            ("date_only", "2026-10-01"),
            ("plus_offset", "2026-10-01T00:00:00+00:00"),
            ("calendar_invalid", CALENDAR_INVALID),
            *OUT_OF_RANGE_INSTANTS,
            ("fractional", valid[:-1] + ".000Z"),
            ("lowercase_z", valid[:-1] + "z"),
            ("unicode_digit", valid[:3] + UNICODE_ONE + valid[4:]),
            ("false", False),
        )
    if field == "scope":
        extra = copy.deepcopy(VALID_AUTHORIZATION["scope"])
        extra["control_ids"] = list(APPROVED_CONTROL_IDS)
        missing = copy.deepcopy(VALID_AUTHORIZATION["scope"])
        del missing["profile_digest"]
        return (
            ("a_string", TARGET),
            ("a_list", [TARGET]),
            ("extra_field", extra),
            ("missing_field", missing),
            ("the_request", copy.deepcopy(VALID_REQUEST)),
        )
    if field == "target_repository":
        return (
            *_string_variants(TARGET),
            ("http_scheme", "http://github.com/oscarmackjr-twg/RiskMVP"),
            ("owner_only", "https://github.com/oscarmackjr-twg"),
            ("over_length", "https://github.com/" + "a" * 190 + "/RiskMVP"),
            ("unicode_letter", "https://github.com/oscarmackjr-twg/Risk" + NON_ASCII_E),
            ("false", False),
        )
    if field == "commit_sha":
        return (*_hex_variants(TARGET_COMMIT), ("false", False))
    if field == "profile_digest":
        return (*_hex_variants(APPROVED_PROFILE_DIGEST), ("false", False))
    raise AssertionError(f"no degenerate values declared for {path}")


def _mutated(path: tuple[str, ...], value: object) -> dict:
    authorization = _authorization()
    target = authorization
    for segment in path[:-1]:
        target = target[segment]
    if value is ABSENT:
        del target[path[-1]]
    else:
        target[path[-1]] = copy.deepcopy(value)
    return authorization


def _field_paths() -> list[tuple[str, ...]]:
    paths = [(name,) for name in sorted(AUTHORIZATION_FIELDS)]
    paths.extend(("scope", name) for name in sorted(SCOPE_FIELDS))
    return paths


def _expected_code(path: tuple[str, ...], value: object) -> str:
    if path == ("authorization_id",) and type(value) is str:
        return SVC_AUTHORIZATION_ABSENT
    return SVC_AUTHORIZATION_MALFORMED


def _degenerate_cases() -> list[tuple[str, dict, str]]:
    cases: list[tuple[str, dict, str]] = []
    for path in _field_paths():
        for label, value in (*COMMON_DEGENERATE, *_degenerate_values(path)):
            name = ".".join(path) + ":" + label
            cases.append((name, _mutated(path, value), _expected_code(path, value)))
    return cases


def _missing_window_cases() -> list[tuple[str, dict]]:
    return [
        (field + ":" + label, _mutated((field,), value))
        for field in ("window_start_utc", "window_end_utc")
        for label, value in WINDOW_DEFECTS
    ]


def _agreement_cases() -> list[tuple[str, object]]:
    merged: dict[str, object] = {"valid": _authorization()}
    for label, case, _code in _degenerate_cases():
        merged[label] = case
    for label, case in _missing_window_cases():
        assert label in merged, label
        assert merged[label] == case, label
    merged["not_an_object:none"] = None
    merged["not_an_object:list"] = [_authorization()]
    merged["not_an_object:string"] = AUTHORIZATION_ID
    merged["root_unknown_field"] = dict(_authorization(), status="granted")
    merged["other_id"] = _mutated(("authorization_id",), OTHER_AUTHORIZATION_ID)
    merged["other_commit"] = _mutated(("scope", "commit_sha"), OTHER_COMMIT)
    merged["inverted_window"] = dict(
        _authorization(), window_start_utc=WINDOW_END, window_end_utc=WINDOW_START
    )
    return list(merged.items())


def test_the_authorization_schema_is_closed_and_every_string_is_constrained() -> None:
    assert open_object_problems(SCHEMA) == []
    assert unconstrained_string_pointers(SCHEMA) == []
    assert name_shape_problems(SCHEMA) == []
    assert discovery_id_problems(SCHEMA) == []
    assert SCHEMA_TEXT == schema_canonical_text(SCHEMA)
    assert SCHEMA["$id"] == SCHEMA_ID
    assert SCHEMA["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    assert SCHEMA["additionalProperties"] is False
    assert SCOPE_SCHEMA["additionalProperties"] is False
    assert sorted(SCHEMA["required"]) == sorted(SCHEMA["properties"])
    assert sorted(SCOPE_SCHEMA["required"]) == sorted(SCOPE_SCHEMA["properties"])
    assert set(SCHEMA["properties"]) == AUTHORIZATION_FIELDS
    assert set(SCOPE_SCHEMA["properties"]) == SCOPE_FIELDS
    assert SCHEMA["properties"]["record_kind"]["const"] == "RUN_SERVICE_AUTHORIZATION"
    assert AUTHORIZATION_RECORD_KIND == "RUN_SERVICE_AUTHORIZATION"
    assert "AUTHORIZATION_OF_" + "RECORD" not in SCHEMA_TEXT
    assert "result_states" not in SCHEMA
    assert "evaluation_states" not in SCHEMA
    Draft202012Validator.check_schema(SCHEMA)
    assert Draft202012Validator(SCHEMA).is_valid(_authorization())


def test_five_defects_give_five_distinct_codes() -> None:
    cases = [
        ("absent", None, frozenset(), NOW),
        (
            "malformed",
            {k: v for k, v in _authorization().items() if k != "scope"},
            frozenset(),
            NOW,
        ),
        ("expired", _authorization(), frozenset(), WINDOW_END),
        ("out_of_scope", _mutated(("scope", "commit_sha"), OTHER_COMMIT), frozenset(), NOW),
        ("already_consumed", _authorization(), frozenset({AUTHORIZATION_ID}), NOW),
    ]
    results = [
        check_authorization(_request(), authorization, ledger, now)
        for _label, authorization, ledger, now in cases
    ]
    assert results == list(AUTHORIZATION_DEFECT_CODES)
    assert results == [
        SVC_AUTHORIZATION_ABSENT,
        SVC_AUTHORIZATION_MALFORMED,
        SVC_AUTHORIZATION_EXPIRED,
        SVC_AUTHORIZATION_OUT_OF_SCOPE,
        SVC_AUTHORIZATION_ALREADY_CONSUMED,
    ]
    assert len(set(results)) == 5
    via_evaluate = [
        evaluate_request(_request(), authorization, ledger, now)
        for _label, authorization, ledger, now in cases
    ]
    assert via_evaluate == results
    assert check_authorization(_request(), _authorization(), frozenset(), NOW) is None


def test_an_unparseable_now_is_refused_first_and_is_not_a_defect_code() -> None:
    assert SVC_CLOCK_INSTANT_INVALID not in AUTHORIZATION_DEFECT_CODES
    assert AUTHORIZATION_REFUSAL_CODES[0] == SVC_CLOCK_INSTANT_INVALID
    bad_now = (
        "2026-10-17T12:00:00+00:00",
        "2026-02-30T12:00:00Z",
        "2026-10-1" + UNICODE_ONE + "T12:00:00Z",
        NOW + "\n",
        None,
        20261017,
    )
    for now in bad_now:
        assert check_authorization(_request(), None, frozenset(), now) == (
            SVC_CLOCK_INSTANT_INVALID
        ), repr(now)
        assert check_authorization(_request(), _authorization(), frozenset(), now) == (
            SVC_CLOCK_INSTANT_INVALID
        ), repr(now)
        assert evaluate_request(_request(), None, frozenset(), now) == (
            SVC_CLOCK_INSTANT_INVALID
        ), repr(now)


def test_an_authorization_for_another_id_is_refused_absent() -> None:
    other = _mutated(("authorization_id",), OTHER_AUTHORIZATION_ID)
    assert Draft202012Validator(SCHEMA).is_valid(other)
    assert request_module._authorization_well_formed(_request(), other, frozenset(), NOW)
    assert check_authorization(_request(), other, frozenset(), NOW) == SVC_AUTHORIZATION_ABSENT
    assert evaluate_request(_request(), other, frozenset(), NOW) == SVC_AUTHORIZATION_ABSENT
    request = _request()
    request["run_authorization_id"] = OTHER_AUTHORIZATION_ID
    assert check_authorization(request, other, frozenset(), NOW) is None


def test_window_boundaries_start_inclusive_end_exclusive() -> None:
    def code(now: str, authorization: dict | None = None) -> str | None:
        chosen = _authorization() if authorization is None else authorization
        return check_authorization(_request(), chosen, frozenset(), now)

    assert code(WINDOW_START) is None
    assert code("2026-09-30T23:59:59Z") == SVC_AUTHORIZATION_EXPIRED
    assert code(WINDOW_END) == SVC_AUTHORIZATION_EXPIRED
    assert code("2026-10-31T23:59:59Z") is None
    assert code("2027-01-01T00:00:00Z") == SVC_AUTHORIZATION_EXPIRED
    inverted = dict(_authorization(), window_start_utc=WINDOW_END, window_end_utc=WINDOW_START)
    assert code(NOW, inverted) == SVC_AUTHORIZATION_EXPIRED
    assert code(WINDOW_START, inverted) == SVC_AUTHORIZATION_EXPIRED
    assert code(WINDOW_END, inverted) == SVC_AUTHORIZATION_EXPIRED


def test_a_missing_or_unparseable_window_is_malformed_never_valid() -> None:
    cases = _missing_window_cases()
    assert len(cases) == 12
    for label, case in cases:
        assert check_authorization(_request(), case, frozenset(), NOW) == (
            SVC_AUTHORIZATION_MALFORMED
        ), label
        assert evaluate_request(_request(), case, frozenset(), NOW) is not None, label


def test_an_id_in_the_consumed_set_is_refused() -> None:
    consumed = frozenset({AUTHORIZATION_ID})
    assert check_authorization(_request(), _authorization(), consumed, NOW) == (
        SVC_AUTHORIZATION_ALREADY_CONSUMED
    )
    both = frozenset({AUTHORIZATION_ID, OTHER_AUTHORIZATION_ID})
    assert check_authorization(_request(), _authorization(), both, NOW) == (
        SVC_AUTHORIZATION_ALREADY_CONSUMED
    )
    other = frozenset({OTHER_AUTHORIZATION_ID})
    assert check_authorization(_request(), _authorization(), other, NOW) is None
    assert evaluate_request(_request(), _authorization(), other, NOW) is None


def test_a_ledger_that_is_not_a_frozenset_is_a_type_error() -> None:
    ledgers = ([AUTHORIZATION_ID], {AUTHORIZATION_ID}, (AUTHORIZATION_ID,), None, {})
    for ledger in ledgers:
        with pytest.raises(TypeError):
            check_authorization(_request(), _authorization(), ledger, NOW)
        with pytest.raises(TypeError):
            evaluate_request(_request(), _authorization(), ledger, NOW)
        with pytest.raises(TypeError):
            evaluate_request(None, None, ledger, None)
    with pytest.raises(TypeError):
        check_authorization(_request(), _authorization(), set(), NOW)


def test_ems_authority_supplied_as_the_authorization_is_refused() -> None:
    triple = {
        "ems_commit": CONFIRMED_EMS_COMMIT,
        "authority_path": AUTHORITY_PATH,
        "authority_blob": CONFIRMED_AUTHORITY_BLOB,
    }
    basis = json.loads(COUNTS_PATH.read_text(encoding="utf-8"))["applicability_basis"]
    # D67-04: the demo3 counts basis is DEMO-1A history at the superseded commit.
    assert basis["ems_pin"] == SUPERSEDED_EMS_COMMIT
    own_pin = copy.deepcopy(VALID_REQUEST["ems_authority_pin"])
    validator = Draft202012Validator(SCHEMA)
    for label, supplied in (("triple", triple), ("basis", basis), ("own_pin", own_pin)):
        assert not validator.is_valid(supplied), label
        assert check_authorization(_request(), supplied, frozenset(), NOW) == (
            SVC_AUTHORIZATION_MALFORMED
        ), label
        assert evaluate_request(_request(), supplied, frozenset(), NOW) == (
            SVC_AUTHORIZATION_MALFORMED
        ), label
    ems_as_id = _request()
    ems_as_id["run_authorization_id"] = CONFIRMED_EMS_COMMIT
    assert evaluate_request(ems_as_id, _authorization(), frozenset(), NOW) == (
        SVC_RUN_AUTHORIZATION_ID_INVALID
    )
    record = _mutated(("authorization_id",), CONFIRMED_EMS_COMMIT)
    assert check_authorization(_request(), record, frozenset(), NOW) == SVC_AUTHORIZATION_ABSENT
    assert evaluate_request(_request(), record, frozenset(), NOW) == SVC_AUTHORIZATION_ABSENT
    every = [
        evaluate_request(_request(), supplied, frozenset(), NOW)
        for supplied in (triple, basis, own_pin, record)
    ]
    every.append(evaluate_request(ems_as_id, _authorization(), frozenset(), NOW))
    assert None not in every


def test_authorization_id_pattern_is_disjoint_from_every_ems_pin_value() -> None:
    values = [
        CONFIRMED_EMS_COMMIT,
        CONFIRMED_AUTHORITY_BLOB,
        AUTHORITY_PATH,
        APPROVED_PROFILE_DIGEST,
        "RUN_SERVICE_AUTHORIZATION",
        OTHER_COMMIT,
        OTHER_DIGEST,
    ]
    for seed in range(32):
        material = f"seed-{seed}".encode("ascii")
        values.append(hashlib.sha1(material).hexdigest())
        values.append(hashlib.sha256(material).hexdigest())
    values.extend(value.upper() for value in list(values))
    values.extend(("0" * 40, "f" * 64, "F" * 40, "A" * 64))
    for value in values:
        assert re.fullmatch(AUTHORIZATION_ID_PATTERN, value) is None, value
    assert AUTHORIZATION_ID_PATTERN.startswith("RSA-")
    assert re.fullmatch(AUTHORIZATION_ID_PATTERN, AUTHORIZATION_ID) is not None


@pytest.mark.parametrize("path", _field_paths(), ids=[".".join(p) for p in _field_paths()])
def test_each_authorization_field_degenerate_value_is_refused(path: tuple[str, ...]) -> None:
    assert {p[0] for p in _field_paths() if len(p) == 1} == set(SCHEMA["properties"])
    assert {p[1] for p in _field_paths() if len(p) == 2} == set(SCOPE_SCHEMA["properties"])
    assert check_authorization(_request(), _authorization(), frozenset(), NOW) is None
    values = (*COMMON_DEGENERATE, *_degenerate_values(path))
    assert len(values) >= 13, (path, len(values))
    wrong = {}
    for label, value in values:
        expected = _expected_code(path, value)
        found = check_authorization(_request(), _mutated(path, value), frozenset(), NOW)
        if found != expected:
            wrong[label] = (found, expected)
    assert wrong == {}, path


def test_hand_checks_agree_with_the_authorization_schema() -> None:
    assert HAND_STRICTER_THAN_SCHEMA != frozenset()
    validator = Draft202012Validator(SCHEMA)
    cases = _agreement_cases()
    labels = [label for label, _case in cases]
    assert len(labels) == len(set(labels))
    for required in (
        "authorization_id:unicode_digit",
        "window_start_utc:unicode_digit",
        "scope.commit_sha:unicode_digit",
        "authorization_id:trailing_newline",
        "window_end_utc:trailing_newline",
        "scope.target_repository:trailing_newline",
        "record_kind:false",
        "scope.profile_digest:false",
        *HAND_STRICTER_THAN_SCHEMA,
    ):
        assert required in labels, required

    def hand(case: object) -> bool:
        return request_module._authorization_well_formed(_request(), case, frozenset(), NOW)

    disagreements = {
        label: (hand(case), validator.is_valid(case))
        for label, case in cases
        if hand(case) != validator.is_valid(case)
    }
    assert set(disagreements) == set(HAND_STRICTER_THAN_SCHEMA), disagreements
    for label in HAND_STRICTER_THAN_SCHEMA:
        assert disagreements[label] == (False, True), label
    assert any(validator.is_valid(case) for _label, case in cases)
    assert any(not validator.is_valid(case) for _label, case in cases)


def _drive_svc_clock_instant_invalid() -> str | None:
    return check_authorization(_request(), _authorization(), frozenset(), "2026-10-17")


def _drive_svc_authorization_absent() -> str | None:
    return check_authorization(_request(), None, frozenset(), NOW)


def _drive_svc_authorization_malformed() -> str | None:
    malformed = {k: v for k, v in _authorization().items() if k != "scope"}
    return check_authorization(_request(), malformed, frozenset(), NOW)


def _drive_svc_authorization_expired() -> str | None:
    return check_authorization(_request(), _authorization(), frozenset(), WINDOW_END)


def _drive_svc_authorization_out_of_scope() -> str | None:
    other = _mutated(("scope", "commit_sha"), OTHER_COMMIT)
    return check_authorization(_request(), other, frozenset(), NOW)


def _drive_svc_authorization_already_consumed() -> str | None:
    return check_authorization(_request(), _authorization(), frozenset({AUTHORIZATION_ID}), NOW)


LEGS: Final[tuple] = (
    (SVC_CLOCK_INSTANT_INVALID, "_now_ok", _drive_svc_clock_instant_invalid),
    (
        SVC_AUTHORIZATION_ABSENT,
        "_authorization_supplied_for_request",
        _drive_svc_authorization_absent,
    ),
    (
        SVC_AUTHORIZATION_MALFORMED,
        "_authorization_well_formed",
        _drive_svc_authorization_malformed,
    ),
    (SVC_AUTHORIZATION_EXPIRED, "_authorization_in_window", _drive_svc_authorization_expired),
    (
        SVC_AUTHORIZATION_OUT_OF_SCOPE,
        "_authorization_in_scope",
        _drive_svc_authorization_out_of_scope,
    ),
    (
        SVC_AUTHORIZATION_ALREADY_CONSUMED,
        "_authorization_not_consumed",
        _drive_svc_authorization_already_consumed,
    ),
)


def _declared() -> set[tuple[str, str]]:
    return set(request_module._AUTHORIZATION_CHECKS)


def _leg_problems(legs: tuple) -> dict:
    """What is wrong with a leg table: positions with no leg, legs naming no declared position,
    positions with two legs, and drivers not named `_drive_<code lower>`."""
    declared = _declared()
    keys = [(code, predicate) for code, predicate, _driver in legs]
    legged = set(keys)
    return {
        "unlegged": sorted(declared - legged),
        "undeclared": sorted(legged - declared),
        "duplicated": sorted({key for key in keys if keys.count(key) > 1}),
        "misnamed": sorted(
            code for code, _predicate, driver in legs if driver.__name__ != "_drive_" + code.lower()
        ),
    }


def _clean_of_problems(problems: dict) -> bool:
    return all(not found for found in problems.values())


@pytest.mark.parametrize(("code", "predicate_name", "driver"), LEGS, ids=[leg[0] for leg in LEGS])
def test_each_authorization_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, code: str, predicate_name: str, driver
) -> None:
    assert (code, predicate_name) in request_module._AUTHORIZATION_CHECKS
    assert callable(getattr(request_module, predicate_name)), predicate_name
    before = driver()
    monkeypatch.setattr(request_module, predicate_name, lambda *_a, **_k: True)
    follow_on = driver()
    monkeypatch.undo()
    restored = driver()
    assert before == code, (before, code)
    assert follow_on != code, (follow_on, code)
    assert restored == code, (restored, code)


def test_every_authorization_code_has_exactly_one_load_bearing_leg() -> None:
    problems = _leg_problems(LEGS)
    assert _clean_of_problems(problems), problems
    assert len(LEGS) == 6
    assert len(_declared()) == 6
    assert [driver() for _code, _predicate, driver in LEGS] == list(AUTHORIZATION_REFUSAL_CODES)
    duplicated = _leg_problems(LEGS + (LEGS[0],))
    assert duplicated["duplicated"] == [(LEGS[0][0], LEGS[0][1])], duplicated
    missing = _leg_problems(LEGS[1:])
    assert missing["unlegged"] == [(LEGS[0][0], LEGS[0][1])], missing
    assert not _clean_of_problems(duplicated)
    assert not _clean_of_problems(missing)


def test_stages_run_in_the_ruled_order(monkeypatch: pytest.MonkeyPatch) -> None:
    all_three = _request()
    all_three["commit_sha"] = ""
    all_three["profile_digest"] = OTHER_DIGEST
    assert evaluate_request(all_three, None, frozenset(), NOW) == SVC_COMMIT_SHA_INVALID
    assert evaluate_request(all_three, None, frozenset(), None) == SVC_COMMIT_SHA_INVALID
    stage_two = _request()
    stage_two["profile_digest"] = OTHER_DIGEST
    assert evaluate_request(stage_two, None, frozenset(), NOW) == SVC_PROFILE_DIGEST_MISMATCH
    assert evaluate_request(stage_two, None, frozenset(), None) == SVC_PROFILE_DIGEST_MISMATCH
    assert evaluate_request(_request(), None, frozenset(), NOW) == SVC_AUTHORIZATION_ABSENT

    calls: list[str] = []
    for _code, predicate_name in request_module._AUTHORIZATION_CHECKS:
        original = getattr(request_module, predicate_name)

        def counting(*arguments, _name=predicate_name, _original=original):
            calls.append(_name)
            return _original(*arguments)

        monkeypatch.setattr(request_module, predicate_name, counting)
    evaluate_request(all_three, None, frozenset(), NOW)
    evaluate_request(stage_two, None, frozenset(), NOW)
    evaluate_request(stage_two, _authorization(), frozenset({AUTHORIZATION_ID}), None)
    assert calls == []
    assert evaluate_request(_request(), None, frozenset(), NOW) == SVC_AUTHORIZATION_ABSENT
    assert calls == ["_now_ok", "_authorization_supplied_for_request"]
    monkeypatch.undo()


def test_a_fully_valid_request_is_accepted() -> None:
    assert evaluate_request(VALID_REQUEST, VALID_AUTHORIZATION, frozenset(), NOW) is None
    assert evaluate_request(_request(), _authorization(), frozenset(), NOW) is None
    assert check_authorization(_request(), _authorization(), frozenset(), NOW) is None


def test_all_refusal_codes_are_pairwise_distinct_and_equal_their_names() -> None:
    # Phase 67 (D67-05): 22 with SVC_EMS_PIN_SUPERSEDED.
    assert len(REFUSAL_CODES) == 22
    assert len(set(REFUSAL_CODES)) == 22
    assert REFUSAL_CODES == (
        REQUEST_REFUSAL_CODES + PROFILE_REFUSAL_CODES + AUTHORIZATION_REFUSAL_CODES
    )
    assert len(AUTHORIZATION_REFUSAL_CODES) == 6
    assert AUTHORIZATION_DEFECT_CODES == AUTHORIZATION_REFUSAL_CODES[1:]
    for code in REFUSAL_CODES:
        assert getattr(request_module, code) == code, code
        assert code.startswith("SVC_"), code
        assert "ORCH_" not in code, code
        assert code not in CONTROL_OUTCOMES, code


def _entries(directory: Path) -> list[str]:
    return sorted(path.name for path in directory.iterdir()) if directory.is_dir() else []


def _stage_three_cases() -> list[tuple[str, object, frozenset, object, str]]:
    cases: list[tuple[str, object, frozenset, object, str]] = [
        ("clock", _authorization(), frozenset(), "2026-10-17", SVC_CLOCK_INSTANT_INVALID),
        ("absent", None, frozenset(), NOW, SVC_AUTHORIZATION_ABSENT),
        ("expired", _authorization(), frozenset(), WINDOW_END, SVC_AUTHORIZATION_EXPIRED),
        (
            "out_of_scope",
            _mutated(("scope", "commit_sha"), OTHER_COMMIT),
            frozenset(),
            NOW,
            SVC_AUTHORIZATION_OUT_OF_SCOPE,
        ),
        (
            "consumed",
            _authorization(),
            frozenset({AUTHORIZATION_ID}),
            NOW,
            SVC_AUTHORIZATION_ALREADY_CONSUMED,
        ),
    ]
    for label, case, code in _degenerate_cases():
        cases.append((label, case, frozenset(), NOW, code))
    return cases


def test_no_refusal_path_of_any_stage_creates_a_file(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    cases = _stage_three_cases()
    protected = {name: _entries(REPO_ROOT / name) for name in ("evidence", "generated")}
    present = {name: (REPO_ROOT / name).exists() for name in protected}
    before = sorted(str(path) for path in tmp_path.rglob("*"))
    opened: list[object] = []

    def _refuse_open(*arguments, **_keywords):
        opened.append(arguments[:1])
        raise AssertionError("a refusal path opened a file")

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(builtins, "open", _refuse_open)
    monkeypatch.setattr(io, "open", _refuse_open)
    results = [
        (evaluate_request(_request(), authorization, ledger, now), code)
        for _label, authorization, ledger, now, code in cases
    ]
    monkeypatch.undo()

    assert opened == []
    assert all(result == code for result, code in results), results
    assert {code for _result, code in results} == set(AUTHORIZATION_REFUSAL_CODES)
    assert len(results) > 100
    assert sorted(str(path) for path in tmp_path.rglob("*")) == before
    assert {name: (REPO_ROOT / name).exists() for name in protected} == present
    assert {name: _entries(REPO_ROOT / name) for name in protected} == protected


CLOCK_CALLS: Final[frozenset[str]] = frozenset(
    {"now", "utcnow", "today", "time", "monotonic", "perf_counter"}
)


def clock_reads(path: Path) -> list[str]:
    """Every call naming a clock reader, and every import of `time`, in the file's AST."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    hits: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            function = node.func
            if isinstance(function, ast.Name) and function.id in CLOCK_CALLS:
                hits.append(f"{path.name}:{node.lineno}: call {function.id}")
            elif isinstance(function, ast.Attribute) and function.attr in CLOCK_CALLS:
                hits.append(f"{path.name}:{node.lineno}: call {function.attr}")
        elif isinstance(node, ast.Import):
            hits.extend(
                f"{path.name}:{node.lineno}: import time"
                for alias in node.names
                if alias.name.split(".")[0] == "time"
            )
        elif isinstance(node, ast.ImportFrom) and (node.module or "").split(".")[0] == "time":
            hits.append(f"{path.name}:{node.lineno}: import time")
    return hits


def test_the_module_reads_no_clock(tmp_path: Path) -> None:
    assert clock_reads(MODULE_PATH) == []
    planted = tmp_path / "clock_plant.py"
    planted.write_bytes(b"from datetime import datetime\n\nSTAMP = datetime.now()\n")
    assert clock_reads(planted) == ["clock_plant.py:3: call now"]
    imported = tmp_path / "time_plant.py"
    imported.write_bytes(b"import time\n")
    assert clock_reads(imported) == ["time_plant.py:1: import time"]


# CR41-01 (41-REVIEW.md): every other OUT_OF_SCOPE case mutates scope.commit_sha only, so a
# comparison that dropped target_repository or profile_digest stayed green. One well-formed
# mismatch per scope member; the mapping has no default, so a fourth member raises KeyError.
OTHER_SCOPE_VALUES: Final[dict[str, str]] = {
    "target_repository": "https://github.com/oscarmackjr-twg/OtherRepository",
    "commit_sha": OTHER_COMMIT,
    "profile_digest": OTHER_DIGEST,
}


@pytest.mark.parametrize("member", sorted(SCOPE_FIELDS))
def test_each_scope_member_mismatch_is_out_of_scope(member: str) -> None:
    record = _mutated(("scope", member), OTHER_SCOPE_VALUES[member])
    assert record["scope"][member] != _request()[member]
    assert Draft202012Validator(SCHEMA).is_valid(record)
    refused = SVC_AUTHORIZATION_OUT_OF_SCOPE
    assert check_authorization(_request(), record, frozenset(), NOW) == refused
    assert evaluate_request(_request(), record, frozenset(), NOW) == refused


CASE_VARIANT_TARGET: Final[str] = "https://github.com/OSCARMACKJR-TWG/riskmvp"


def test_a_case_variant_target_fails_the_authorization_scope_match() -> None:
    """D49-01, threat row T-49-02 (accept): case stays byte-exact in the request identity.

    A case-variant target passes stage 1 and mints its own run id, so the exact scope match is
    what refuses it under the unchanged authorization. A second run under one authorization is
    refused by `test_a_consumed_authorization_cannot_start_a_run` and
    `test_a_stale_consumed_set_journals_a_spent_authorization` (`test_run_service_single_use.py`).
    """
    refused = SVC_AUTHORIZATION_OUT_OF_SCOPE
    for target in (CASE_VARIANT_TARGET, CASE_VARIANT_TARGET + ".GIT"):
        request = _request()
        request["target_repository"] = target
        assert request_module.check_request(request) is None, target
        assert check_authorization(request, _authorization(), frozenset(), NOW) == refused
        assert evaluate_request(request, _authorization(), frozenset(), NOW) == refused


def test_a_dot_git_scope_target_is_malformed() -> None:
    """D49-01: an authorization whose scope target ends in `.git` is malformed, not in scope."""
    record = _mutated(("scope", "target_repository"), TARGET + ".git")
    request = _request()
    request["target_repository"] = TARGET + ".git"
    assert check_authorization(request, record, frozenset(), NOW) == SVC_AUTHORIZATION_MALFORMED
    assert not Draft202012Validator(SCHEMA).is_valid(record)
    assert Draft202012Validator(SCHEMA).is_valid(_authorization())
