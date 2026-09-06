"""CERT-01's reporting artifact: a pure, capability-free module turning the three shipped
portfolio envelopes into one stream-indexed coverage matrix (D9-01/D9-02/D9-03).

`build_coverage_matrix` reports. It never decides -- D9-03's one-line summary of this whole
plan's shape: "the matrix reports; the gate decides." The matrix transcribes five envelope
dimensions D9-01 names (`read_state`, `identity`, `citations`, `stream_recorded_state`,
`anchor_status`) per stream, recomputing nothing, and carries no row, column, or key that spans
the three streams -- any set-level statement belongs exclusively to plan 09-04's certification
gate.

This module's transitive import closure is exactly `{__future__, typing}`, provable by
`assert_pure` verbatim -- the continuous, always-run form of that same claim is
`tests/test_portfolio_purity.py::test_portfolio_coverage_matrix_import_closure_is_allowlisted`,
created by Task 3 of this same plan. `assert_pure` checks a **subset** relation
(`tops <= ALLOWED_IMPORTS`) and so is the weaker half of the word "exactly" above; the exact-set
pin is `::test_portfolio_coverage_matrix_closure_is_exactly_the_two_allowed_modules`, added in the
same task so the docstring's "exactly" claim is never enforced by only the weaker check (the gap
08-REVIEW.md WR-03 found and closed for `stream_identity_authority.py`, avoided here from the
start).

This module declares no seam at all, because it needs none: it is testable without git, a
provider, or the object store. `build_coverage_matrix` takes the three envelopes as plain
arguments; no injectable interface of any kind is declared here, and it never calls
`stream_portfolio_reader.read_all_streams` -- that composition happens once, at the test tier,
in `tests/test_portfolio_coverage_matrix.py`.

**Which side of D-05 this module sits on.** `stream_portfolio_reader.PortfolioStreamSetError`'s
own docstring names the deliberate exception to D-05's classify-never-raise rule: "a structural
programming error at a capability boundary, not a governance condition." The three envelopes this
module receives are the opposite case -- they are untrusted data arriving from outside this
module's own capability boundary, built by adapters it does not control, exactly the kind of input
`stream_identity_authority.derive_authority_stream` already classifies rather than trusts. So this
module classifies too: `build_coverage_matrix` never raises for a malformed or version-drifted
envelope, returning `None` instead. Before 08-REVIEW.md CR-03's repair, `stream_identity_
authority`'s own docstring claimed a never-raise contract while `evaluate_claim` propagated a bare
`AttributeError` for a non-dict envelope -- that history is why the claim here is cited to a named
test rather than left as prose: `tests/test_portfolio_coverage_matrix.py::
test_a_malformed_envelope_is_refused_rather_than_raising`, parametrised over non-dict arguments, an
envelope missing a required key, and an envelope whose `stream_id` does not match its argument
position.

**Why the envelope `schema_version` is pinned and checked first.** `ENVELOPE_SCHEMA_VERSION` is
duplicated from each stream adapter's own `SCHEMA_VERSION` constant (`"1.1.0"`) rather than
imported, for the same import-closure reason `STREAM_IDS`/`MODULE_NAME_BY_STREAM` below are
duplicated. No `import jsonschema` exists anywhere in `src/hayes_verify/`, so the envelope
schema's own `"schema_version": {"const": "1.1.0"}` fires only inside test files -- nothing sits
between the adapters and this module at run time. The version check therefore runs before every
other field read: a drifted envelope's fields may no longer mean what this module assumes, and
reading them anyway would be exactly the kind of narrative-sourced trust `evaluate_claim`'s
ordered-refusal shape avoids. Enforcing tests:
`tests/test_portfolio_coverage_matrix.py::
test_the_matrix_refuses_a_schema_version_that_has_drifted_from_1_1_0` and
`::test_the_matrix_tables_match_the_adapters`.

This module forms no view about whether any stream's own record is complete, correct, or internally
consistent -- reference integrity, not result adjudication (D7-12/D7-13), applied here to five
transcribed dimensions rather than to a citation hash. It reports what the three envelopes already
say; it decides nothing about the set of them, and it never re-derives, re-runs, or re-certifies
any stream result.
"""

from __future__ import annotations

from typing import Any, Final

MATRIX_SCHEMA_VERSION: Final[str] = "1.0.0"
MATRIX_KIND: Final[str] = "portfolio_coverage_matrix"

# Pinned to the value every stream adapter's own SCHEMA_VERSION constant carries
# (stream_adapter_{aa4,ruby,cpp3}.py). This module cannot import an adapter without breaking its
# own import closure of exactly {__future__, typing}, so the value is duplicated here rather than
# derived, and cross-checked against the adapters' own constants by
# tests/test_portfolio_coverage_matrix.py::test_the_matrix_tables_match_the_adapters -- the same
# duplicate-then-cross-check discipline stream_identity_authority.py's own STREAM_IDS/
# MODULE_NAME_BY_STREAM tables (and the adapters' own PINNED_COMMIT/ARTIFACT_PATHS) already carry.
# enforced-by: tests/test_portfolio_coverage_matrix.py::test_the_matrix_tables_match_the_adapters
ENVELOPE_SCHEMA_VERSION: Final[str] = "1.1.0"

STREAM_IDS: Final[tuple[str, str, str]] = ("aa4", "ruby", "cpp3")

MODULE_NAME_BY_STREAM: Final[dict[str, str]] = {
    "aa4": "stream_adapter_aa4",
    "ruby": "stream_adapter_ruby",
    "cpp3": "stream_adapter_cpp3",
}

# The envelope schema's own identity_entry.label enum order (D8-02).
IDENTITY_LABELS: Final[tuple[str, str, str, str, str]] = (
    "target",
    "authorization",
    "reviewer",
    "evidence",
    "certification",
)

# The envelope schema's own identity_entry.presence enum -- three states, never two, so the
# NOT_DECLARED-versus-DECLARED_NULL asymmetry the three real streams carry survives the matrix
# rather than being flattened to present/absent (D8-05, the "do not tidy the asymmetry" note).
PRESENCE_STATES: Final[tuple[str, str, str]] = ("DECLARED", "DECLARED_NULL", "NOT_DECLARED")

# The envelope schema's own read_state enum.
READ_STATES: Final[tuple[str, str]] = ("RESOLVED", "BLOCKED")

# Duplicated from portfolio_certification_gate.RECORDED_STATUS_FIELD_PATH, never imported --
# the same import-closure
# reason ENVELOPE_SCHEMA_VERSION/STREAM_IDS/MODULE_NAME_BY_STREAM/READ_STATES above are already
# duplicated (D10-05). Cross-checked against the gate's own copy, by `==` against the other
# module's value rather than a hand-written literal, by
# tests/test_portfolio_envelope_boundary_agreement.py::
# test_the_envelope_boundary_duplicated_constants_match_across_both_modules (added by plan 10-02
# Task 2). Per D10-08, this comment cites that test rather than re-asserting the equality in prose.
# enforced-by: tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_duplicated_constants_match_across_both_modules
RECORDED_STATUS_FIELD_PATH: Final[str] = "status"

# The five cell keys D9-01 names, in the fixed order every column's own `cells` dict below uses.
CELL_KEYS: Final[tuple[str, str, str, str, str]] = (
    "read_state",
    "identity_presence",
    "citations",
    "recorded_state",
    "anchor_durability",
)


def _identity_is_the_five_kind_covering(identity: Any) -> bool:
    """`True` only when `identity` is a list of exactly `len(IDENTITY_LABELS)` entries, each a
    dict naming one of `IDENTITY_LABELS` exactly once with a `presence` in `PRESENCE_STATES`.
    This is the boundary-check half of D9-01's identity dimension: a matrix cell that maps every
    label to a presence token cannot be honestly built from anything looser than this, so an
    envelope whose identity does not cover the five kinds is refused here rather than partially
    transcribed."""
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


def _envelope_boundary_ok(envelope: Any, expected_stream_id: str) -> bool:
    """Applies an ordered, `isinstance`-guard-first refusal sequence that never raises to one
    envelope; every read below is guarded by the check immediately before it, mirroring
    `stream_identity_authority.derive_authority_stream`'s own shape. Per D10-08, the checks
    themselves are not re-enumerated here (a prior "documented in the module docstring" reference
    was already stale -- the module docstring contains no such enumeration). Enforcing tests:
    `tests/test_portfolio_envelope_boundary_agreement.py::
    test_the_envelope_boundary_predicates_agree_on_every_degradation_case` (the full 40-case
    degradation table) and `tests/test_portfolio_coverage_matrix.py::
    test_a_malformed_envelope_is_refused_rather_than_raising`."""
    if not isinstance(envelope, dict):
        return False
    if envelope.get("schema_version") != ENVELOPE_SCHEMA_VERSION:
        return False
    if envelope.get("stream_id") != expected_stream_id:
        return False
    if envelope.get("module") != MODULE_NAME_BY_STREAM.get(expected_stream_id):
        return False
    if envelope.get("read_state") not in READ_STATES:
        return False
    if not _identity_is_the_five_kind_covering(envelope.get("identity")):
        return False
    if not isinstance(envelope.get("citations"), list):
        return False
    # The recorded-state list must carry exactly one `status` entry before this module trusts it
    # is present at all -- checking only "is a list" let an envelope with zero or many status
    # entries through, silently narrower than the certification gate's own check 4 (v2.0 audit
    # GAP-1 / verifier W-2: "never raises" and "fails closed" are different properties, and this
    # module's prior check satisfied only the first). This is the matrix half of D10-01's strict
    # union with `portfolio_certification_gate._certification_refusal_for_stream`'s own
    # status-entry-count check, using
    # the same comprehension variable name (`entry`) so plan 10-03's field-read collector sees no
    # spurious asymmetry. Enforcing tests: tests/test_portfolio_envelope_boundary_agreement.py::
    # test_the_envelope_boundary_predicates_agree_on_every_degradation_case
    # [stream_recorded_state__empty] and [stream_recorded_state__degenerate], with
    # ::test_the_envelope_boundary_predicates_both_accept_a_clean_envelope as the boundary control.
    stream_recorded_state = envelope.get("stream_recorded_state")
    if not isinstance(stream_recorded_state, list):
        return False
    status_entries = [
        entry
        for entry in stream_recorded_state
        if isinstance(entry, dict) and entry.get("field_path") == RECORDED_STATUS_FIELD_PATH
    ]
    if len(status_entries) != 1:
        return False
    # Both anchor_status members must be present and boolean before this module trusts the anchor
    # is durable-or-not at all -- checking only "is a dict" let an envelope with absent or
    # non-boolean members through, and `_build_column`'s own `bool(anchor_status.get(..., False))`
    # coercion below would then silently read a missing member as non-durable rather than refusing
    # the envelope outright: an anchor could be made to look non-durable by *deleting* two fields,
    # the mirror image of the CR-02 defect the gate already fixed in the other direction (v2.0
    # audit GAP-1 / verifier W-2). This is the matrix half of D10-01's strict union with
    # `portfolio_certification_gate._certification_refusal_for_stream`'s own anchor member-type
    # check, using the same local name
    # (`anchor_status`) so plan 10-03's field-read collector sees no spurious asymmetry. This
    # boundary read takes no default, unlike `_build_column`'s reporting read below, which stays
    # unreachable-for-degraded-input rather than removed (removing it would change the emitted
    # cell shape and force a schema edit, which D10-15 forbids). Enforcing tests:
    # tests/test_portfolio_envelope_boundary_agreement.py::
    # test_the_envelope_boundary_predicates_agree_on_every_degradation_case[anchor_status__empty]
    # and [anchor_status__degenerate], with
    # ::test_the_envelope_boundary_predicates_both_accept_a_clean_envelope as the boundary control.
    anchor_status = envelope.get("anchor_status")
    if not isinstance(anchor_status, dict):
        return False
    reachable_from_ref = anchor_status.get("reachable_from_ref")
    is_ancestor_of_head = anchor_status.get("is_ancestor_of_head")
    return isinstance(reachable_from_ref, bool) and isinstance(is_ancestor_of_head, bool)


def _build_column(stream_id: str, envelope: dict) -> dict:
    """The only place a cell is constructed (D9-02). `stream_id` comes from this function's own
    argument and `declared_by` from this same envelope's own `module` field -- never from a shared
    or accumulated variable -- so no cell built here can acquire a second stream's provenance.
    `len()` over one stream's own list is the only counting this function performs; no value is
    computed across two streams, and no arithmetic operator or `sum`/`min`/`max`/`round`/
    `statistics` call appears anywhere in this module (the AST gate proving that is plan 09-03's
    `test_no_portfolio_module_derives_a_value_by_arithmetic`)."""
    declared_by = envelope["module"]

    def _cell(value: Any) -> dict:
        return {"stream_id": stream_id, "declared_by": declared_by, "value": value}

    presence_by_label = {entry["label"]: entry["presence"] for entry in envelope["identity"]}
    identity_presence_value = {label: presence_by_label[label] for label in IDENTITY_LABELS}

    citations = envelope["citations"]
    resolved_citations = [
        citation
        for citation in citations
        if isinstance(citation, dict) and citation.get("resolution_state") == "RESOLVED"
    ]
    citations_value = {"pinned": len(citations), "resolved": len(resolved_citations)}

    stream_recorded_state = envelope["stream_recorded_state"]
    recorded_state_value = {
        "entries": len(stream_recorded_state),
        "field_paths": [
            entry.get("field_path") if isinstance(entry, dict) else None
            for entry in stream_recorded_state
        ],
    }

    anchor_status = envelope["anchor_status"]
    anchor_durability_value = {
        "reachable_from_ref": bool(anchor_status.get("reachable_from_ref", False)),
        "is_ancestor_of_head": bool(anchor_status.get("is_ancestor_of_head", False)),
    }

    return {
        "stream_id": stream_id,
        "cells": {
            "read_state": _cell(envelope["read_state"]),
            "identity_presence": _cell(identity_presence_value),
            "citations": _cell(citations_value),
            "recorded_state": _cell(recorded_state_value),
            "anchor_durability": _cell(anchor_durability_value),
        },
    }


def build_coverage_matrix(
    aa4_envelope: Any, ruby_envelope: Any, cpp3_envelope: Any
) -> dict[str, Any] | None:
    """Build the portfolio coverage matrix from the three stream envelopes (D9-01/D9-04). Returns
    a dict conforming to `schemas/portfolio_coverage_matrix.schema.json`, or `None`. Never raises
    (D-05's classify branch, see the module docstring's own "which side of D-05" section): every
    one of the three arguments is untrusted input, and each is checked against
    `_envelope_boundary_ok`, in this fixed order -- not a `dict`; `schema_version` not equal to
    `ENVELOPE_SCHEMA_VERSION`; `stream_id` not the id expected for that argument's position;
    `module` not `MODULE_NAME_BY_STREAM[stream_id]`; `read_state` not in `READ_STATES`; or
    `identity`, `citations`, `stream_recorded_state`, or `anchor_status` not of the shape the
    envelope schema requires -- with the three arguments themselves checked in `STREAM_IDS` order.
    A single failing argument, anywhere in that order, refuses the whole call: a matrix built from
    two genuine envelopes and one malformed one would still carry no honest account of the
    malformed stream, so there is nothing this function could report for it.
    """
    envelopes = (aa4_envelope, ruby_envelope, cpp3_envelope)
    for stream_id, envelope in zip(STREAM_IDS, envelopes, strict=True):
        if not _envelope_boundary_ok(envelope, stream_id):
            return None

    streams = {
        stream_id: _build_column(stream_id, envelope)
        for stream_id, envelope in zip(STREAM_IDS, envelopes, strict=True)
    }

    return {
        "schema_version": MATRIX_SCHEMA_VERSION,
        "matrix_kind": MATRIX_KIND,
        "streams": streams,
    }
