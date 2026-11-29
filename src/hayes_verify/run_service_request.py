"""The run-service request contract: shape, profile and control set (D41-01..D41-04, D41-06).

A request is refused in ordered stages, each a first-match chain of `(CODE, predicate_name)` pairs
whose predicates are looked up by name at call time (D41-06):

* stage 1, request shape (`check_request`): the request is an object holding exactly the six
  bound fields, each well formed;
* stage 2, profile and control set (`check_profile_and_control_set`): the profile digest, the
  control list and the EMS authority pin equal the approved values injected below;
* stage 3, run authorization, is added by plan 41-04.

The chains look predicates up through `globals()` at call time by design, so a test can rebind one
predicate in memory to prove it load-bearing (IN41-02).

The EMS authority pin names the pinned applicability source. The run authorization id names the
permission to run. The two are kept apart: neither stands in for the other.

Every predicate is total: it returns a bool for any input and never raises. A stage function
returns the first refusal code, or None when every check in its chain passes. The identity of a
request is the sha256 of the canonical text of its six fields, with the control ids sorted and
no volatile field (D41-01); its run id carries the whole digest (D41-02). This module writes
nothing and reads nothing.

Stage 3, run authorization (`check_authorization`, plan 41-04), takes the clock as the `now`
argument and never reads one (D41-07). The window is start-inclusive and end-exclusive, and the
chain is first-match: this deliberately diverges from aa4 `evaluate_run_authorization`, whose end
is inclusive and which reports every applicable code. The consumed set is a `frozenset` argument,
and Phase 41 takes no position on how it is read (D41-08); any other ledger type is a caller
error raised as `TypeError`, so a missing ledger never reads as an empty one. The clock code is a
caller error outside the five authorization defects (P41-03). `evaluate_request` runs the three
stages in the ruled order: request shape, then profile and control set, then authorization.
"""

from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime
from typing import Final

REQUEST_FIELDS: Final[frozenset[str]] = frozenset(
    {
        "target_repository",
        "commit_sha",
        "profile_digest",
        "control_ids",
        "ems_authority_pin",
        "run_authorization_id",
    }
)
EMS_PIN_FIELDS: Final[frozenset[str]] = frozenset(
    {"ems_commit", "authority_path", "authority_blob"}
)

TARGET_REPOSITORY_PATTERN: Final[str] = (
    "(?!.*\\.git$)https://github\\.com/[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*"
)
TARGET_REPOSITORY_MAX_LENGTH: Final[int] = 200
COMMIT_SHA_PATTERN: Final[str] = "[0-9a-f]{40}"
DIGEST_PATTERN: Final[str] = "[0-9a-f]{64}"
CONTROL_ID_PATTERN: Final[str] = "EMS-CTRL-[0-9]{3}"
AUTHORIZATION_ID_PATTERN: Final[str] = "RSA-[A-Z0-9][A-Z0-9-]{2,62}"
# R67-03 / D67-04 (Phase 67): the one 2.0.3 source, as (commit, path, blob). The request
# check and the applicability check both read it, under their existing names.
EMS_PIN_2_0_3: Final[tuple[str, str, str]] = (
    "1544dc19ba235d732c832d1651895550ed5a265d",
    "registry/archive_assessment_applicability_authority_v2.json",
    "e8637ed0aa94f616be1edcb96edb65a4d5a6843e",
)
AUTHORITY_PATH: Final[str] = EMS_PIN_2_0_3[1]
UTC_INSTANT_PATTERN: Final[str] = "[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z"

# DPIN-02: docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json, approved at checkpoint 2.
APPROVED_PROFILE_DIGEST: Final[str] = (
    "7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c"
)
APPROVED_CONTROL_IDS: Final[tuple[str, ...]] = (
    "EMS-CTRL-009",
    "EMS-CTRL-010",
    "EMS-CTRL-011",
    "EMS-CTRL-012",
    "EMS-CTRL-013",
    "EMS-CTRL-014",
    "EMS-CTRL-015",
    "EMS-CTRL-017",
    "EMS-CTRL-018",
    "EMS-CTRL-019",
    "EMS-CTRL-020",
    "EMS-CTRL-021",
    "EMS-CTRL-022",
    "EMS-CTRL-030",
    "EMS-CTRL-033",
    "EMS-CTRL-039",
    "EMS-CTRL-042",
    "EMS-CTRL-052",
    "EMS-CTRL-062",
    "EMS-CTRL-075",
    "EMS-CTRL-079",
)
CONFIRMED_EMS_COMMIT: Final[str] = EMS_PIN_2_0_3[0]
CONFIRMED_AUTHORITY_BLOB: Final[str] = EMS_PIN_2_0_3[2]
APPLICABILITY_EMS_COMMIT: Final[str] = EMS_PIN_2_0_3[0]
APPLICABILITY_AUTHORITY_PATH: Final[str] = EMS_PIN_2_0_3[1]
APPLICABILITY_AUTHORITY_BLOB: Final[str] = EMS_PIN_2_0_3[2]
# D67-04: the superseded set (the WSPLIT-01 request pin). SVC_EMS_PIN_SUPERSEDED refuses a
# request citing its commit or blob; the DEMO-1A constants keep these values as history.
SUPERSEDED_EMS_COMMIT: Final[str] = "62a8955dc28d9458cd1167fad314926e057c31fc"
SUPERSEDED_AUTHORITY_PATH: Final[str] = (
    "registry/archive_assessment_applicability_authority.json"
)
SUPERSEDED_AUTHORITY_BLOB: Final[str] = "26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b"
RUN_ID_PREFIX: Final[str] = "SVC-"

SVC_REQUEST_NOT_AN_OBJECT: Final[str] = "SVC_REQUEST_NOT_AN_OBJECT"
SVC_REQUEST_UNKNOWN_FIELD: Final[str] = "SVC_REQUEST_UNKNOWN_FIELD"
SVC_TARGET_REPOSITORY_INVALID: Final[str] = "SVC_TARGET_REPOSITORY_INVALID"
SVC_COMMIT_SHA_INVALID: Final[str] = "SVC_COMMIT_SHA_INVALID"
SVC_PROFILE_DIGEST_INVALID: Final[str] = "SVC_PROFILE_DIGEST_INVALID"
SVC_CONTROL_IDS_INVALID: Final[str] = "SVC_CONTROL_IDS_INVALID"
SVC_EMS_PIN_INVALID: Final[str] = "SVC_EMS_PIN_INVALID"
SVC_EMS_PIN_UNKNOWN_FIELD: Final[str] = "SVC_EMS_PIN_UNKNOWN_FIELD"
SVC_EMS_COMMIT_INVALID: Final[str] = "SVC_EMS_COMMIT_INVALID"
SVC_EMS_AUTHORITY_PATH_INVALID: Final[str] = "SVC_EMS_AUTHORITY_PATH_INVALID"
SVC_EMS_AUTHORITY_BLOB_INVALID: Final[str] = "SVC_EMS_AUTHORITY_BLOB_INVALID"
SVC_RUN_AUTHORIZATION_ID_INVALID: Final[str] = "SVC_RUN_AUTHORIZATION_ID_INVALID"

SVC_PROFILE_DIGEST_MISMATCH: Final[str] = "SVC_PROFILE_DIGEST_MISMATCH"
SVC_CONTROL_SET_MISMATCH: Final[str] = "SVC_CONTROL_SET_MISMATCH"
SVC_EMS_PIN_SUPERSEDED: Final[str] = "SVC_EMS_PIN_SUPERSEDED"
SVC_EMS_PIN_MISMATCH: Final[str] = "SVC_EMS_PIN_MISMATCH"

_ABSENT: Final[object] = object()


def _field(request: object, name: str) -> object:
    """The value of `name` in `request`, or a private sentinel when it is absent or no object."""
    if type(request) is not dict:
        return _ABSENT
    return request.get(name, _ABSENT)


def _pin_field(request: object, name: str) -> object:
    pin = _field(request, "ems_authority_pin")
    if type(pin) is not dict:
        return _ABSENT
    return pin.get(name, _ABSENT)


def _matches(pattern: str, value: object) -> bool:
    return type(value) is str and re.fullmatch(pattern, value) is not None


def _is_an_object(request: object) -> bool:
    return type(request) is dict


def _has_no_unknown_field(request: object) -> bool:
    return type(request) is dict and all(key in REQUEST_FIELDS for key in request)


def _target_repository_ok(request: object) -> bool:
    value = _field(request, "target_repository")
    return (
        type(value) is str
        and len(value) <= TARGET_REPOSITORY_MAX_LENGTH
        and _matches(TARGET_REPOSITORY_PATTERN, value)
    )


def _commit_sha_ok(request: object) -> bool:
    return _matches(COMMIT_SHA_PATTERN, _field(request, "commit_sha"))


def _profile_digest_ok(request: object) -> bool:
    return _matches(DIGEST_PATTERN, _field(request, "profile_digest"))


def _control_ids_ok(request: object) -> bool:
    value = _field(request, "control_ids")
    return type(value) is list and all(_matches(CONTROL_ID_PATTERN, item) for item in value)


def _ems_pin_is_an_object(request: object) -> bool:
    pin = _field(request, "ems_authority_pin")
    return type(pin) is dict and len(pin) > 0


def _ems_pin_has_no_unknown_field(request: object) -> bool:
    pin = _field(request, "ems_authority_pin")
    return type(pin) is dict and all(key in EMS_PIN_FIELDS for key in pin)


def _ems_commit_ok(request: object) -> bool:
    return _matches(COMMIT_SHA_PATTERN, _pin_field(request, "ems_commit"))


def _ems_authority_path_ok(request: object) -> bool:
    value = _pin_field(request, "authority_path")
    return type(value) is str and value == AUTHORITY_PATH


def _ems_authority_blob_ok(request: object) -> bool:
    return _matches(COMMIT_SHA_PATTERN, _pin_field(request, "authority_blob"))


def _run_authorization_id_ok(request: object) -> bool:
    return _matches(AUTHORIZATION_ID_PATTERN, _field(request, "run_authorization_id"))


def _profile_digest_matches(request: object) -> bool:
    value = _field(request, "profile_digest")
    return type(value) is str and value == APPROVED_PROFILE_DIGEST


def _control_set_matches(request: object) -> bool:
    value = _field(request, "control_ids")
    if type(value) is not list or not all(type(item) is str for item in value):
        return False
    # IN41-01: belt and braces, since equality with the approved tuple already implies
    # distinctness; kept so the predicate stays correct if the approved list ever changes.
    return len(set(value)) == len(value) and sorted(value) == sorted(APPROVED_CONTROL_IDS)


def _ems_pin_not_superseded(request: object) -> bool:
    """False only when the pin cites the superseded commit or blob exactly (D67-05); any
    other input is True and falls through to `_ems_pin_matches`."""
    commit = _pin_field(request, "ems_commit")
    blob = _pin_field(request, "authority_blob")
    return not (
        (type(commit) is str and commit == SUPERSEDED_EMS_COMMIT)
        or (type(blob) is str and blob == SUPERSEDED_AUTHORITY_BLOB)
    )


def _ems_pin_matches(request: object) -> bool:
    # WR41-01 (developer ruling, 41-RULINGS-WR.md): the path is compared here as well as in stage 1,
    # so stage 2 fails closed when it is called on its own.
    commit = _pin_field(request, "ems_commit")
    path = _pin_field(request, "authority_path")
    blob = _pin_field(request, "authority_blob")
    return (
        type(commit) is str
        and type(path) is str
        and type(blob) is str
        and commit == CONFIRMED_EMS_COMMIT
        and path == AUTHORITY_PATH
        and blob == CONFIRMED_AUTHORITY_BLOB
    )


_REQUEST_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (SVC_REQUEST_NOT_AN_OBJECT, "_is_an_object"),
    (SVC_REQUEST_UNKNOWN_FIELD, "_has_no_unknown_field"),
    (SVC_TARGET_REPOSITORY_INVALID, "_target_repository_ok"),
    (SVC_COMMIT_SHA_INVALID, "_commit_sha_ok"),
    (SVC_PROFILE_DIGEST_INVALID, "_profile_digest_ok"),
    (SVC_CONTROL_IDS_INVALID, "_control_ids_ok"),
    (SVC_EMS_PIN_INVALID, "_ems_pin_is_an_object"),
    (SVC_EMS_PIN_UNKNOWN_FIELD, "_ems_pin_has_no_unknown_field"),
    (SVC_EMS_COMMIT_INVALID, "_ems_commit_ok"),
    (SVC_EMS_AUTHORITY_PATH_INVALID, "_ems_authority_path_ok"),
    (SVC_EMS_AUTHORITY_BLOB_INVALID, "_ems_authority_blob_ok"),
    (SVC_RUN_AUTHORIZATION_ID_INVALID, "_run_authorization_id_ok"),
)
REQUEST_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(code for code, _name in _REQUEST_CHECKS)

_PROFILE_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (SVC_PROFILE_DIGEST_MISMATCH, "_profile_digest_matches"),
    (SVC_CONTROL_SET_MISMATCH, "_control_set_matches"),
    (SVC_EMS_PIN_SUPERSEDED, "_ems_pin_not_superseded"),
    (SVC_EMS_PIN_MISMATCH, "_ems_pin_matches"),
)
PROFILE_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(code for code, _name in _PROFILE_CHECKS)


def _first_refusal(checks: tuple[tuple[str, str], ...], *arguments: object) -> str | None:
    """The code of the first check whose predicate, looked up by name now, returns False."""
    namespace = globals()
    for code, predicate_name in checks:
        if not namespace[predicate_name](*arguments):
            return code
    return None


def check_request(request: object) -> str | None:
    """Stage 1: the first request-shape refusal code, or None."""
    return _first_refusal(_REQUEST_CHECKS, request)


def check_profile_and_control_set(request: object) -> str | None:
    """Stage 2: the first profile, control-set or EMS-pin refusal code, or None."""
    return _first_refusal(_PROFILE_CHECKS, request)


def is_utc_instant(value: object) -> bool:
    """True only for a calendar-valid instant in the one `Z` form, so string order is time
    order (D41-07)."""
    if not _matches(UTC_INSTANT_PATTERN, value):
        return False
    try:
        datetime.strptime(value, "%Y-%m-%dT%H:%M:%S%z")
    except ValueError:
        return False
    return True


def canonical_text(document: object) -> str:
    """`json.dumps(indent=2, sort_keys=True)` plus one LF: the form of `serialize_record`."""
    return json.dumps(document, indent=2, sort_keys=True) + "\n"


def identity_of(request: object) -> dict:
    """The six identity members of a stage-1-valid request, control ids sorted.

    It mints an identity for any request that passes stage 1, including one stage 2 then refuses
    (IN41-07).
    """
    code = check_request(request)
    if code is not None:
        raise ValueError(f"request refused before identity: {code}")
    pin = request["ems_authority_pin"]
    return {
        "target_repository": request["target_repository"],
        "commit_sha": request["commit_sha"],
        "profile_digest": request["profile_digest"],
        "control_ids": sorted(request["control_ids"]),
        "ems_authority_pin": {
            "ems_commit": pin["ems_commit"],
            "authority_path": pin["authority_path"],
            "authority_blob": pin["authority_blob"],
        },
        "run_authorization_id": request["run_authorization_id"],
    }


def request_digest(request: object) -> str:
    """The sha256 hex of the canonical text of the request's identity, encoded as UTF-8.

    It mints a digest for any request that passes stage 1, including one stage 2 then refuses
    (IN41-07).
    """
    return hashlib.sha256(canonical_text(identity_of(request)).encode("utf-8")).hexdigest()


def run_id_for(request: object) -> str:
    """`RUN_ID_PREFIX` followed by the full 64-hex request digest (D41-02).

    It mints an id for any request that passes stage 1, including one stage 2 then refuses
    (IN41-07).
    """
    return RUN_ID_PREFIX + request_digest(request)


AUTHORIZATION_RECORD_KIND: Final[str] = "RUN_SERVICE_AUTHORIZATION"
AUTHORIZATION_FIELDS: Final[frozenset[str]] = frozenset(
    {"record_kind", "authorization_id", "window_start_utc", "window_end_utc", "scope"}
)
SCOPE_FIELDS: Final[frozenset[str]] = frozenset(
    {"target_repository", "commit_sha", "profile_digest"}
)

SVC_CLOCK_INSTANT_INVALID: Final[str] = "SVC_CLOCK_INSTANT_INVALID"
SVC_AUTHORIZATION_ABSENT: Final[str] = "SVC_AUTHORIZATION_ABSENT"
SVC_AUTHORIZATION_MALFORMED: Final[str] = "SVC_AUTHORIZATION_MALFORMED"
SVC_AUTHORIZATION_EXPIRED: Final[str] = "SVC_AUTHORIZATION_EXPIRED"
SVC_AUTHORIZATION_OUT_OF_SCOPE: Final[str] = "SVC_AUTHORIZATION_OUT_OF_SCOPE"
SVC_AUTHORIZATION_ALREADY_CONSUMED: Final[str] = "SVC_AUTHORIZATION_ALREADY_CONSUMED"


def _authorization_field(authorization: object, name: str) -> object:
    if type(authorization) is not dict:
        return _ABSENT
    return authorization.get(name, _ABSENT)


def _scope_field(authorization: object, name: str) -> object:
    scope = _authorization_field(authorization, "scope")
    if type(scope) is not dict:
        return _ABSENT
    return scope.get(name, _ABSENT)


def _now_ok(request: object, authorization: object, consumed_ids: object, now: object) -> bool:
    return is_utc_instant(now)


def _authorization_supplied_for_request(
    request: object, authorization: object, consumed_ids: object, now: object
) -> bool:
    """False for no authorization, and for a record naming a different request's id (P41-03)."""
    if authorization is None:
        return False
    identifier = _authorization_field(authorization, "authorization_id")
    if type(identifier) is not str:
        return True
    wanted = _field(request, "run_authorization_id")
    return type(wanted) is str and identifier == wanted


def _scope_well_formed(scope: object) -> bool:
    if type(scope) is not dict or set(scope) != SCOPE_FIELDS:
        return False
    target = scope["target_repository"]
    return (
        type(target) is str
        and len(target) <= TARGET_REPOSITORY_MAX_LENGTH
        and _matches(TARGET_REPOSITORY_PATTERN, target)
        and _matches(COMMIT_SHA_PATTERN, scope["commit_sha"])
        and _matches(DIGEST_PATTERN, scope["profile_digest"])
    )


def _authorization_well_formed(
    request: object, authorization: object, consumed_ids: object, now: object
) -> bool:
    if type(authorization) is not dict or set(authorization) != AUTHORIZATION_FIELDS:
        return False
    kind = authorization["record_kind"]
    return (
        type(kind) is str
        and kind == AUTHORIZATION_RECORD_KIND
        and _matches(AUTHORIZATION_ID_PATTERN, authorization["authorization_id"])
        and is_utc_instant(authorization["window_start_utc"])
        and is_utc_instant(authorization["window_end_utc"])
        and _scope_well_formed(authorization["scope"])
    )


def _authorization_in_window(
    request: object, authorization: object, consumed_ids: object, now: object
) -> bool:
    """`start <= now < end` on fixed-width `Z` strings, whose order is time order (D41-07)."""
    start = _authorization_field(authorization, "window_start_utc")
    end = _authorization_field(authorization, "window_end_utc")
    if not (is_utc_instant(now) and is_utc_instant(start) and is_utc_instant(end)):
        return False
    return start <= now < end


def _authorization_in_scope(
    request: object, authorization: object, consumed_ids: object, now: object
) -> bool:
    for name in sorted(SCOPE_FIELDS):
        granted = _scope_field(authorization, name)
        asked = _field(request, name)
        if type(granted) is not str or type(asked) is not str or granted != asked:
            return False
    return True


def _authorization_not_consumed(
    request: object, authorization: object, consumed_ids: object, now: object
) -> bool:
    identifier = _authorization_field(authorization, "authorization_id")
    return (
        type(consumed_ids) is frozenset
        and type(identifier) is str
        and identifier not in consumed_ids
    )


_AUTHORIZATION_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (SVC_CLOCK_INSTANT_INVALID, "_now_ok"),
    (SVC_AUTHORIZATION_ABSENT, "_authorization_supplied_for_request"),
    (SVC_AUTHORIZATION_MALFORMED, "_authorization_well_formed"),
    (SVC_AUTHORIZATION_EXPIRED, "_authorization_in_window"),
    (SVC_AUTHORIZATION_OUT_OF_SCOPE, "_authorization_in_scope"),
    (SVC_AUTHORIZATION_ALREADY_CONSUMED, "_authorization_not_consumed"),
)
AUTHORIZATION_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(
    code for code, _name in _AUTHORIZATION_CHECKS
)
AUTHORIZATION_DEFECT_CODES: Final[tuple[str, ...]] = AUTHORIZATION_REFUSAL_CODES[1:]
REFUSAL_CODES: Final[tuple[str, ...]] = (
    REQUEST_REFUSAL_CODES + PROFILE_REFUSAL_CODES + AUTHORIZATION_REFUSAL_CODES
)


def _require_ledger(consumed_ids: object) -> None:
    if type(consumed_ids) is not frozenset:
        raise TypeError(
            "consumed_ids must be a frozenset of consumed authorization ids, not "
            + type(consumed_ids).__name__
        )


def check_authorization(
    request: object, authorization: object, consumed_ids: object, now: object
) -> str | None:
    """Stage 3: the first run-authorization refusal code, or None (D41-07, D41-08, P41-03)."""
    _require_ledger(consumed_ids)
    return _first_refusal(_AUTHORIZATION_CHECKS, request, authorization, consumed_ids, now)


def evaluate_request(
    request: object, authorization: object, consumed_ids: object, now: object
) -> str | None:
    """The first refusal of stage 1, then stage 2, then stage 3, or None (D41-06)."""
    _require_ledger(consumed_ids)
    code = check_request(request)
    if code is not None:
        return code
    code = check_profile_and_control_set(request)
    if code is not None:
        return code
    return check_authorization(request, authorization, consumed_ids, now)
