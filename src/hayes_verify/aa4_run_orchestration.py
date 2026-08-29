"""AA4 run orchestration: a pure, capability-free decision that seals a complete
`EXECUTION_BLOCKED` run record and returns a governed envelope alongside it.

This is the module all six ORCH requirements are about. It is pure for the same reason its three
predecessors (`aa4_github_app_launcher.py`, `aa4_live_runtime.py`, `aa4_real_evidence.py`) are:
capability-by-absence is provable by import closure, and a claim that a module "does not write" is
worth exactly as much as the test that would fail if it did.

Deliberate departures a reviewer must not read as oversights:
    - This module reaches the three upstream envelopes, the authorization, the clock, provenance,
      schema validation, and the write only through eight injected seams. It never imports
      `hayes_verify.aa4_run_record_sink`, `hayes_verify.aa4_github_app_launcher`,
      `hayes_verify.aa4_live_runtime`, `hayes_verify.aa4_fixture_evidence_provider`,
      `hayes_verify.aa4_evidence_contract`, or `hayes_verify.orchestration` --
      `tests/test_aa4_run_orchestration_purity.py::test_orchestration_import_closure_is_allowlisted`
      and `::test_orchestration_does_not_import_its_providers` (plan 04-08) are the enforcing
      checks for that non-import.
    - The single first-party import of `normalize_utc_instant` from `hayes_verify.aa4_real_evidence`
      is sanctioned by D4-08 and is a reuse rather than an exception to the purity claim: that
      module's own import closure is `{__future__, typing}`, so `assert_pure` follows this one
      first-party import and still finds a clean closure.
    - No governance condition raises. Every outcome -- including every provider exception -- is a
      returned dict a downstream caller can capture (D-05).
    - The purity claim rests on the zero-argument-or-record-argument seam contract *together with*
      the import closure, never on the closure alone: an injected `Path` with a read method would
      pass `assert_pure` today while handing this module full filesystem capability. No seam
      defined below accepts a `Path`, a filename, or any filesystem-locating value.
"""

from __future__ import annotations

from typing import Final, NamedTuple, Protocol

from hayes_verify.aa4_real_evidence import normalize_utc_instant

MODULE_NAME: Final[str] = "aa4_run_orchestration"
SCHEMA_VERSION: Final[str] = "1.0.0"
MODE: Final[str] = "STATIC"
RECORD_KIND: Final[str] = "SEALED_RUN_RECORD"
RECORD_SCHEMA_VERSION: Final[str] = "1.0.0"
RUN_ID_PREFIX: Final[str] = "AA4-RUN-"
NO_AUTHORIZATION_TOKEN: Final[str] = "NO-AUTHORIZATION"

# The five gate names, in evaluation order -- also the five check names plan 04-01 appended to
# the shared envelope enum, and the five `gate` values plan 04-02's schema enumerates.
GATE_NAMES: Final[tuple[str, ...]] = (
    "underlying_results",
    "run_authorization",
    "result_aggregation",
    "record_conformance",
    "record_persistence",
)
# Deliberately the same tuple object, not a second literal: one check per gate is what makes the
# envelope's checks[] and the record's gate_trail two views of one evaluation rather than two
# vocabularies to keep in sync.
CHECK_NAMES: Final[tuple[str, ...]] = GATE_NAMES

# D4-07's frozen required set. Requiredness describes the AA4 model rather than filtering it, so
# there is no caller-settable switch and no bypass -- the same discipline as 01-02's ruling that
# `mode` be a schema `const` rather than a parameter.
REQUIRED_UNDERLYING_MODULES: Final[tuple[str, ...]] = (
    "aa4_github_app_launcher",
    "aa4_live_runtime",
    "aa4_real_evidence",
)

# Reason vocabulary (D-16): module-owned, ORCH_-prefixed, frozen. Each value equals its own name.
# Three declared precedence groups.
#
# Group 1 -- could not verify (tier 1). Every code here outranks every code in groups 2 and 3.
ORCH_LAUNCHER_ENVELOPE_PROVIDER_UNAVAILABLE: Final[str] = (
    "ORCH_LAUNCHER_ENVELOPE_PROVIDER_UNAVAILABLE"
)
ORCH_LAUNCHER_ENVELOPE_MALFORMED: Final[str] = "ORCH_LAUNCHER_ENVELOPE_MALFORMED"
ORCH_RUNTIME_ENVELOPE_PROVIDER_UNAVAILABLE: Final[str] = (
    "ORCH_RUNTIME_ENVELOPE_PROVIDER_UNAVAILABLE"
)
ORCH_RUNTIME_ENVELOPE_MALFORMED: Final[str] = "ORCH_RUNTIME_ENVELOPE_MALFORMED"
ORCH_EVIDENCE_ENVELOPE_PROVIDER_UNAVAILABLE: Final[str] = (
    "ORCH_EVIDENCE_ENVELOPE_PROVIDER_UNAVAILABLE"
)
ORCH_EVIDENCE_ENVELOPE_MALFORMED: Final[str] = "ORCH_EVIDENCE_ENVELOPE_MALFORMED"
ORCH_UPSTREAM_REASON_CODE_UNCLASSIFIED: Final[str] = "ORCH_UPSTREAM_REASON_CODE_UNCLASSIFIED"
ORCH_AUTHORIZATION_PROVIDER_UNAVAILABLE: Final[str] = "ORCH_AUTHORIZATION_PROVIDER_UNAVAILABLE"
ORCH_AUTHORIZATION_ABSENT: Final[str] = "ORCH_AUTHORIZATION_ABSENT"
ORCH_AUTHORIZATION_MALFORMED: Final[str] = "ORCH_AUTHORIZATION_MALFORMED"
ORCH_CLOCK_PROVIDER_UNAVAILABLE: Final[str] = "ORCH_CLOCK_PROVIDER_UNAVAILABLE"
ORCH_CLOCK_MALFORMED: Final[str] = "ORCH_CLOCK_MALFORMED"
ORCH_PROVENANCE_PROVIDER_UNAVAILABLE: Final[str] = "ORCH_PROVENANCE_PROVIDER_UNAVAILABLE"
ORCH_PROVENANCE_MALFORMED: Final[str] = "ORCH_PROVENANCE_MALFORMED"
ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED: Final[str] = "ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED"
ORCH_RESULT_STATE_SUBSTITUTION_REFUSED: Final[str] = "ORCH_RESULT_STATE_SUBSTITUTION_REFUSED"
ORCH_UNDERLYING_RESULT_UNRESOLVED: Final[str] = "ORCH_UNDERLYING_RESULT_UNRESOLVED"
ORCH_RECORD_VALIDATOR_UNAVAILABLE: Final[str] = "ORCH_RECORD_VALIDATOR_UNAVAILABLE"
ORCH_RECORD_SCHEMA_INVALID: Final[str] = "ORCH_RECORD_SCHEMA_INVALID"
ORCH_SINK_UNAVAILABLE: Final[str] = "ORCH_SINK_UNAVAILABLE"
ORCH_SINK_WRITE_FAILED: Final[str] = "ORCH_SINK_WRITE_FAILED"
# --- verified-and-failed group (tier 2) begins here; every code below outranked by every code
# above, and every code below outranks the single derived-consequence code further down ---
ORCH_AUTHORIZATION_EXPIRED: Final[str] = "ORCH_AUTHORIZATION_EXPIRED"
ORCH_AUTHORIZATION_ALREADY_CONSUMED: Final[str] = "ORCH_AUTHORIZATION_ALREADY_CONSUMED"
ORCH_AUTHORIZATION_NOT_ACTIVE: Final[str] = "ORCH_AUTHORIZATION_NOT_ACTIVE"
ORCH_UNDERLYING_RESULT_EXECUTION_BLOCKED: Final[str] = "ORCH_UNDERLYING_RESULT_EXECUTION_BLOCKED"
ORCH_UNDERLYING_RESULT_FAILED: Final[str] = "ORCH_UNDERLYING_RESULT_FAILED"
ORCH_SINK_PATH_REFUSED: Final[str] = "ORCH_SINK_PATH_REFUSED"
ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING: Final[str] = "ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING"
# --- derived-consequence group (tier 3) begins here; outranked by every code above. Ranked last
# deliberately (D-11): this code must never displace a real cause as primary_reason.
ORCH_GATE_NOT_REACHED: Final[str] = "ORCH_GATE_NOT_REACHED"

PRIMARY_REASON_PRECEDENCE: Final[tuple[str, ...]] = (
    ORCH_LAUNCHER_ENVELOPE_PROVIDER_UNAVAILABLE,
    ORCH_LAUNCHER_ENVELOPE_MALFORMED,
    ORCH_RUNTIME_ENVELOPE_PROVIDER_UNAVAILABLE,
    ORCH_RUNTIME_ENVELOPE_MALFORMED,
    ORCH_EVIDENCE_ENVELOPE_PROVIDER_UNAVAILABLE,
    ORCH_EVIDENCE_ENVELOPE_MALFORMED,
    ORCH_UPSTREAM_REASON_CODE_UNCLASSIFIED,
    ORCH_AUTHORIZATION_PROVIDER_UNAVAILABLE,
    ORCH_AUTHORIZATION_ABSENT,
    ORCH_AUTHORIZATION_MALFORMED,
    ORCH_CLOCK_PROVIDER_UNAVAILABLE,
    ORCH_CLOCK_MALFORMED,
    ORCH_PROVENANCE_PROVIDER_UNAVAILABLE,
    ORCH_PROVENANCE_MALFORMED,
    ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED,
    ORCH_RESULT_STATE_SUBSTITUTION_REFUSED,
    ORCH_UNDERLYING_RESULT_UNRESOLVED,
    ORCH_RECORD_VALIDATOR_UNAVAILABLE,
    ORCH_RECORD_SCHEMA_INVALID,
    ORCH_SINK_UNAVAILABLE,
    ORCH_SINK_WRITE_FAILED,
    ORCH_AUTHORIZATION_EXPIRED,
    ORCH_AUTHORIZATION_ALREADY_CONSUMED,
    ORCH_AUTHORIZATION_NOT_ACTIVE,
    ORCH_UNDERLYING_RESULT_EXECUTION_BLOCKED,
    ORCH_UNDERLYING_RESULT_FAILED,
    ORCH_SINK_PATH_REFUSED,
    ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING,
    ORCH_GATE_NOT_REACHED,
)


class _Message(NamedTuple):
    """One (code, text) pair -- a NamedTuple rather than a plain tuple so `_MESSAGES` entries are
    self-documenting at the declaration site, matching `aa4_real_evidence.py`'s own idiom."""

    code: str
    text: str


# Each message names the distinct condition it reports, never a family (D-11): the message for
# ORCH_AUTHORIZATION_ABSENT must not read as expiry, and the message for ORCH_CLOCK_MALFORMED
# must not read as "unexpired".
_MESSAGES: Final[tuple[_Message, ...]] = (
    _Message(
        ORCH_LAUNCHER_ENVELOPE_PROVIDER_UNAVAILABLE,
        "launcher_envelope_provider raised, returned a non-dict, or reported envelope_present "
        "false.",
    ),
    _Message(
        ORCH_LAUNCHER_ENVELOPE_MALFORMED,
        "The launcher envelope's own shape could not be classified.",
    ),
    _Message(
        ORCH_RUNTIME_ENVELOPE_PROVIDER_UNAVAILABLE,
        "runtime_envelope_provider raised, returned a non-dict, or reported envelope_present "
        "false.",
    ),
    _Message(
        ORCH_RUNTIME_ENVELOPE_MALFORMED,
        "The runtime envelope's own shape could not be classified.",
    ),
    _Message(
        ORCH_EVIDENCE_ENVELOPE_PROVIDER_UNAVAILABLE,
        "evidence_envelope_provider raised, returned a non-dict, or reported envelope_present "
        "false.",
    ),
    _Message(
        ORCH_EVIDENCE_ENVELOPE_MALFORMED,
        "The evidence envelope's own shape could not be classified.",
    ),
    _Message(
        ORCH_UPSTREAM_REASON_CODE_UNCLASSIFIED,
        "An upstream envelope reported a reason code in neither tier set.",
    ),
    _Message(
        ORCH_AUTHORIZATION_PROVIDER_UNAVAILABLE,
        "authorization_provider raised or returned a non-dict result.",
    ),
    _Message(ORCH_AUTHORIZATION_ABSENT, "No authorization record was reported present."),
    _Message(
        ORCH_AUTHORIZATION_MALFORMED,
        "The authorization record could not be parsed into the required shape.",
    ),
    _Message(
        ORCH_CLOCK_PROVIDER_UNAVAILABLE,
        "clock_provider raised, or returned a result carrying no usable instant.",
    ),
    _Message(
        ORCH_CLOCK_MALFORMED,
        "clock_provider returned an instant that is not a well-formed UTC instant.",
    ),
    _Message(
        ORCH_PROVENANCE_PROVIDER_UNAVAILABLE,
        "provenance_provider raised or returned a non-dict result.",
    ),
    _Message(
        ORCH_PROVENANCE_MALFORMED,
        "provenance_provider returned a field that is not a string or null.",
    ),
    _Message(
        ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED,
        "A value that is not exactly an ExecutionState was supplied where one is required.",
    ),
    _Message(
        ORCH_RESULT_STATE_SUBSTITUTION_REFUSED,
        "A value that is not exactly a ResultState was supplied where one is required.",
    ),
    _Message(
        ORCH_UNDERLYING_RESULT_UNRESOLVED,
        "A required underlying result classified UNRESOLVED.",
    ),
    _Message(
        ORCH_RECORD_VALIDATOR_UNAVAILABLE,
        "record_validator reported the sealed-record schema could not be loaded.",
    ),
    _Message(
        ORCH_RECORD_SCHEMA_INVALID,
        "The built record failed validation against the sealed-record schema.",
    ),
    _Message(ORCH_SINK_UNAVAILABLE, "record_sink raised or returned a non-dict result."),
    _Message(ORCH_SINK_WRITE_FAILED, "record_sink reported a real write failure."),
    _Message(
        ORCH_AUTHORIZATION_EXPIRED,
        "The current instant falls outside the authorization's window.",
    ),
    _Message(
        ORCH_AUTHORIZATION_ALREADY_CONSUMED,
        "The authorization record's consumed field is exactly true.",
    ),
    _Message(
        ORCH_AUTHORIZATION_NOT_ACTIVE,
        'The authorization record\'s status field is not exactly "active".',
    ),
    _Message(
        ORCH_UNDERLYING_RESULT_EXECUTION_BLOCKED,
        "A required underlying result classified EXECUTION_BLOCKED.",
    ),
    _Message(
        ORCH_UNDERLYING_RESULT_FAILED,
        "A required underlying result classified FAIL.",
    ),
    _Message(
        ORCH_SINK_PATH_REFUSED,
        "record_sink refused the write: the run_id or the resolved path was rejected.",
    ),
    _Message(
        ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING,
        "The computed aggregate was PASS, and no authorization exists under which a PASS run "
        "could be sealed in this milestone; the aggregate is refused, never downgraded.",
    ),
    _Message(
        ORCH_GATE_NOT_REACHED,
        "This gate was never reached because an earlier gate stopped the run.",
    ),
)


def _message(code: str) -> str:
    """Never raises on an unknown code -- returns the code itself as a fallback."""
    for known_code, text in _MESSAGES:
        if known_code == code:
            return text
    return code


# The three run-state vocabularies and the aggregation precedence, matching
# schemas/aa4_sealed_run_record.schema.json's own enums exactly -- a divergence between the two
# is what plan 04-06's schema-validated sealing test would catch.
EXECUTION_STATES: Final[frozenset[str]] = frozenset({"EXECUTION_BLOCKED"})
RESULT_STATES: Final[frozenset[str]] = frozenset({"UNRESOLVED"})
UNDERLYING_CLASSIFICATIONS: Final[frozenset[str]] = frozenset(
    {"PASS", "FAIL", "UNRESOLVED", "EXECUTION_BLOCKED"}
)
AGGREGATE_PRECEDENCE: Final[tuple[str, ...]] = ("UNRESOLVED", "EXECUTION_BLOCKED", "FAIL", "PASS")

# D4-05's mapping onto the frozen Wave 2D vocabulary. Nothing frozen is touched -- the mapping is
# asserted against contracts/registry/evaluation_status_vocabulary.json by a test, so Gate B-2
# stays green. This is not the cross-stream vocabulary, which is deferred convergence-layer work
# (PORT-01..04, v2).
RUN_STATE_FROZEN_VOCABULARY_MAP: Final[tuple[tuple[str, str, str], ...]] = (
    ("EXECUTION_BLOCKED", "evaluation_states", "BLOCKED"),
    ("UNRESOLVED", "result_states", "NOT_EVALUATED"),
    ("FAIL", "result_states", "FAIL"),
    ("PASS", "result_states", "PASS"),
)

# The upstream tier sets, transcribed by reading each of the three upstream modules' own
# PRIMARY_REASON_PRECEDENCE tuples and splitting at each file's own tier-boundary comment:
#   - aa4_github_app_launcher.py:70-89 -- "the first three entries are 'we could not verify'".
#   - aa4_live_runtime.py:84-130 -- "entries 1-10 (through RUNTIME_PROVENANCE_MALFORMED)".
#   - aa4_real_evidence.py:56-111 -- Group 1 (eight codes) and Group 2 (seven codes); its own
#     derived-consequence code, EVIDENCE_ACQUISITION_NOT_ATTEMPTED, is placed in the tier-two set
#     below rather than tier one: that code is ranked last in aa4_real_evidence's own precedence
#     specifically so it never outranks the real cause it is a symptom of, and it always
#     co-occurs with a real authorization-check code from the same envelope. Placing it in tier
#     one here would let a symptom rather than a cause force this module's could-not-verify
#     classification -- the same displacement its own source module's design comment refuses.
# These are enumerated rather than inferred because the tier split is not machine-readable in the
# upstream modules, and completeness is proved by plan 04-07's
# test_upstream_tier_sets_classify_every_code_each_module_declares, which imports all three
# modules and asserts the union covers each declared precedence tuple with the two sets disjoint.
# This module itself never imports those three modules (D4-06).
UPSTREAM_TIER_ONE_REASON_CODES: Final[frozenset[str]] = frozenset(
    {
        # aa4_github_app_launcher -- its own precedence's first three entries.
        "LAUNCH_INSTALLATION_STATE_UNAVAILABLE",
        "LAUNCH_CREDENTIAL_PROVIDER_UNAVAILABLE",
        "LAUNCH_CREDENTIAL_VERDICT_MALFORMED",
        # aa4_live_runtime -- entries 1-10 (through RUNTIME_PROVENANCE_MALFORMED).
        "RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE",
        "RUNTIME_OPERATOR_IDENTITY_PROVIDER_UNAVAILABLE",
        "RUNTIME_GIT_OBJECT_RESULT_MALFORMED",
        "RUNTIME_OPERATOR_IDENTITY_MALFORMED",
        "RUNTIME_BINDING_ARTIFACT_ABSENT_FROM_HEAD",
        "RUNTIME_BINDING_ARTIFACT_UNPARSABLE",
        "RUNTIME_LIVE_SOURCE_SUBSTITUTION_REFUSED",
        "RUNTIME_EVIDENCE_REQUEST_MALFORMED",
        "RUNTIME_SUPPLIED_REVISION_MALFORMED",
        "RUNTIME_PROVENANCE_MALFORMED",
        # aa4_real_evidence -- Group 1 (could not verify), eight codes.
        "EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE",
        "EVIDENCE_AUTHORIZATION_ABSENT",
        "EVIDENCE_AUTHORIZATION_MALFORMED",
        "EVIDENCE_CLOCK_UNAVAILABLE",
        "EVIDENCE_CLOCK_MALFORMED",
        "EVIDENCE_FIXTURE_PROVIDER_UNAVAILABLE",
        "EVIDENCE_FIXTURE_RESULT_MALFORMED",
        "EVIDENCE_PROVENANCE_MALFORMED",
    }
)

UPSTREAM_TIER_TWO_REASON_CODES: Final[frozenset[str]] = frozenset(
    {
        # aa4_github_app_launcher -- the remaining twelve entries.
        "LAUNCH_INSTALLATION_STATE_MALFORMED",
        "LAUNCH_PROVENANCE_MALFORMED",
        "LAUNCH_IDENTITY_APP_MISMATCH",
        "LAUNCH_IDENTITY_INSTALLATION_MISMATCH",
        "LAUNCH_SCOPE_UNBOUNDED",
        "LAUNCH_SCOPE_NOT_TARGET_LIMITED",
        "LAUNCH_PERMISSION_MISMATCH",
        "LAUNCH_PERMISSION_SHORTFALL",
        "LAUNCH_PERMISSION_OVER_GRANT",
        "LAUNCH_PERMISSION_LEVEL_ESCALATED",
        "LAUNCH_PERMISSION_UNRECOGNIZED",
        "LAUNCH_CREDENTIAL_PROVISIONING_FAILED",
        # aa4_live_runtime -- the verified-and-failed group, four entries.
        "RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT",
        "RUNTIME_TARGET_REVISION_MISMATCH",
        "RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED",
        "RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION",
        # aa4_real_evidence -- Group 2 (verified and failed), seven entries, plus its own
        # derived-consequence code (see the module comment above for why it belongs here).
        "EVIDENCE_AUTHORIZATION_EXPIRED",
        "EVIDENCE_AUTHORIZATION_NOT_ACTIVE",
        "EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE",
        "EVIDENCE_PROVENANCE_STAMP_MISSING",
        "EVIDENCE_RECORD_NOT_CONTRACT_CONFORMANT",
        "EVIDENCE_SOURCE_NOT_A_LOCAL_FIXTURE",
        "EVIDENCE_PROMOTION_MARKER_PRESENT",
        "EVIDENCE_ACQUISITION_NOT_ATTEMPTED",
    }
)


# D4-10's second enforcement layer: two field-disjoint NamedTuple types. No field name here
# appears in the other type, so the two cannot be structurally confused -- a shared `str` type
# alone does not enforce separation (D4-10's own "considered and rejected" note refuses that).
class ExecutionState(NamedTuple):
    """The sealed record's execution_state carrier. Field-disjoint from ResultState."""

    execution_state_value: str


class ResultState(NamedTuple):
    """The sealed record's result_state carrier. Field-disjoint from ExecutionState."""

    result_state_value: str


def describe_execution_state(value: object) -> dict:
    """Never raises. Accepts only exact ExecutionState type identity -- a subclass or a
    same-shaped anonymous tuple (including a ResultState) is refused, exactly as
    `aa4_live_runtime.describe_frozen_target_binding` refuses a non-exact type."""
    accepted = type(value) is ExecutionState
    return {
        "accepted": accepted,
        "refusal_code": None if accepted else ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED,
        "received_type": type(value).__name__,
        "fields": ExecutionState._fields if accepted else (),
    }


def describe_result_state(value: object) -> dict:
    """Never raises. Accepts only exact ResultState type identity."""
    accepted = type(value) is ResultState
    return {
        "accepted": accepted,
        "refusal_code": None if accepted else ORCH_RESULT_STATE_SUBSTITUTION_REFUSED,
        "received_type": type(value).__name__,
        "fields": ResultState._fields if accepted else (),
    }


# Pure character predicate, in the style of aa4_live_runtime.py:363-402, matching plan 04-02's
# run_id pattern character class so a value this predicate accepts cannot produce a run_id the
# schema rejects or a filename the sink refuses.
_IDENTIFIER_ALLOWED_CHARACTERS: Final[str] = (
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789._-"
)


def _is_safe_identifier(value: object) -> bool:
    """True only for a non-empty string whose characters are all ASCII letters, digits, '.',
    '_', or '-'. No bare truthiness anywhere: a whitespace-only value fails here (a space is not
    in the allowed character set) rather than being treated as present -- the CR-01 conflation
    class this project exists to refuse."""
    if not isinstance(value, str) or not value:
        return False
    return all(character in _IDENTIFIER_ALLOWED_CHARACTERS for character in value)


# The six seam Protocols. None accepts a Path, a filename, or any filesystem-locating value --
# the sink derives its own path from its own root constant and the record's run_id -- because a
# Path-shaped seam would pass assert_pure while handing this module full filesystem capability
# (D3-18, measured).


class UpstreamEnvelopeProvider(Protocol):
    """Zero-argument callable returning one upstream module's governed envelope wrapper as a dict.

    Contract (read exactly these keys with `.get()` and copy nothing else):
        envelope_present: bool
        envelope: dict | None
        parse_error: str | None
    """

    def __call__(self) -> dict:
        ...


class AuthorizationProvider(Protocol):
    """Zero-argument callable returning the one-run authorization record as a dict.

    Contract (the same four keys `hayes_verify.aa4_fixture_evidence_provider`'s
    `CommittedAuthorizationSource`/`FixtureAuthorizationSource` already return; read exactly
    these keys with `.get()` and copy nothing else):
        artifact_path: str
        authorization_present: bool
        authorization: dict | None
        parse_error: str | None
    """

    def __call__(self) -> dict:
        ...


class ClockProvider(Protocol):
    """Zero-argument callable returning one instant as a dict.

    Contract: `instant_utc: str | None`, read with `.get()`.
    """

    def __call__(self) -> dict:
        ...


class ProvenanceProvider(Protocol):
    """Zero-argument callable returning the five governed-result provenance keys as a dict.

    Contract (read exactly these keys with `.get()` and copy nothing else):
        collector: str | None
        collector_version: str | None
        repository_commit_sha: str | None
        collected_at_utc: str | None
        command_or_method: str | None
    """

    def __call__(self) -> dict:
        ...


class RecordValidator(Protocol):
    """Callable taking the record this module itself built and returning a validation verdict.

    Contract: `validator_available: bool`, `valid: bool`, `errors: list[str]`. Accepts exactly one
    argument, the record dict -- never a path, a filename, or any filesystem-locating value.
    """

    def __call__(self, record: dict) -> dict:
        ...


class RunRecordSink(Protocol):
    """Callable taking the record this module itself built and returning a write verdict.

    Contract: `written: bool`, `relative_path: str | None`, `record_sha256: str | None`,
    `refusal: str | None`, `refusal_detail: dict`. Accepts exactly one argument, the record dict
    -- never a path, a filename, or any filesystem-locating value; the sink derives its own path
    from its own root constant and the record's own `run_id`.
    """

    def __call__(self, record: dict) -> dict:
        ...


def _call_upstream_envelope_provider(
    seam_name: str, provider: UpstreamEnvelopeProvider
) -> dict:
    """Exception-containment call wrapper (D-05). Never raises; always returns a dict, using
    `.get()` semantics downstream (`classify_upstream_envelope`) to detect a wrapper-level
    failure. The returned detail dict is this module's own synthetic dict -- never raw provider
    output (the CR-02(a) precedent)."""
    try:
        result = provider()
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return {"seam": seam_name, "provider_exception_type": type(exc).__name__}
    if not isinstance(result, dict):
        return {"seam": seam_name, "provider_result_type": type(result).__name__}
    return result


def _call_authorization_provider(provider: AuthorizationProvider) -> dict:
    """Exception-containment call wrapper (D-05), matching the shape of
    `aa4_real_evidence._call_authorization_provider`. Never raises; always returns a dict."""
    try:
        result = provider()
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return {"provider_exception_type": type(exc).__name__}
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}
    return result


def _call_clock_provider(provider: ClockProvider) -> dict:
    try:
        result = provider()
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return {"provider_exception_type": type(exc).__name__}
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}
    return result


def _call_provenance_provider(provider: ProvenanceProvider) -> dict:
    try:
        result = provider()
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return {"provider_exception_type": type(exc).__name__}
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}
    return result


def _call_record_validator(validator: RecordValidator, record: dict) -> dict:
    try:
        result = validator(record)
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return {
            "validator_available": False,
            "valid": False,
            "errors": [type(exc).__name__],
        }
    if not isinstance(result, dict):
        return {
            "validator_available": False,
            "valid": False,
            "errors": [type(result).__name__],
        }
    return result


def _call_record_sink(sink: RunRecordSink, record: dict) -> dict:
    try:
        result = sink(record)
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate (D-05)
        return {
            "written": False,
            "relative_path": None,
            "record_sha256": None,
            "refusal": "SINK_RAISED",
            "refusal_detail": {"provider_exception_type": type(exc).__name__},
        }
    if not isinstance(result, dict):
        return {
            "written": False,
            "relative_path": None,
            "record_sha256": None,
            "refusal": "SINK_RESULT_MALFORMED",
            "refusal_detail": {"provider_result_type": type(result).__name__},
        }
    return result


# The per-module tier-1 (seam, module) code pairs -- (provider_unavailable, malformed).
_SEAM_CODES: Final[dict[str, tuple[str, str]]] = {
    "aa4_github_app_launcher": (
        ORCH_LAUNCHER_ENVELOPE_PROVIDER_UNAVAILABLE,
        ORCH_LAUNCHER_ENVELOPE_MALFORMED,
    ),
    "aa4_live_runtime": (
        ORCH_RUNTIME_ENVELOPE_PROVIDER_UNAVAILABLE,
        ORCH_RUNTIME_ENVELOPE_MALFORMED,
    ),
    "aa4_real_evidence": (
        ORCH_EVIDENCE_ENVELOPE_PROVIDER_UNAVAILABLE,
        ORCH_EVIDENCE_ENVELOPE_MALFORMED,
    ),
}

_ENVELOPE_STATE_VALUES: Final[frozenset[str]] = frozenset({"READY_STATIC", "BLOCKED"})


class _UnderlyingOutcome(NamedTuple):
    """One upstream module's classification outcome (D4-06)."""

    source_module: str
    classification: str
    primary_reason: str | None
    codes: tuple[str, ...]
    detail: dict


def classify_upstream_envelope(source_module: str, provider_result: object) -> _UnderlyingOutcome:
    """D4-06's ordered classification rules, applied to one upstream module's envelope wrapper
    result. `provider_result` is whatever the wrapped seam call produced -- either the seam's own
    contract-shaped dict, or the wrapper's own synthetic failure dict; both are read with
    `.get()` here, never assumed present.

    Two points that decide correctness rather than style: an envelope carrying *any* tier-1
    upstream code classifies UNRESOLVED even when tier-2 codes are also present, because
    could-not-verify outranks verified-and-failed (D-11); and a code in *neither* tier set yields
    ORCH_UPSTREAM_REASON_CODE_UNCLASSIFIED and classification EXECUTION_BLOCKED rather than a
    guess, because an unrecognised upstream code is a could-not-verify condition, not licence to
    infer.
    """
    provider_unavailable_code, malformed_code = _SEAM_CODES[source_module]

    if (
        not isinstance(provider_result, dict)
        or provider_result.get("envelope_present") is not True
    ):
        detail = {
            "envelope_present": (
                provider_result.get("envelope_present")
                if isinstance(provider_result, dict)
                else None
            )
        }
        return _UnderlyingOutcome(
            source_module, "UNRESOLVED", provider_unavailable_code, (provider_unavailable_code,), detail
        )

    envelope = provider_result.get("envelope")
    if (
        not isinstance(envelope, dict)
        or "state" not in envelope
        or "reasons" not in envelope
        or envelope.get("state") not in _ENVELOPE_STATE_VALUES
    ):
        detail = {"envelope_present": True, "envelope_is_dict": isinstance(envelope, dict)}
        return _UnderlyingOutcome(
            source_module, "UNRESOLVED", malformed_code, (malformed_code,), detail
        )

    state = envelope["state"]
    reasons = envelope.get("reasons")
    if not isinstance(reasons, list) or any(
        not isinstance(reason, dict) or not isinstance(reason.get("code"), str)
        for reason in reasons
    ):
        detail = {"envelope_present": True, "reasons_well_formed": False}
        return _UnderlyingOutcome(
            source_module, "UNRESOLVED", malformed_code, (malformed_code,), detail
        )

    codes: tuple[str, ...] = tuple(reason["code"] for reason in reasons)
    code_set = set(codes)

    if code_set & UPSTREAM_TIER_ONE_REASON_CODES:
        # The first tier-1 code among the envelope's own codes, in the order the upstream
        # envelope reported them -- could-not-verify outranks verified-and-failed (D-11).
        primary = next(code for code in codes if code in UPSTREAM_TIER_ONE_REASON_CODES)
        return _UnderlyingOutcome(source_module, "UNRESOLVED", primary, codes, {"codes": list(codes)})

    if codes and code_set <= UPSTREAM_TIER_TWO_REASON_CODES:
        return _UnderlyingOutcome(source_module, "FAIL", codes[0], codes, {"codes": list(codes)})

    if state == "BLOCKED" and not codes:
        return _UnderlyingOutcome(source_module, "EXECUTION_BLOCKED", None, (), {"codes": []})

    if state == "BLOCKED" and codes:
        # At least one code is in neither tier set (the tier-1-present and all-tier-2 arms above
        # already returned) -- an unrecognised upstream code is a could-not-verify condition,
        # never a guess.
        unclassified = (ORCH_UPSTREAM_REASON_CODE_UNCLASSIFIED,)
        return _UnderlyingOutcome(
            source_module,
            "EXECUTION_BLOCKED",
            ORCH_UPSTREAM_REASON_CODE_UNCLASSIFIED,
            unclassified,
            {"codes": list(codes)},
        )

    # state == "READY_STATIC" here. The READY_STATIC arm requires empty reasons AND every
    # checks[].verdict == PASS; a READY_STATIC envelope carrying a FAIL check is malformed, not
    # clean.
    checks = envelope.get("checks")
    if (
        not codes
        and isinstance(checks, list)
        and checks
        and all(isinstance(check, dict) and check.get("verdict") == "PASS" for check in checks)
    ):
        return _UnderlyingOutcome(source_module, "PASS", None, (), {"codes": []})

    detail = {"envelope_present": True, "state": state}
    return _UnderlyingOutcome(source_module, "UNRESOLVED", malformed_code, (malformed_code,), detail)


def aggregate_underlying_results(classifications: object) -> str:
    """Return the first member of AGGREGATE_PRECEDENCE present among `classifications`.

    This function *can* return PASS, and that is deliberate. ORCH-04's guarantee is that a PASS
    aggregate is never *sealed*, not that it is never *computed*. A module whose aggregation
    could not express PASS would make ORCH-04's test unfalsifiable -- the WR-04/T-1-19 shape for
    a fourth time in this repository. The refusal happens at sealing, under
    ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING, and is never a silent downgrade to
    EXECUTION_BLOCKED, because a downgrade would make the computation invisible rather than
    refused.
    """
    present = set(classifications)
    for candidate in AGGREGATE_PRECEDENCE:
        if candidate in present:
            return candidate
    return "UNRESOLVED"


_AUTHORIZATION_REQUIRED_KEYS: Final[tuple[str, ...]] = (
    "authorization_id",
    "status",
    "window_start_utc",
    "window_end_utc",
    "consumed",
)

_AUTHORIZATION_METADATA_KEYS: Final[tuple[str, ...]] = (
    "authorization_id",
    "window_start_utc",
    "window_end_utc",
    "status",
    "consumed",
    "record_kind",
)


def _default_authorization_metadata() -> dict:
    return {key: None for key in _AUTHORIZATION_METADATA_KEYS}


class _AuthorizationOutcome(NamedTuple):
    """The run authorization's evaluation outcome (D4-08)."""

    codes: tuple[str, ...]
    metadata: dict
    detail: dict


def evaluate_run_authorization(authorization_result: object, instant_result: object) -> _AuthorizationOutcome:
    """Evaluate the run authorization under this module's own codes, never by inheriting a
    verdict from an injected evidence envelope (D4-08).

    Every sub-condition on a successfully-read record is evaluated and every applicable code is
    reported, never short-circuiting after the first (D-07/D-17): activity, expiry, and prior
    consumption can all fire together from the same record.
    """
    if not isinstance(authorization_result, dict) or "authorization_present" not in authorization_result:
        return _AuthorizationOutcome(
            (ORCH_AUTHORIZATION_PROVIDER_UNAVAILABLE,),
            _default_authorization_metadata(),
            {"authorization_present": None},
        )

    present = authorization_result.get("authorization_present")
    if present is not True:
        return _AuthorizationOutcome(
            (ORCH_AUTHORIZATION_ABSENT,),
            _default_authorization_metadata(),
            {"authorization_present": present if isinstance(present, bool) else None},
        )

    record = authorization_result.get("authorization")
    parse_error = authorization_result.get("parse_error")
    # Explicit key-presence test (D3-07 precedent): a missing key is malformed, never defaulted
    # via `.get(...)` truthiness -- a missing key and an explicit null are different states.
    malformed = (
        parse_error is not None
        or not isinstance(record, dict)
        or any(key not in record for key in _AUTHORIZATION_REQUIRED_KEYS)
        or not _is_safe_identifier(record.get("authorization_id"))
    )
    if malformed:
        return _AuthorizationOutcome(
            (ORCH_AUTHORIZATION_MALFORMED,),
            _default_authorization_metadata(),
            {
                "authorization_present": True,
                "parse_error": parse_error if isinstance(parse_error, str) else None,
                "record_is_dict": isinstance(record, dict),
            },
        )

    metadata = {
        "authorization_id": record.get("authorization_id"),
        "window_start_utc": record.get("window_start_utc") if isinstance(record.get("window_start_utc"), str) else None,
        "window_end_utc": record.get("window_end_utc") if isinstance(record.get("window_end_utc"), str) else None,
        "status": record.get("status") if isinstance(record.get("status"), str) else None,
        "consumed": record.get("consumed") if isinstance(record.get("consumed"), bool) else None,
        "record_kind": record.get("record_kind") if isinstance(record.get("record_kind"), str) else None,
    }

    # Clock evaluation. A raising clock and a non-string instant both classify as
    # ORCH_CLOCK_PROVIDER_UNAVAILABLE -- the seam did not deliver an instant at all. A string
    # that fails normalize_utc_instant is ORCH_CLOCK_MALFORMED -- a broken clock must never yield
    # "unexpired": the window comparison is not attempted when the instant cannot be normalized.
    raw_instant = instant_result.get("instant_utc") if isinstance(instant_result, dict) else None
    if not isinstance(raw_instant, str):
        clock_code: str | None = ORCH_CLOCK_PROVIDER_UNAVAILABLE
        instant: str | None = None
    else:
        instant = normalize_utc_instant(raw_instant)
        clock_code = None if instant is not None else ORCH_CLOCK_MALFORMED

    codes: list[str] = []
    status = metadata["status"]
    # Activity is read from the explicit status field, never inferred from the window (D3-06).
    if status != "active":
        codes.append(ORCH_AUTHORIZATION_NOT_ACTIVE)

    normalized_start = normalize_utc_instant(metadata["window_start_utc"])
    normalized_end = normalize_utc_instant(metadata["window_end_utc"])
    if clock_code is not None:
        codes.append(clock_code)
    elif normalized_start is None or normalized_end is None:
        # A malformed window value must never be reported as "unexpired" -- comparing what is
        # left when one side of the comparison is unusable is exactly the hazard this refuses.
        codes.append(ORCH_AUTHORIZATION_MALFORMED)
    elif instant is not None and (instant > normalized_end or instant < normalized_start):
        # Comparing only normalized canonical strings, never raw ones (the Z-versus-+00:00
        # hazard D3-09 documented).
        codes.append(ORCH_AUTHORIZATION_EXPIRED)

    if metadata["consumed"] is True:
        # A distinct code from expiry (D-11): the committed AA4-BLUTO-ONE-RUN-002 record is
        # consumed: false, so only plan 04-03's synthetic consumed fixture exercises this path.
        codes.append(ORCH_AUTHORIZATION_ALREADY_CONSUMED)

    detail = {
        "authorization_id": metadata["authorization_id"],
        "status": status,
        "window_start_utc": metadata["window_start_utc"],
        "window_end_utc": metadata["window_end_utc"],
        "consumed": metadata["consumed"],
        "normalized_instant": instant,
    }
    return _AuthorizationOutcome(tuple(codes), metadata, detail)


def _merge_detail(detail_by_code: dict[str, dict], code: str, check_name: str, detail: dict) -> None:
    """Additive per-code detail merge (CR-02(b)) -- never last-write-wins. A code shared by more
    than one check keeps every contributing check's own evidence, keyed by the check name that
    produced it, instead of the second detail silently replacing the first."""
    detail_by_code.setdefault(code, {}).setdefault(check_name, detail)
