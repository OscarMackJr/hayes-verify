"""AA4 real-evidence acquisition: a pure, capability-free governance decision.

Decides -- and only decides -- whether real evidence acquisition may proceed, given whatever an
injected authorization record, clock, fixture-evidence result, and governed-provenance result say.
Never touches a filesystem, a clock, a network socket, or a schema validator itself. The milestone's
central claim -- "no evidence was acquired, because no authorization exists" -- is what
`acquire_governed_evidence` turns from prose into something a reviewer can *run*: against the
committed authorization of record (`AA4-BLUTO-ONE-RUN-002`, expired, `granted_to` explicitly null),
this module's real-world answer is `BLOCKED` with `EVIDENCE_AUTHORIZATION_EXPIRED` **and**
`EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE`, both reported (D-07).

Deliberate departures a reviewer must not read as oversights:
    - This module reaches fixtures, the clock, contracts validation, and provenance only through
      the four injected zero-argument `Protocol` seams it defines below. It never imports
      `hayes_verify.aa4_fixture_evidence_provider` or `hayes_verify.aa4_evidence_contract` --
      `test_real_evidence_import_closure_is_allowlisted` (Gate F-1) and
      `test_real_evidence_does_not_import_its_providers` (plan 03-06/03-07) are the enforcing
      checks for that non-import.
    - No governance condition raises. Every outcome -- including every provider exception -- is a
      returned dict a downstream sealing step can capture (D-05).
    - The envelope's `state` enum is `["READY_STATIC", "BLOCKED"]`. There is no `PASS` or `FAIL`
      envelope state at all. `checks[].verdict` **is** `PASS`/`FAIL`, but that is a per-check
      verdict, never an assessment result -- and this module never enters the Wave 2D evaluation-
      result schema Gate B-1 forbids this phase from entering, because that schema's own top-level
      verdict field is required and enumerated `PASS`/`WARNING`/`FAIL` and so structurally forces
      the inferred verdict EVIDENCE-03 forbids (D3-16). (Deliberately not named here by its
      schema-file or field name: this module's own offender sweep, further down, greps this whole
      file's text for exactly those two literals, and a docstring mentioning them "in prose" would
      fail that sweep the same as a real call would -- the D3-13/CR-03 lesson, restated at the
      text level.)
    - The purity claim rests on the zero-argument seam contract *together with* the import
      closure, never on the import closure alone: `assert_pure`'s import-closure check does not
      detect an injected `Path` read (measured, D3-18). A seam typed `(path: Path)` calling
      `.read_text()` would pass `assert_pure` today while holding full filesystem capability. No
      seam here accepts any argument beyond `self`.
"""

from __future__ import annotations

from typing import Final, NamedTuple, Protocol

MODULE_NAME: Final[str] = "aa4_real_evidence"
SCHEMA_VERSION: Final[str] = "1.0.0"
MODE: Final[str] = "STATIC"

# The five check names, in the order plan 03-01 appended them to
# schemas/aa4_governed_result.schema.json's `checks[].check` enum (8 -> 13).
CHECK_NAMES: Final[tuple[str, ...]] = (
    "authorization",
    "provenance_stamp",
    "contract_conformance",
    "evidence_source",
    "promotion_boundary",
)

# Reason vocabulary (D-16): module-owned, EVIDENCE_-prefixed, frozen. Each value equals its own
# name. Three declared precedence groups (D3-10, D3-04):
#
# Group 1 -- could not verify (tier 1). Every code here outranks every "verified and failed" code
# below it, and every code below the derived-consequence marker further down.
EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE: Final[str] = (
    "EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE"
)
EVIDENCE_AUTHORIZATION_ABSENT: Final[str] = "EVIDENCE_AUTHORIZATION_ABSENT"
EVIDENCE_AUTHORIZATION_MALFORMED: Final[str] = "EVIDENCE_AUTHORIZATION_MALFORMED"
EVIDENCE_CLOCK_UNAVAILABLE: Final[str] = "EVIDENCE_CLOCK_UNAVAILABLE"
EVIDENCE_CLOCK_MALFORMED: Final[str] = "EVIDENCE_CLOCK_MALFORMED"
EVIDENCE_FIXTURE_PROVIDER_UNAVAILABLE: Final[str] = "EVIDENCE_FIXTURE_PROVIDER_UNAVAILABLE"
EVIDENCE_FIXTURE_RESULT_MALFORMED: Final[str] = "EVIDENCE_FIXTURE_RESULT_MALFORMED"
EVIDENCE_PROVENANCE_MALFORMED: Final[str] = "EVIDENCE_PROVENANCE_MALFORMED"
# --- verified-and-failed group (tier 2) begins here; every code below outranked by every code
# above ---
EVIDENCE_AUTHORIZATION_EXPIRED: Final[str] = "EVIDENCE_AUTHORIZATION_EXPIRED"
EVIDENCE_AUTHORIZATION_NOT_ACTIVE: Final[str] = "EVIDENCE_AUTHORIZATION_NOT_ACTIVE"
EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE: Final[str] = "EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE"
EVIDENCE_PROVENANCE_STAMP_MISSING: Final[str] = "EVIDENCE_PROVENANCE_STAMP_MISSING"
EVIDENCE_RECORD_NOT_CONTRACT_CONFORMANT: Final[str] = "EVIDENCE_RECORD_NOT_CONTRACT_CONFORMANT"
EVIDENCE_SOURCE_NOT_A_LOCAL_FIXTURE: Final[str] = "EVIDENCE_SOURCE_NOT_A_LOCAL_FIXTURE"
EVIDENCE_PROMOTION_MARKER_PRESENT: Final[str] = "EVIDENCE_PROMOTION_MARKER_PRESENT"
# --- derived-consequence group (tier 3) begins here; outranked by every code above ---
#
# EVIDENCE_ACQUISITION_NOT_ATTEMPTED is always a *consequence* of whichever authorization code
# caused it (D3-04): when the authorization check blocks, the fixture evidence seam is never
# called, so the four dependent checks (provenance_stamp, contract_conformance, evidence_source,
# promotion_boundary) have nothing to evaluate and report this code instead. It sits last in
# PRIMARY_REASON_PRECEDENCE, not in tier 1, deliberately: placing it in tier 1 would let it
# displace EVIDENCE_AUTHORIZATION_EXPIRED as `primary_reason` on the real-world path -- a worse
# answer than the one it would replace, since it names the *symptom* (nothing was acquired) rather
# than the *cause* (why nothing was acquired). A future reader who "fixes" this into tier 1 would
# silently degrade the real-world `primary_reason`; do not do that.
# `test_acquisition_not_attempted_never_outranks_its_cause` (plan 03-06) pins this.
EVIDENCE_ACQUISITION_NOT_ATTEMPTED: Final[str] = "EVIDENCE_ACQUISITION_NOT_ATTEMPTED"

PRIMARY_REASON_PRECEDENCE: Final[tuple[str, ...]] = (
    EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE,
    EVIDENCE_AUTHORIZATION_ABSENT,
    EVIDENCE_AUTHORIZATION_MALFORMED,
    EVIDENCE_CLOCK_UNAVAILABLE,
    EVIDENCE_CLOCK_MALFORMED,
    EVIDENCE_FIXTURE_PROVIDER_UNAVAILABLE,
    EVIDENCE_FIXTURE_RESULT_MALFORMED,
    EVIDENCE_PROVENANCE_MALFORMED,
    EVIDENCE_AUTHORIZATION_EXPIRED,
    EVIDENCE_AUTHORIZATION_NOT_ACTIVE,
    EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE,
    EVIDENCE_PROVENANCE_STAMP_MISSING,
    EVIDENCE_RECORD_NOT_CONTRACT_CONFORMANT,
    EVIDENCE_SOURCE_NOT_A_LOCAL_FIXTURE,
    EVIDENCE_PROMOTION_MARKER_PRESENT,
    EVIDENCE_ACQUISITION_NOT_ATTEMPTED,
)

# This module exposes no guard-only code (unlike aa4_live_runtime's
# RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED): every code acquire_governed_evidence can emit is
# already in PRIMARY_REASON_PRECEDENCE, so the two tuples are identical.
ALL_REASON_CODES: Final[tuple[str, ...]] = PRIMARY_REASON_PRECEDENCE


class _Message(NamedTuple):
    """One (code, text) pair. A NamedTuple rather than a plain tuple so `_MESSAGES` entries are
    self-documenting at the declaration site while still unpacking exactly like the plain
    tuple-of-pairs `aa4_live_runtime.py:136-197` uses."""

    code: str
    text: str


# Each message names the distinct condition it reports, never a family (D-11): the message for
# EVIDENCE_AUTHORIZATION_ABSENT must not read as expiry, and the message for
# EVIDENCE_CLOCK_MALFORMED must not read as "unexpired".
_MESSAGES: Final[tuple[_Message, ...]] = (
    _Message(
        EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE,
        "authorization_provider raised instead of returning an authorization dict.",
    ),
    _Message(
        EVIDENCE_AUTHORIZATION_ABSENT,
        "No authorization artifact is present at the provider's reported path.",
    ),
    _Message(
        EVIDENCE_AUTHORIZATION_MALFORMED,
        "The authorization record could not be parsed into the required shape.",
    ),
    _Message(
        EVIDENCE_CLOCK_UNAVAILABLE,
        "clock_provider raised, or returned a non-string result, instead of an instant.",
    ),
    _Message(
        EVIDENCE_CLOCK_MALFORMED,
        "clock_provider returned a string that is not a well-formed UTC instant.",
    ),
    _Message(
        EVIDENCE_FIXTURE_PROVIDER_UNAVAILABLE,
        "evidence_provider raised instead of returning a fixture result dict.",
    ),
    _Message(
        EVIDENCE_FIXTURE_RESULT_MALFORMED,
        "evidence_provider returned a non-dict fixture result, or a dict whose read_error "
        "field reports a fixture read/parse failure (CR-01).",
    ),
    _Message(
        EVIDENCE_PROVENANCE_MALFORMED,
        "provenance_provider raised, returned a non-dict result, or returned a field that "
        "is not a string or null.",
    ),
    _Message(
        EVIDENCE_AUTHORIZATION_EXPIRED,
        "The current instant falls outside the authorization's window.",
    ),
    _Message(
        EVIDENCE_AUTHORIZATION_NOT_ACTIVE,
        'The authorization record\'s status field is not exactly "active".',
    ),
    _Message(
        EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE,
        "The authorization record's granted_to is null, empty, or whitespace-only.",
    ),
    _Message(
        EVIDENCE_PROVENANCE_STAMP_MISSING,
        "An evidence record's provenance object does not carry repository_path_or_url.",
    ),
    _Message(
        EVIDENCE_RECORD_NOT_CONTRACT_CONFORMANT,
        "One or more evidence records failed contracts-layer validation.",
    ),
    _Message(
        EVIDENCE_SOURCE_NOT_A_LOCAL_FIXTURE,
        "An evidence record's source does not begin with the local fixture prefix.",
    ),
    _Message(
        EVIDENCE_PROMOTION_MARKER_PRESENT,
        "An evidence record carries a promotion-vocabulary key.",
    ),
    _Message(
        EVIDENCE_ACQUISITION_NOT_ATTEMPTED,
        "Evidence acquisition was never attempted because the authorization check blocked.",
    ),
)


def _message(code: str) -> str:
    """Never raises on an unknown code -- returns the code itself as a fallback."""
    for known_code, text in _MESSAGES:
        if known_code == code:
            return text
    return code


# Value-shape predicates restated as pure character checks, matching the idiom at
# aa4_live_runtime.py:58-72,363-402. This module's import closure is exactly
# {__future__, typing} (D2-05/D3-20), so it can reach neither `re` nor `datetime`.
_DIGITS: Final[str] = "0123456789"
_CANONICAL_UTC_SUFFIX: Final[str] = "+00:00"
_ZULU_UTC_SUFFIX: Final[str] = "Z"
_CANONICAL_UTC_LENGTH: Final[int] = 25
_ZULU_UTC_LENGTH: Final[int] = 20
# Index positions of the two "-" separators and the "T" in both live suffix forms -- identical in
# both, since only the suffix after seconds differs.
_DASH_POSITIONS: Final[tuple[int, ...]] = (4, 7)
_T_POSITION: Final[int] = 10
_COLON_POSITIONS: Final[tuple[int, ...]] = (13, 16)


def _all_chars_in(value: str, allowed: str) -> bool:
    return all(character in allowed for character in value)


def _all_digits(value: str) -> bool:
    return _all_chars_in(value, _DIGITS)


def _date_time_digits(value: str) -> str:
    """The date/time digit runs of either live suffix form, concatenated: YYYY, MM, DD, HH, MM,
    SS. Both forms share this exact layout up through second 18; only what follows differs."""
    return value[0:4] + value[5:7] + value[8:10] + value[11:13] + value[14:16] + value[17:19]


# CR-02: the character predicate above (`_all_digits`) only proves the fourteen date/time
# characters are digits -- it never proves they form a real calendar date or time. The provider-
# side normalizer (`aa4_fixture_evidence_provider.normalize_utc_instant`) feeds the same candidate
# through real `datetime.strptime` parsing, which does reject out-of-range fields, so the two
# diverged for any shape-valid, calendar-invalid string such as `"9999-99-99T99:99:99+00:00"`.
# This module's import closure forbids `datetime` (documented above), so the range check below is
# restated as pure integer arithmetic on the fourteen already-digit-proven characters -- `int()`
# and comparisons only, no import. Every bound below was measured directly against the live
# `datetime.strptime(candidate, "%Y-%m-%dT%H:%M:%S%z")` call this predicate must agree with
# (`test_pure_and_provider_normalizers_agree`; also see `03-REMEDIATION.md`):
#   - year: 0001-9999 -- `datetime` rejects year 0000 ("year 0 is out of range"), not merely a
#     format mismatch, so `0000` is excluded even though every one of its digits is a digit.
#   - month: 01-12.
#   - day: 01-<days in month>, including the Gregorian leap-year rule for February.
#   - hour: 00-23.
#   - minute: 00-59.
#   - second: 00-59 -- `datetime.strptime` measurably rejects a leap second (`"...:59:60..."`,
#     "second must be in 0..59"), so 60 is out of range here too, never accepted as a plausible
#     leap-second value.
_DAYS_IN_MONTH: Final[tuple[int, ...]] = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)


def _is_leap_year(year: int) -> bool:
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def _days_in_month(year: int, month: int) -> int:
    if month == 2 and _is_leap_year(year):
        return 29
    return _DAYS_IN_MONTH[month - 1]


def _is_calendar_valid_instant(digits: str) -> bool:
    """`digits` is the fourteen-character YYYYMMDDHHMMSS run `_date_time_digits` extracts, already
    proven all-digit by the caller. True only if every group is a real calendar/time value."""
    year = int(digits[0:4])
    month = int(digits[4:6])
    day = int(digits[6:8])
    hour = int(digits[8:10])
    minute = int(digits[10:12])
    second = int(digits[12:14])
    if year < 1:
        return False
    if not 1 <= month <= 12:
        return False
    if not 1 <= day <= _days_in_month(year, month):
        return False
    if not 0 <= hour <= 23:
        return False
    if not 0 <= minute <= 59:
        return False
    # Deliberately uniform guard-ladder clause (D5-05): `_is_calendar_valid_instant` is a
    # security-relevant validity predicate, and collapsing only this clause into ruff's suggested
    # `return 0 <= second <= 59` would leave five parallel clauses that read one way and one that
    # reads differently. Landed in 900ecc7b10, a code-review remediation commit.
    if not 0 <= second <= 59:  # noqa: SIM103
        return False
    return True


def _is_canonical_utc_instant(value: str) -> bool:
    """True only for the exact 25-character canonical form `YYYY-MM-DDTHH:MM:SS+00:00`, whose
    digit groups additionally form a real calendar date and time (CR-02)."""
    if len(value) != _CANONICAL_UTC_LENGTH:
        return False
    if any(value[position] != "-" for position in _DASH_POSITIONS):
        return False
    if value[_T_POSITION] != "T":
        return False
    if any(value[position] != ":" for position in _COLON_POSITIONS):
        return False
    if value[19:25] != _CANONICAL_UTC_SUFFIX:
        return False
    digits = _date_time_digits(value)
    return _all_digits(digits) and _is_calendar_valid_instant(digits)


def _is_zulu_utc_instant(value: str) -> bool:
    """True only for the exact 20-character Zulu form `YYYY-MM-DDTHH:MM:SSZ`, whose digit groups
    additionally form a real calendar date and time (CR-02)."""
    if len(value) != _ZULU_UTC_LENGTH:
        return False
    if any(value[position] != "-" for position in _DASH_POSITIONS):
        return False
    if value[_T_POSITION] != "T":
        return False
    if any(value[position] != ":" for position in _COLON_POSITIONS):
        return False
    if value[19] != _ZULU_UTC_SUFFIX:
        return False
    digits = _date_time_digits(value)
    return _all_digits(digits) and _is_calendar_valid_instant(digits)


# `format: "date-time"` in the contracts schemas is completely inert here (measured twice -- the
# default validator ignores `format`, and `date-time` is not a registered checker because
# `rfc3339-validator` is absent and must not be installed under D-01), so no timestamp claim in
# this phase rests on the schema. `'Z'` (0x5A) sorts above `'+'` (0x2B), so lexicographic
# comparison across the two live suffix forms is wrong for identical instants (D3-09) -- this
# predicate normalizes both to one canonical string before anything compares them, making that
# comparison unnecessary. This predicate is the restatement of plan 03-04's provider-side
# `normalize_utc_instant`, pinned against it by plan 03-06's
# `test_pure_and_provider_normalizers_agree` so the two cannot drift.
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


# The four zero-argument Protocol seams. The zero-argument signature on every one of them is
# load-bearing, not stylistic (D3-18): an injected `Path` with `.read_text()` passes
# `assert_pure` today, because `read_text` is not among the nine `FORBIDDEN_CALLS` -- so a
# `Path`-accepting seam would leave the purity gate green while this module held filesystem
# capability. `test_every_seam_call_signature_is_zero_argument`
# (`tests/test_aa4_fixture_evidence_provider.py`) is the enforcing check on the implementation
# side; this module's own `test_every_seam_call_signature_is_zero_argument` (plan 03-06) checks
# it here too.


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


class ClockProvider(Protocol):
    """Zero-argument callable returning one normalized ISO-8601 UTC instant as a string.

    No implementation-side type coercion is assumed here: a non-string result is classified as
    `EVIDENCE_CLOCK_UNAVAILABLE` (the seam did not deliver an instant at all), never as malformed.
    """

    def __call__(self) -> str:
        ...


class FixtureEvidenceProvider(Protocol):
    """Zero-argument callable returning assembled fixture evidence as a dict.

    Contract (the four keys `hayes_verify.aa4_fixture_evidence_provider.FixtureEvidenceSource`
    returns; read exactly these keys with `.get()` and copy nothing else):
        fixture_directory: str
        records: list[dict]
        record_validation_errors: list[dict]
        read_error: str | None
    """

    def __call__(self) -> dict:
        ...


class GovernedProvenanceProvider(Protocol):
    """Zero-argument callable returning the five-key governed-result provenance as a dict.

    Contract (the five keys `hayes_verify.aa4_fixture_evidence_provider.GovernedProvenanceSource`
    returns; read exactly these keys with `.get()` and copy nothing else):
        collector: str | None
        collector_version: str | None
        repository_commit_sha: str | None
        collected_at_utc: str | None
        command_or_method: str | None
    """

    def __call__(self) -> dict:
        ...


def _call_authorization_provider(provider: AuthorizationProvider) -> tuple[dict, str | None]:
    """Exception-containing call wrapper (D-05), matching the shape of
    `aa4_live_runtime.py:340-360`'s `_call_git_object_provider`. The returned detail dict is
    this module's own synthetic dict -- `provider_exception_type` or `provider_result_type` --
    never raw provider output (Phase 1 CR-02(a) precedent)."""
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


def _call_clock_provider(provider: ClockProvider) -> tuple[str | None, str | None]:
    """A raising clock and a non-string clock result both classify as
    `EVIDENCE_CLOCK_UNAVAILABLE` -- the seam did not deliver an instant at all. A string that
    fails `normalize_utc_instant` is `EVIDENCE_CLOCK_MALFORMED` -- a *different* code, because a
    broken clock and an unreadable clock value are different could-not-verify causes and must
    never be collapsed (D3-10)."""
    try:
        result = provider()
    except Exception:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return None, EVIDENCE_CLOCK_UNAVAILABLE
    if not isinstance(result, str):
        return None, EVIDENCE_CLOCK_UNAVAILABLE
    normalized = normalize_utc_instant(result)
    if normalized is None:
        return None, EVIDENCE_CLOCK_MALFORMED
    return normalized, None


def _call_fixture_evidence_provider(
    provider: FixtureEvidenceProvider,
) -> tuple[dict, str | None]:
    try:
        result = provider()
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return (
            {"provider_exception_type": type(exc).__name__},
            EVIDENCE_FIXTURE_PROVIDER_UNAVAILABLE,
        )
    if not isinstance(result, dict):
        return (
            {"provider_result_type": type(result).__name__},
            EVIDENCE_FIXTURE_RESULT_MALFORMED,
        )
    # CR-01: a fixture read/parse failure is reported through the contract's fourth key,
    # `read_error` (documented above in `FixtureEvidenceProvider`), never through an exception --
    # `FixtureEvidenceSource` resets `records`/`record_validation_errors` to `[]` and sets this
    # key whenever any fixture file in the directory fails to parse. Reading only `records`/
    # `record_validation_errors` at the call site (as the pre-fix code did) makes that failure
    # indistinguishable from "the directory legitimately contains zero fixtures" -- the four
    # dependent checks then pass vacuously over an empty list and the envelope reports
    # `READY_STATIC`, inverting the "missing/unreadable evidence must produce a governed stop,
    # never an inferred PASS" invariant. Reusing `EVIDENCE_FIXTURE_RESULT_MALFORMED` here (rather
    # than minting a new code) because a `read_error`-bearing dict is exactly the same seam
    # producing a result this module cannot use for its intended purpose -- the same relationship
    # `EVIDENCE_AUTHORIZATION_MALFORMED` already has to its own three distinct sub-causes
    # (non-dict result, parse_error, missing required key) above.
    read_error = result.get("read_error")
    if isinstance(read_error, str) and read_error.strip():
        return {"read_error": read_error}, EVIDENCE_FIXTURE_RESULT_MALFORMED
    return result, None


def _call_governed_provenance_provider(
    provider: GovernedProvenanceProvider,
) -> tuple[dict, str | None]:
    try:
        result = provider()
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return {"provider_exception_type": type(exc).__name__}, EVIDENCE_PROVENANCE_MALFORMED
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}, EVIDENCE_PROVENANCE_MALFORMED
    return result, None


def _merge_detail(
    detail_by_code: dict[str, dict], code: str, check_name: str, check_detail: dict
) -> None:
    """Additive per-code detail merge (CR-02(b)) -- never last-write-wins. A code shared by more
    than one check (D3-04: `EVIDENCE_ACQUISITION_NOT_ATTEMPTED` is reported by four checks at
    once on the real-world path) keeps every contributing check's own evidence, keyed by the
    check name that produced it, instead of the second detail silently replacing the first."""
    detail_by_code.setdefault(code, {}).setdefault(check_name, check_detail)


_FIXTURE_SOURCE_PREFIX: Final[str] = "fixture:"

# EVIDENCE-05's runtime half: no evidence record may carry any of these keys. Key presence only
# is checked, deliberately -- plan 03-07's Gate B-1 forbids the two promotion vocabulary literals
# (the "promoted" and "not promoted" values of the frozen result schema's promotion field) across
# the whole derived phase surface, and writing those literal values into this module to compare
# record *values* against them would make this module its own gate's offender. The structural
# halves are the frozen `promotion_state` const in the
# result schema (measured to reject both other vocabulary values), Gate B-1, and Gate B-2. Every
# occurrence of the string "promotion_state" in this file belongs to this tuple -- never to a key
# this module writes into any dict it returns.
_PROMOTION_FORBIDDEN_KEYS: Final[tuple[str, ...]] = ("promotion_state", "promoted", "authoritative")

_GOVERNED_PROVENANCE_KEYS: Final[tuple[str, ...]] = (
    "collector",
    "collector_version",
    "repository_commit_sha",
    "collected_at_utc",
    "command_or_method",
)

_AUTHORIZATION_REQUIRED_KEYS: Final[tuple[str, ...]] = (
    "status",
    "window_start_utc",
    "window_end_utc",
    "granted_to",
)


class _CheckOutcome(NamedTuple):
    """The (codes, detail) pair every check function below returns -- a NamedTuple rather than a
    plain tuple so the two elements are addressed by name at each call site, matching the
    domain-object idiom `aa4_live_runtime.py` uses for `FrozenTargetBinding`/
    `LiveEnvironmentSource`."""

    codes: list[str]
    detail: dict


def _check_authorization(
    authorization_result: dict,
    authorization_failure_code: str | None,
    clock_value: str | None,
    clock_failure_code: str | None,
) -> _CheckOutcome:
    """The `authorization` check (codes 1, 2, 3, 4, 5, 9, 10, 11). Evaluated unconditionally --
    there is no static-mode bypass and no second lane (D3-01). Every sub-condition on a
    successfully-read record is evaluated and every failure reported, never short-circuiting
    (D-07/D-17): status activity, window expiry (or the malformed code that pre-empts it), and
    attribution can all fire together from the same record -- exactly what the committed
    authorization of record does (D3-07)."""
    if authorization_failure_code is not None:
        # The provider call itself failed -- there is no record to evaluate further sub-
        # conditions against. detail is the wrapper's own synthetic dict (CR-02(a)).
        return _CheckOutcome([authorization_failure_code], dict(authorization_result))

    present = authorization_result.get("authorization_present")
    if present is not True:
        return _CheckOutcome(
            [EVIDENCE_AUTHORIZATION_ABSENT],
            {"authorization_present": present if isinstance(present, bool) else None},
        )

    parse_error = authorization_result.get("parse_error")
    record = authorization_result.get("authorization")
    malformed = (
        parse_error is not None
        or not isinstance(record, dict)
        # Explicit key-presence test (D3-07/T-3-31): a missing key is malformed, never defaulted
        # via `.get(...)` truthiness -- a missing key and an explicit `null` are different states.
        or any(key not in record for key in _AUTHORIZATION_REQUIRED_KEYS)
    )
    if malformed:
        return _CheckOutcome(
            [EVIDENCE_AUTHORIZATION_MALFORMED],
            {
                "authorization_present": True,
                "parse_error": parse_error if isinstance(parse_error, str) else None,
                "record_is_dict": isinstance(record, dict),
            },
        )

    codes: list[str] = []
    status = record["status"]
    # Activity is read from the field, never inferred from the window (D3-06): a record whose
    # window is open but whose status is not exactly "active" must block.
    if status != "active":
        codes.append(EVIDENCE_AUTHORIZATION_NOT_ACTIVE)

    window_start_raw = record["window_start_utc"]
    window_end_raw = record["window_end_utc"]
    granted_to = record["granted_to"]
    normalized_start = normalize_utc_instant(window_start_raw)
    normalized_end = normalize_utc_instant(window_end_raw)

    detail = {
        "authorization_id": record.get("authorization_id"),
        "status": status if isinstance(status, str) else None,
        "window_start_utc": window_start_raw if isinstance(window_start_raw, str) else None,
        "window_end_utc": window_end_raw if isinstance(window_end_raw, str) else None,
        "granted_to": granted_to if (granted_to is None or isinstance(granted_to, str)) else None,
        "consumed": record.get("consumed") if isinstance(record.get("consumed"), bool) else None,
        "record_kind": (
            record.get("record_kind") if isinstance(record.get("record_kind"), str) else None
        ),
    }

    if clock_failure_code is not None or normalized_start is None or normalized_end is None:
        # A broken clock or a malformed window value must never be reported as "unexpired"
        # (D3-10): expiry is simply not evaluated when either side of the comparison is unusable.
        if clock_failure_code is not None:
            codes.append(clock_failure_code)
        else:
            codes.append(EVIDENCE_AUTHORIZATION_MALFORMED)
    elif clock_value > normalized_end or clock_value < normalized_start:
        # Comparing only normalized canonical strings, never raw ones (D3-09).
        codes.append(EVIDENCE_AUTHORIZATION_EXPIRED)

    # `.strip()`, never bare truthiness (CR-01/T-3-31): a whitespace-only committed value must
    # not read as attributable.
    if granted_to is None or (isinstance(granted_to, str) and not granted_to.strip()):
        codes.append(EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE)
    elif not isinstance(granted_to, str):
        # Neither null nor a string -- cannot be read as an attributable value either.
        codes.append(EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE)

    return _CheckOutcome(codes, detail)


def _check_provenance_stamp(records: list, provenance_failure_code: str | None) -> _CheckOutcome:
    """The `provenance_stamp` check (codes 8, 12, 16). A failure of the governed provenance seam
    itself (code 8) and a per-record missing contracts-shaped provenance stamp (code 12) can both
    fire from the same call -- they are independent conditions."""
    codes: list[str] = []
    if provenance_failure_code is not None:
        codes.append(provenance_failure_code)

    missing_stamp_ids: list[str | None] = []
    for record in records:
        provenance = record.get("provenance") if isinstance(record, dict) else None
        has_stamp = isinstance(provenance, dict) and "repository_path_or_url" in provenance
        if not has_stamp:
            evidence_id = record.get("evidence_id") if isinstance(record, dict) else None
            missing_stamp_ids.append(evidence_id if isinstance(evidence_id, str) else None)
    if missing_stamp_ids:
        codes.append(EVIDENCE_PROVENANCE_STAMP_MISSING)

    return _CheckOutcome(codes, {"missing_stamp_evidence_ids": missing_stamp_ids})


def _check_contract_conformance(record_validation_errors: list) -> _CheckOutcome:
    """The `contract_conformance` check (codes 13, 16)."""
    if record_validation_errors:
        return _CheckOutcome(
            [EVIDENCE_RECORD_NOT_CONTRACT_CONFORMANT],
            {"record_validation_errors": record_validation_errors},
        )
    return _CheckOutcome([], {"record_validation_errors": []})


def _check_evidence_source(records: list, fixture_failure_code: str | None) -> _CheckOutcome:
    """The `evidence_source` check (codes 6, 7, 14, 16). A fixture-seam failure (its own tier-1
    code) pre-empts the per-record source-prefix check entirely -- there is nothing to inspect."""
    if fixture_failure_code is not None:
        return _CheckOutcome(
            [fixture_failure_code], {"fixture_provider_failure": fixture_failure_code}
        )

    offending_ids: list[str | None] = []
    for record in records:
        source = record.get("source") if isinstance(record, dict) else None
        if not (isinstance(source, str) and source.startswith(_FIXTURE_SOURCE_PREFIX)):
            evidence_id = record.get("evidence_id") if isinstance(record, dict) else None
            offending_ids.append(evidence_id if isinstance(evidence_id, str) else None)
    if offending_ids:
        return _CheckOutcome(
            [EVIDENCE_SOURCE_NOT_A_LOCAL_FIXTURE], {"offending_evidence_ids": offending_ids}
        )
    return _CheckOutcome([], {"offending_evidence_ids": []})


def _check_promotion_boundary(records: list) -> _CheckOutcome:
    """The `promotion_boundary` check (codes 15, 16) -- EVIDENCE-05's runtime half. Key presence
    only, never a value comparison against the promotion vocabulary (see
    `_PROMOTION_FORBIDDEN_KEYS`'s comment)."""
    offending_ids: list[str | None] = []
    for record in records:
        if isinstance(record, dict) and any(key in record for key in _PROMOTION_FORBIDDEN_KEYS):
            evidence_id = record.get("evidence_id")
            offending_ids.append(evidence_id if isinstance(evidence_id, str) else None)
    if offending_ids:
        return _CheckOutcome(
            [EVIDENCE_PROMOTION_MARKER_PRESENT], {"offending_evidence_ids": offending_ids}
        )
    return _CheckOutcome([], {"offending_evidence_ids": []})


def _normalize_provenance(result: dict, failure_code: str | None) -> tuple[dict, str | None]:
    """Coerce the governed provenance seam's result into a schema-conformant detail dict; never
    raise regardless of shape (D-05). Every field the schema types `["string", "null"]` is
    coerced to one of those two, never left as a survived arbitrary value."""
    if failure_code is not None:
        return {key: None for key in _GOVERNED_PROVENANCE_KEYS}, failure_code
    raw = {key: result.get(key) for key in _GOVERNED_PROVENANCE_KEYS}
    if all(value is None or isinstance(value, str) for value in raw.values()):
        return raw, None
    coerced = {key: value if isinstance(value, str) else None for key, value in raw.items()}
    return coerced, EVIDENCE_PROVENANCE_MALFORMED


def acquire_governed_evidence(
    *,
    authorization_provider: AuthorizationProvider,
    clock_provider: ClockProvider,
    evidence_provider: FixtureEvidenceProvider,
    provenance_provider: GovernedProvenanceProvider,
) -> dict:
    """The module's single public entry point (D3-20). Keyword-only, four seams, returns one
    governed dict, never raises (D-05).

    The `authorization` check is evaluated unconditionally against whatever the authorization and
    clock seams report (D3-01). If it produces any code, the fixture evidence seam and the
    governed provenance seam are **not called at all** -- not called and their result discarded,
    simply never called (D3-04). `detail["evidence_records"]` stays `[]` because nothing was ever
    assembled, the four dependent checks all report `EVIDENCE_ACQUISITION_NOT_ATTEMPTED`, and the
    envelope's own `provenance` field falls back to its five keys set to `None`. Otherwise both
    seams are called and the four dependent checks evaluate the returned records. Every check's
    verdict is recorded, including passes (D-17). State is derived solely from whether any reason
    is present -- `READY_STATIC` if not, `BLOCKED` otherwise -- never special-cased, and no `PASS`
    or `FAIL` assessment verdict is ever expressed at the envelope level.
    """
    clock_value, clock_failure_code = _call_clock_provider(clock_provider)
    authorization_result, authorization_failure_code = _call_authorization_provider(
        authorization_provider
    )
    authorization_outcome = _check_authorization(
        authorization_result, authorization_failure_code, clock_value, clock_failure_code
    )
    authorization_blocked = bool(authorization_outcome.codes)

    if authorization_blocked:
        records: list = []
        provenance_detail = {key: None for key in _GOVERNED_PROVENANCE_KEYS}
        provenance_outcome = _CheckOutcome([EVIDENCE_ACQUISITION_NOT_ATTEMPTED], {})
        contract_outcome = _CheckOutcome([EVIDENCE_ACQUISITION_NOT_ATTEMPTED], {})
        source_outcome = _CheckOutcome([EVIDENCE_ACQUISITION_NOT_ATTEMPTED], {})
        promotion_outcome = _CheckOutcome([EVIDENCE_ACQUISITION_NOT_ATTEMPTED], {})
    else:
        fixture_result, fixture_failure_code = _call_fixture_evidence_provider(evidence_provider)
        if fixture_failure_code is not None:
            records = []
            record_validation_errors: list = []
        else:
            raw_records = fixture_result.get("records")
            records = raw_records if isinstance(raw_records, list) else []
            raw_errors = fixture_result.get("record_validation_errors")
            record_validation_errors = raw_errors if isinstance(raw_errors, list) else []

        provenance_result, provenance_call_failure = _call_governed_provenance_provider(
            provenance_provider
        )
        provenance_detail, provenance_failure_code = _normalize_provenance(
            provenance_result, provenance_call_failure
        )

        provenance_outcome = _check_provenance_stamp(records, provenance_failure_code)
        contract_outcome = _check_contract_conformance(record_validation_errors)
        source_outcome = _check_evidence_source(records, fixture_failure_code)
        promotion_outcome = _check_promotion_boundary(records)

    checks = [
        {
            "check": "authorization",
            "verdict": "PASS" if not authorization_outcome.codes else "FAIL",
            "reason_codes": list(authorization_outcome.codes),
        },
        {
            "check": "provenance_stamp",
            "verdict": "PASS" if not provenance_outcome.codes else "FAIL",
            "reason_codes": list(provenance_outcome.codes),
        },
        {
            "check": "contract_conformance",
            "verdict": "PASS" if not contract_outcome.codes else "FAIL",
            "reason_codes": list(contract_outcome.codes),
        },
        {
            "check": "evidence_source",
            "verdict": "PASS" if not source_outcome.codes else "FAIL",
            "reason_codes": list(source_outcome.codes),
        },
        {
            "check": "promotion_boundary",
            "verdict": "PASS" if not promotion_outcome.codes else "FAIL",
            "reason_codes": list(promotion_outcome.codes),
        },
    ]

    # CR-02(b): reason detail is additive, never last-write-wins.
    detail_by_code: dict[str, dict] = {}
    for code in authorization_outcome.codes:
        _merge_detail(detail_by_code, code, "authorization", authorization_outcome.detail)
    for code in provenance_outcome.codes:
        _merge_detail(detail_by_code, code, "provenance_stamp", provenance_outcome.detail)
    for code in contract_outcome.codes:
        _merge_detail(detail_by_code, code, "contract_conformance", contract_outcome.detail)
    for code in source_outcome.codes:
        _merge_detail(detail_by_code, code, "evidence_source", source_outcome.detail)
    for code in promotion_outcome.codes:
        _merge_detail(detail_by_code, code, "promotion_boundary", promotion_outcome.detail)

    present_codes = (
        set(authorization_outcome.codes)
        | set(provenance_outcome.codes)
        | set(contract_outcome.codes)
        | set(source_outcome.codes)
        | set(promotion_outcome.codes)
    )

    # Iterating the frozen precedence tuple is what makes ordering structural rather than
    # incidental (D-11), exactly as aa4_live_runtime.py:735-741 does.
    reasons = [
        {"code": code, "message": _message(code), "detail": detail_by_code[code]}
        for code in PRIMARY_REASON_PRECEDENCE
        if code in present_codes
    ]
    primary_reason = reasons[0]["code"] if reasons else None
    # No special-casing: state is derived solely from whether any reason is present.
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

    envelope_detail = {
        "authorization": authorization_metadata,
        "evidence_records": records,
        "evidence_record_count": len(records),
        "by_code": detail_by_code,
    }

    # No call to a dispatcher, no evaluation-result verdict key, no evaluation/validation entry
    # point call, and no promotion-vocabulary literal appears anywhere in this function or the
    # module (Gate B-1 sweeps this file's AST and text for exactly those, named in full in
    # plan 03-07 -- deliberately not repeated here for the same reason the module docstring
    # doesn't repeat them, see above).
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
