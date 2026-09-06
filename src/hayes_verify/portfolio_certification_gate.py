"""CERT-02's deciding artifact: a distinct, pure, fail-closed portfolio certification gate whose
outcome vocabulary is refusal-only (D9-06), with one named reason code per refusal condition
(D9-10) and its own JSON Schema (`schemas/portfolio_certification_outcome.schema.json`, Task 1 of
this plan). "The matrix reports; the gate decides" (D9-03) is this module's whole shape:
`portfolio_coverage_matrix.py` transcribes what the three envelopes already say, and this module is
the one place in v2.0 that forms a view about the set of them.

This module's transitive import closure is exactly `{__future__, typing}`, provable by
`assert_pure` verbatim -- the continuous, always-run form of that same claim is
`tests/test_portfolio_purity.py::test_portfolio_certification_gate_import_closure_is_allowlisted`,
created by Task 3 of this plan. `assert_pure` checks a **subset** relation
(`tops <= ALLOWED_IMPORTS`) and so is the weaker half of the word "exactly" above; the exact-set
pin is `::test_portfolio_certification_gate_closure_is_exactly_the_two_allowed_modules`, added in
the same task so the docstring's "exactly" claim is never enforced by only the weaker check -- the
gap 08-REVIEW.md WR-03 found and closed for `stream_identity_authority.py`, and
`portfolio_coverage_matrix.py` already avoided from the start by shipping both halves together;
this module follows the same discipline.

This module declares no seam at all, because it needs none: it is testable without git, a
provider, or the object store. `evaluate_portfolio_certification` takes the three envelopes as
plain arguments; no injectable interface of any kind is declared here, and it never calls
`stream_portfolio_reader.read_all_streams` -- that composition happens once, at the test tier, in
`tests/test_portfolio_certification_gate.py`.

**Which side of D-05 this module sits on.** `stream_portfolio_reader.PortfolioStreamSetError`'s own
docstring names the deliberate exception to D-05's classify-never-raise rule: "a structural
programming error at a capability boundary, not a governance condition." The three envelopes this
module receives are the opposite case -- untrusted data arriving from outside this module's own
capability boundary, built by adapters it does not control, exactly the kind of input
`stream_identity_authority.derive_authority_stream` and `portfolio_coverage_matrix.
build_coverage_matrix` already classify rather than trust. So this module classifies too:
`evaluate_portfolio_certification` never raises for a malformed or version-drifted envelope,
returning a typed refusal instead. Enforcing test:
`tests/test_portfolio_certification_gate.py::test_a_malformed_envelope_is_refused_rather_than_raising`,
parametrised over six malformed shapes.

**Why the reason namespace carries no `PORT_` prefix.** None of the five `CERTIFICATION_*`
constants below is `PORT_`-prefixed: these are not stream reason codes, they never appear in an
envelope, and a `PORT_`-prefixed constant in a `portfolio_`-stemmed file would fall inside the
reach of Phase 7/8's reason-code coverage and namespace gates, which this module must not join --
it is not a stream adapter and emits no envelope. This is `stream_identity_authority.py:66-69`'s
own precedent, restated verbatim for this module's namespace (D9-12).

**D9-09's written ruling.** Measured 2026-09-02, all three streams refuse on the real portfolio
today: AA4 on its own recorded status (its "status" field reads a blocking value under this
module's own `BLOCKING_RECORDED_STATUS` table), and Ruby and CPP3 on non-durable anchors (their
pinned commits are reachable from no ref and are ancestors of nothing, the D7-02 exposure
`STATE.md` records as reported and deliberately unrepaired). So the `RECOMMENDATION_PREPARED` arm
and the `CERTIFICATION_STREAM_UNREADABLE` refusal code are exercisable by fixture only on real data
today. That is not a defect to engineer around; it is what fail-closed federation looks like when
one stream is genuinely blocked and two rest on a commit no ref holds, and fabricating a live input
that makes either arm reachable would be a D7-11 violation. Three parts make this ruling a
monitored fact rather than static prose, all created in plan 09-05: the fixture arms proven capable
of firing, the test asserting AA4's recorded status is a blocking one today, and the test pinning
the measured anchor durability of all three streams.

This module forms no view about whether any stream's own record is complete, correct, or
internally consistent -- reference integrity, not result adjudication (D7-12/D7-13), applied here
to a stream's own transcribed status and anchor durability rather than to a citation hash. It
decides only whether the portfolio, taken as the set of three envelopes it is handed, can be
recommended for certification; it never re-derives, re-runs, or re-certifies any stream result, and
it never rules -- `RECOMMENDATION_PREPARED` states only that a recommendation is prepared, never
that one has been performed.
"""

from __future__ import annotations

from typing import Any, Final

OUTCOME_SCHEMA_VERSION: Final[str] = "1.0.0"
OUTCOME_KIND: Final[str] = "portfolio_certification_outcome"

# Pinned to the value every stream adapter's own SCHEMA_VERSION constant carries
# (stream_adapter_{aa4,ruby,cpp3}.py), and to the same value portfolio_coverage_matrix.py's own
# ENVELOPE_SCHEMA_VERSION pins. This module cannot import an adapter without breaking its own
# import closure of exactly {__future__, typing}, so the value is duplicated here rather than
# derived, and cross-checked against the adapters' own constants by
# tests/test_portfolio_certification_gate.py::test_the_certification_gate_tables_match_the_adapters
# -- the same duplicate-then-cross-check discipline stream_identity_authority.py's own STREAM_IDS/
# MODULE_NAME_BY_STREAM tables (and portfolio_coverage_matrix.py's own copies of them) already
# carry.
# enforced-by: tests/test_portfolio_certification_gate.py::test_the_certification_gate_tables_match_the_adapters
ENVELOPE_SCHEMA_VERSION: Final[str] = "1.1.0"

STREAM_IDS: Final[tuple[str, str, str]] = ("aa4", "ruby", "cpp3")

MODULE_NAME_BY_STREAM: Final[dict[str, str]] = {
    "aa4": "stream_adapter_aa4",
    "ruby": "stream_adapter_ruby",
    "cpp3": "stream_adapter_cpp3",
}

# All three adapters transcribe exactly one `stream_recorded_state` entry whose `field_path` is
# `status` (RECORDED_STATE_SOURCES on each of stream_adapter_{aa4,ruby,cpp3}.py). This gate selects
# that entry and takes its value verbatim; it forms no view about whether the value is correct,
# sufficient, or complete -- it only compares it for membership against BLOCKING_RECORDED_STATUS
# below, which is this gate's own judgement about the set, in this gate's own namespace, and never
# a statement about the stream (D9-12, IDENT-03). If a stream's `stream_recorded_state` does not
# carry exactly one entry whose field_path equals this constant, the envelope is refused as
# CERTIFICATION_ENVELOPE_MALFORMED -- the lookup cannot honestly proceed on anything looser.
RECORDED_STATUS_FIELD_PATH: Final[str] = "status"

# The envelope schema's own `read_state` enum, duplicated here rather than derived for the same
# reason ENVELOPE_SCHEMA_VERSION above is: this module cannot import an adapter or read a file
# without breaking its import closure of exactly {__future__, typing}. Cross-checked against both
# the sibling module's own copy and the schema's own enum -- the single source of truth neither
# copy may drift from -- by tests/test_portfolio_certification_gate.py::
# test_the_gates_read_state_enum_matches_the_matrix_and_the_envelope_schema.
# enforced-by: tests/test_portfolio_certification_gate.py::test_the_gates_read_state_enum_matches_the_matrix_and_the_envelope_schema
READ_STATES: Final[tuple[str, str]] = ("RESOLVED", "BLOCKED")

# Duplicated from portfolio_coverage_matrix.IDENTITY_LABELS and .PRESENCE_STATES, never imported
# (D10-05) -- the same import-closure reason every other table on this page is duplicated.
# Cross-checked against the matrix's own copies, by `==` against the other module's value rather
# than a hand-written literal, by tests/test_portfolio_envelope_boundary_agreement.py::
# test_the_envelope_boundary_duplicated_constants_match_across_both_modules, which additionally
# drives both modules' `_identity_is_the_five_kind_covering` implementations over an eight-input
# probe table and asserts they agree on every one. Per D10-08, this comment cites that test rather
# than re-asserting the equality in prose.

# The envelope schema's own identity_entry.label enum order (D8-02).
IDENTITY_LABELS: Final[tuple[str, str, str, str, str]] = (
    "target",
    "authorization",
    "reviewer",
    "evidence",
    "certification",
)

# The envelope schema's own identity_entry.presence enum -- three states, never two.
PRESENCE_STATES: Final[tuple[str, str, str]] = ("DECLARED", "DECLARED_NULL", "NOT_DECLARED")

# This gate's own pinned judgement about which recorded status tokens are blocking, per stream --
# never a statement about the stream's own record (D9-12). AA4's own recorded status is a single
# lowercase token this module pins directly; Ruby's and CPP3's own recorded status tokens are
# deliberately *not* written here (see the module docstring's D9-09 paragraph and this plan's own
# vocabulary_constraint): both streams currently map to an empty tuple, so their transcribed status
# never needs to be spelled in this file to be compared. The measured current status token for all
# three streams is pinned only in tests/test_portfolio_certification_gate.py, which is outside the
# swept surface this module and its schema both stay inside of.
BLOCKING_RECORDED_STATUS: Final[dict[str, tuple[str, ...]]] = {
    "aa4": ("expired",),
    "ruby": (),
    "cpp3": (),
}

# The refusal-only outcome vocabulary (D9-06). Exactly two members; neither is an affirmative
# verdict of any kind. RECOMMENDATION_PREPARED means only that a recommendation is prepared and
# that no ruling has been performed -- never a certification.
CERTIFICATION_OUTCOMES: Final[frozenset[str]] = frozenset({"BLOCKED", "RECOMMENDATION_PREPARED"})

# The five refusal reasons (D9-10). None is `PORT_`-prefixed -- see the module docstring's own
# paragraph above. Each value equals its own name (the D-16 discipline, restated here for this
# module's namespace, matching stream_identity_authority.py's own CLAIM_* constants).
CERTIFICATION_ENVELOPE_MALFORMED: Final[str] = "CERTIFICATION_ENVELOPE_MALFORMED"
CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED: Final[str] = (
    "CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED"
)
CERTIFICATION_STREAM_UNREADABLE: Final[str] = "CERTIFICATION_STREAM_UNREADABLE"
CERTIFICATION_STREAM_BLOCKED: Final[str] = "CERTIFICATION_STREAM_BLOCKED"
CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE: Final[str] = "CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE"

# Collected in refusal-check order (see `_certification_refusal_for_stream`'s own in-line
# rationale for why each check precedes the next), mirroring PRIMARY_REASON_PRECEDENCE's own
# structural-not-incidental ordering discipline on every stream adapter.
CERTIFICATION_REASON_CODES: Final[tuple[str, ...]] = (
    CERTIFICATION_ENVELOPE_MALFORMED,
    CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED,
    CERTIFICATION_STREAM_UNREADABLE,
    CERTIFICATION_STREAM_BLOCKED,
    CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE,
)

# The three fields checked before any other field is read (checks 1-2 below). Deliberately minimal:
# `stream_recorded_state` and `anchor_status` are read further down, inside checks 4 and 5's own
# logic, where an absent key or a wrong-shaped value already yields CERTIFICATION_ENVELOPE_MALFORMED
# through the same isinstance guard -- there is no need to name them twice.
_REQUIRED_ENVELOPE_KEYS: Final[frozenset[str]] = frozenset(
    {"schema_version", "stream_id", "module", "read_state"}
)


def _identity_is_the_five_kind_covering(identity: Any) -> bool:
    """Duplicated from `portfolio_coverage_matrix._identity_is_the_five_kind_covering`, never
    imported (D10-05) -- see
    `IDENTITY_LABELS`'/`PRESENCE_STATES`' own duplication comment above for the import-closure
    reason. Behaviourally identical to the matrix's own copy, including its parameter name
    (`identity`) and loop variable name (`entry`): plan 10-03's AST field-set collector keys on
    receiver names, and a rename here would produce a spurious asymmetry there. `True` only when
    `identity` is a list of exactly `len(IDENTITY_LABELS)` entries, each a dict naming one of
    `IDENTITY_LABELS` exactly once with a `presence` in `PRESENCE_STATES`. Cross-checked against
    the matrix's own implementation, over an eight-input probe table, by
    tests/test_portfolio_envelope_boundary_agreement.py::
    test_the_envelope_boundary_duplicated_constants_match_across_both_modules."""
    if not isinstance(identity, list) or len(identity) != len(IDENTITY_LABELS):
        return False
    labels_seen: set[str] = set()
    for entry in identity:
        if not isinstance(entry, dict):
            return False
        label = entry.get("label")
        presence = entry.get("presence")
        if label not in IDENTITY_LABELS or presence not in PRESENCE_STATES:
            return False
        labels_seen.add(label)
    return labels_seen == set(IDENTITY_LABELS)


def _certification_refusal_for_stream(envelope: Any, expected_stream_id: str) -> str | None:
    """Applies an ordered, `isinstance`-guard-first refusal sequence to one envelope, returning a
    reason code or `None` when the stream does not refuse. Never raises: every read below is
    guarded by the check immediately before it, mirroring `portfolio_coverage_matrix.
    _envelope_boundary_ok`'s and `stream_identity_authority.derive_authority_stream`'s own shape.
    Per D10-08, the checks themselves are not re-enumerated here (a prior "from the module
    docstring" reference was already stale -- the module docstring contains no such enumeration).
    Enforcing tests: `tests/test_portfolio_certification_gate.py::
    test_a_malformed_envelope_is_refused_rather_than_raising` (six malformed shapes) for check 1
    generally, the per-check comments inline below for checks specific to one field, and
    `tests/test_portfolio_envelope_boundary_agreement.py::
    test_the_envelope_boundary_predicates_agree_on_every_degradation_case` for the two checks
    D10-02 adds.

    **Why this order, not another.** Check 1 comes first because nothing else here can be safely
    interpreted from an envelope whose own shape cannot be trusted -- a `stream_id` mismatch or a
    missing key makes every later read meaningless. Check 2 (schema-version drift) is ordered
    before every remaining field read, because a drifted envelope's fields may no longer mean what
    this module assumes -- the same reasoning `portfolio_coverage_matrix.py`'s own docstring gives
    for its identical ordering. Check 3 (unreadable) precedes checks 4 and 5 because a stream the
    layer could not read has no trustworthy recorded status or anchor to inspect at all -- there is
    nothing honest for either later check to report. Check 4 (the stream's own recorded status)
    precedes check 5 (anchor durability) because a stream whose own record declares it blocked is a
    more specific, more useful fact than a non-durable anchor, so a reader is told the more specific
    finding first when an envelope satisfies both.
    """
    # Check 1: envelope malformed.
    if not isinstance(envelope, dict):
        return CERTIFICATION_ENVELOPE_MALFORMED
    if any(key not in envelope for key in _REQUIRED_ENVELOPE_KEYS):
        return CERTIFICATION_ENVELOPE_MALFORMED
    if envelope.get("stream_id") != expected_stream_id:
        return CERTIFICATION_ENVELOPE_MALFORMED
    # The envelope's own declared producer must be the module MODULE_NAME_BY_STREAM names for the
    # stream being evaluated. Without this the gate's only identity binding was the `stream_id`
    # comparison above, so an envelope declaring one stream's id while carrying another's `module`
    # was evaluated as -- and had its refusal attributed to -- the stream it merely claimed to be
    # (09-REVIEW.md CR-03). This is the read that makes MODULE_NAME_BY_STREAM a control rather than
    # a documented, cross-checked table nothing consults; it is the same check the sibling module
    # applies at `portfolio_coverage_matrix._envelope_boundary_ok`'s module binding check, using
    # the same table. Enforcing checks:
    # tests/test_portfolio_certification_gate.py::
    # test_an_envelope_declaring_one_streams_id_and_anothers_module_is_refused (real data),
    # ::test_a_module_that_is_not_the_expected_streams_own_is_refused (five values),
    # ::test_an_envelope_missing_the_module_field_entirely_is_refused, and
    # ::test_each_streams_own_module_name_still_passes_the_binding_check as boundary control.
    if envelope.get("module") != MODULE_NAME_BY_STREAM.get(expected_stream_id):
        return CERTIFICATION_ENVELOPE_MALFORMED
    # The token is constrained to the schema's own enum here, in check 1, where the shape checks
    # live -- not left to check 3's single `== "BLOCKED"` comparison. Every other value (case drift,
    # an unrecognised token, the empty string, None, a non-string) previously fell through checks 3,
    # 4 and 5 and was evaluated exactly as if the stream had been read successfully (09-REVIEW.md
    # CR-01). Enforcing check: tests/test_portfolio_certification_gate.py::
    # test_a_read_state_outside_the_schema_enum_is_refused_rather_than_evaluated, with
    # ::test_both_enum_members_of_read_state_still_reach_their_own_outcome as its boundary control.
    if envelope.get("read_state") not in READ_STATES:
        return CERTIFICATION_ENVELOPE_MALFORMED

    # Check 2: schema_version drift, before every other field read.
    if envelope.get("schema_version") != ENVELOPE_SCHEMA_VERSION:
        return CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED

    # This gate never read `identity` at all before this check: an envelope whose identity did not
    # five-kind-cover was refused by the matrix (`portfolio_coverage_matrix._envelope_boundary_ok`'s
    # identity check) but silently
    # accepted here, so a synthetic envelope corrupting only `identity` could be reported by the
    # matrix as malformed while this gate evaluated it as if it were clean (v2.0 audit GAP-1). Per
    # GAP-1's own correction, corrupting `identity` on any of the three real streams does not yield
    # `RECOMMENDATION_PREPARED` against the real portfolio today: all three streams already refuse
    # for independent reasons (AA4 on its own recorded status; Ruby and CPP3 on non-durable
    # anchors -- see `test_the_gate_refuses_the_real_portfolio_as_measured`, which pins `BLOCKED`
    # with exactly 3 refusals). This asymmetry is observable only on a synthetic, otherwise-clean
    # stream -- a latent design-scope gap in a defence-in-depth boundary, not a currently
    # exploitable fail-open; this comment must not be read as claiming otherwise. This check runs
    # after check 2 (schema_version drift), not before it: a drifted envelope's fields may no
    # longer mean what this module assumes, so drift must be reported ahead of a shape refusal on
    # a field the drift may itself explain (10-REVIEW.md CR-01). This is the gate half of D10-01's
    # strict union with the matrix's own identity check at
    # `portfolio_coverage_matrix._envelope_boundary_ok`'s identity check,
    # duplicating `_identity_is_the_five_kind_covering` rather than importing it (D10-05).
    # Enforcing tests: tests/test_portfolio_envelope_boundary_agreement.py::
    # test_the_envelope_boundary_predicates_agree_on_every_degradation_case[identity__absent],
    # [identity__empty], [identity__wrong_typed], [identity__null], [identity__degenerate], with
    # ::test_the_envelope_boundary_predicates_both_accept_a_clean_envelope as the boundary control,
    # and ::test_the_envelope_boundary_gate_reports_drift_before_malformed_identity_or_citations
    # for the precedence itself.
    if not _identity_is_the_five_kind_covering(envelope.get("identity")):
        return CERTIFICATION_ENVELOPE_MALFORMED
    # This gate never read `citations` at all before this check, for the same reason and with the
    # same GAP-1 correction as the `identity` check immediately above: the matrix already refused a
    # non-list `citations` (`portfolio_coverage_matrix._envelope_boundary_ok`'s citations check)
    # while this gate silently accepted
    # it, observable only on a synthetic, otherwise-clean stream -- not a currently exploitable
    # fail-open against the real portfolio (see the paragraph above for the full correction). This
    # check runs after check 2 for the same reason the identity check immediately above does. This
    # is the gate half of D10-01's strict union with the matrix's own citations check. Enforcing
    # tests: tests/test_portfolio_envelope_boundary_agreement.py::
    # test_the_envelope_boundary_predicates_agree_on_every_degradation_case[citations__absent],
    # [citations__wrong_typed], [citations__null], with
    # ::test_the_envelope_boundary_predicates_both_accept_a_clean_envelope as the boundary control.
    if not isinstance(envelope.get("citations"), list):
        return CERTIFICATION_ENVELOPE_MALFORMED

    # Check 3: unreadable.
    if envelope.get("read_state") == "BLOCKED":
        return CERTIFICATION_STREAM_UNREADABLE

    # Check 4: the stream's own transcribed status. The recorded-status lookup itself can still
    # discover malformation the earlier checks could not see (an entry count other than exactly
    # one) -- that discovery still yields CERTIFICATION_ENVELOPE_MALFORMED, the same code check 1
    # would have reported had it been detectable there.
    stream_recorded_state = envelope.get("stream_recorded_state")
    if not isinstance(stream_recorded_state, list):
        return CERTIFICATION_ENVELOPE_MALFORMED
    status_entries = [
        entry
        for entry in stream_recorded_state
        if isinstance(entry, dict) and entry.get("field_path") == RECORDED_STATUS_FIELD_PATH
    ]
    if len(status_entries) != 1:
        return CERTIFICATION_ENVELOPE_MALFORMED
    recorded_status_value = status_entries[0].get("value")
    if recorded_status_value in BLOCKING_RECORDED_STATUS.get(expected_stream_id, ()):
        return CERTIFICATION_STREAM_BLOCKED

    # Check 5: anchor durability (the B.1 definition of "incomplete" -- read_state RESOLVED, own
    # recorded status not blocking, and the pinned commit reachable from no ref and an ancestor of
    # nothing).
    #
    # B.1's first conjunct (09-04-PLAN.md:107-110's `read_state == "RESOLVED"`) is not restated here
    # because it is already enforced, jointly and exhaustively, by two earlier checks: check 1
    # refuses any token outside READ_STATES, and check 3 returns on the only other member. Control
    # reaches this line only when read_state is exactly "RESOLVED", so a restatement would be a
    # branch no input can drive and no test could cover -- see 09-REVIEW.md CR-01, whose suggested
    # restatement this comment discharges by naming the enforcing checks instead (CLAUDE.md
    # § Threat models: name the executable check, never assert the control in prose). The two checks
    # are driven by ::test_a_read_state_outside_the_schema_enum_is_refused_rather_than_evaluated and
    # ::test_both_enum_members_of_read_state_still_reach_their_own_outcome respectively.
    anchor_status = envelope.get("anchor_status")
    if not isinstance(anchor_status, dict):
        return CERTIFICATION_ENVELOPE_MALFORMED
    # Both members must be present and boolean before either is compared. `dict.get` returns `None`
    # for an absent key and `None is False` is `False`, so the earlier `is False` pair read a
    # *missing* anchor as a *durable* one -- an anchor could be made to look durable by deleting two
    # fields rather than by falsifying them, which is the strictly easier mutation, and it silenced
    # the only refusal code that fires on two of the three real streams today (09-REVIEW.md CR-02).
    # An anchor whose durability cannot be determined is a malformed envelope, never a durable
    # anchor -- the third state the never-raise contract requires, since 09-04-PLAN.md:109-110's own
    # subscript form would have raised here instead. Enforcing checks:
    # tests/test_portfolio_certification_gate.py::
    # test_an_anchor_whose_durability_cannot_be_determined_is_malformed_never_durable (six degraded
    # shapes) and ::test_the_anchor_durability_branch_still_decides_both_well_formed_cases.
    reachable_from_ref = anchor_status.get("reachable_from_ref")
    is_ancestor_of_head = anchor_status.get("is_ancestor_of_head")
    if not isinstance(reachable_from_ref, bool) or not isinstance(is_ancestor_of_head, bool):
        return CERTIFICATION_ENVELOPE_MALFORMED
    if not reachable_from_ref and not is_ancestor_of_head:
        return CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE

    return None


def evaluate_portfolio_certification(
    aa4_envelope: Any, ruby_envelope: Any, cpp3_envelope: Any
) -> dict[str, Any]:
    """Evaluate CERT-02's certification gate over the three stream envelopes (D9-06/D9-10). Always
    returns a well-formed outcome object conforming to
    `schemas/portfolio_certification_outcome.schema.json`; never raises. Walks the three arguments
    in `STREAM_IDS` order, collecting at most one refusal per stream via
    `_certification_refusal_for_stream`. `outcome` is `BLOCKED` when the refusal list is non-empty
    and `RECOMMENDATION_PREPARED` when it is empty -- fail-closed means any refusal at all produces
    `BLOCKED`, never a partial credit.
    """
    envelopes = (aa4_envelope, ruby_envelope, cpp3_envelope)
    refusals: list[dict[str, str]] = []
    for stream_id, envelope in zip(STREAM_IDS, envelopes, strict=True):
        code = _certification_refusal_for_stream(envelope, stream_id)
        if code is not None:
            refusals.append({"stream_id": stream_id, "code": code})

    outcome = "BLOCKED" if refusals else "RECOMMENDATION_PREPARED"

    return {
        "schema_version": OUTCOME_SCHEMA_VERSION,
        "outcome_kind": OUTCOME_KIND,
        "outcome": outcome,
        "refusals": refusals,
    }
