"""The IDENT-03 authority predicate: a pure, capability-free module giving the milestone's hard
boundary a callable form (D8-10).

`PROJECT.md` § Current Milestone states the boundary in one sentence: *a CPP3 or RB-6G18 result is
not AA4 authority.* A `Claim` names the assertion, the stream whose authority it declares to rest
on, and the envelope it was sourced from. `evaluate_claim` takes that claim and returns a `Verdict`
-- runnable, not stated -- so ROADMAP criterion 3 has something Phase 9's certification gate can
call rather than reimplement.

This module's transitive import closure is exactly `{__future__, typing}`, provable by
`assert_pure` verbatim -- the continuous, always-run form of that same claim is
`tests/test_stream_adapters_purity.py::test_stream_identity_authority_import_closure_is_allowlisted`,
created by plan 08-06 Task 2.

Per D8-13, this module declares no seam at all, because it needs none: it is testable without git,
a provider, or the object store. Its two public functions take the claim and/or the envelope as
plain arguments; no `Protocol` is declared here.

**Which side of D-05 this module sits on.** `stream_portfolio_reader.PortfolioStreamSetError`'s own
docstring names the deliberate exception to D-05's classify-never-raise rule: "a structural
programming error at a capability boundary, not a governance condition." A claim citing the wrong
stream's authority is the opposite case -- it is about data, an envelope's `stream_id` against a
claim's declared authority -- so it is a governance condition, and this module classifies. Neither
`derive_authority_stream` nor `evaluate_claim` ever raises for a malformed or contaminating input;
each returns a typed, inspectable result instead.

This module forms no view about whether any assertion is true. It decides whose authority a claim
rests on, never whether the claim is correct -- reference integrity, not result adjudication
(D7-12, D7-13), applied here to authority binding rather than to citation hashes.
"""

from __future__ import annotations

from typing import Any, Final, NamedTuple

# The three stream ids, in the same fixed order `stream_portfolio_reader.STREAM_IDS` declares.
STREAM_IDS: Final[tuple[str, str, str]] = ("aa4", "ruby", "cpp3")

# Duplicated here rather than imported from the three adapters, because importing any adapter (or
# the reader) would break this module's own import closure of exactly `{__future__, typing}`.
# `test_the_stream_tables_match_the_adapters` (tests/test_stream_identity_authority.py, created by
# plan 08-06 Task 2) cross-checks all three of these tables against the adapters' own constants --
# the same duplicate-then-cross-check discipline `PINNED_COMMIT` and `ARTIFACT_PATHS` already carry
# on every stream adapter.
MODULE_NAME_BY_STREAM: Final[dict[str, str]] = {
    "aa4": "stream_adapter_aa4",
    "ruby": "stream_adapter_ruby",
    "cpp3": "stream_adapter_cpp3",
}

REASON_PREFIX_BY_STREAM: Final[dict[str, str]] = {
    "aa4": "PORT_AA4_",
    "ruby": "PORT_RB_",
    "cpp3": "PORT_CPP3_",
}

# The four refusal reasons. None is `PORT_`-prefixed: these are not stream reason codes, they never
# appear in an envelope, and a `PORT_`-prefixed constant in a `stream_`-stemmed file would fall
# inside the reach of this phase's reason-code coverage and namespace gates, which this module must
# not join -- it is not a stream adapter and emits no envelope.
CLAIM_AUTHORITY_STREAM_UNKNOWN: Final[str] = "CLAIM_AUTHORITY_STREAM_UNKNOWN"
CLAIM_ENVELOPE_AUTHORITY_UNDERIVABLE: Final[str] = "CLAIM_ENVELOPE_AUTHORITY_UNDERIVABLE"
CLAIM_DECLARED_AUTHORITY_DIVERGES_FROM_DERIVED: Final[str] = (
    "CLAIM_DECLARED_AUTHORITY_DIVERGES_FROM_DERIVED"
)
CLAIM_RESTS_ON_ANOTHER_STREAMS_ASSERTION: Final[str] = "CLAIM_RESTS_ON_ANOTHER_STREAMS_ASSERTION"


class Claim(NamedTuple):
    """D8-10's typed triple, with the assertion split into its key and value so a claim can be
    constructed directly from a `cross_stream_assertions` entry without reassembly."""

    assertion_key: str
    assertion_value: Any
    declared_authority_stream: str
    sourced_envelope: dict


class Verdict(NamedTuple):
    """`upheld` is the outcome; `reason` is one of the four refusal constants above (or `None` when
    upheld); `derived_authority_stream` is whatever `derive_authority_stream` returned for the
    claim's sourced envelope (or `None` when it could not be derived); `detail` carries the values
    that drove the outcome, for a caller that wants to explain a refusal rather than only observe
    it."""

    upheld: bool
    reason: str | None
    derived_authority_stream: str | None
    detail: dict


def derive_authority_stream(envelope: dict) -> str | None:
    """Derive an authority stream from three independent signals in `envelope`, returning it only
    when all three agree. Returns `None` on any disagreement, any unrecognised id or module name,
    or any reason code whose prefix matches no stream -- the fail-closed direction (D8-11): an
    envelope whose own authority cannot be derived can never uphold a claim.

    Signal one is `envelope["stream_id"]`. Signal two is the stream whose entry in
    `MODULE_NAME_BY_STREAM` equals `envelope["module"]`. Signal three is the set of streams implied
    by the prefixes of every `code` in `envelope["reasons"]` together with a non-`None`
    `envelope["primary_reason"]`; when the envelope carries no reason codes at all (a RESOLVED
    envelope legitimately carries none) this signal is unconstraining and contributes nothing --
    deliberate, not an oversight.
    """
    signal_one = envelope.get("stream_id")
    if signal_one not in STREAM_IDS:
        return None

    module_name = envelope.get("module")
    signal_two = next(
        (stream for stream, name in MODULE_NAME_BY_STREAM.items() if name == module_name),
        None,
    )
    if signal_two is None:
        return None

    reason_codes: list[str] = []
    for reason in envelope.get("reasons") or []:
        code = reason.get("code") if isinstance(reason, dict) else None
        if isinstance(code, str):
            reason_codes.append(code)
    primary_reason = envelope.get("primary_reason")
    if isinstance(primary_reason, str):
        reason_codes.append(primary_reason)

    signal_three_streams: set[str] = set()
    for code in reason_codes:
        matched_stream = next(
            (stream for stream, prefix in REASON_PREFIX_BY_STREAM.items() if code.startswith(prefix)),
            None,
        )
        if matched_stream is None:
            # A code whose prefix matches no stream is contamination or malformation -- refuse.
            return None
        signal_three_streams.add(matched_stream)

    if signal_one != signal_two:
        return None
    if signal_three_streams and signal_three_streams != {signal_one}:
        return None

    return signal_one


def evaluate_claim(claim: Claim) -> Verdict:
    """Apply D8-11's checks in order, returning at the first refusal. Never raises (D-05's
    classify branch): a claim is untrusted input about data, not a capability-boundary defect.
    """
    if claim.declared_authority_stream not in STREAM_IDS:
        return Verdict(
            upheld=False,
            reason=CLAIM_AUTHORITY_STREAM_UNKNOWN,
            derived_authority_stream=None,
            detail={"declared_authority_stream": claim.declared_authority_stream},
        )

    derived_stream = derive_authority_stream(claim.sourced_envelope)
    if derived_stream is None:
        return Verdict(
            upheld=False,
            reason=CLAIM_ENVELOPE_AUTHORITY_UNDERIVABLE,
            derived_authority_stream=None,
            detail={
                "stream_id": claim.sourced_envelope.get("stream_id"),
                "module": claim.sourced_envelope.get("module"),
            },
        )

    # Check 3 is deliberately ordered before check 4, even though check 4 would also refuse the
    # same input: criterion 3 is about substitution specifically, and a verdict that names the
    # generic divergence when the specific substitution is present would be a less useful record
    # for Phase 9 to cite.
    own_stream_id = claim.sourced_envelope.get("stream_id")
    for assertion in claim.sourced_envelope.get("cross_stream_assertions") or []:
        if not isinstance(assertion, dict):
            continue
        about_stream = assertion.get("about_stream")
        if (
            assertion.get("key") == claim.assertion_key
            and about_stream != own_stream_id
            and claim.declared_authority_stream == about_stream
        ):
            return Verdict(
                upheld=False,
                reason=CLAIM_RESTS_ON_ANOTHER_STREAMS_ASSERTION,
                derived_authority_stream=derived_stream,
                detail={
                    "asserted_by_stream": assertion.get("asserted_by_stream"),
                    "about_stream": about_stream,
                },
            )

    if claim.declared_authority_stream != derived_stream:
        return Verdict(
            upheld=False,
            reason=CLAIM_DECLARED_AUTHORITY_DIVERGES_FROM_DERIVED,
            derived_authority_stream=derived_stream,
            detail={
                "declared_authority_stream": claim.declared_authority_stream,
                "derived_authority_stream": derived_stream,
            },
        )

    return Verdict(
        upheld=True,
        reason=None,
        derived_authority_stream=derived_stream,
        detail={},
    )
