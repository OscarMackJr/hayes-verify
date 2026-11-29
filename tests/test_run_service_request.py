"""SVC-01 and SVC-03: the run-service request contract refuses with its own codes (D41-01..D41-06).

* SVC-01: every bound field, and every EMS pin sub-field, is mutated over a degenerate-value matrix
  whose keys equal the schema's properties; each mutation is refused with that field's own code.
  An unknown field at the root or in the pin is refused (the closed-schema negative control).
* D41-14: the hand checks agree with `schemas/run_service_request.schema.json` under
  `Draft202012Validator` on the same planted cases; no case is declared hand-stricter.
* D41-06: each stage-1 and stage-2 code has exactly one load-bearing leg, disarmed in memory by
  rebinding the predicate on the module object, never by editing a file.
* SVC-03: a profile digest, a control set or an EMS pin other than the approved values is
  refused with its own code, and no refusal path creates a file.
* D41-01 and D41-02: the identity is the canonical text of the six request fields; the run id
  carries the whole digest.
"""

from __future__ import annotations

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
from hayes_verify.aa4_run_record_sink import serialize_record
from hayes_verify.demo1a_applicability_resolution import CONFIRMED_EMS_PIN
from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES, document_sha256
from hayes_verify.demo3_control_collectors import CONTROL_BINDINGS
from hayes_verify.fixture_package_launcher import BOUND_AUTHORITY_BLOB
from hayes_verify.run_service_request import (
    APPLICABILITY_AUTHORITY_BLOB,
    APPLICABILITY_AUTHORITY_PATH,
    APPLICABILITY_EMS_COMMIT,
    APPROVED_CONTROL_IDS,
    APPROVED_PROFILE_DIGEST,
    AUTHORITY_PATH,
    CONFIRMED_AUTHORITY_BLOB,
    CONFIRMED_EMS_COMMIT,
    EMS_PIN_2_0_3,
    PROFILE_REFUSAL_CODES,
    REQUEST_FIELDS,
    REQUEST_REFUSAL_CODES,
    SUPERSEDED_AUTHORITY_BLOB,
    SUPERSEDED_AUTHORITY_PATH,
    SUPERSEDED_EMS_COMMIT,
    SVC_COMMIT_SHA_INVALID,
    SVC_CONTROL_IDS_INVALID,
    SVC_CONTROL_SET_MISMATCH,
    SVC_EMS_AUTHORITY_BLOB_INVALID,
    SVC_EMS_AUTHORITY_PATH_INVALID,
    SVC_EMS_COMMIT_INVALID,
    SVC_EMS_PIN_INVALID,
    SVC_EMS_PIN_MISMATCH,
    SVC_EMS_PIN_SUPERSEDED,
    SVC_EMS_PIN_UNKNOWN_FIELD,
    SVC_PROFILE_DIGEST_INVALID,
    SVC_PROFILE_DIGEST_MISMATCH,
    SVC_REQUEST_NOT_AN_OBJECT,
    SVC_REQUEST_UNKNOWN_FIELD,
    SVC_RUN_AUTHORIZATION_ID_INVALID,
    SVC_TARGET_REPOSITORY_INVALID,
    canonical_text,
    check_profile_and_control_set,
    check_request,
    identity_of,
    is_utc_instant,
    request_digest,
    run_id_for,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "schemas" / "run_service_request.schema.json"
SCHEMA_TEXT = SCHEMA_PATH.read_text(encoding="utf-8")
SCHEMA: Final[dict] = json.loads(SCHEMA_TEXT)
PIN_SCHEMA: Final[dict] = SCHEMA["properties"]["ems_authority_pin"]
SCHEMA_ID: Final[str] = "https://hayes-verify.local/schemas/run_service_request.schema.json"
PROFILE_PATH = REPO_ROOT / "docs" / "demo1a" / "DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json"
COUNTS_PATH = REPO_ROOT / "docs" / "demo3" / "EXPECTED_COUNTS_POST_CRITERIA.json"
NEW_PROFILE_PATH = REPO_ROOT / "docs" / "run_service" / "RUN_SERVICE_APPROVED_PROFILE_2_0_3.json"
PINNED_RECORDS_PATH = REPO_ROOT / "docs" / "run_service" / "PINNED_APPLICABILITY_RECORDS.json"

TARGET: Final[str] = "https://github.com/oscarmackjr-twg/RiskMVP"
TARGET_COMMIT: Final[str] = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
AUTHORIZATION_ID: Final[str] = "RSA-PHASE41-TEST-01"

VALID: Final[dict] = {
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

FIELD_CODES: Final[dict[str, str]] = {
    "target_repository": SVC_TARGET_REPOSITORY_INVALID,
    "commit_sha": SVC_COMMIT_SHA_INVALID,
    "profile_digest": SVC_PROFILE_DIGEST_INVALID,
    "control_ids": SVC_CONTROL_IDS_INVALID,
    "ems_authority_pin": SVC_EMS_PIN_INVALID,
    "run_authorization_id": SVC_RUN_AUTHORIZATION_ID_INVALID,
}
PIN_FIELD_CODES: Final[dict[str, str]] = {
    "ems_commit": SVC_EMS_COMMIT_INVALID,
    "authority_path": SVC_EMS_AUTHORITY_PATH_INVALID,
    "authority_blob": SVC_EMS_AUTHORITY_BLOB_INVALID,
}

HAND_STRICTER_THAN_SCHEMA: Final[frozenset[str]] = frozenset()

UNICODE_ONE: Final[str] = chr(0x0661)
UNICODE_TWO: Final[str] = chr(0x0662)
NON_ASCII_E: Final[str] = chr(0x00E9)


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
        ("all_unicode_digits", UNICODE_ONE * len(valid)),
    )


def _degenerate_values(path: tuple[str, ...]) -> tuple[tuple[str, object], ...]:
    """Every degenerate value planted for the field at `path`, beyond the common nine."""
    field = path[-1]
    if field == "target_repository":
        return (
            *_string_variants(TARGET),
            ("http_scheme", "http://github.com/oscarmackjr-twg/RiskMVP"),
            ("other_host", "https://gitlab.com/oscarmackjr-twg/RiskMVP"),
            ("owner_only", "https://github.com/oscarmackjr-twg"),
            ("three_segments", TARGET + "/tree"),
            ("over_length", "https://github.com/" + "a" * 190 + "/RiskMVP"),
            ("unicode_letter", "https://github.com/oscarmackjr-twg/Risk" + NON_ASCII_E),
        )
    if field in ("commit_sha", "ems_commit"):
        return _hex_variants(TARGET_COMMIT if field == "commit_sha" else CONFIRMED_EMS_COMMIT)
    if field == "authority_blob":
        return _hex_variants(CONFIRMED_AUTHORITY_BLOB)
    if field == "profile_digest":
        return _hex_variants(APPROVED_PROFILE_DIGEST)
    if field == "authority_path":
        return (
            *_string_variants(AUTHORITY_PATH),
            ("other_path", "registry/other_authority.json"),
            ("uppercase", AUTHORITY_PATH.upper()),
        )
    if field == "run_authorization_id":
        return (
            *_string_variants(AUTHORIZATION_ID),
            ("lowercase", AUTHORIZATION_ID.lower()),
            ("prefix_only", "RSA-"),
            ("too_short", "RSA-AB"),
            ("too_long", "RSA-" + "A" * 64),
            ("ems_commit_as_id", CONFIRMED_EMS_COMMIT),
            ("unicode_digit", "RSA-PHASE" + UNICODE_ONE),
        )
    if field == "control_ids":
        ids = list(APPROVED_CONTROL_IDS)
        return (
            ("tuple", tuple(ids)),
            ("holds_an_int", [*ids[:-1], 79]),
            ("lowercase_id", [*ids[:-1], ids[-1].lower()]),
            ("trailing_newline_id", [*ids[:-1], ids[-1] + "\n"]),
            ("leading_space_id", [*ids[:-1], " " + ids[-1]]),
            ("unicode_digit_id", [*ids[:-1], "EMS-CTRL-" + UNICODE_ONE * 3]),
            ("bool_id", [*ids[:-1], True]),
            ("a_string", ids[0]),
        )
    if field == "ems_authority_pin":
        return (("a_string", CONFIRMED_EMS_COMMIT), ("a_list", [CONFIRMED_EMS_COMMIT]))
    raise AssertionError(f"no degenerate values declared for {path}")


def _mutated(path: tuple[str, ...], value: object) -> object:
    request = copy.deepcopy(VALID)
    target = request
    for segment in path[:-1]:
        target = target[segment]
    if value is ABSENT:
        del target[path[-1]]
    else:
        target[path[-1]] = copy.deepcopy(value)
    return request


def _field_paths() -> list[tuple[str, ...]]:
    paths = [(name,) for name in sorted(FIELD_CODES)]
    paths.extend(("ems_authority_pin", name) for name in sorted(PIN_FIELD_CODES))
    return paths


def _code_of(path: tuple[str, ...]) -> str:
    return FIELD_CODES[path[0]] if len(path) == 1 else PIN_FIELD_CODES[path[1]]


def _cases_for(path: tuple[str, ...]) -> list[tuple[str, object]]:
    common = [
        (label, value)
        for label, value in COMMON_DEGENERATE
        if not (path == ("control_ids",) and label == "empty_list")
    ]
    return [*common, *_degenerate_values(path)]


def _degenerate_cases() -> list[tuple[str, object, str]]:
    cases: list[tuple[str, object, str]] = []
    for path in _field_paths():
        for label, value in _cases_for(path):
            cases.append((".".join(path) + ":" + label, _mutated(path, value), _code_of(path)))
    return cases


def _unknown_field_cases() -> list[tuple[str, object, str]]:
    root = copy.deepcopy(VALID)
    root["submitted_by"] = "developer"
    pin = copy.deepcopy(VALID)
    pin["ems_authority_pin"]["resolver"] = "resolve_control_applicability"
    return [
        ("root_unknown_field", root, SVC_REQUEST_UNKNOWN_FIELD),
        ("pin_unknown_field", pin, SVC_EMS_PIN_UNKNOWN_FIELD),
    ]


def _not_an_object_cases() -> list[tuple[str, object, str]]:
    return [
        ("request_none", None, SVC_REQUEST_NOT_AN_OBJECT),
        ("request_list", [copy.deepcopy(VALID)], SVC_REQUEST_NOT_AN_OBJECT),
        ("request_string", "request", SVC_REQUEST_NOT_AN_OBJECT),
        ("request_true", True, SVC_REQUEST_NOT_AN_OBJECT),
    ]


def _with(path: tuple[str, ...], value: object) -> dict:
    request = _mutated(path, value)
    assert isinstance(request, dict)
    return request


OTHER_DIGEST: Final[str] = hashlib.sha256(b"not the approved profile").hexdigest()
OTHER_COMMIT: Final[str] = hashlib.sha256(b"not the confirmed commit").hexdigest()[:40]


def _stage_two_cases() -> list[tuple[str, dict, str]]:
    ids = list(APPROVED_CONTROL_IDS)
    return [
        ("wrong_digest", _with(("profile_digest",), OTHER_DIGEST), SVC_PROFILE_DIGEST_MISMATCH),
        ("extra_id", _with(("control_ids",), [*ids, "EMS-CTRL-001"]), SVC_CONTROL_SET_MISMATCH),
        ("missing_id", _with(("control_ids",), ids[:-1]), SVC_CONTROL_SET_MISMATCH),
        ("duplicate_id", _with(("control_ids",), [*ids, ids[0]]), SVC_CONTROL_SET_MISMATCH),
        (
            "duplicate_in_place",
            _with(("control_ids",), [*ids[:-1], ids[0]]),
            SVC_CONTROL_SET_MISMATCH,
        ),
        ("empty_list", _with(("control_ids",), []), SVC_CONTROL_SET_MISMATCH),
        (
            "wrong_ems_commit",
            _with(("ems_authority_pin", "ems_commit"), OTHER_COMMIT),
            SVC_EMS_PIN_MISMATCH,
        ),
        (
            "wrong_blob",
            _with(("ems_authority_pin", "authority_blob"), OTHER_COMMIT),
            SVC_EMS_PIN_MISMATCH,
        ),
        (
            "superseded_commit",
            _with(("ems_authority_pin", "ems_commit"), SUPERSEDED_EMS_COMMIT),
            SVC_EMS_PIN_SUPERSEDED,
        ),
    ]


def _bool_for_each_string() -> list[tuple[str, object]]:
    planted: list[tuple[str, object]] = []
    for path in _field_paths():
        if path == ("control_ids",) or path == ("ems_authority_pin",):
            continue
        planted.append((".".join(path) + ":false", _mutated(path, False)))
    return planted


def _agreement_cases() -> list[tuple[str, object]]:
    cases: list[tuple[str, object]] = [("valid", copy.deepcopy(VALID))]
    cases.extend((label, case) for label, case, _code in _degenerate_cases())
    cases.extend((label, case) for label, case, _code in _unknown_field_cases())
    cases.extend((label, case) for label, case, _code in _not_an_object_cases())
    cases.extend((label, case) for label, case, _code in _stage_two_cases())
    cases.extend(_bool_for_each_string())
    cases.append(("control_ids:one_tuple", _mutated(("control_ids",), ("EMS-CTRL-009",))))
    cases.append(("empty_pin", _mutated(("ems_authority_pin",), {})))
    cases.append(("reversed_ids", _mutated(("control_ids",), list(reversed(APPROVED_CONTROL_IDS)))))
    # D49-01 (WR41-02): the trailing `.git` rule and the case accept row, hand check vs schema.
    cases.extend(
        (label, _mutated(("target_repository",), target))
        for label, target in (
            ("target_repository:dot_git", TARGET + ".git"),
            ("target_repository:dot_git_twice", TARGET + ".git.git"),
            ("target_repository:short_dot_git", "https://github.com/oscarmackjr-twg/a.git"),
            ("target_repository:upper_dot_git", TARGET + ".GIT"),
            ("target_repository:dot_gitx", TARGET + ".gitx"),
            ("target_repository:dot_git_owner", "https://github.com/oscar.git/RiskMVP"),
            ("target_repository:case_variant", "https://github.com/OSCARMACKJR-TWG/riskmvp"),
        )
    )
    return cases


def test_the_request_schema_is_closed_and_every_string_is_constrained() -> None:
    assert open_object_problems(SCHEMA) == []
    assert unconstrained_string_pointers(SCHEMA) == []
    assert name_shape_problems(SCHEMA) == []
    assert discovery_id_problems(SCHEMA) == []
    assert SCHEMA_TEXT == schema_canonical_text(SCHEMA)
    assert SCHEMA["$id"] == SCHEMA_ID
    assert SCHEMA["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    assert SCHEMA["additionalProperties"] is False
    assert PIN_SCHEMA["additionalProperties"] is False
    assert sorted(SCHEMA["required"]) == sorted(SCHEMA["properties"])
    assert sorted(PIN_SCHEMA["required"]) == sorted(PIN_SCHEMA["properties"])
    assert set(SCHEMA["properties"]) == REQUEST_FIELDS
    Draft202012Validator.check_schema(SCHEMA)


@pytest.mark.parametrize("path", _field_paths(), ids=[".".join(p) for p in _field_paths()])
def test_each_field_degenerate_value_is_refused_with_its_own_code(path: tuple[str, ...]) -> None:
    assert set(FIELD_CODES) == set(SCHEMA["properties"])
    assert set(PIN_FIELD_CODES) == set(PIN_SCHEMA["properties"])
    assert check_request(copy.deepcopy(VALID)) is None
    code = _code_of(path)
    cases = _cases_for(path)
    assert len(cases) >= 10, (path, len(cases))
    wrong = {
        label: check_request(_mutated(path, value))
        for label, value in cases
        if check_request(_mutated(path, value)) != code
    }
    assert wrong == {}, (path, code)


def test_an_unknown_field_is_refused_by_the_closed_schema() -> None:
    validator = Draft202012Validator(SCHEMA)
    assert validator.is_valid(copy.deepcopy(VALID))
    for label, case, code in _unknown_field_cases():
        assert check_request(case) == code, label
        assert not validator.is_valid(case), label


def test_hand_checks_agree_with_the_request_schema() -> None:
    # IN41-06: the agreement is asserted over JSON-native values only (str, int, bool, None, list,
    # dict); tuples and other Python types are the hand check's own domain.
    assert HAND_STRICTER_THAN_SCHEMA == frozenset()
    validator = Draft202012Validator(SCHEMA)
    cases = _agreement_cases()
    labels = [label for label, _case in cases]
    assert len(labels) == len(set(labels)), "two agreement cases share a label"
    for required in (
        "commit_sha:trailing_newline",
        "target_repository:trailing_newline",
        "run_authorization_id:trailing_newline",
        "ems_authority_pin.ems_commit:all_unicode_digits",
        "profile_digest:unicode_digit",
        "control_ids:tuple",
        "commit_sha:false",
    ):
        assert required in labels, required
    disagreements = {
        label: (check_request(case), validator.is_valid(case))
        for label, case in cases
        if (check_request(case) is None) != validator.is_valid(case)
    }
    unexplained = {label for label in disagreements if label not in HAND_STRICTER_THAN_SCHEMA}
    assert unexplained == set(), disagreements
    assert any(validator.is_valid(case) for _label, case in cases)
    assert any(not validator.is_valid(case) for _label, case in cases)


def _drive_svc_request_not_an_object() -> str | None:
    return check_request(["request"])


def _drive_svc_request_unknown_field() -> str | None:
    return check_request(_unknown_field_cases()[0][1])


def _drive_svc_target_repository_invalid() -> str | None:
    return check_request(_with(("target_repository",), None))


def _drive_svc_commit_sha_invalid() -> str | None:
    return check_request(_with(("commit_sha",), ""))


def _drive_svc_profile_digest_invalid() -> str | None:
    return check_request(_with(("profile_digest",), ""))


def _drive_svc_control_ids_invalid() -> str | None:
    return check_request(_with(("control_ids",), "EMS-CTRL-009"))


def _drive_svc_ems_pin_invalid() -> str | None:
    return check_request(_with(("ems_authority_pin",), {}))


def _drive_svc_ems_pin_unknown_field() -> str | None:
    return check_request(_unknown_field_cases()[1][1])


def _drive_svc_ems_commit_invalid() -> str | None:
    return check_request(_with(("ems_authority_pin", "ems_commit"), ""))


def _drive_svc_ems_authority_path_invalid() -> str | None:
    return check_request(_with(("ems_authority_pin", "authority_path"), "registry/other.json"))


def _drive_svc_ems_authority_blob_invalid() -> str | None:
    return check_request(_with(("ems_authority_pin", "authority_blob"), ""))


def _drive_svc_run_authorization_id_invalid() -> str | None:
    return check_request(_with(("run_authorization_id",), ""))


def _drive_svc_profile_digest_mismatch() -> str | None:
    return check_profile_and_control_set(_with(("profile_digest",), OTHER_DIGEST))


def _drive_svc_control_set_mismatch() -> str | None:
    return check_profile_and_control_set(_with(("control_ids",), []))


def _drive_svc_ems_pin_superseded() -> str | None:
    # D67-05: the superseded commit with the v2 path (R67-04), refused before the generic compare.
    return check_profile_and_control_set(
        _with(("ems_authority_pin", "ems_commit"), SUPERSEDED_EMS_COMMIT)
    )


def _drive_svc_ems_pin_mismatch() -> str | None:
    return check_profile_and_control_set(_with(("ems_authority_pin", "ems_commit"), OTHER_COMMIT))


CHAIN_OF: Final[dict[str, tuple[tuple[str, str], ...]]] = {
    "request": request_module._REQUEST_CHECKS,
    "profile": request_module._PROFILE_CHECKS,
}

LEGS: Final[tuple] = (
    ("request", SVC_REQUEST_NOT_AN_OBJECT, "_is_an_object", _drive_svc_request_not_an_object),
    (
        "request",
        SVC_REQUEST_UNKNOWN_FIELD,
        "_has_no_unknown_field",
        _drive_svc_request_unknown_field,
    ),
    (
        "request",
        SVC_TARGET_REPOSITORY_INVALID,
        "_target_repository_ok",
        _drive_svc_target_repository_invalid,
    ),
    ("request", SVC_COMMIT_SHA_INVALID, "_commit_sha_ok", _drive_svc_commit_sha_invalid),
    (
        "request",
        SVC_PROFILE_DIGEST_INVALID,
        "_profile_digest_ok",
        _drive_svc_profile_digest_invalid,
    ),
    ("request", SVC_CONTROL_IDS_INVALID, "_control_ids_ok", _drive_svc_control_ids_invalid),
    ("request", SVC_EMS_PIN_INVALID, "_ems_pin_is_an_object", _drive_svc_ems_pin_invalid),
    (
        "request",
        SVC_EMS_PIN_UNKNOWN_FIELD,
        "_ems_pin_has_no_unknown_field",
        _drive_svc_ems_pin_unknown_field,
    ),
    ("request", SVC_EMS_COMMIT_INVALID, "_ems_commit_ok", _drive_svc_ems_commit_invalid),
    (
        "request",
        SVC_EMS_AUTHORITY_PATH_INVALID,
        "_ems_authority_path_ok",
        _drive_svc_ems_authority_path_invalid,
    ),
    (
        "request",
        SVC_EMS_AUTHORITY_BLOB_INVALID,
        "_ems_authority_blob_ok",
        _drive_svc_ems_authority_blob_invalid,
    ),
    (
        "request",
        SVC_RUN_AUTHORIZATION_ID_INVALID,
        "_run_authorization_id_ok",
        _drive_svc_run_authorization_id_invalid,
    ),
    (
        "profile",
        SVC_PROFILE_DIGEST_MISMATCH,
        "_profile_digest_matches",
        _drive_svc_profile_digest_mismatch,
    ),
    (
        "profile",
        SVC_CONTROL_SET_MISMATCH,
        "_control_set_matches",
        _drive_svc_control_set_mismatch,
    ),
    (
        "profile",
        SVC_EMS_PIN_SUPERSEDED,
        "_ems_pin_not_superseded",
        _drive_svc_ems_pin_superseded,
    ),
    ("profile", SVC_EMS_PIN_MISMATCH, "_ems_pin_matches", _drive_svc_ems_pin_mismatch),
)


def _declared() -> set[tuple[str, str]]:
    return {pair for chain in CHAIN_OF.values() for pair in chain}


def _leg_problems(legs: tuple) -> dict:
    """What is wrong with a leg table: positions with no leg, legs naming no declared position,
    positions with two legs, drivers not named `_drive_<code lower>`, and legs in the wrong
    chain."""
    declared = _declared()
    keys = [(code, predicate) for _chain, code, predicate, _driver in legs]
    legged = set(keys)
    return {
        "unlegged": sorted(declared - legged),
        "undeclared": sorted(legged - declared),
        "duplicated": sorted({key for key in keys if keys.count(key) > 1}),
        "misnamed": sorted(
            code
            for _chain, code, _predicate, driver in legs
            if driver.__name__ != "_drive_" + code.lower()
        ),
        "wrong_chain": sorted(
            code
            for chain, code, predicate, _driver in legs
            if (code, predicate) not in CHAIN_OF.get(chain, ())
        ),
    }


def _clean_of_problems(problems: dict) -> bool:
    return all(not found for found in problems.values())


@pytest.mark.parametrize(
    ("stage", "code", "predicate_name", "driver"), LEGS, ids=[leg[1] for leg in LEGS]
)
def test_each_request_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, stage: str, code: str, predicate_name: str, driver
) -> None:
    assert (code, predicate_name) in CHAIN_OF[stage], (code, predicate_name)
    assert callable(getattr(request_module, predicate_name)), predicate_name
    before = driver()
    monkeypatch.setattr(request_module, predicate_name, lambda *_a, **_k: True)
    follow_on = driver()
    monkeypatch.undo()
    restored = driver()
    assert before == code, (before, code)
    assert follow_on != code, (follow_on, code)
    assert restored == code, (restored, code)


def test_every_request_code_has_exactly_one_load_bearing_leg() -> None:
    problems = _leg_problems(LEGS)
    assert _clean_of_problems(problems), problems
    assert len(LEGS) == 16
    assert len(_declared()) == 16
    duplicated = _leg_problems(LEGS + (LEGS[0],))
    assert duplicated["duplicated"] == [(LEGS[0][1], LEGS[0][2])], duplicated
    missing = _leg_problems(LEGS[1:])
    assert missing["unlegged"] == [(LEGS[0][1], LEGS[0][2])], missing
    assert not _clean_of_problems(duplicated)
    assert not _clean_of_problems(missing)


def test_each_declared_request_code_is_individually_reachable() -> None:
    reached = [driver() for _stage, _code, _predicate, driver in LEGS]
    assert reached == [code for _stage, code, _predicate, _driver in LEGS]
    assert len(set(reached)) == 16
    assert tuple(reached) == REQUEST_REFUSAL_CODES + PROFILE_REFUSAL_CODES


def test_stages_one_and_two_run_in_the_ruled_order(monkeypatch: pytest.MonkeyPatch) -> None:
    both = _with(("commit_sha",), "")
    both["profile_digest"] = OTHER_DIGEST
    both["control_ids"] = []
    assert check_request(both) == SVC_COMMIT_SHA_INVALID

    calls: list[str] = []
    for _code, predicate_name in request_module._PROFILE_CHECKS:
        original = getattr(request_module, predicate_name)

        def counting(*arguments, _name=predicate_name, _original=original):
            calls.append(_name)
            return _original(*arguments)

        monkeypatch.setattr(request_module, predicate_name, counting)
    for _label, case, _code in [*_degenerate_cases(), *_stage_two_cases()]:
        check_request(case)
    check_request(both)
    assert calls == []
    assert check_profile_and_control_set(copy.deepcopy(VALID)) is None
    assert len(calls) == 4
    monkeypatch.undo()

    stage_one_clean = _with(("profile_digest",), OTHER_DIGEST)
    stage_one_clean["control_ids"] = []
    stage_one_clean["ems_authority_pin"]["ems_commit"] = OTHER_COMMIT
    assert check_request(stage_one_clean) is None
    assert check_profile_and_control_set(stage_one_clean) == SVC_PROFILE_DIGEST_MISMATCH
    stage_one_clean["profile_digest"] = APPROVED_PROFILE_DIGEST
    assert check_profile_and_control_set(stage_one_clean) == SVC_CONTROL_SET_MISMATCH
    stage_one_clean["control_ids"] = list(APPROVED_CONTROL_IDS)
    assert check_profile_and_control_set(stage_one_clean) == SVC_EMS_PIN_MISMATCH


def test_codes_equal_their_names_and_carry_no_outcome_token() -> None:
    codes = REQUEST_REFUSAL_CODES + PROFILE_REFUSAL_CODES
    assert len(codes) == 16
    assert len(set(codes)) == 16
    for code in codes:
        assert getattr(request_module, code) == code, code
        assert code.startswith("SVC_"), code
        assert "ORCH_" not in code, code
        assert "IDEMPOTENCY" not in code, code
        assert code not in CONTROL_OUTCOMES, code
    assert not [name for name in vars(request_module) if "IDEMPOTENCY" in name]


def test_injected_constants_equal_their_sources() -> None:
    # D67-04 (Phase 67): one 2.0.3 source feeds the request check and applicability; the
    # superseded set equals the DEMO-1A history constants, which stay 62a8955.
    profile = json.loads(NEW_PROFILE_PATH.read_text(encoding="utf-8"))
    assert APPROVED_PROFILE_DIGEST == document_sha256(profile)
    assert profile["ems_pin"]["ems_commit"] == CONFIRMED_EMS_COMMIT
    assert list(APPROVED_CONTROL_IDS) == [binding[0] for binding in CONTROL_BINDINGS]
    profile_ids = [control["control_id"] for control in profile["controls"]]
    assert len(profile_ids) == 21
    assert set(profile_ids) == set(APPROVED_CONTROL_IDS)
    assert len(set(APPROVED_CONTROL_IDS)) == 21
    demo1a = json.loads(PROFILE_PATH.read_text(encoding="utf-8"))
    assert [control["control_id"] for control in demo1a["controls"]] == profile_ids

    assert (CONFIRMED_EMS_COMMIT, AUTHORITY_PATH, CONFIRMED_AUTHORITY_BLOB) == EMS_PIN_2_0_3
    applicability = (
        APPLICABILITY_EMS_COMMIT,
        APPLICABILITY_AUTHORITY_PATH,
        APPLICABILITY_AUTHORITY_BLOB,
    )
    assert applicability == EMS_PIN_2_0_3
    records = json.loads(PINNED_RECORDS_PATH.read_text(encoding="utf-8"))
    assert sorted(records) == sorted(APPROVED_CONTROL_IDS)
    cited = {
        (citation["ems_commit"], citation["path"], citation["blob"])
        for record in records.values()
        for citation in record["applicability_rule_citations"]
    }
    assert cited == {EMS_PIN_2_0_3}

    superseded = (SUPERSEDED_EMS_COMMIT, SUPERSEDED_AUTHORITY_PATH, SUPERSEDED_AUTHORITY_BLOB)
    assert SUPERSEDED_EMS_COMMIT == CONFIRMED_EMS_PIN
    assert SUPERSEDED_AUTHORITY_BLOB == BOUND_AUTHORITY_BLOB
    assert demo1a["ems_pin"]["ems_commit"] == SUPERSEDED_EMS_COMMIT
    basis = json.loads(COUNTS_PATH.read_text(encoding="utf-8"))["applicability_basis"]
    assert superseded == (basis["ems_pin"], basis["authority_path"], basis["authority_blob"])
    assert set(superseded).isdisjoint(EMS_PIN_2_0_3)
    assert PIN_SCHEMA["properties"]["authority_path"]["const"] == AUTHORITY_PATH


def test_profile_and_control_set_mismatches_have_their_own_codes() -> None:
    for label, case, code in _stage_two_cases():
        assert check_request(case) is None, label
        assert check_profile_and_control_set(case) == code, label
    assert check_profile_and_control_set(copy.deepcopy(VALID)) is None
    reversed_ids = _with(("control_ids",), list(reversed(APPROVED_CONTROL_IDS)))
    assert check_request(reversed_ids) is None
    assert check_profile_and_control_set(reversed_ids) is None
    codes = {
        SVC_PROFILE_DIGEST_MISMATCH,
        SVC_CONTROL_SET_MISMATCH,
        SVC_EMS_PIN_SUPERSEDED,
        SVC_EMS_PIN_MISMATCH,
    }
    assert len(codes) == 4
    assert {code for _label, _case, code in _stage_two_cases()} == codes


def _entries(directory: Path) -> list[str]:
    return sorted(path.name for path in directory.iterdir()) if directory.is_dir() else []


def test_no_refusal_path_creates_a_file(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    stage_one = [*_degenerate_cases(), *_unknown_field_cases(), *_not_an_object_cases()]
    stage_two = _stage_two_cases()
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
    stage_one_results = [(check_request(case), code) for _label, case, code in stage_one]
    stage_two_results = [
        (check_profile_and_control_set(case), code) for _label, case, code in stage_two
    ]
    monkeypatch.undo()

    assert opened == []
    assert all(result == code for result, code in stage_one_results)
    assert all(result == code for result, code in stage_two_results)
    assert len(stage_one_results) > 100
    assert len(stage_two_results) == 9
    assert sorted(str(path) for path in tmp_path.rglob("*")) == before
    assert {name: (REPO_ROOT / name).exists() for name in protected} == present
    assert {name: _entries(REPO_ROOT / name) for name in protected} == protected


def test_request_digest_agrees_with_serialize_record() -> None:
    document = {"b": [3, {"z": 1, "a": NON_ASCII_E}], "a": {"y": None, "x": True}}
    assert canonical_text(document) == serialize_record(document)
    identity = identity_of(copy.deepcopy(VALID))
    expected = hashlib.sha256(serialize_record(identity).encode("utf-8")).hexdigest()
    assert request_digest(copy.deepcopy(VALID)) == expected
    with pytest.raises(ValueError, match=SVC_COMMIT_SHA_INVALID):
        request_digest(_with(("commit_sha",), ""))


_VOLATILE_WORDS: Final[frozenset[str]] = frozenset(
    {"time", "timestamp", "date", "at", "now", "clock", "instant", "submitted", "received"}
)


def _key_words(document: object) -> set[str]:
    words: set[str] = set()
    if isinstance(document, dict):
        for key, value in document.items():
            words.update(str(key).split("_"))
            words.update(_key_words(value))
    return words


def test_each_identity_member_changes_the_digest(monkeypatch: pytest.MonkeyPatch) -> None:
    identity = identity_of(copy.deepcopy(VALID))
    assert set(identity) == REQUEST_FIELDS
    assert set(identity["ems_authority_pin"]) == {"ems_commit", "authority_path", "authority_blob"}
    assert not _key_words(identity) & _VOLATILE_WORDS
    baseline = request_digest(copy.deepcopy(VALID))
    changed = {
        ("target_repository",): "https://github.com/oscarmackjr-twg/OtherRepository",
        ("commit_sha",): OTHER_COMMIT,
        ("profile_digest",): OTHER_DIGEST,
        ("control_ids",): list(APPROVED_CONTROL_IDS)[:-1],
        ("ems_authority_pin", "ems_commit"): OTHER_COMMIT,
        ("ems_authority_pin", "authority_blob"): OTHER_COMMIT,
        ("run_authorization_id",): "RSA-PHASE41-TEST-02",
    }
    digests = {path: request_digest(_with(path, value)) for path, value in changed.items()}
    assert all(digest != baseline for digest in digests.values()), digests
    assert len(set(digests.values())) == len(digests)

    other_path = "registry/other_applicability_authority.json"
    monkeypatch.setattr(request_module, "AUTHORITY_PATH", other_path)
    moved = request_digest(_with(("ems_authority_pin", "authority_path"), other_path))
    monkeypatch.undo()
    assert moved != baseline

    reordered = _with(("control_ids",), list(reversed(APPROVED_CONTROL_IDS)))
    assert request_digest(reordered) == baseline
    assert identity_of(reordered)["control_ids"] == sorted(APPROVED_CONTROL_IDS)


def test_the_run_id_carries_the_full_digest() -> None:
    run_id = run_id_for(copy.deepcopy(VALID))
    digest = request_digest(copy.deepcopy(VALID))
    assert run_id == "SVC-" + digest
    assert len(run_id) == 68
    assert re.fullmatch("[0-9a-f]{64}", run_id[len("SVC-") :]) is not None


def test_is_utc_instant_accepts_only_the_zulu_form_and_real_dates() -> None:
    assert is_utc_instant("2026-10-17T00:00:00Z") is True
    refused = (
        "2026-10-17T00:00:00+00:00",
        "2026-10-17T00:00:00.000Z",
        "2026-10-17T00:00:00z",
        "2026-10-17T00:00:00Z\n",
        UNICODE_TWO + "026-10-17T00:00:00Z",
        "2026-02-30T00:00:00Z",
        None,
        0,
        True,
        b"2026-10-17T00:00:00Z",
    )
    for value in refused:
        assert is_utc_instant(value) is False, repr(value)


def test_stage_two_alone_refuses_a_wrong_authority_path() -> None:
    # WR41-01 (developer ruling, 41-RULINGS-WR.md): stage 2 compares the whole pin, path included,
    # so a direct caller of check_profile_and_control_set cannot pass a wrong path through.
    assert check_profile_and_control_set(copy.deepcopy(VALID)) is None
    for wrong in ("x", "registry/other.json", AUTHORITY_PATH.upper(), AUTHORITY_PATH + "\n"):
        request = _with(("ems_authority_pin", "authority_path"), wrong)
        assert check_profile_and_control_set(request) == SVC_EMS_PIN_MISMATCH, repr(wrong)


# D49-01 (WR41-02, HCON-01): a trailing lowercase `.git` is refused on every target surface with
# the existing codes. Case and every other spelling stay byte-exact (threat row T-49-02, accept).
DOT_GIT_TARGETS: Final[tuple[str, ...]] = (
    TARGET + ".git",
    TARGET + ".git.git",
    "https://github.com/oscarmackjr-twg/a.git",
)
KEPT_TARGETS: Final[tuple[str, ...]] = (
    TARGET + ".GIT",
    TARGET + ".gitx",
    "https://github.com/oscar.git/RiskMVP",
    "https://github.com/OSCARMACKJR-TWG/riskmvp",
)
# The pattern at P0, before D49-01, copied literally: the disarmed form of the `.git` rule.
HEAD_TARGET_PATTERN: Final[str] = (
    "https://github\\.com/[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*"
)
IN_WINDOW: Final[str] = "2026-10-17T12:00:00Z"


def _authorization_for(target: str) -> dict:
    """A well-formed authorization for `VALID`, built as the authorization tests build theirs."""
    return {
        "record_kind": "RUN_SERVICE_AUTHORIZATION",
        "authorization_id": AUTHORIZATION_ID,
        "window_start_utc": "2026-10-01T00:00:00Z",
        "window_end_utc": "2026-11-01T00:00:00Z",
        "scope": {
            "target_repository": target,
            "commit_sha": TARGET_COMMIT,
            "profile_digest": APPROVED_PROFILE_DIGEST,
        },
    }


def test_a_dot_git_target_is_refused_by_every_target_surface() -> None:
    """D49-01: stage 1 refuses a `.git` target, and so does the authorization scope."""
    check_authorization = request_module.check_authorization
    malformed = request_module.SVC_AUTHORIZATION_MALFORMED
    assert check_request(copy.deepcopy(VALID)) is None
    assert check_authorization(VALID, _authorization_for(TARGET), frozenset(), IN_WINDOW) is None
    for target in DOT_GIT_TARGETS:
        request = _with(("target_repository",), target)
        assert check_request(request) == SVC_TARGET_REPOSITORY_INVALID, target
        found = check_authorization(request, _authorization_for(target), frozenset(), IN_WINDOW)
        assert found == malformed, target


def test_the_dot_git_rule_is_load_bearing() -> None:
    """D49-01: with the P0 pattern rebound in memory, a `.git` target passes stage 1 again."""
    request = _with(("target_repository",), TARGET + ".git")
    assert check_request(request) == SVC_TARGET_REPOSITORY_INVALID
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(request_module, "TARGET_REPOSITORY_PATTERN", HEAD_TARGET_PATTERN)
        assert check_request(request) is None
    finally:
        disarm.undo()
    assert check_request(request) == SVC_TARGET_REPOSITORY_INVALID


def test_a_case_variant_target_gets_its_own_identity() -> None:
    """D49-01 (accept, T-49-02): each kept spelling passes stage 1 and mints its own run id."""
    baseline = run_id_for(copy.deepcopy(VALID))
    run_ids = set()
    for target in KEPT_TARGETS:
        request = _with(("target_repository",), target)
        assert check_request(request) is None, target
        assert identity_of(request)["target_repository"] == target
        run_ids.add(run_id_for(request))
    assert baseline not in run_ids
    assert len(run_ids) == len(KEPT_TARGETS)


# Plan 63-05 (WSPLIT-01, Q4, D63-01) kept the DEMO-1A profile at 347364b8 and its ruling record
# byte-unchanged. Phase 67 retires the split (D67-04): the run service's digest is the 2.0.3
# profile's, and these two pins are facts about the DEMO-1A file only.
RULING_RECORD_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "23-supported-control-profile-its-approval-gate"
    / "23-CHECKPOINT-PROFILE-REVIEW.md"
)
RULING_RECORD_SHA256: Final[str] = (
    "b8aeaaa9974bd674cc20ee1da4b47302e2707d0e2caac8be6f447d24f4ece140"
)


def test_the_approved_profile_is_byte_unchanged() -> None:
    assert (
        hashlib.sha256(PROFILE_PATH.read_bytes()).hexdigest()
        == "347364b827a0f602e21da5c73691f7904d27c5ff82416c8fcc8e655f7a679d74"
    )
    assert hashlib.sha256(RULING_RECORD_PATH.read_bytes()).hexdigest() == RULING_RECORD_SHA256
