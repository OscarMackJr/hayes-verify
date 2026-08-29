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

from typing import Final, NamedTuple, Protocol  # noqa: F401 -- Protocol used from Task 2 onward

from hayes_verify.aa4_real_evidence import normalize_utc_instant  # noqa: F401 -- used from Task 2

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
