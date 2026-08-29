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
      verdict, never an assessment result -- and this module never constructs a
      `wave2d_evaluation_result`, because that schema's `result_state` is required and enumerated
      `PASS`/`WARNING`/`FAIL` and so structurally forces the inferred verdict EVIDENCE-03 forbids
      (D3-16).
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
        "evidence_provider returned a non-dict fixture result.",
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


def _is_canonical_utc_instant(value: str) -> bool:
    """True only for the exact 25-character canonical form `YYYY-MM-DDTHH:MM:SS+00:00`."""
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
    return _all_digits(_date_time_digits(value))


def _is_zulu_utc_instant(value: str) -> bool:
    """True only for the exact 20-character Zulu form `YYYY-MM-DDTHH:MM:SSZ`."""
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
    return _all_digits(_date_time_digits(value))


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
# capability. `tests/test_aa4_fixture_evidence_provider.py::test_every_seam_call_signature_is_zero_argument`
# is the enforcing check on the implementation side; this module's own
# `test_every_seam_call_signature_is_zero_argument` (plan 03-06) checks it here too.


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
