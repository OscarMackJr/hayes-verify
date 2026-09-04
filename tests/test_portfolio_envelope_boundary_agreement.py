"""Phase 10's single new test file (D10-07). Closes v2.0 audit GAP-1 and verifier W-2:
`portfolio_coverage_matrix._envelope_boundary_ok` and
`portfolio_certification_gate._certification_refusal_for_stream` must reach the same
accept/refuse verdict on every *shape* degradation (absent/empty/wrong-typed/null/degenerate,
D10-04) of every envelope field either one reads, and that agreement is proven by a test rather
than asserted in prose (BOUNDARY-01/02/03). This is narrower than "every envelope field either
one reads" on every value it can carry: the gate's checks 3-5 (`read_state == "BLOCKED"`, a
blocking recorded status, a non-durable anchor) are the gate's own *decisions*, not boundary
checks, and on those the matrix deliberately accepts and reports while the gate refuses (D9-03,
"the matrix reports; the gate decides"). That divergence is pinned, not merely disclosed, by
`::test_the_envelope_boundary_predicates_diverge_only_on_the_gates_three_decision_arms`
(10-REVIEW.md CR-02 -- correcting the wider, false claim this docstring made before).

**What this file holds, and when.** Plan 10-01 added the 8x5 degradation table, the agreement
harness that drives both boundary predicates over one envelope, the clean-envelope control, and
the harness's own non-vacuity control -- and recorded the pre-fix RED that plan's own SUMMARY
carries verbatim. Plan 10-02 turned that RED green by extending both production modules under
D10-01's strict-union rule, and added the duplicated-constant cross-check and the
fixture-coverage AST gate. Plan 10-03 (this plan) adds D10-06's AST field-set gate: the six-form
envelope field-read collector, its scope declaration (`_BOUNDARY_SURFACE_FUNCTIONS`/
`_BOUNDARY_SURFACE_CONSTANTS`), its non-vacuity controls, the commented allowlist
(`_FIELD_SET_ASYMMETRY_ALLOWLIST`), and the real-surface equality assertion. Plan 10-04 adds the
check-4 unreachability legs (D10-09/D10-10) and the verdict-sweep-not-weakened regression
(D10-11). That later section does not exist yet; do not expect an `unreachab`-substring test name
to collect anything from this plan.

**D10-04's fifth mutation kind, resolved field-aware (this plan's Q2).** D10-04 names the five
degradation kinds as absent, empty, wrong-typed, None, whitespace-only. "Whitespace-only" is
meaningless for the four non-string fields this table covers (`identity`, `citations`,
`stream_recorded_state` are lists; `anchor_status` is a dict) -- D10-04's own cited precedent
(06-REVIEW WR-01) concerned a *string* field under a schema `minLength: 1`, which does not
transfer. The fifth kind is therefore renamed `degenerate` and defined per field type, keeping
D10-04's intent (a value present and correctly typed but carrying no information) while staying
a shape a real producer could emit: string fields use the literal whitespace-only string
`"   "` (D10-04's own literal form); list fields use a one-element list holding a
whitespace-only string, `["   "]`; the one dict field (`anchor_status`) uses a dict whose two
members are whitespace-only strings, a real serialiser failure mode (booleans stringified and
padded). The grid stays 8x5 = 40 cases; no case is skipped and none is mechanically
manufactured against a field it cannot honestly describe.

**Literal verdict tokens are permitted here, no fragment assembly needed (this plan's Q3).**
D9-05's verdict-token sweep (`tests/test_portfolio_phase_governance.py`) derives its surface
from `_portfolio_module_files()` (glob `src/hayes_verify/portfolio_*.py`) and
`_portfolio_schema_files()` (glob `schemas/portfolio_*.json`). Neither glob reaches `tests/`.
This file may therefore spell verdict-adjacent tokens as plain literals if it ever needs to; it
must not import or reproduce D9-08's `_VERDICT_TOKEN_*_FRAGMENTS` assembly scheme, which solves
a problem this file does not have.

**The four envelope fields this sweep excludes.** The envelope schema requires twelve top-level
fields; this table covers the eight either production module actually reads
(`schema_version`, `stream_id`, `module`, `read_state`, `identity`, `citations`,
`stream_recorded_state`, `anchor_status`, per D10-03). The remaining four --
`cross_stream_assertions`, `reasons`, `primary_reason`, `detail` -- are read by neither module
today (confirmed by grep of both production files) and are named here as a stated exclusion,
not an oversight. `cross_stream_assertions` in particular is GAP-2's "nothing reads this field"
and is Phase 11's CONTROL-02 decision to make, not this phase's.

**Where the chosen direction for each divergence is written down.**
`.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` is this phase's
dedicated decision record (D10-12): one row per divergence, the direction chosen, why, and the
enforcing test. Per D10-08 (and CLAUDE.md's threat-model rule), this docstring cites that record
and the enforcing tests below by name; it does not re-enumerate either production module's own
ordered checks in prose -- both modules' own docstrings already own that description and this
file must not risk drifting out of sync with them.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path
from typing import Any, Final

import pytest
from test_portfolio_certification_gate import (
    _durable_anchor,
    _permissive_refusal_skipping_the_read_state_check,
    _status_entry,
)
from test_portfolio_phase_governance import (
    _VERDICT_TOKEN_FOUR_FRAGMENTS,
    _VERDICT_TOKEN_ONE_FRAGMENTS,
    _VERDICT_TOKEN_THREE_FRAGMENTS,
    _VERDICT_TOKEN_TWO_FRAGMENTS,
    _assembled_verdict_tokens,
    _contains_a_verdict_token,
    _portfolio_module_files,
    _portfolio_schema_files,
)

from hayes_verify import portfolio_certification_gate as gate
from hayes_verify import portfolio_coverage_matrix as matrix
from hayes_verify.portfolio_certification_gate import (
    CERTIFICATION_REASON_CODES,
    RECORDED_STATUS_FIELD_PATH,
    _certification_refusal_for_stream,
)
from hayes_verify.portfolio_coverage_matrix import (
    ENVELOPE_SCHEMA_VERSION,
    IDENTITY_LABELS,
    MODULE_NAME_BY_STREAM,
    PRESENCE_STATES,
    STREAM_IDS,
    _envelope_boundary_ok,
)

# ---------------------------------------------------------------------------------------------
# Local well-formed value builders.
#
# Defined here rather than imported from tests/test_portfolio_certification_gate.py: that file's
# own equivalent identity/citations builders do not exist yet -- plan 10-02 Task 3 adds them --
# and this file must be writable and runnable *before* 10-02 lands, which is the whole point of
# this plan's RED ordering. Do not "de-duplicate" these against a future helper in that file;
# doing so would break the ordering this plan deliberately depends on.
# ---------------------------------------------------------------------------------------------


def _boundary_identity_covering() -> list[dict[str, str]]:
    """A well-formed `identity` value: every `IDENTITY_LABELS` label covered exactly once, with
    a presence drawn from `PRESENCE_STATES` -- the shape `_identity_is_the_five_kind_covering`
    requires."""
    return [{"label": label, "presence": PRESENCE_STATES[0]} for label in IDENTITY_LABELS]


def _boundary_citations() -> list[Any]:
    """A well-formed `citations` value. `[]` is sufficient: both boundary predicates check only
    `isinstance(citations, list)`, never descending into individual citation entries."""
    return []


def _boundary_base_envelope(stream_id: str) -> dict[str, Any]:
    """An envelope with all eight fields this table degrades well-formed for `stream_id`.
    `"active"` is a non-member of every stream's `BLOCKING_RECORDED_STATUS` tuple, so check 4
    never fires on an envelope built here -- the same reasoning
    `tests/test_portfolio_certification_gate.py::_clean_envelope`'s own docstring gives."""
    return {
        "schema_version": ENVELOPE_SCHEMA_VERSION,
        "stream_id": stream_id,
        "module": MODULE_NAME_BY_STREAM[stream_id],
        "read_state": "RESOLVED",
        "identity": _boundary_identity_covering(),
        "citations": _boundary_citations(),
        "stream_recorded_state": [
            _status_entry(declared_by=MODULE_NAME_BY_STREAM[stream_id], value="active")
        ],
        "anchor_status": _durable_anchor(),
    }


# Sanity check on the builder above, run once at collection time: the status entry it builds
# must carry the exact field_path the gate keys its check-4 lookup off of, or every case in the
# degradation table below would be measuring the wrong thing without any test ever failing loudly
# about it.
_SANITY_ENVELOPE: Final[dict[str, Any]] = _boundary_base_envelope("aa4")
assert _SANITY_ENVELOPE["stream_recorded_state"][0]["field_path"] == RECORDED_STATUS_FIELD_PATH, (
    "the base envelope's status entry must carry the field_path the gate keys off of"
)


# ---------------------------------------------------------------------------------------------
# The agreement harness (D10-05: the agreement *is* the test, driven directly against both
# private predicates -- never via a shared production import, which would break both modules'
# exact-{__future__, typing} closure pins).
# ---------------------------------------------------------------------------------------------


def _boundary_verdicts(
    envelope: dict[str, Any],
    stream_id: str,
    *,
    matrix: Any = _envelope_boundary_ok,
    gate: Any = _certification_refusal_for_stream,
) -> tuple[bool, str | None]:
    """Drive `matrix` and `gate` over the same envelope and return their raw verdicts. Defaults
    to the two real predicates; parameterised so the non-vacuity control below can drive the
    same harness with relaxed, in-memory copies instead (D10-14) rather than a parallel one."""
    return matrix(envelope, stream_id), gate(envelope, stream_id)


def _predicates_agree(matrix_accepted: bool, gate_refusal: str | None) -> bool:
    """`True` only when the matrix's accept/refuse verdict and the gate's refuse-or-None verdict
    point the same way: the matrix accepted and the gate did not refuse, or the matrix refused
    and the gate did too (any reason code). This function makes no claim about *which* inputs
    produce `True`: callers below drive it over the 40-case shape-degradation table, where it is
    `True` throughout, and separately over the gate's three decision-arm values
    (`read_state == "BLOCKED"`, a blocking recorded status, a non-durable anchor), where it is
    deliberately `False` (D9-03, "the matrix reports; the gate decides") -- pinned by
    `::test_the_envelope_boundary_predicates_diverge_only_on_the_gates_three_decision_arms`."""
    return bool(matrix_accepted) == (gate_refusal is None)


# ---------------------------------------------------------------------------------------------
# The 8x5 degradation table (D10-03/D10-04). One row per (field, mutation-kind) pair, naming the
# post-strict-union expected verdict for BOTH predicates -- the target state D10-01 and D10-02
# fix plan 10-02 lands, not necessarily today's pre-fix behaviour of either predicate.
# ---------------------------------------------------------------------------------------------

_ABSENT: Final[object] = object()  # sentinel: "delete this key from the envelope"

# absent / empty / wrong_typed / null / degenerate, in that fixed order, matching every case
# id's "{field}__{kind}" suffix below.
_STRING_FIELD_MUTATIONS: Final[tuple[tuple[str, Any, bool], ...]] = (
    ("absent", _ABSENT, False),
    ("empty", "", False),
    ("wrong_typed", 1, False),
    ("null", None, False),
    ("degenerate", "   ", False),
)

_IDENTITY_MUTATIONS: Final[tuple[tuple[str, Any, bool], ...]] = (
    ("absent", _ABSENT, False),
    ("empty", [], False),
    ("wrong_typed", {}, False),
    ("null", None, False),
    ("degenerate", ["   "], False),
)

# The table's built-in refuse-everything guard (T-10-01): both predicates check only
# `isinstance(citations, list)`, never descending into citation entries, so a list is a list --
# `empty` and `degenerate` are pinned **accepted**, proving a predicate that refused every case
# would itself fail this table.
_CITATIONS_MUTATIONS: Final[tuple[tuple[str, Any, bool], ...]] = (
    ("absent", _ABSENT, False),
    ("empty", [], True),
    ("wrong_typed", {}, False),
    ("null", None, False),
    ("degenerate", ["   "], True),
)

_STREAM_RECORDED_STATE_MUTATIONS: Final[tuple[tuple[str, Any, bool], ...]] = (
    ("absent", _ABSENT, False),
    ("empty", [], False),
    ("wrong_typed", {}, False),
    ("null", None, False),
    ("degenerate", ["   "], False),
)

_ANCHOR_STATUS_MUTATIONS: Final[tuple[tuple[str, Any, bool], ...]] = (
    ("absent", _ABSENT, False),
    ("empty", {}, False),
    ("wrong_typed", [], False),
    ("null", None, False),
    ("degenerate", {"reachable_from_ref": "   ", "is_ancestor_of_head": "   "}, False),
)

# The 8 fields D10-03 names, in the envelope schema's own field order.
_FIELD_ORDER: Final[tuple[str, ...]] = (
    "schema_version",
    "stream_id",
    "module",
    "read_state",
    "identity",
    "citations",
    "stream_recorded_state",
    "anchor_status",
)

_MUTATIONS_BY_FIELD: Final[dict[str, tuple[tuple[str, Any, bool], ...]]] = {
    "schema_version": _STRING_FIELD_MUTATIONS,
    "stream_id": _STRING_FIELD_MUTATIONS,
    "module": _STRING_FIELD_MUTATIONS,
    "read_state": _STRING_FIELD_MUTATIONS,
    "identity": _IDENTITY_MUTATIONS,
    "citations": _CITATIONS_MUTATIONS,
    "stream_recorded_state": _STREAM_RECORDED_STATE_MUTATIONS,
    "anchor_status": _ANCHOR_STATUS_MUTATIONS,
}

_DEGRADATION_CASES: Final[tuple[tuple[str, str, Any, bool], ...]] = tuple(
    (f"{field}__{kind}", field, mutation, expected_accepted)
    for field in _FIELD_ORDER
    for kind, mutation, expected_accepted in _MUTATIONS_BY_FIELD[field]
)

# The same `assert len(...) == N` discipline tests/test_aa4_suite_lint.py:686 uses for its own
# marker tuple -- a table this load-bearing must assert its own shape, not merely be trusted to
# have it.
assert len(_DEGRADATION_CASES) == 40, (
    f"expected exactly 40 degradation cases (8 fields x 5 kinds), built {len(_DEGRADATION_CASES)}"
)
_DEGRADATION_CASE_IDS: Final[tuple[str, ...]] = tuple(case[0] for case in _DEGRADATION_CASES)
assert len(_DEGRADATION_CASE_IDS) == len(set(_DEGRADATION_CASE_IDS)), (
    "degradation case ids must be unique"
)


# ---------------------------------------------------------------------------------------------
# Test 1 -- the agreement table itself.
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("case_id", "field", "mutation", "expected_accepted"),
    _DEGRADATION_CASES,
    ids=_DEGRADATION_CASE_IDS,
)
def test_the_envelope_boundary_predicates_agree_on_every_degradation_case(
    case_id: str, field: str, mutation: Any, expected_accepted: bool
) -> None:
    """Degrade exactly one field of one otherwise-clean envelope and assert three things: the
    matrix and the gate agree, the matrix's own verdict matches this case's pinned expectation,
    and every refusal is drawn from the pinned five-code vocabulary (D10-02's no-sixth-code
    decision, made executable rather than merely asserted)."""
    envelope = _boundary_base_envelope("aa4")
    if mutation is _ABSENT:
        del envelope[field]
    else:
        envelope[field] = mutation

    matrix_accepted, gate_refusal = _boundary_verdicts(envelope, "aa4")

    assert _predicates_agree(matrix_accepted, gate_refusal), (
        f"{case_id}: the matrix (accepted={matrix_accepted}) and the gate "
        f"(refusal={gate_refusal!r}) must agree on this envelope"
    )
    assert matrix_accepted is expected_accepted, (
        f"{case_id}: expected the matrix to report accepted={expected_accepted}, "
        f"got {matrix_accepted}"
    )
    if expected_accepted is False:
        assert gate_refusal in CERTIFICATION_REASON_CODES, (
            f"{case_id}: refusal code {gate_refusal!r} is outside the pinned five-code vocabulary"
        )


# ---------------------------------------------------------------------------------------------
# Test 2 -- the clean-envelope control. The table's negative control: it fails if either new
# check plan 10-02 introduces is over-strict on an envelope no field of which was degraded.
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("stream_id", STREAM_IDS)
def test_the_envelope_boundary_predicates_both_accept_a_clean_envelope(stream_id: str) -> None:
    envelope = _boundary_base_envelope(stream_id)
    matrix_accepted, gate_refusal = _boundary_verdicts(envelope, stream_id)
    assert matrix_accepted is True, f"{stream_id}: the matrix must accept a clean envelope"
    assert gate_refusal is None, (
        f"{stream_id}: the gate must accept a clean envelope, got refusal {gate_refusal!r}"
    )


# ---------------------------------------------------------------------------------------------
# WR-01 (10-REVIEW.md): the permissive mirror in the Phase 9 gate file
# (`tests/test_portfolio_certification_gate.py::_permissive_refusal_skipping_the_read_state_check`)
# exists to measure that check 3 is the only behavioural difference from the real gate. Phase 10
# added two checks to the real function and not, until this plan, to the mirror -- this test
# drives both functions over the same 40-case degradation table Test 1 uses, rather than trusting
# the mirror's own docstring, and closes with the two rows the review measured diverging.
# ---------------------------------------------------------------------------------------------


def test_the_envelope_boundary_permissive_mirror_differs_from_the_real_gate_only_on_the_read_state_check() -> (
    None
):
    """Leg 1: the real gate and the permissive mirror must agree on all 40 shape-degradation
    cases -- neither identity nor citations degradation may diverge the two, now that the mirror
    reproduces D10-01's strict union. Leg 2 (non-vacuity): a `read_state == \"BLOCKED\"` envelope
    must diverge -- the real gate refuses with check 3's own code and the mirror does not -- proving
    the comparison in leg 1 is capable of reporting a difference at all, and that check 3 really is
    the one removed check. Leg 3 pins WR-01's own two measured rows: `identity = None` and
    `citations = \"nope\"` on an otherwise-clean aa4 envelope must each produce
    `CERTIFICATION_ENVELOPE_MALFORMED` from **both** functions -- the two inputs the review measured
    the unrepaired mirror silently accepting."""
    # Leg 1: agreement over all 40 shape-degradation cases. Assert the loop actually ran 40 times
    # so a table that silently shrinks cannot make this pass vacuously.
    ran = 0
    for case_id, field, mutation, _expected_accepted in _DEGRADATION_CASES:
        envelope = _boundary_base_envelope("aa4")
        if mutation is _ABSENT:
            del envelope[field]
        else:
            envelope[field] = mutation
        real_code = _certification_refusal_for_stream(envelope, "aa4")
        mirror_code = _permissive_refusal_skipping_the_read_state_check(envelope, "aa4")
        assert real_code == mirror_code, (
            f"{case_id}: the real gate (refusal={real_code!r}) and the permissive mirror "
            f"(refusal={mirror_code!r}) must agree on every shape-degradation case"
        )
        ran += 1
    assert ran == 40, f"expected to drive all 40 degradation cases, ran {ran}"

    # Leg 2 (non-vacuity): a BLOCKED read_state must diverge.
    blocked = _boundary_base_envelope("aa4")
    blocked["read_state"] = "BLOCKED"
    real_blocked = _certification_refusal_for_stream(blocked, "aa4")
    mirror_blocked = _permissive_refusal_skipping_the_read_state_check(blocked, "aa4")
    assert real_blocked == gate.CERTIFICATION_STREAM_UNREADABLE, (
        f"the real gate must refuse a BLOCKED read_state with its own decision code, got "
        f"{real_blocked!r}"
    )
    assert mirror_blocked != gate.CERTIFICATION_STREAM_UNREADABLE, (
        f"the permissive mirror must not reproduce check 3's own refusal, got {mirror_blocked!r} "
        f"-- if it does, the comparison in leg 1 could never report a real divergence"
    )

    # Leg 3 (WR-01's own two measured rows, pinned).
    identity_none = _boundary_base_envelope("aa4")
    identity_none["identity"] = None
    assert (
        _certification_refusal_for_stream(identity_none, "aa4")
        == gate.CERTIFICATION_ENVELOPE_MALFORMED
    )
    assert (
        _permissive_refusal_skipping_the_read_state_check(identity_none, "aa4")
        == gate.CERTIFICATION_ENVELOPE_MALFORMED
    ), "the unrepaired mirror accepted identity=None -- this is WR-01's first measured row"

    citations_nope = _boundary_base_envelope("aa4")
    citations_nope["citations"] = "nope"
    assert (
        _certification_refusal_for_stream(citations_nope, "aa4")
        == gate.CERTIFICATION_ENVELOPE_MALFORMED
    )
    assert (
        _permissive_refusal_skipping_the_read_state_check(citations_nope, "aa4")
        == gate.CERTIFICATION_ENVELOPE_MALFORMED
    ), "the unrepaired mirror accepted citations='nope' -- this is WR-01's second measured row"


# ---------------------------------------------------------------------------------------------
# CR-01 regression (10-REVIEW.md): the identity/citations checks D10-01 folds into check 1 must
# not precede check 2's schema_version drift comparison. `10-CONTEXT.md:24` puts "any change to
# what the gate decides" out of this phase's scope; an envelope that is both drifted and
# identity-malformed must still report drift -- the more specific, actionable code -- exactly as
# it did before the two new checks existed, not CERTIFICATION_ENVELOPE_MALFORMED.
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("stream_id", STREAM_IDS)
def test_the_envelope_boundary_gate_reports_drift_before_malformed_identity_or_citations(
    stream_id: str,
) -> None:
    """CR-01's pinned regression, for all three streams. Three legs: drift alone still reports
    drift; a malformed identity alone still reports malformation (proving D10-01's strict union
    survived the reordering); and both together must report drift, not malformation, because
    check 2 precedes the identity/citations checks."""
    drift_only = _boundary_base_envelope(stream_id)
    drift_only["schema_version"] = "1.0.9"
    assert (
        _certification_refusal_for_stream(drift_only, stream_id)
        == gate.CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED
    ), f"{stream_id}: drift alone must report drift"

    malformed_identity_only = _boundary_base_envelope(stream_id)
    malformed_identity_only["identity"] = None
    assert (
        _certification_refusal_for_stream(malformed_identity_only, stream_id)
        == gate.CERTIFICATION_ENVELOPE_MALFORMED
    ), (
        f"{stream_id}: a malformed identity alone must still report malformation -- the identity "
        f"check must still run, only after check 2"
    )

    drifted_and_malformed_identity = _boundary_base_envelope(stream_id)
    drifted_and_malformed_identity["schema_version"] = "1.0.9"
    drifted_and_malformed_identity["identity"] = None
    assert (
        _certification_refusal_for_stream(drifted_and_malformed_identity, stream_id)
        == gate.CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED
    ), (
        f"{stream_id}: an envelope carrying both schema drift and a malformed identity must "
        f"report drift, not malformation -- check 2 must precede the identity check "
        f"(10-REVIEW.md CR-01)"
    )


# ---------------------------------------------------------------------------------------------
# CR-02 regression (10-REVIEW.md): pin the module docstring's and `_predicates_agree`'s
# corrected, narrower invariant as an executable fact. `_predicates_agree` is `True` throughout
# the 40-case shape-degradation table (Test 1), but the gate's checks 3-5 are *decisions*, not
# boundary checks (D9-03, "the matrix reports; the gate decides"): on those three legal,
# schema-valid values the matrix deliberately accepts and reports while the gate refuses, and
# `_predicates_agree` is deliberately `False`. This test drives all three, for every stream the
# table names, and closes with a non-vacuity control proving `_predicates_agree` can also report
# agreement -- without it, an `_predicates_agree` that always returned `False` would pass every
# divergence assertion below with no real divergence behind any of them.
# ---------------------------------------------------------------------------------------------


def test_the_envelope_boundary_predicates_diverge_only_on_the_gates_three_decision_arms() -> None:
    """Measured (10-REVIEW.md CR-02), against `_boundary_base_envelope`:

    | mutation | stream(s) | matrix accepted | gate refusal | agree |
    |---|---|---|---|---|
    | `read_state = "BLOCKED"` | aa4, ruby, cpp3 | `True` | `CERTIFICATION_STREAM_UNREADABLE` | `False` |
    | `anchor_status` both `False` | aa4, ruby, cpp3 | `True` | `CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE` | `False` |
    | recorded status `"expired"` | aa4 | `True` | `CERTIFICATION_STREAM_BLOCKED` | `False` |
    | recorded status `"expired"` | ruby, cpp3 | `True` | `None` | `True` |

    The fourth row is not a fourth divergence -- it is the same decision arm (check 4,
    `BLOCKING_RECORDED_STATUS`) landing on agreement for ruby and cpp3 because D10-09 declines to
    populate either stream's table, so the gate's own decision is unreachable there rather than
    merely undecided by the matrix. A future change that populates either tuple, or that makes
    the matrix start refusing on any of the three legal values above, must turn this test red.
    """
    # read_state == "BLOCKED": check 3's own decision arm.
    for stream_id in STREAM_IDS:
        envelope = _boundary_base_envelope(stream_id)
        envelope["read_state"] = "BLOCKED"
        matrix_accepted, gate_refusal = _boundary_verdicts(envelope, stream_id)
        assert matrix_accepted is True, (
            f"{stream_id}: the matrix must still accept a BLOCKED read_state -- it is a reporter"
        )
        assert gate_refusal == gate.CERTIFICATION_STREAM_UNREADABLE, (
            f"{stream_id}: the gate must refuse a BLOCKED read_state with its own decision code"
        )
        assert not _predicates_agree(matrix_accepted, gate_refusal), (
            f"{stream_id}: read_state == BLOCKED is check 3's own decision arm; this divergence "
            f"is deliberate (D9-03), not a defect"
        )

    # A non-durable anchor (both members legally False): check 5's own decision arm.
    for stream_id in STREAM_IDS:
        envelope = _boundary_base_envelope(stream_id)
        envelope["anchor_status"] = {"reachable_from_ref": False, "is_ancestor_of_head": False}
        matrix_accepted, gate_refusal = _boundary_verdicts(envelope, stream_id)
        assert matrix_accepted is True, (
            f"{stream_id}: the matrix must still accept a non-durable anchor -- it is a reporter"
        )
        assert gate_refusal == gate.CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE, (
            f"{stream_id}: the gate must refuse a non-durable anchor with its own decision code"
        )
        assert not _predicates_agree(matrix_accepted, gate_refusal), (
            f"{stream_id}: a non-durable anchor is check 5's own decision arm; this divergence "
            f"is deliberate (D9-03), not a defect"
        )

    # A blocking recorded status ("expired"): check 4's own decision arm. Diverges for aa4
    # (BLOCKING_RECORDED_STATUS["aa4"] == ("expired",)) but agrees for ruby and cpp3, whose own
    # tables are empty (D10-09) -- the one row of the measured table where the divergence vanishes.
    aa4_envelope = _boundary_base_envelope("aa4")
    aa4_envelope["stream_recorded_state"] = [
        _status_entry(declared_by=MODULE_NAME_BY_STREAM["aa4"], value="expired")
    ]
    matrix_accepted, gate_refusal = _boundary_verdicts(aa4_envelope, "aa4")
    assert matrix_accepted is True, "aa4: the matrix must still accept its own blocking status"
    assert gate_refusal == gate.CERTIFICATION_STREAM_BLOCKED, (
        "aa4: the gate must refuse its own recorded blocking status with its own decision code"
    )
    assert not _predicates_agree(matrix_accepted, gate_refusal), (
        "aa4: 'expired' is BLOCKING_RECORDED_STATUS['aa4']'s own member; this divergence is "
        "deliberate (D9-03), not a defect"
    )

    for stream_id in ("ruby", "cpp3"):
        envelope = _boundary_base_envelope(stream_id)
        envelope["stream_recorded_state"] = [
            _status_entry(declared_by=MODULE_NAME_BY_STREAM[stream_id], value="expired")
        ]
        matrix_accepted, gate_refusal = _boundary_verdicts(envelope, stream_id)
        assert matrix_accepted is True, f"{stream_id}: the matrix must still accept"
        assert gate_refusal is None, (
            f"{stream_id}: BLOCKING_RECORDED_STATUS[{stream_id!r}] is empty (D10-09's declined "
            f"reachability) -- the gate must not refuse on 'expired' or any recorded status"
        )
        assert _predicates_agree(matrix_accepted, gate_refusal), (
            f"{stream_id}: with an empty BLOCKING_RECORDED_STATUS the two predicates agree on "
            f"this value -- the one row of the measured table where the divergence vanishes"
        )

    # Non-vacuity control (D10-13/D10-14): every `not _predicates_agree(...)` assertion above is
    # only meaningful if `_predicates_agree` can also report agreement -- an always-False
    # `_predicates_agree` would pass every leg above with no real divergence behind any of them.
    # Driven against an unmutated clean envelope for every stream, the two real predicates agree.
    for stream_id in STREAM_IDS:
        clean_envelope = _boundary_base_envelope(stream_id)
        matrix_accepted, gate_refusal = _boundary_verdicts(clean_envelope, stream_id)
        assert _predicates_agree(matrix_accepted, gate_refusal), (
            f"{stream_id}: non-vacuity control failed -- the real predicate pair must agree on "
            f"an unmutated clean envelope, or the divergence assertions above prove nothing"
        )


# ---------------------------------------------------------------------------------------------
# Test 3 -- the harness non-vacuity control (D10-13/D10-14). An empty-set assertion over a
# broken harness passes exactly as loudly as over a genuinely agreeing pair, so the harness is
# first proven able to report a disagreement before it is trusted to assert an agreement over
# the real predicates. Every offender below is built in this test's own body -- no pytest
# fixture-provided temp directory, no file on disk, and neither real module is ever mutated.
# ---------------------------------------------------------------------------------------------


def test_the_envelope_boundary_agreement_harness_catches_a_relaxed_predicate() -> None:
    """Two relaxed, in-body copies -- `_relaxed_matrix` (reproduces `_envelope_boundary_ok` but
    omits the identity check) and `_relaxed_gate` (returns `None`, i.e. "accept", for every
    envelope) -- are each driven against the *real* predicate on its other side, over a case
    engineered to make that pairing provably diverge under the current, unrepaired modules.

    Pairing note: the identity relaxation is driven on the `stream_recorded_state__empty`
    mutation (not `identity__null`), and the never-refuses gate relaxation is driven on the
    `identity__null` mutation (not `stream_recorded_state__empty`). This is deliberate, not a
    transcription slip -- the real (pre-10-02) gate never reads `identity` and the real
    (pre-10-02) matrix checks `stream_recorded_state` only for list-ness, so pairing each
    relaxed copy with its *own*-named case would make both legs agree, defeating the control.
    This pairing is the one that is a genuine, provable offender against the modules as they
    stand today; plan 10-02's SUMMARY may re-derive this table once the strict union lands.
    """

    def _relaxed_matrix(envelope: dict[str, Any], expected_stream_id: str) -> bool:
        if not isinstance(envelope, dict):
            return False
        if envelope.get("schema_version") != ENVELOPE_SCHEMA_VERSION:
            return False
        if envelope.get("stream_id") != expected_stream_id:
            return False
        if envelope.get("module") != MODULE_NAME_BY_STREAM.get(expected_stream_id):
            return False
        if envelope.get("read_state") not in ("RESOLVED", "BLOCKED"):
            return False
        # The identity check is intentionally omitted here -- this is the relaxation under test.
        if not isinstance(envelope.get("citations"), list):
            return False
        if not isinstance(envelope.get("stream_recorded_state"), list):
            return False
        return isinstance(envelope.get("anchor_status"), dict)

    def _relaxed_gate(envelope: dict[str, Any], expected_stream_id: str) -> str | None:
        del envelope, expected_stream_id
        return None

    # Offender leg 1: a relaxed matrix (identity check omitted) against the real gate, over an
    # envelope whose stream_recorded_state is empty. The real gate refuses this (check 4 requires
    # exactly one status entry); the relaxed matrix, checking only list-ness, accepts it.
    offender_envelope_1 = _boundary_base_envelope("aa4")
    offender_envelope_1["stream_recorded_state"] = []
    matrix_accepted, gate_refusal = _boundary_verdicts(
        offender_envelope_1, "aa4", matrix=_relaxed_matrix, gate=_certification_refusal_for_stream
    )
    assert not _predicates_agree(matrix_accepted, gate_refusal), (
        "harness non-vacuity control failed: a relaxed matrix and the real gate were reported "
        "as agreeing on an envelope engineered to make them disagree "
        f"(accepted={matrix_accepted}, refusal={gate_refusal!r})"
    )

    # Offender leg 2: the real matrix against a relaxed gate that never refuses, over an envelope
    # whose identity is None. The real matrix refuses this (identity must five-kind-cover); the
    # relaxed gate accepts everything.
    offender_envelope_2 = _boundary_base_envelope("aa4")
    offender_envelope_2["identity"] = None
    matrix_accepted, gate_refusal = _boundary_verdicts(
        offender_envelope_2, "aa4", matrix=_envelope_boundary_ok, gate=_relaxed_gate
    )
    assert not _predicates_agree(matrix_accepted, gate_refusal), (
        "harness non-vacuity control failed: the real matrix and a relaxed gate were reported "
        "as agreeing on an envelope engineered to make them disagree "
        f"(accepted={matrix_accepted}, refusal={gate_refusal!r})"
    )

    # Clean control: the real pair, unmutated, must still be reported as agreeing.
    clean_envelope = _boundary_base_envelope("aa4")
    matrix_accepted, gate_refusal = _boundary_verdicts(clean_envelope, "aa4")
    assert _predicates_agree(matrix_accepted, gate_refusal), (
        "harness non-vacuity control failed: the real predicate pair must agree on an unmutated "
        f"clean envelope (accepted={matrix_accepted}, refusal={gate_refusal!r})"
    )


# ---------------------------------------------------------------------------------------------
# Test 4 -- the duplicated-constant cross-check (T-10-12, plan 10-02 Task 2). D10-05 forbids the
# import that would make drift between the two modules' duplicated tables impossible, so drift
# must be caught by a check instead. Asserts each duplicated constant equals the *other* module's
# own value (never a hand-written literal copy), and drives both modules'
# `_identity_is_the_five_kind_covering` implementations over a shared probe table, asserting they
# return equal booleans on every input -- proving the two implementations agree, not merely that
# two constants match.
# ---------------------------------------------------------------------------------------------


def test_the_envelope_boundary_duplicated_constants_match_across_both_modules() -> None:
    assert gate.IDENTITY_LABELS == matrix.IDENTITY_LABELS
    assert gate.PRESENCE_STATES == matrix.PRESENCE_STATES
    assert matrix.RECORDED_STATUS_FIELD_PATH == gate.RECORDED_STATUS_FIELD_PATH

    well_formed = _boundary_identity_covering()
    four_entries = well_formed[:4]
    six_entries = [*well_formed, {"label": "target", "presence": "DECLARED"}]
    duplicated_label = [well_formed[0], *well_formed[1:]]
    duplicated_label[1] = dict(duplicated_label[0])
    presence_outside_states = [dict(entry) for entry in well_formed]
    presence_outside_states[0]["presence"] = "UNRECOGNISED"
    non_dict_entry = [*well_formed[1:], "not-a-dict"]

    probes: tuple[Any, ...] = (
        well_formed,
        four_entries,
        six_entries,
        duplicated_label,
        presence_outside_states,
        non_dict_entry,
        {},
        None,
    )
    assert len(probes) >= 8, "the probe table must cover at least eight inputs"

    for probe in probes:
        matrix_verdict = matrix._identity_is_the_five_kind_covering(probe)
        gate_verdict = gate._identity_is_the_five_kind_covering(probe)
        assert matrix_verdict == gate_verdict, (
            f"the matrix's and the gate's _identity_is_the_five_kind_covering disagreed on "
            f"probe {probe!r}: matrix={matrix_verdict}, gate={gate_verdict}"
        )


# ---------------------------------------------------------------------------------------------
# Test 5 -- the fixture-coverage gate (T-10-16, plan 10-02 Task 3; widened and rescoped by plan
# 10-09 per 10-REVIEW.md WR-07). D10-16 named three sites in
# tests/test_portfolio_certification_gate.py whose clean-envelope dict literals needed repair once
# the gate started reading `identity`/`citations`. This gate keeps that three-site scope enforced
# rather than remembered -- pinned by enclosing-function *name*, not by a bare literal count a
# maintainer is trained to bump (WR-07's `== 5` pin) -- and now walks every file in
# `_PORTFOLIO_FIXTURE_TEST_FILES` (both portfolio test modules share the same strict-union
# boundary, WR-07b), honouring an explicit `_BOUNDARY_FIXTURE_EXEMPTION_MARKER` so a
# deliberately-malformed literal written for a future negative test is not misreported as an
# unrepaired fixture (WR-07a).
# ---------------------------------------------------------------------------------------------

_PHASE_9_GATE_TEST_FILE: Final[Path] = Path(__file__).resolve().with_name(
    "test_portfolio_certification_gate.py"
)

# T-10-93 (10-REVIEW.md WR-07b): both portfolio test modules share the same strict-union boundary,
# so a clean-envelope literal missing identity/citations in either is a fixture gap this gate must
# see. `tests/test_portfolio_coverage_matrix.py` carries zero such literals today (confirmed by
# direct read) -- widening the surface here adds no offender and no repair, only future coverage.
# A two-element tuple, not a glob derivation, so a rename of either file is caught by the
# `.is_file()` assertion below rather than silently narrowing the surface to whichever file still
# exists.
_PORTFOLIO_FIXTURE_TEST_FILES: Final[tuple[Path, ...]] = (
    _PHASE_9_GATE_TEST_FILE,
    Path(__file__).resolve().with_name("test_portfolio_coverage_matrix.py"),
)
assert all(path.is_file() for path in _PORTFOLIO_FIXTURE_TEST_FILES), (
    f"expected every path in _PORTFOLIO_FIXTURE_TEST_FILES to exist, so a rename cannot silently "
    f"empty the surface: {[str(p) for p in _PORTFOLIO_FIXTURE_TEST_FILES]}"
)

# T-10-94 (10-REVIEW.md WR-07a): a future negative test for the very strict-union check Phase 10
# added needs to write a deliberately-malformed clean-envelope-shaped literal. Without an
# exemption, this gate would fail that legitimate test as an "unrepaired fixture," training authors
# to widen the gate reflexively instead of marking their intent. Honoured when this marker appears
# on the literal's own source line or the line immediately above it (see `_literal_is_exempt`).
_BOUNDARY_FIXTURE_EXEMPTION_MARKER: Final[str] = "# boundary-fixture: intentionally-malformed"


def _dict_literal_string_keys(node: ast.Dict) -> set[str]:
    """The set of string-constant keys a `ast.Dict` node's literal carries at its top level."""
    return {
        key.value
        for key in node.keys
        if isinstance(key, ast.Constant) and isinstance(key.value, str)
    }


def _schema_version_dict_literals(source_text: str) -> list[tuple[ast.Dict, str]]:
    """Parse `source_text` and return every `ast.Dict` node whose literal keys include the string
    constant `"schema_version"`, paired with the name of its innermost enclosing function (or
    `_MODULE_SCOPE` for a module-level literal) -- the envelope-shaped dict literals this gate is
    scoped to. Walks with a function-name stack, the same shape `_EnvelopeFieldReadVisitor` (below)
    uses, so D10-16's three repair sites can be pinned by the enclosing function's own name rather
    than approximated by a bare count."""

    class _Visitor(ast.NodeVisitor):
        def __init__(self) -> None:
            self.function_stack: list[str] = [_MODULE_SCOPE]
            self.literals: list[tuple[ast.Dict, str]] = []

        def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
            self.function_stack.append(node.name)
            self.generic_visit(node)
            self.function_stack.pop()

        def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
            self.function_stack.append(node.name)
            self.generic_visit(node)
            self.function_stack.pop()

        def visit_Dict(self, node: ast.Dict) -> None:
            if "schema_version" in _dict_literal_string_keys(node):
                self.literals.append((node, self.function_stack[-1]))
            self.generic_visit(node)

    visitor = _Visitor()
    visitor.visit(ast.parse(source_text))
    return visitor.literals


def _literal_is_exempt(node: ast.Dict, source_lines: list[str]) -> bool:
    """`True` when `_BOUNDARY_FIXTURE_EXEMPTION_MARKER` appears on the literal's own `lineno`
    source line (1-indexed) or on the line immediately above it."""
    own_index = node.lineno - 1
    candidate_indices = (
        index for index in (own_index - 1, own_index) if 0 <= index < len(source_lines)
    )
    return any(_BOUNDARY_FIXTURE_EXEMPTION_MARKER in source_lines[index] for index in candidate_indices)


def test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_both_portfolio_test_files() -> (
    None
):
    """AST-walks both `_PORTFOLIO_FIXTURE_TEST_FILES` for every dict literal carrying a
    `"schema_version"` key. Every non-exempt literal must also carry `"identity"` and
    `"citations"`; the non-exempt count is floored at 5, not pinned by equality, so a legitimate
    sixth literal does not force a maintainer to edit two numbers in an unrelated file (WR-07a);
    and the set of enclosing function names holding a non-exempt literal must be a superset of
    D10-16's three repair sites (`_clean_envelope`,
    `test_the_gate_accepts_a_synthetic_fully_clean_stream`,
    `test_the_non_refusing_arm_is_reachable_at_all`), pinning that guarantee by identity rather
    than by the bare count WR-07 found reflexively bumped."""
    non_exempt: list[tuple[Path, ast.Dict, str]] = []
    for path in _PORTFOLIO_FIXTURE_TEST_FILES:
        source_text = path.read_text(encoding="utf-8")
        source_lines = source_text.splitlines()
        for node, enclosing_name in _schema_version_dict_literals(source_text):
            if _literal_is_exempt(node, source_lines):
                continue
            non_exempt.append((path, node, enclosing_name))

    offenders = [
        (path, node, enclosing_name)
        for path, node, enclosing_name in non_exempt
        if not {"identity", "citations"} <= _dict_literal_string_keys(node)
    ]
    assert not offenders, (
        f"{len(offenders)} of {len(non_exempt)} non-exempt schema_version-carrying dict literals "
        f"are missing 'identity' and/or 'citations': "
        f"{[(path.name, node.lineno) for path, node, _enclosing in offenders]}"
    )

    assert len(non_exempt) >= 5, (
        f"expected at least 5 non-exempt schema_version-carrying dict literals across "
        f"{[p.name for p in _PORTFOLIO_FIXTURE_TEST_FILES]}, found {len(non_exempt)}"
    )

    enclosing_names = {enclosing_name for _path, _node, enclosing_name in non_exempt}
    expected_sites = {
        "_clean_envelope",
        "test_the_gate_accepts_a_synthetic_fully_clean_stream",
        "test_the_non_refusing_arm_is_reachable_at_all",
    }
    assert expected_sites <= enclosing_names, (
        f"expected D10-16's three repair sites {expected_sites} to be a subset of the enclosing "
        f"function names holding a non-exempt literal, got {enclosing_names}"
    )

    # Non-vacuity leg 1 (D10-13/D10-14): a synthetic offender built here, in memory, never on
    # disk -- schema_version present, identity/citations absent -- must be reported.
    synthetic_offender_source = (
        "def _synthetic_offender():\n"
        "    return {\n"
        "        'schema_version': ENVELOPE_SCHEMA_VERSION,\n"
        "        'stream_id': 'aa4',\n"
        "    }\n"
    )
    offender_literals = _schema_version_dict_literals(synthetic_offender_source)
    assert len(offender_literals) == 1, "non-vacuity control setup failed to build one literal"
    offender_node, _offender_enclosing = offender_literals[0]
    assert not {"identity", "citations"} <= _dict_literal_string_keys(offender_node), (
        "non-vacuity control failed: the detector did not report the synthetic offender as "
        "missing identity/citations"
    )

    # Non-vacuity leg 2: a synthetic clean source carrying all three keys must not be reported.
    synthetic_clean_source = (
        "def _synthetic_clean():\n"
        "    return {\n"
        "        'schema_version': ENVELOPE_SCHEMA_VERSION,\n"
        "        'identity': _identity_covering(),\n"
        "        'citations': _citations(),\n"
        "    }\n"
    )
    clean_literals = _schema_version_dict_literals(synthetic_clean_source)
    assert len(clean_literals) == 1, "non-vacuity control setup failed to build one literal"
    clean_node, _clean_enclosing = clean_literals[0]
    assert {"identity", "citations"} <= _dict_literal_string_keys(clean_node), (
        "non-vacuity control failed: the detector fired on a synthetic literal that already "
        "carries identity and citations"
    )

    # Non-vacuity leg 3 (T-10-94): the same synthetic offender source, once with the exemption
    # marker on the line above the literal and once without -- the marked version must be
    # classified exempt and the unmarked version must be classified as an offender, proving the
    # marker is honoured and that honouring it is not blanket amnesty.
    marked_source = (
        "def _synthetic_marked_offender():\n"
        "    # boundary-fixture: intentionally-malformed\n"
        "    return {\n"
        "        'schema_version': ENVELOPE_SCHEMA_VERSION,\n"
        "        'stream_id': 'aa4',\n"
        "    }\n"
    )
    marked_lines = marked_source.splitlines()
    marked_literals = _schema_version_dict_literals(marked_source)
    assert len(marked_literals) == 1, "non-vacuity control setup failed to build one literal"
    marked_node, _marked_enclosing = marked_literals[0]
    assert _literal_is_exempt(marked_node, marked_lines), (
        "non-vacuity control failed: the marker on the line above the literal was not honoured"
    )

    unmarked_source = (
        "def _synthetic_unmarked_offender():\n"
        "    return {\n"
        "        'schema_version': ENVELOPE_SCHEMA_VERSION,\n"
        "        'stream_id': 'aa4',\n"
        "    }\n"
    )
    unmarked_lines = unmarked_source.splitlines()
    unmarked_literals = _schema_version_dict_literals(unmarked_source)
    assert len(unmarked_literals) == 1, "non-vacuity control setup failed to build one literal"
    unmarked_node, _unmarked_enclosing = unmarked_literals[0]
    assert not _literal_is_exempt(unmarked_node, unmarked_lines), (
        "non-vacuity control failed: an unmarked literal was classified exempt -- the check is "
        "granting blanket amnesty rather than honouring the marker"
    )


# ---------------------------------------------------------------------------------------------
# The AST field-set gate (D10-06, plan 10-03). Walks each module's boundary-predicate surface,
# collects every envelope field key it reads, and asserts the two key sets are equal modulo an
# explicit, commented allowlist -- the structural gate that catches a field added later and read
# by one predicate and not the other, which the degradation table above cannot: the table only
# proves agreement for cases someone wrote down.
#
# Scope (this plan's Q1, decisions_this_plan_settles): boundary-surface scope, not a whole-module
# walk. The phase's own domain statement names exactly two functions -- _envelope_boundary_ok and
# _certification_refusal_for_stream -- and D10-01's strict union is defined over the fields those
# two read. A whole-module walk (the shape test_portfolio_phase_governance.py's own arithmetic
# visitor uses over these same two modules) would sweep in _build_column's reporting-only reads
# of identity/citations/stream_recorded_state/anchor_status, which happen only after
# _envelope_boundary_ok has already accepted and were never part of the divergence this phase
# closes -- including them would inflate the allowlist past what D10-06's own framing implies. A
# bare single-function walk is also wrong: _identity_is_the_five_kind_covering is called from the
# boundary predicate in both modules (after plan 10-02) and its reads are genuinely part of the
# boundary surface. The scope is *declared* in `_BOUNDARY_SURFACE_FUNCTIONS` and *derived
# independently* by call-graph closure from `_BOUNDARY_ENTRY_POINTS` (the same two named
# functions). The two are pinned equal, in both directions, by
# ::test_the_envelope_boundary_surface_scope_equals_the_entry_point_call_closure -- an undeclared
# helper reachable from either entry point, or a declared name no longer reachable from it, both
# turn that assertion red. The derivation's own reach is bounded: every `ast.Call` inside the
# closure must have a `func` that is either an allowlisted builtin
# (`_BOUNDARY_CLOSURE_ALLOWED_BUILTINS`), an allowlisted dict/set method
# (`_BOUNDARY_CLOSURE_ALLOWED_METHODS`), or itself a module-level def already inside the closure
# -- anything else fails the same test. This replaces a prior version of this comment
# (10-REVIEW.md CR-03) that asserted the same completeness guarantee while nothing checked
# `_BOUNDARY_SURFACE_FUNCTIONS` against the real call graph; that claim was false as written
# until this derivation existed.
# ---------------------------------------------------------------------------------------------

_BOUNDARY_SURFACE_FUNCTIONS: Final[dict[str, frozenset[str]]] = {
    "portfolio_coverage_matrix.py": frozenset(
        {"_envelope_boundary_ok", "_identity_is_the_five_kind_covering"}
    ),
    "portfolio_certification_gate.py": frozenset(
        {"_certification_refusal_for_stream", "_identity_is_the_five_kind_covering"}
    ),
}

# Module filename to the frozenset of module-level constant names whose string-literal members
# count as envelope-level key reads (read form 3: `key not in envelope` against a frozenset
# constant, never a `.get()`/subscript at the read site at all). Only `_REQUIRED_ENVELOPE_KEYS`
# qualifies -- it is the only module-level constant in either file whose members are themselves
# envelope field names; every other ALL_CAPS constant (`MODULE_NAME_BY_STREAM`,
# `BLOCKING_RECORDED_STATUS`, `READ_STATES`, `IDENTITY_LABELS`, `PRESENCE_STATES`, ...) holds a
# different kind of value (stream ids, module names, states, labels) and is not an envelope-key
# container.
_BOUNDARY_SURFACE_CONSTANTS: Final[dict[str, frozenset[str]]] = {
    "portfolio_coverage_matrix.py": frozenset(),
    "portfolio_certification_gate.py": frozenset({"_REQUIRED_ENVELOPE_KEYS"}),
}

# CR-03's fix (10-06-PLAN.md, closure choice (a)): the two functions the phase's own domain
# statement names as the boundary entry points -- not `_identity_is_the_five_kind_covering`,
# which is a declared helper, not a root; seeding it as its own root would let it self-justify and
# the derivation would prove nothing. `_called_names_within` walks the transitive call closure
# from these roots, independently of `_BOUNDARY_SURFACE_FUNCTIONS`, and
# ::test_the_envelope_boundary_surface_scope_equals_the_entry_point_call_closure pins the two
# equal.
_BOUNDARY_ENTRY_POINTS: Final[dict[str, frozenset[str]]] = {
    "portfolio_coverage_matrix.py": frozenset({"_envelope_boundary_ok"}),
    "portfolio_certification_gate.py": frozenset({"_certification_refusal_for_stream"}),
}

# The two call-form allowlists that bound the derivation's own reach (T-10-62): a Name-call not a
# closure member must be one of these pure builtins, which read no envelope field.
_BOUNDARY_CLOSURE_ALLOWED_BUILTINS: Final[frozenset[str]] = frozenset(
    {"isinstance", "len", "set", "any"}
)
# An Attribute-call's `attr` must be one of these two: `.get` is the read form
# `_EnvelopeFieldReadVisitor.visit_Call` already collects; `.add` is `labels_seen.add`, a set
# write, never a read.
_BOUNDARY_CLOSURE_ALLOWED_METHODS: Final[frozenset[str]] = frozenset({"get", "add"})

_MODULE_SCOPE: Final[str] = "<module>"


def _called_names_within(tree: ast.Module, roots: frozenset[str]) -> frozenset[str]:
    """Build the module-level function/async-function def table from `tree.body`, then walk the
    transitive closure of names reachable from `roots`, following an `ast.Call` only when
    `node.func` is an `ast.Name` whose `id` is itself in the def table. Returns the visited-name
    frozenset (including the roots). This is the independent derivation
    `_BOUNDARY_SURFACE_FUNCTIONS` is pinned against -- it never reads that constant."""
    def_table: dict[str, ast.FunctionDef | ast.AsyncFunctionDef] = {
        stmt.name: stmt
        for stmt in tree.body
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    visited: set[str] = set()
    frontier: list[str] = [name for name in roots if name in def_table]
    while frontier:
        name = frontier.pop()
        if name in visited:
            continue
        visited.add(name)
        for node in ast.walk(def_table[name]):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id in def_table
                and node.func.id not in visited
            ):
                frontier.append(node.func.id)
    return frozenset(visited)


def _boundary_closure_call_forms(
    tree: ast.Module, closure: frozenset[str]
) -> tuple[frozenset[str], frozenset[str], list[str]]:
    """Over every function named in `closure` (module-level defs on `tree`), classify every
    `ast.Call`'s `func` shape: an `ast.Name` id, an `ast.Attribute`'s `attr`, or -- for any other
    shape -- an `ast.dump` prefix recorded as an "other call shape" the closure derivation cannot
    follow. Without this, `_called_names_within` would silently follow only `Name` calls while
    implying it accounted for every call inside the closure."""
    def_table: dict[str, ast.FunctionDef | ast.AsyncFunctionDef] = {
        stmt.name: stmt
        for stmt in tree.body
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    name_call_ids: set[str] = set()
    attribute_call_attrs: set[str] = set()
    other_call_shapes: list[str] = []
    for func_name in closure:
        func_node = def_table.get(func_name)
        if func_node is None:
            continue
        for node in ast.walk(func_node):
            if not isinstance(node, ast.Call):
                continue
            if isinstance(node.func, ast.Name):
                name_call_ids.add(node.func.id)
            elif isinstance(node.func, ast.Attribute):
                attribute_call_attrs.add(node.func.attr)
            else:
                other_call_shapes.append(ast.dump(node.func)[:120])
    return frozenset(name_call_ids), frozenset(attribute_call_attrs), other_call_shapes


def _is_pinned_table_name(name: str) -> bool:
    """`True` for a receiver name that is this codebase's own module-level `Final` constant shape
    (SCREAMING_SNAKE_CASE, optionally leading-underscore-prefixed) rather than an envelope-derived
    parameter or local. Both boundary predicates call `.get()` on at least one such constant
    directly -- `MODULE_NAME_BY_STREAM.get(expected_stream_id)` (both modules) and
    `BLOCKING_RECORDED_STATUS.get(expected_stream_id, ())` (the gate, check 4) -- and in every one
    of those calls the key argument is a *variable* (`expected_stream_id`), not a field-name
    literal: a lookup into a pinned table, keyed by which stream is being evaluated, never an
    envelope field read. Without this filter the collector would either fabricate a bogus finding
    (if the key happened to be a literal) or, as actually happens here, a bogus `unresolved` entry
    for every one of these calls -- breaking the real-surface non-vacuity this gate exists to
    prove. Every genuine envelope-derived receiver in either module (`envelope`, `anchor_status`,
    `entry`, `status_entries`) is lowercase, matching this codebase's own naming convention for
    everything that is *not* a module-level constant."""
    stripped = name.lstrip("_")
    return bool(stripped) and stripped == stripped.upper() and stripped != stripped.lower()


# WR-03 (10-REVIEW.md): the pre-widening collector matched only `.get`. All three of these take a
# field key as their first positional argument and read the mapping -- `.get` returns the current
# value or a default, `.pop` returns and removes it, `.setdefault` returns the existing value or
# installs and returns a default -- so a `.pop`/`.setdefault` envelope read escaped the field-set
# equality gate entirely, collected by neither `found` nor `unresolved`.
_ENVELOPE_READ_METHODS: Final[frozenset[str]] = frozenset({"get", "pop", "setdefault"})


class _EnvelopeFieldReadVisitor(ast.NodeVisitor):
    """Walks one module's AST, in scope of `in_scope_functions`' names (checked against the whole
    enclosing-function stack, not only its top, so a nested helper defined inside a boundary
    predicate stays in scope), collecting every envelope field key the read forms enumerated in
    `10-RESEARCH.md` section "D10-06 AST-gate mechanics" produce.

    Three categories, and nothing claimed beyond them (WR-03, 10-REVIEW.md):

    1. **Resolved into `found`** -- a string-constant key on a `.get`/`.pop`/`.setdefault` call
       (`_ENVELOPE_READ_METHODS`), a string-constant subscript, a string-constant-left membership
       test (`visit_Compare`), and the string members of a constant declared in
       `_BOUNDARY_SURFACE_CONSTANTS` (`_module_level_constant_string_values`, a separate,
       module-level pass).
    2. **Reported into `unresolved`, rather than dropped** -- a non-constant key on a read call
       (an f-string, a `.format()` result, a concatenation, a variable key), a non-constant
       subscript slice, and a subscript receiver that is not a bare name (a nested subscript, a
       call result, an attribute).
    3. **The single deliberate residual** -- a membership test whose `left` is a loop variable
       (`key not in envelope`, iterating `_REQUIRED_ENVELOPE_KEYS`), resolved only through
       category 1's declared-constant pass and gated by
       `::test_the_envelope_boundary_membership_reads_resolve_through_a_declared_constant`, which
       asserts exactly one such Compare exists across the boundary surface and that its iteration
       constant is declared.

    Receiver-name sensitivity is deliberate: the collector compares receiver names verbatim, so
    renaming `anchor_status` to `anchor` in one module and not the other fails the gate. That is a
    false positive in the safe direction -- it forces a human to look at a rename that changed one
    module's boundary surface and not the other's. Do not normalise receiver names away."""

    def __init__(self, in_scope_functions: frozenset[str]) -> None:
        self._in_scope_functions = in_scope_functions
        self._function_stack: list[str] = [_MODULE_SCOPE]
        self.found: set[tuple[str, str]] = set()
        self.unresolved: list[tuple[str, str]] = []

    def _in_scope(self) -> bool:
        return any(name in self._in_scope_functions for name in self._function_stack)

    def _enclosing(self) -> str:
        return self._function_stack[-1]

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        # Visit only the body -- never `node.args` or `node.returns`. A parameter or return type
        # annotation (`labels_seen: set[str] = set()`'s own `set[str]`) uses the identical
        # Subscript(Name, ...) AST shape a real subscript read does, and is not a field read.
        self._function_stack.append(node.name)
        for statement in node.body:
            self.visit(statement)
        self._function_stack.pop()

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._function_stack.append(node.name)
        for statement in node.body:
            self.visit(statement)
        self._function_stack.pop()

    def visit_AnnAssign(self, node: ast.AnnAssign) -> None:
        # Visit only the assigned value, never the annotation itself, for the same reason as
        # above -- `labels_seen: set[str] = set()`'s annotation is `Subscript(Name('set'),
        # Name('str'))`, structurally identical to `envelope["field"]` but not a field read.
        if node.value is not None:
            self.visit(node.value)

    def _receiver_name(self, node: ast.expr) -> str | None:
        """Render a `.get()` call's receiver as its verbatim source name -- a bare `ast.Name`, or
        a subscript-on-a-name rendered as the base name followed by empty square brackets (read
        form 5: `status_entries[0].get("value")` -> `"status_entries[]"`, so the pair is recorded
        rather than dropped). `None` for any other receiver shape passed to a
        `.get`/`.pop`/`.setdefault` call (out of scope for both real modules today) or for a
        pinned-table constant (`_is_pinned_table_name`) -- not to be confused with
        `visit_Subscript`'s own handling of a non-bare-name subscript receiver (a direct read, not
        a method call), which reports into `unresolved` rather than returning `None` here."""
        if isinstance(node, ast.Name):
            return None if _is_pinned_table_name(node.id) else node.id
        if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name):
            return None if _is_pinned_table_name(node.value.id) else f"{node.value.id}[]"
        return None

    def visit_Call(self, node: ast.Call) -> None:
        if (
            self._in_scope()
            and isinstance(node.func, ast.Attribute)
            and node.func.attr in _ENVELOPE_READ_METHODS
            and 1 <= len(node.args) <= 2
        ):
            receiver = self._receiver_name(node.func.value)
            if receiver is not None:
                key_node = node.args[0]
                if isinstance(key_node, ast.Constant) and isinstance(key_node.value, str):
                    self.found.add((receiver, key_node.value))
                else:
                    # Category 2 (see this class's own docstring): reported into `unresolved`,
                    # rather than dropped. An f-string, a `.format()` result, a concatenation, or a
                    # variable key. Neither module does this today for a genuine envelope
                    # receiver -- the real surface's own unresolved list must come back empty.
                    self.unresolved.append((receiver, self._enclosing()))
        self.generic_visit(node)

    def visit_Subscript(self, node: ast.Subscript) -> None:
        if self._in_scope():
            if isinstance(node.value, ast.Name):
                receiver = node.value.id
                if not _is_pinned_table_name(receiver):
                    slice_node = node.slice
                    if isinstance(slice_node, ast.Constant) and isinstance(slice_node.value, str):
                        self.found.add((receiver, slice_node.value))
                    elif not isinstance(slice_node, ast.Constant):
                        # A non-constant slice (a Name, a Call, a JoinedStr, a BinOp) could be a
                        # dynamically-computed field name -- category 2, per the same rule as the
                        # read-method branch above. A *constant but non-string* slice (an int
                        # index, e.g. `status_entries[0]`) is a positional list access, not a
                        # field-key read, and is neither a finding nor an unresolved key.
                        self.unresolved.append((receiver, self._enclosing()))
            else:
                # Category 2, the receiver-shape row: a nested subscript, a call result, or an
                # attribute as the receiver -- WR-03's own
                # `envelope["anchor_status"]["reachable_from_ref"]` row. Reported rather than
                # silently falling through, keyed by a truncated `ast.dump` of the receiver so the
                # report is at least locatable.
                self.unresolved.append((ast.dump(node.value)[:40], self._enclosing()))
        self.generic_visit(node)

    def visit_Compare(self, node: ast.Compare) -> None:
        if (
            self._in_scope()
            and len(node.ops) == 1
            and isinstance(node.ops[0], (ast.In, ast.NotIn))
            and isinstance(node.comparators[0], ast.Name)
            and not _is_pinned_table_name(node.comparators[0].id)
        ):
            comparator = node.comparators[0]
            left = node.left
            if isinstance(left, ast.Constant) and isinstance(left.value, str):
                self.found.add((comparator.id, left.value))
            # A `left` that is itself an `ast.Name` (the `key not in envelope` comprehension form,
            # `for key in _REQUIRED_ENVELOPE_KEYS`) is deliberately NOT reported into `unresolved`
            # here: it resolves through `_module_level_constant_string_values`'s separate,
            # module-level pass (category 1), and reporting it here would make the real surface's
            # own `unresolved == []` assertion fail for a read form the collector already covers by
            # a different route. Category 3 -- the one deliberate residual -- and
            # `::test_the_envelope_boundary_membership_reads_resolve_through_a_declared_constant`
            # is the named gate covering it.
        self.generic_visit(node)


def _module_level_constant_string_values(
    tree: ast.Module, in_scope_constants: frozenset[str]
) -> set[str]:
    """Read form 3: a separate, module-level pass over the parsed tree's top-level `Assign` and
    `AnnAssign` statements whose target name is in `in_scope_constants`, extracting every string
    `ast.Constant` anywhere inside the assigned value. Never attempted at the `Compare` node
    itself (`key not in envelope`) -- the field names live in the constant's own definition, not
    at the read site."""
    values: set[str] = set()
    for stmt in tree.body:
        target_ids: set[str] = set()
        value_node: ast.expr | None = None
        if isinstance(stmt, ast.Assign):
            target_ids = {t.id for t in stmt.targets if isinstance(t, ast.Name)}
            value_node = stmt.value
        elif isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name):
            target_ids = {stmt.target.id}
            value_node = stmt.value
        if not target_ids & in_scope_constants or value_node is None:
            continue
        for node in ast.walk(value_node):
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                values.add(node.value)
    return values


def _scan_envelope_field_reads(
    source_text: str,
    in_scope_functions: frozenset[str],
    in_scope_constants: frozenset[str],
) -> tuple[set[tuple[str, str]], list[tuple[str, str]]]:
    """Parse `source_text` -- always a source string, never a path (D10-14: so the non-vacuity
    controls below can drive this exact function over in-memory synthetic sources) -- and return
    `(found, unresolved)`: every `(receiver, key)` pair the visitor and the module-level constant
    pass collect, and every `(receiver, enclosing_function)` pair whose key could not be
    statically resolved."""
    tree = ast.parse(source_text)
    visitor = _EnvelopeFieldReadVisitor(in_scope_functions)
    visitor.visit(tree)
    found = set(visitor.found)
    for key in _module_level_constant_string_values(tree, in_scope_constants):
        found.add(("envelope", key))
    return found, list(visitor.unresolved)


def _boundary_field_read_sets() -> dict[str, tuple[set[tuple[str, str]], list[tuple[str, str]]]]:
    """Module filename -> `(found, unresolved)`, over the real, current source of both modules.
    File surface is `_portfolio_module_files()` -- glob-derived and non-empty-asserted at its own
    source, never a hand-written path list -- read via `path.read_text(encoding="utf-8")`, never
    an import of the module under analysis (T-10-31)."""
    result: dict[str, tuple[set[tuple[str, str]], list[tuple[str, str]]]] = {}
    for path in _portfolio_module_files():
        in_scope_functions = _BOUNDARY_SURFACE_FUNCTIONS.get(path.name, frozenset())
        in_scope_constants = _BOUNDARY_SURFACE_CONSTANTS.get(path.name, frozenset())
        source_text = path.read_text(encoding="utf-8")
        result[path.name] = _scan_envelope_field_reads(
            source_text, in_scope_functions, in_scope_constants
        )
    return result


# ---------------------------------------------------------------------------------------------
# Proving the collector fires (T-10-23/T-10-24/T-10-30, plan 10-03 Task 2). Every offender below
# is a source string built in the test body -- never on disk, never by mutating either real
# module (D10-14).
# ---------------------------------------------------------------------------------------------


def test_the_envelope_boundary_field_read_set_collector_fires_on_every_read_form() -> None:
    """Nine offender legs, one per read form enumerated in `10-RESEARCH.md` section "D10-06
    AST-gate mechanics" plus WR-03's three widened forms (`.pop`, `.setdefault`, a
    string-constant-left membership test), each asserting the specific `(receiver, key)` pair the
    collector must report. Each leg passes an `in_scope_functions` set naming only that leg's own
    function, so scope filtering is exercised on every leg rather than assumed."""
    # Form 1: envelope.get("alpha").
    leg_one_source = "def leg_one(envelope):\n    return envelope.get('alpha')\n"
    found, _ = _scan_envelope_field_reads(leg_one_source, frozenset({"leg_one"}), frozenset())
    assert ("envelope", "alpha") in found, found

    # Form 2: a local's own .get() with a default -- receiver is not literally "envelope".
    leg_two_source = "def leg_two(anchor_status):\n    return anchor_status.get('bravo', False)\n"
    found, _ = _scan_envelope_field_reads(leg_two_source, frozenset({"leg_two"}), frozenset())
    assert ("anchor_status", "bravo") in found, found

    # Form 3: a module-level frozenset constant consumed by `key not in envelope`.
    leg_three_source = (
        "_LEG_THREE_KEYS = frozenset({'charlie', 'delta'})\n\n"
        "def leg_three(envelope):\n"
        "    return any(key not in envelope for key in _LEG_THREE_KEYS)\n"
    )
    found, _ = _scan_envelope_field_reads(
        leg_three_source, frozenset({"leg_three"}), frozenset({"_LEG_THREE_KEYS"})
    )
    assert ("envelope", "charlie") in found, found
    assert ("envelope", "delta") in found, found

    # Form 4: .get() captured at the call site, on a destructured local used afterward.
    leg_four_source = "def leg_four(payload):\n    x = payload.get('echo')\n    return x\n"
    found, _ = _scan_envelope_field_reads(leg_four_source, frozenset({"leg_four"}), frozenset())
    assert ("payload", "echo") in found, found

    # Form 5: a subscript receiver, rendered as the base name plus empty square brackets.
    leg_five_source = "def leg_five(entries):\n    return entries[0].get('foxtrot')\n"
    found, _ = _scan_envelope_field_reads(leg_five_source, frozenset({"leg_five"}), frozenset())
    assert ("entries[]", "foxtrot") in found, found

    # Form 6: direct subscript on a parameter not literally named "envelope".
    leg_six_source = "def leg_six(identity):\n    return identity['golf']\n"
    found, _ = _scan_envelope_field_reads(leg_six_source, frozenset({"leg_six"}), frozenset())
    assert ("identity", "golf") in found, found

    # Form 7 (WR-03 widening): .pop() with a default, the widened _ENVELOPE_READ_METHODS set.
    leg_seven_source = "def leg_seven(envelope):\n    return envelope.pop('india', None)\n"
    found, _ = _scan_envelope_field_reads(leg_seven_source, frozenset({"leg_seven"}), frozenset())
    assert ("envelope", "india") in found, found

    # Form 8 (WR-03 widening): .setdefault(), the widened _ENVELOPE_READ_METHODS set.
    leg_eight_source = "def leg_eight(envelope):\n    return envelope.setdefault('juliett', {})\n"
    found, _ = _scan_envelope_field_reads(leg_eight_source, frozenset({"leg_eight"}), frozenset())
    assert ("envelope", "juliett") in found, found

    # Form 9 (WR-03 widening): a membership test whose left is a string constant --
    # visit_Compare's direct-resolve arm, distinct from the loop-variable-left form the
    # module-level constant pass (category 3) handles.
    leg_nine_source = "def leg_nine(envelope):\n    return 'kilo' in envelope\n"
    found, _ = _scan_envelope_field_reads(leg_nine_source, frozenset({"leg_nine"}), frozenset())
    assert ("envelope", "kilo") in found, found


def test_the_envelope_boundary_field_read_set_collector_reports_a_dynamic_key_rather_than_dropping_it() -> (
    None
):
    """A key that cannot be statically resolved must be reported in `unresolved`, rather than
    dropped from a smaller `found`. Paired with a negative leg: the same source with the dynamic
    keys replaced by string constants yields an empty `unresolved`. A third leg (WR-03 widening)
    covers a nested-subscript receiver -- `envelope["anchor_status"]["reachable_from_ref"]` --
    which `visit_Subscript`'s else-arm now reports rather than silently falling through."""
    dynamic_source = (
        "def dynamic_leg(envelope, prefix, dynamic_key):\n"
        "    fstring_read = envelope.get(f'{prefix}_id')\n"
        "    variable_read = envelope.get(dynamic_key)\n"
        "    return fstring_read, variable_read\n"
    )
    _found, unresolved = _scan_envelope_field_reads(
        dynamic_source, frozenset({"dynamic_leg"}), frozenset()
    )
    assert unresolved, "a dynamically-keyed read must be reported in unresolved, not dropped"
    assert all(enclosing == "dynamic_leg" for _receiver, enclosing in unresolved), unresolved

    static_source = (
        "def dynamic_leg(envelope, prefix, dynamic_key):\n"
        "    fstring_read = envelope.get('prefix_id')\n"
        "    variable_read = envelope.get('dynamic_key_id')\n"
        "    return fstring_read, variable_read\n"
    )
    _, unresolved_static = _scan_envelope_field_reads(
        static_source, frozenset({"dynamic_leg"}), frozenset()
    )
    assert unresolved_static == [], unresolved_static

    nested_subscript_source = (
        "def nested_leg(envelope):\n"
        "    return envelope['anchor_status']['reachable_from_ref']\n"
    )
    _found_nested, unresolved_nested = _scan_envelope_field_reads(
        nested_subscript_source, frozenset({"nested_leg"}), frozenset()
    )
    assert unresolved_nested, (
        f"a nested-subscript receiver must be reported into unresolved, not dropped: "
        f"{unresolved_nested}"
    )


def test_the_envelope_boundary_field_read_set_collector_is_silent_on_a_clean_control() -> None:
    """Two legs. First, an out-of-scope function calling `envelope.get("hotel")` must yield an
    empty `found` -- proving scope filtering is real, not decorative. Second, an in-scope function
    performing only a `len()` call and a bare `return True` must yield an empty `found`, copying
    the closing clean leg of
    `tests/test_portfolio_phase_governance.py::test_the_arithmetic_visitor_fires_on_synthetic_offenders`."""
    out_of_scope_source = "def not_in_scope(envelope):\n    return envelope.get('hotel')\n"
    found, _ = _scan_envelope_field_reads(
        out_of_scope_source, frozenset({"some_other_function"}), frozenset()
    )
    assert found == set(), f"scope filtering failed, found reads outside the in-scope set: {found}"

    clean_source = (
        "def in_scope(stream_cell_values):\n    len(stream_cell_values)\n    return True\n"
    )
    found, _ = _scan_envelope_field_reads(clean_source, frozenset({"in_scope"}), frozenset())
    assert found == set(), f"len() and a bare return must never be reported: {found}"


def test_the_envelope_boundary_membership_reads_resolve_through_a_declared_constant() -> None:
    """The gate for category 3 in `_EnvelopeFieldReadVisitor`'s own docstring -- the collector's
    one deliberate residual. A membership test whose `left` is a loop variable is resolved only
    through `_module_level_constant_string_values`'s declared-constant pass, never through
    `visit_Compare` at the read site itself (`visit_Compare` deliberately does not report this
    shape into `unresolved`, or the real surface's own `unresolved == []` assertion would fail).

    Over each boundary-surface function (never a whole-module walk), every `ast.Compare` with a
    single `In`/`NotIn` op whose non-pinned-table `comparators[0]` is an `ast.Name` must have
    either a string-constant `left` (resolved directly by `visit_Compare`) or a `left` bound as the
    `target` of an enclosing comprehension whose `iter` is a name declared in
    `_BOUNDARY_SURFACE_CONSTANTS`. Asserts the total count of the loop-variable-left form is
    exactly `1` across both modules -- a vacuous scan finding zero must not pass -- and names the
    one it is: `key not in envelope`, iterating `_REQUIRED_ENVELOPE_KEYS`."""
    total_loop_variable_compares = 0
    for path in _portfolio_module_files():
        source_text = path.read_text(encoding="utf-8")
        tree = ast.parse(source_text)
        parents: dict[ast.AST, ast.AST] = {}
        for parent in ast.walk(tree):
            for child in ast.iter_child_nodes(parent):
                parents[child] = parent

        def _enclosing_comprehension_iter_name(
            name_node: ast.Name, parents: dict[ast.AST, ast.AST] = parents
        ) -> str | None:
            current: ast.AST | None = parents.get(name_node)
            while current is not None:
                if isinstance(current, (ast.GeneratorExp, ast.ListComp, ast.SetComp)):
                    for generator in current.generators:
                        target = generator.target
                        if (
                            isinstance(target, ast.Name)
                            and target.id == name_node.id
                            and isinstance(generator.iter, ast.Name)
                        ):
                            return generator.iter.id
                current = parents.get(current)
            return None

        in_scope_constants = _BOUNDARY_SURFACE_CONSTANTS.get(path.name, frozenset())
        function_names = _BOUNDARY_SURFACE_FUNCTIONS.get(path.name, frozenset())
        for def_node in tree.body:
            if not (
                isinstance(def_node, (ast.FunctionDef, ast.AsyncFunctionDef))
                and def_node.name in function_names
            ):
                continue
            for node in ast.walk(def_node):
                if not isinstance(node, ast.Compare):
                    continue
                if len(node.ops) != 1 or not isinstance(node.ops[0], (ast.In, ast.NotIn)):
                    continue
                comparator = node.comparators[0]
                if not isinstance(comparator, ast.Name) or _is_pinned_table_name(comparator.id):
                    continue
                left = node.left
                if isinstance(left, ast.Constant) and isinstance(left.value, str):
                    continue  # resolved directly by visit_Compare -- not this residual
                assert isinstance(left, ast.Name), (
                    f"{path.name}: a non-pinned membership test's left operand is neither a "
                    f"string constant nor a bare Name: {ast.dump(left)}"
                )
                iter_name = _enclosing_comprehension_iter_name(left)
                assert iter_name is not None, (
                    f"{path.name}: {left.id!r} is not bound as a comprehension target over a "
                    f"named iteration constant"
                )
                assert iter_name in in_scope_constants, (
                    f"{path.name}: the membership test's loop variable {left.id!r} iterates "
                    f"{iter_name!r}, which is not declared in _BOUNDARY_SURFACE_CONSTANTS"
                )
                total_loop_variable_compares += 1

    assert total_loop_variable_compares == 1, (
        f"expected exactly one loop-variable-left membership test across the boundary surface "
        f"(the gate's `key not in envelope` form, iterating `_REQUIRED_ENVELOPE_KEYS`); a "
        f"vacuous scan finding zero must not pass. Found {total_loop_variable_compares}"
    )


# ---------------------------------------------------------------------------------------------
# The real-surface equality assertion and its allowlist (plan 10-03 Task 3).
# ---------------------------------------------------------------------------------------------

# Module filename to the frozenset of `(receiver, key)` pairs that module is permitted to read
# and the other is not (D10-06). `portfolio_certification_gate.py`'s single entry is check 4's
# read of the recorded *status value* (`status_entries[0].get("value")`) -- the gate's own B.1
# decision about which statuses block, not a boundary or shape check. D9-03 makes the matrix a
# reporter -- it transcribes the `recorded_state` cell's entry count and field paths without
# forming a view about the value -- so this asymmetry is deliberate and permanent, not a
# divergence awaiting closure. `10-CONTEXT.md`'s domain section states that changing what the
# gate decides is out of scope for this phase. Pinned by two *directional* assertions in
# `test_the_envelope_boundary_field_read_sets_are_equal_across_both_modules` (WR-06's fix, plan
# 10-08 Task 2): `gate_found - matrix_found` must equal exactly this dict's
# `"portfolio_certification_gate.py"` entry, and `matrix_found - gate_found` must equal exactly
# its `"portfolio_coverage_matrix.py"` entry -- so an asymmetry filed under one module's key can
# no longer excuse an asymmetry in the other direction, and an entry that stops being asymmetric
# in its own direction still fails. `_EXPECTED_GATE_FIELD_READS` below is derived from this dict
# rather than duplicating it, so editing the allowlist necessarily moves that constant with it.
_FIELD_SET_ASYMMETRY_ALLOWLIST: Final[dict[str, frozenset[tuple[str, str]]]] = {
    "portfolio_coverage_matrix.py": frozenset(),
    "portfolio_certification_gate.py": frozenset({("status_entries[]", "value")}),
}

# Cross-checked by hand against `10-RESEARCH.md` section "Field-by-Field Read Table" and Task 1's
# own `<verify>` probe output before being written down (D10-06's pinning requirement).
_EXPECTED_MATRIX_FIELD_READS: Final[frozenset[tuple[str, str]]] = frozenset(
    {
        ("envelope", "schema_version"),
        ("envelope", "stream_id"),
        ("envelope", "module"),
        ("envelope", "read_state"),
        ("envelope", "identity"),
        ("envelope", "citations"),
        ("envelope", "stream_recorded_state"),
        ("entry", "field_path"),
        ("envelope", "anchor_status"),
        ("anchor_status", "reachable_from_ref"),
        ("anchor_status", "is_ancestor_of_head"),
        ("entry", "label"),
        ("entry", "presence"),
    }
)

# Derived from `_FIELD_SET_ASYMMETRY_ALLOWLIST` rather than hand-copied (WR-06's fix, plan
# 10-08 Task 2): the matrix's own expected set, plus whatever the gate's allowlist entry says it
# reads that the matrix does not, minus whatever the matrix's own allowlist entry says it reads
# that the gate does not (empty today). The pair `("status_entries[]", "value")` is now written
# down in exactly one place -- the allowlist above -- so editing the allowlist necessarily moves
# this constant with it; it can no longer go stale as a second, uncoupled copy of the same fact.
_EXPECTED_GATE_FIELD_READS: Final[frozenset[tuple[str, str]]] = (
    _EXPECTED_MATRIX_FIELD_READS
    | _FIELD_SET_ASYMMETRY_ALLOWLIST["portfolio_certification_gate.py"]
) - _FIELD_SET_ASYMMETRY_ALLOWLIST["portfolio_coverage_matrix.py"]


def _asymmetric_pairs(
    found_a: set[tuple[str, str]], found_b: set[tuple[str, str]]
) -> set[tuple[str, str]]:
    """The symmetric difference of two field-read sets: every `(receiver, key)` pair read by
    exactly one side. Its only remaining caller (WR-06's fix, plan 10-08 Task 2) is
    `test_the_envelope_boundary_field_read_set_gate_fires_on_an_asymmetric_module_pair` below --
    the real assertion above compares each direction separately against its own allowlist entry
    and no longer calls this helper, since a flattened symmetric difference is exactly the
    property WR-06 found erased direction."""
    return found_a ^ found_b


def test_the_envelope_boundary_field_read_sets_are_equal_across_both_modules() -> None:
    """The D10-06 real-surface gate. T-10-25/T-10-26/T-10-27/T-10-28's enforcing check: the two
    boundary predicates' field-read sets must be equal modulo exactly
    `_FIELD_SET_ASYMMETRY_ALLOWLIST`."""
    module_names = {path.name for path in _portfolio_module_files()}
    assert module_names == {
        "portfolio_coverage_matrix.py",
        "portfolio_certification_gate.py",
    }, f"the derived module surface narrowed or widened: {module_names}"

    assert _BOUNDARY_SURFACE_FUNCTIONS == {
        "portfolio_coverage_matrix.py": frozenset(
            {"_envelope_boundary_ok", "_identity_is_the_five_kind_covering"}
        ),
        "portfolio_certification_gate.py": frozenset(
            {"_certification_refusal_for_stream", "_identity_is_the_five_kind_covering"}
        ),
    }, "the declared boundary-surface function scope drifted from its pinned literal"
    assert _BOUNDARY_SURFACE_CONSTANTS == {
        "portfolio_coverage_matrix.py": frozenset(),
        "portfolio_certification_gate.py": frozenset({"_REQUIRED_ENVELOPE_KEYS"}),
    }, "the declared boundary-surface constant scope drifted from its pinned literal"

    read_sets = _boundary_field_read_sets()
    for name, (_found, unresolved) in read_sets.items():
        assert unresolved == [], (
            f"{name}: unresolvable reads must fail this gate rather than shrink its output: "
            f"{unresolved}"
        )

    matrix_found, _ = read_sets["portfolio_coverage_matrix.py"]
    gate_found, _ = read_sets["portfolio_certification_gate.py"]
    assert matrix_found, "the matrix's found set must be non-empty"
    assert gate_found, "the gate's found set must be non-empty"
    assert matrix_found == _EXPECTED_MATRIX_FIELD_READS, (
        f"the matrix's field-read set drifted from its pinned expectation. "
        f"Newly found: {matrix_found - _EXPECTED_MATRIX_FIELD_READS}; "
        f"missing (pinned but not found): {_EXPECTED_MATRIX_FIELD_READS - matrix_found}"
    )
    assert gate_found == _EXPECTED_GATE_FIELD_READS, (
        f"the gate's field-read set drifted from its pinned expectation. "
        f"Newly found: {gate_found - _EXPECTED_GATE_FIELD_READS}; "
        f"missing (pinned but not found): {_EXPECTED_GATE_FIELD_READS - gate_found}"
    )

    # WR-06's fix: two *directional* assertions replace the single flattened
    # `observed_asymmetry == <the union of every allowlist value>` comparison. The flattened
    # form erased direction --
    # an asymmetry newly appearing in either direction was excused as long as *some* allowlist
    # entry, filed under *either* key, matched it. Each assertion below compares one direction's
    # observed difference against exactly that direction's own allowlist entry, so an asymmetry
    # filed under the gate's key can no longer excuse one that appears in the matrix's direction,
    # or vice versa -- the property the flattened comparison could not express.
    gate_only = gate_found - matrix_found
    matrix_only = matrix_found - gate_found
    assert gate_only == _FIELD_SET_ASYMMETRY_ALLOWLIST["portfolio_certification_gate.py"], (
        f"the gate-direction asymmetry drifted from its own allowlist entry. "
        f"Newly asymmetric (not on the allowlist): "
        f"{gate_only - _FIELD_SET_ASYMMETRY_ALLOWLIST['portfolio_certification_gate.py']}; "
        f"allowlisted pairs no longer asymmetric (the entry has become unnecessary): "
        f"{_FIELD_SET_ASYMMETRY_ALLOWLIST['portfolio_certification_gate.py'] - gate_only}"
    )
    assert matrix_only == _FIELD_SET_ASYMMETRY_ALLOWLIST["portfolio_coverage_matrix.py"], (
        f"the matrix-direction asymmetry drifted from its own allowlist entry. "
        f"Newly asymmetric (not on the allowlist): "
        f"{matrix_only - _FIELD_SET_ASYMMETRY_ALLOWLIST['portfolio_coverage_matrix.py']}; "
        f"allowlisted pairs no longer asymmetric (the entry has become unnecessary): "
        f"{_FIELD_SET_ASYMMETRY_ALLOWLIST['portfolio_coverage_matrix.py'] - matrix_only}"
    )


def test_the_envelope_boundary_field_read_set_gate_fires_on_an_asymmetric_module_pair() -> None:
    """D10-13/D10-14's mandatory non-vacuity control for the equality assertion itself. Two
    in-memory synthetic module sources: a matched pair whose in-scope functions read the same
    three fields, and an asymmetric pair where one reads an extra field (the gate-direction leg).
    A third leg proves the allowlist works as intended by emulating
    `_FIELD_SET_ASYMMETRY_ALLOWLIST`'s own shape: a frozenset supplied as the allowlisted
    difference. A fourth, wrong-direction leg (WR-06's fix, plan 10-08 Task 2) proves the
    directional comparison itself: an asymmetry appearing in the *matrix*'s direction is not
    excused by a synthetic allowlist entry filed under the *gate*'s key -- the property the old
    flattened symmetric-difference comparison could not express. Never touches either real
    module; never writes a file."""
    matched_a_source = (
        "def f(envelope):\n"
        "    return envelope.get('one'), envelope.get('two'), envelope.get('three')\n"
    )
    matched_b_source = (
        "def g(envelope):\n"
        "    return envelope.get('one'), envelope.get('two'), envelope.get('three')\n"
    )
    found_a, _ = _scan_envelope_field_reads(matched_a_source, frozenset({"f"}), frozenset())
    found_b, _ = _scan_envelope_field_reads(matched_b_source, frozenset({"g"}), frozenset())
    assert (
        _asymmetric_pairs(found_a, found_b) == set()
    ), "non-vacuity control failed: a matched pair must yield an empty symmetric difference"

    asymmetric_b_source = (
        "def g(envelope):\n"
        "    return (\n"
        "        envelope.get('one'), envelope.get('two'), envelope.get('three'),\n"
        "        envelope.get('four'),\n"
        "    )\n"
    )
    found_b_asymmetric, _ = _scan_envelope_field_reads(
        asymmetric_b_source, frozenset({"g"}), frozenset()
    )
    diff = _asymmetric_pairs(found_a, found_b_asymmetric)
    assert diff == {("envelope", "four")}, (
        f"non-vacuity control failed: an asymmetric pair must yield exactly the extra pair, "
        f"got {diff}"
    )

    synthetic_allowlisted_diff: frozenset[tuple[str, str]] = frozenset({("envelope", "four")})
    assert diff == synthetic_allowlisted_diff, (
        "non-vacuity control failed: supplying the extra pair as an allowlist entry must make "
        f"the real assertion's own comparison agree (observed={diff}, "
        f"allowlist={synthetic_allowlisted_diff})"
    )

    # Wrong-direction leg: the *first* source (standing in for the matrix) now reads an extra
    # field the second (standing in for the gate) does not -- the asymmetry has flipped
    # direction relative to the leg above. A synthetic allowlist filed under the *gate*'s key
    # must not excuse it: the matrix-direction difference is non-empty, and is not equal to
    # (i.e. not excused by) an allowlist entry filed under the wrong key. This is exactly WR-06's
    # defect inverted into a control -- the old flattened comparison would have accepted this
    # allowlist as excusing the observed asymmetry, since it only checked the union.
    asymmetric_a_source = (
        "def f(envelope):\n"
        "    return (\n"
        "        envelope.get('one'), envelope.get('two'), envelope.get('three'),\n"
        "        envelope.get('five'),\n"
        "    )\n"
    )
    found_a_asymmetric, _ = _scan_envelope_field_reads(
        asymmetric_a_source, frozenset({"f"}), frozenset()
    )
    matrix_direction_diff = found_a_asymmetric - found_b
    gate_direction_diff = found_b - found_a_asymmetric
    synthetic_gate_side_allowlist: frozenset[tuple[str, str]] = frozenset()
    assert matrix_direction_diff == {("envelope", "five")}, (
        f"non-vacuity control failed: the matrix-direction leg must yield exactly the extra "
        f"pair, got {matrix_direction_diff}"
    )
    assert matrix_direction_diff != synthetic_gate_side_allowlist, (
        "non-vacuity control failed: a matrix-direction asymmetry must NOT be excused by an "
        "allowlist entry filed under the gate's key -- the property the flattened comparison "
        "could not express"
    )
    assert gate_direction_diff == synthetic_gate_side_allowlist, (
        f"non-vacuity control failed: the gate-direction leg of this pair must be empty, got "
        f"{gate_direction_diff}"
    )


# ---------------------------------------------------------------------------------------------
# CR-03's fix (10-06-PLAN.md). The AST field-set gate's scope declaration
# (`_BOUNDARY_SURFACE_FUNCTIONS`) previously covered only functions literally named in it; a
# module-level helper called from either boundary predicate but not itself declared was invisible
# to the field-read collector, while the module docstring above claimed the opposite. This section
# pins the declared scope equal to an independently-derived call-graph closure from the two named
# entry points, and proves the derivation can fire against four synthetic offenders, none on disk
# (D10-14).
# ---------------------------------------------------------------------------------------------


def test_the_envelope_boundary_surface_scope_equals_the_entry_point_call_closure() -> None:
    """CR-03's own fix. `_BOUNDARY_SURFACE_FUNCTIONS` must equal, per module, the call-graph
    closure independently derived from `_BOUNDARY_ENTRY_POINTS` -- equality, not `<=`, so an
    undeclared helper (T-10-60) and a stale declaration (T-10-61) both turn this red. The
    derivation's own blind spots are bounded by two named call-form allowlists (T-10-62): every
    `ast.Call` inside the closure must be an allowlisted builtin, an allowlisted dict/set method,
    or itself a module-level def already in the closure."""
    for path in _portfolio_module_files():
        source_text = path.read_text(encoding="utf-8")
        tree = ast.parse(source_text)
        roots = _BOUNDARY_ENTRY_POINTS[path.name]
        closure = _called_names_within(tree, roots)
        declared = _BOUNDARY_SURFACE_FUNCTIONS[path.name]

        assert closure == declared, (
            f"{path.name}: the declared boundary surface disagrees with the entry-point call "
            f"closure. Undeclared but reachable (T-10-60): {closure - declared}; declared but no "
            f"longer reachable (T-10-61): {declared - closure}"
        )
        assert closure, f"{path.name}: the derived closure must not be vacuously empty"

        name_call_ids, attribute_call_attrs, other_call_shapes = _boundary_closure_call_forms(
            tree, closure
        )
        unfollowed_name_calls = name_call_ids - closure
        assert unfollowed_name_calls <= _BOUNDARY_CLOSURE_ALLOWED_BUILTINS, (
            f"{path.name}: a Name-call inside the boundary closure is neither a closure member "
            f"nor an allowlisted builtin: "
            f"{unfollowed_name_calls - _BOUNDARY_CLOSURE_ALLOWED_BUILTINS}"
        )
        assert attribute_call_attrs <= _BOUNDARY_CLOSURE_ALLOWED_METHODS, (
            f"{path.name}: an Attribute-call inside the boundary closure is not on the "
            f"allowlisted-methods list: {attribute_call_attrs - _BOUNDARY_CLOSURE_ALLOWED_METHODS}"
        )
        assert other_call_shapes == [], (
            f"{path.name}: a call form inside the boundary closure is neither an allowlisted "
            f"builtin, an allowlisted method, nor a module-level def: {other_call_shapes}"
        )


def test_the_envelope_boundary_surface_scope_derivation_fires_on_an_undeclared_helper() -> None:
    """D10-14's mandatory non-vacuity control for the equality assertion above: four legs, every
    source a string built in this test's body and parsed with `ast.parse` -- no file written,
    neither real module touched."""
    # Leg 1 -- undeclared helper (CR-03's own reproduction, inverted into a control). A helper
    # called from the entry point but never declared must be visible to the closure derivation,
    # so the exact comparison the real assertion performs would fail here.
    undeclared_helper_source = (
        "def _new_helper(envelope):\n"
        "    return isinstance(envelope.get('cross_stream_assertions'), list)\n"
        "\n"
        "def _envelope_boundary_ok(envelope, expected_stream_id):\n"
        "    return _new_helper(envelope)\n"
    )
    undeclared_tree = ast.parse(undeclared_helper_source)
    undeclared_closure = _called_names_within(undeclared_tree, frozenset({"_envelope_boundary_ok"}))
    assert undeclared_closure == frozenset({"_envelope_boundary_ok", "_new_helper"}), (
        "non-vacuity control failed: the undeclared helper must be reachable from the entry point"
    )
    synthetic_declared = frozenset({"_envelope_boundary_ok"})
    assert undeclared_closure != synthetic_declared, (
        "non-vacuity control failed: the real assertion's == comparison must fail against an "
        "undeclared helper, exactly the CR-03 defect this test inverts into a control"
    )

    # Leg 2 -- stale declaration. A name declared as part of the surface but no longer reachable
    # from the entry point must also make the equality comparison fail -- a subset (`<=`)
    # assertion would not catch this direction.
    stale_declaration_source = (
        "def _envelope_boundary_ok(envelope, expected_stream_id):\n"
        "    return isinstance(envelope, dict)\n"
        "\n"
        "def _orphan_helper(envelope):\n"
        "    return len(envelope)\n"
    )
    stale_tree = ast.parse(stale_declaration_source)
    stale_closure = _called_names_within(stale_tree, frozenset({"_envelope_boundary_ok"}))
    assert stale_closure == frozenset({"_envelope_boundary_ok"}), (
        "non-vacuity control failed: an uncalled module-level def must not be swept into the "
        "closure"
    )
    synthetic_stale_declared = frozenset({"_envelope_boundary_ok", "_orphan_helper"})
    assert stale_closure != synthetic_stale_declared, (
        "non-vacuity control failed: the real assertion's == comparison must fail against a "
        "stale declaration that has outlived its reason (T-10-61)"
    )

    # Leg 3 -- matched pair (clean control). The real surface's own shape: the entry point calls
    # exactly one declared helper. Proves the derivation reports agreement when agreement is real,
    # so legs 1 and 2's failures are not carried by an always-fails detector.
    matched_pair_source = (
        "def _envelope_boundary_ok(envelope, expected_stream_id):\n"
        "    return _identity_is_the_five_kind_covering(envelope.get('identity'))\n"
        "\n"
        "def _identity_is_the_five_kind_covering(identity):\n"
        "    return isinstance(identity, list)\n"
    )
    matched_tree = ast.parse(matched_pair_source)
    matched_closure = _called_names_within(matched_tree, frozenset({"_envelope_boundary_ok"}))
    assert matched_closure == frozenset(
        {"_envelope_boundary_ok", "_identity_is_the_five_kind_covering"}
    ), (
        "non-vacuity control failed: a matched entry-point/helper pair must derive to exactly "
        "both names, the real surface's own shape"
    )

    # Leg 4 -- a call form outside the allowlists. `helpers.read(envelope)` (an Attribute call
    # whose attr is not on the allowed-methods list) and `sorted(envelope)` (a Name call not on
    # the allowed-builtins list) must both be reported by `_boundary_closure_call_forms`, proving
    # the real assertion's allowlist checks (2) and (3) would fail on this source.
    unallowlisted_call_source = (
        "def _envelope_boundary_ok(envelope, expected_stream_id):\n"
        "    helpers.read(envelope)\n"
        "    return sorted(envelope)\n"
    )
    unallowlisted_tree = ast.parse(unallowlisted_call_source)
    unallowlisted_closure = _called_names_within(
        unallowlisted_tree, frozenset({"_envelope_boundary_ok"})
    )
    name_call_ids, attribute_call_attrs, _other = _boundary_closure_call_forms(
        unallowlisted_tree, unallowlisted_closure
    )
    assert "read" in attribute_call_attrs and "read" not in _BOUNDARY_CLOSURE_ALLOWED_METHODS, (
        "non-vacuity control failed: an unallowlisted Attribute-call attr must be reported"
    )
    assert "sorted" in name_call_ids and "sorted" not in _BOUNDARY_CLOSURE_ALLOWED_BUILTINS, (
        "non-vacuity control failed: an unallowlisted Name-call id must be reported"
    )


# ---------------------------------------------------------------------------------------------
# Check-4 unreachability legs (D10-09/D10-10/D10-11, plan 10-04). BOUNDARY-02: the arm is
# unreachable for ruby and cpp3, and that unreachability is *enforced* rather than contained by
# two `==` pins and a comment -- verifier W-2's complaint (09-VERIFICATION.md). D10-09 is a
# decline, not a deferral: BLOCKING_RECORDED_STATUS keeps `()` for ruby and cpp3, and nothing
# below opens a route to populate them -- see the module docstring's D9-09 paragraph and
# `portfolio_certification_gate.BLOCKING_RECORDED_STATUS`'s own comment for why.
# ---------------------------------------------------------------------------------------------


# The constant's value equals its own name (the D-16 discipline `portfolio_certification_gate.py`
# follows for every `CERTIFICATION_*` reason code -- see that module's own comment above
# `CERTIFICATION_ENVELOPE_MALFORMED`). That is exactly why a route written as the bare string
# literal `"CERTIFICATION_STREAM_BLOCKED"` must be matched too, not only the `ast.Name` form:
# nothing about the runtime value distinguishes the two (WR-02(b), 10-REVIEW.md).
_BLOCKED_RETURN_VALUE_NAMES: Final[frozenset[str]] = frozenset({"CERTIFICATION_STREAM_BLOCKED"})


def _blocked_return_sites(source_text: str) -> list[dict[str, bool]]:
    """Parse `source_text` -- always a source string, never a path (D10-14) -- and return one
    record per `ast.Return` whose value matches `_BLOCKED_RETURN_VALUE_NAMES` by *value*, not by
    node shape: a bare `ast.Name` whose `id` is in that set, or an `ast.Constant` whose `value` is
    in that set. Each record is `{"guard_mentions_blocking_recorded_status": bool,
    "in_then_branch": bool}`, in AST-walk order.

    The guard flag walks the return's nearest enclosing `ast.If`'s own `test` expression for an
    `ast.Name` whose id is `BLOCKING_RECORDED_STATUS`. `"in_then_branch"` is `True` only when the
    return node sits somewhere under that same enclosing `ast.If`'s `body` (its `then` arm) rather
    than its `orelse`; it is `False` when there is no enclosing `if` at all -- computed by walking
    every statement of `if_node.body` with `ast.walk` and testing node identity against the return.

    Together the two flags close WR-02(a): a branch-inverted guard
    (`if status in BLOCKING_RECORDED_STATUS.get(sid, ()): pass else: return
    CERTIFICATION_STREAM_BLOCKED`) still mentions `BLOCKING_RECORDED_STATUS` in its guard's test,
    exactly as the real, correctly-guarded route does, but sits in the `else` arm -- the shape a
    mention-only check cannot distinguish, and `in_then_branch` does.

    The claim this function's callers build is bounded to returns inside
    `_certification_refusal_for_stream`, the only function that can produce the code; see
    `::test_the_envelope_boundary_check_4_refusal_returns_only_pinned_reason_constants` for the
    separate, structural exclusion that rules out an alias or an index into
    `CERTIFICATION_REASON_CODES` reaching this predicate at all -- those two forms cannot be
    matched here by widening the value comparison, because the value at the return site (a local
    variable, a subscript expression) is not itself `CERTIFICATION_STREAM_BLOCKED`'s own name or
    string value at the AST level."""
    tree = ast.parse(source_text)
    parents: dict[ast.AST, ast.AST] = {}
    for parent in ast.walk(tree):
        for child in ast.iter_child_nodes(parent):
            parents[child] = parent

    def _nearest_enclosing_if(node: ast.AST) -> ast.If | None:
        current: ast.AST | None = parents.get(node)
        while current is not None:
            if isinstance(current, ast.If):
                return current
            current = parents.get(current)
        return None

    def _guard_mentions_blocking_recorded_status(if_node: ast.If) -> bool:
        return any(
            isinstance(sub, ast.Name) and sub.id == "BLOCKING_RECORDED_STATUS"
            for sub in ast.walk(if_node.test)
        )

    def _in_then_branch(return_node: ast.Return, if_node: ast.If) -> bool:
        return any(
            sub is return_node for statement in if_node.body for sub in ast.walk(statement)
        )

    def _is_blocked_return_value(value: ast.expr | None) -> bool:
        if isinstance(value, ast.Name):
            return value.id in _BLOCKED_RETURN_VALUE_NAMES
        if isinstance(value, ast.Constant):
            return value.value in _BLOCKED_RETURN_VALUE_NAMES
        return False

    records: list[dict[str, bool]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Return) and _is_blocked_return_value(node.value):
            enclosing_if = _nearest_enclosing_if(node)
            records.append(
                {
                    "guard_mentions_blocking_recorded_status": (
                        enclosing_if is not None
                        and _guard_mentions_blocking_recorded_status(enclosing_if)
                    ),
                    "in_then_branch": (
                        enclosing_if is not None and _in_then_branch(node, enclosing_if)
                    ),
                }
            )
    return records


def test_the_envelope_boundary_check_4_arm_is_structurally_unreachable_for_ruby_and_cpp3() -> None:
    """W-2's complaint (09-VERIFICATION.md `:312-314`), discharged: with a synthetically durable
    anchor, ruby returned no refusal for `CERTIFIED`/`BLOCKED`/`FAILED`/`expired` alike, and the
    only thing standing between that arm and reachability was "two `==` pins and a comment". Four
    assertions now jointly carry the claim, and it is bounded to returns inside
    `_certification_refusal_for_stream` -- the only function that can produce the code: the
    return-form exclusion
    (`::test_the_envelope_boundary_check_4_refusal_returns_only_pinned_reason_constants`, which
    rules out an alias or an index into `CERTIFICATION_REASON_CODES` reaching this predicate at
    all), the value match over both `ast.Name` and string-`ast.Constant` return forms in
    `_blocked_return_sites`, the single-site count below, and the then-branch membership check
    (`in_then_branch`) that excludes a branch-inverted guard.
    """
    # 1. Pin the whole table by `==`, not two per-stream `== ()` comparisons: populating a tuple,
    # adding a fourth stream, or removing aa4's entry all fail visibly.
    assert gate.BLOCKING_RECORDED_STATUS == {"aa4": ("expired",), "ruby": (), "cpp3": ()}

    # 2. Every stream in STREAM_IDS has an explicit entry -- the table covers the whole portfolio,
    # so an absent key falling through to `.get(..., ())`'s own default is never mistaken for a
    # deliberate empty tuple.
    assert set(STREAM_IDS) <= gate.BLOCKING_RECORDED_STATUS.keys(), (
        "every stream must carry an explicit BLOCKING_RECORDED_STATUS entry -- an absent key "
        "falling through to .get(..., ())'s default must never be mistaken for a deliberate "
        "empty tuple"
    )

    # 3. The single-route structural claim, read through the same derived module surface D10-06's
    # collector uses -- never a hand-written path.
    gate_path = next(
        path
        for path in _portfolio_module_files()
        if path.name == "portfolio_certification_gate.py"
    )
    source_text = gate_path.read_text(encoding="utf-8")
    sites = _blocked_return_sites(source_text)
    assert len(sites) == 1, (
        f"expected exactly one route to CERTIFICATION_STREAM_BLOCKED in "
        f"{gate_path.name}, found {len(sites)} -- a second route would mean the empty tuples "
        f"pinned above no longer imply unreachability for ruby and cpp3"
    )
    assert sites[0]["guard_mentions_blocking_recorded_status"], (
        f"the single route to CERTIFICATION_STREAM_BLOCKED in {gate_path.name} must be guarded "
        f"by BLOCKING_RECORDED_STATUS"
    )
    assert sites[0]["in_then_branch"] is True, (
        f"the single route to CERTIFICATION_STREAM_BLOCKED in {gate_path.name} must sit in the "
        f"guard's then-branch, not its else -- a branch-inverted guard (`if status in "
        f"BLOCKING_RECORDED_STATUS.get(sid, ()): pass else: return CERTIFICATION_STREAM_BLOCKED`) "
        f"fires exactly when the status is *not* blocking, which for ruby and cpp3 is always"
    )


def test_the_envelope_boundary_check_4_refusal_returns_only_pinned_reason_constants() -> None:
    """The structural exclusion `_blocked_return_sites`' own docstring cites: it rules out
    WR-02(b)'s three unmatched return forms. A local alias (`code = CERTIFICATION_STREAM_BLOCKED;
    return code`) fails because `code` is not a reason-constant name; an index (`return
    CERTIFICATION_REASON_CODES[3]`) fails because the returned value is an `ast.Subscript`, not a
    bare `ast.Name`; the bare string literal is caught separately, by `_blocked_return_sites`' own
    widened value match, not by this test. Reads the gate module through `_portfolio_module_files()`
    -- never a hand-written path -- locates the module-level `_certification_refusal_for_stream`
    def, and requires every `ast.Return` inside it to return either a pinned reason-constant name
    (derived from `gate.CERTIFICATION_REASON_CODES`, never hand-typed here) or `None`. The `>= 6`
    count guards against a refactor that deletes returns making this pass vacuously."""
    gate_path = next(
        path
        for path in _portfolio_module_files()
        if path.name == "portfolio_certification_gate.py"
    )
    source_text = gate_path.read_text(encoding="utf-8")
    tree = ast.parse(source_text)
    reason_constant_names = frozenset(gate.CERTIFICATION_REASON_CODES)
    assert len(reason_constant_names) == 5, reason_constant_names

    refusal_def = next(
        stmt
        for stmt in tree.body
        if isinstance(stmt, ast.FunctionDef) and stmt.name == "_certification_refusal_for_stream"
    )
    returns = [node for node in ast.walk(refusal_def) if isinstance(node, ast.Return)]
    assert len(returns) >= 6, (
        f"expected at least 6 returns in {refusal_def.name}, found {len(returns)} -- a refactor "
        f"that deletes returns must not make this pass vacuously"
    )
    for node in returns:
        value = node.value
        is_pinned_name = isinstance(value, ast.Name) and value.id in reason_constant_names
        is_none_constant = isinstance(value, ast.Constant) and value.value is None
        assert is_pinned_name or is_none_constant, (
            f"a return in {refusal_def.name} is neither a pinned reason-constant name nor "
            f"`None`: {ast.dump(value) if value is not None else 'bare return'}"
        )


def test_the_envelope_boundary_check_4_single_route_detector_fires_on_a_synthetic_second_route() -> (
    None
):
    """Mandatory non-vacuity control (CLAUDE.md's threat-model rule) for `_blocked_return_sites`.
    Six legs, every source built as a string in this test's own body (D10-14) -- never on disk,
    never by mutating the real gate module."""
    # Leg 1: two distinct `return CERTIFICATION_STREAM_BLOCKED` sites. A second route added to the
    # real module later must fail Test 1's count rather than pass unnoticed.
    two_route_source = (
        "BLOCKING_RECORDED_STATUS = {'aa4': ('expired',)}\n"
        "CERTIFICATION_STREAM_BLOCKED = 'CERTIFICATION_STREAM_BLOCKED'\n\n"
        "def _refusal(status, stream_id):\n"
        "    if status in BLOCKING_RECORDED_STATUS.get(stream_id, ()):\n"
        "        return CERTIFICATION_STREAM_BLOCKED\n"
        "    if status == 'synthetic_second_route':\n"
        "        return CERTIFICATION_STREAM_BLOCKED\n"
        "    return None\n"
    )
    two_route_sites = _blocked_return_sites(two_route_source)
    assert len(two_route_sites) == 2, (
        "non-vacuity control failed: a synthetic source with two distinct return sites must be "
        f"reported as 2, got {len(two_route_sites)}"
    )

    # Leg 2: one return site, guarded by an `if` that does not mention BLOCKING_RECORDED_STATUS.
    # This is the leg that matters most -- a count-only check would pass a rewritten guard, since
    # the count stays at 1.
    rewritten_guard_source = (
        "CERTIFICATION_STREAM_BLOCKED = 'CERTIFICATION_STREAM_BLOCKED'\n\n"
        "def _refusal(status):\n"
        "    if status == 'some_other_condition':\n"
        "        return CERTIFICATION_STREAM_BLOCKED\n"
        "    return None\n"
    )
    rewritten_guard_sites = _blocked_return_sites(rewritten_guard_source)
    assert len(rewritten_guard_sites) == 1, rewritten_guard_sites
    assert rewritten_guard_sites[0]["guard_mentions_blocking_recorded_status"] is False, (
        "non-vacuity control failed: a route reachable through some other condition must be "
        "caught even when the count stays at 1"
    )

    # Leg 3 (clean control): a source that never returns the code, despite the constant's name
    # appearing in it as a plain assignment target -- proving the helper matches on the `Return`
    # node's shape, never on the constant's mere textual presence.
    clean_source = (
        "CERTIFICATION_STREAM_BLOCKED = 'CERTIFICATION_STREAM_BLOCKED'\n\n"
        "def _refusal(status):\n"
        "    return None\n"
    )
    clean_sites = _blocked_return_sites(clean_source)
    assert clean_sites == [], (
        f"non-vacuity control failed: a source that never returns the code must report zero "
        f"sites, got {clean_sites}"
    )

    # Leg 4 (inverted guard): the exact shape WR-02(a) measured as passing both old assertions --
    # the return sits in the guard's else-arm, firing exactly when the status is *not* blocking.
    inverted_guard_source = (
        "BLOCKING_RECORDED_STATUS = {'aa4': ('expired',)}\n"
        "CERTIFICATION_STREAM_BLOCKED = 'CERTIFICATION_STREAM_BLOCKED'\n\n"
        "def _refusal(status, stream_id):\n"
        "    if status in BLOCKING_RECORDED_STATUS.get(stream_id, ()):\n"
        "        pass\n"
        "    else:\n"
        "        return CERTIFICATION_STREAM_BLOCKED\n"
        "    return None\n"
    )
    inverted_guard_sites = _blocked_return_sites(inverted_guard_source)
    assert len(inverted_guard_sites) == 1, inverted_guard_sites
    assert inverted_guard_sites[0]["guard_mentions_blocking_recorded_status"] is True, (
        "non-vacuity control failed: the inverted guard still mentions "
        "BLOCKING_RECORDED_STATUS, which is exactly why a mention-only check cannot "
        "distinguish it"
    )
    assert inverted_guard_sites[0]["in_then_branch"] is False, (
        "non-vacuity control failed: the leg WR-02(a) measured as passing both old assertions "
        "must now fail the then-branch membership check -- the return sits in the else-arm, "
        "firing exactly when the status is *not* blocking, which for ruby and cpp3 is always"
    )

    # Leg 5 (string-literal return): the shipped, pre-widening detector matched only a bare
    # ast.Name and measured zero sites for this source (WR-02(b)); the value match over
    # ast.Constant now catches it.
    string_literal_source = (
        "def _refusal(status):\n"
        "    if status == 'blocked_token':\n"
        "        return \"CERTIFICATION_STREAM_BLOCKED\"\n"
        "    return None\n"
    )
    string_literal_sites = _blocked_return_sites(string_literal_source)
    assert len(string_literal_sites) == 1, (
        f"non-vacuity control failed: the shipped detector measured 0 sites for a bare "
        f"string-literal return; the widened value match must report 1, got "
        f"{len(string_literal_sites)}"
    )

    # Leg 6 (alias and index forms): _blocked_return_sites reports 0 sites for both -- proving the
    # exclusion gate
    # (::test_the_envelope_boundary_check_4_refusal_returns_only_pinned_reason_constants), not the
    # site counter, is what covers these two forms. The return-form predicate below (mirroring
    # that test's own classification) independently confirms both returns classify as non-pinned.
    alias_and_index_source = (
        "CERTIFICATION_STREAM_BLOCKED = 'CERTIFICATION_STREAM_BLOCKED'\n"
        "CERTIFICATION_REASON_CODES = ('OTHER_A', 'OTHER_B', 'OTHER_C', "
        "CERTIFICATION_STREAM_BLOCKED)\n\n"
        "def _refusal_alias(status):\n"
        "    code = CERTIFICATION_STREAM_BLOCKED\n"
        "    return code\n\n"
        "def _refusal_index(status):\n"
        "    return CERTIFICATION_REASON_CODES[3]\n"
    )
    alias_and_index_sites = _blocked_return_sites(alias_and_index_source)
    assert alias_and_index_sites == [], (
        f"non-vacuity control failed: the site counter must report 0 for both the alias and the "
        f"index form -- the exclusion gate covers these, not the site counter -- got "
        f"{alias_and_index_sites}"
    )
    synthetic_pinned_names = frozenset(
        {"OTHER_A", "OTHER_B", "OTHER_C", "CERTIFICATION_STREAM_BLOCKED"}
    )
    alias_and_index_tree = ast.parse(alias_and_index_source)
    alias_def = next(
        stmt
        for stmt in alias_and_index_tree.body
        if isinstance(stmt, ast.FunctionDef) and stmt.name == "_refusal_alias"
    )
    index_def = next(
        stmt
        for stmt in alias_and_index_tree.body
        if isinstance(stmt, ast.FunctionDef) and stmt.name == "_refusal_index"
    )
    alias_return_value = next(
        node.value for node in ast.walk(alias_def) if isinstance(node, ast.Return)
    )
    index_return_value = next(
        node.value for node in ast.walk(index_def) if isinstance(node, ast.Return)
    )
    assert not (
        isinstance(alias_return_value, ast.Name)
        and alias_return_value.id in synthetic_pinned_names
    ), "non-vacuity control failed: the return-form predicate must classify the alias as non-pinned"
    assert not isinstance(index_return_value, ast.Name), (
        "non-vacuity control failed: the return-form predicate must classify the index return as "
        "non-pinned -- it is not even a bare ast.Name"
    )


# ---------------------------------------------------------------------------------------------
# The driven companion (D10-10's driven leg, plan 10-04 Task 2). A structural assertion with no
# driven companion is precisely the shape W-2 already calls inadequate. Both tests build envelopes
# from `_boundary_base_envelope`, replacing only the `stream_recorded_state` status entry's
# `value`, so exactly one thing differs per case.
# ---------------------------------------------------------------------------------------------


def test_the_envelope_boundary_check_4_arm_still_fires_for_aa4_on_its_blocking_status() -> None:
    """The non-vacuity companion D10-10's structural leg requires. This is also the positive
    assertion that keeps `CERTIFICATION_STREAM_BLOCKED` off
    `tests/test_portfolio_phase_governance.py::
    test_every_declared_certification_code_is_driven_by_a_positive_assertion`'s negative-only
    list, now that this file names the code."""
    envelope = _boundary_base_envelope("aa4")
    envelope["stream_recorded_state"][0]["value"] = "expired"
    assert (
        _certification_refusal_for_stream(envelope, "aa4") == gate.CERTIFICATION_STREAM_BLOCKED
    ), "aa4's own blocking status must still fire check 4 -- the unreachability pinned above is a property of the table, not of a broken check"


@pytest.mark.parametrize(
    ("stream_id", "recorded_status"),
    [
        (stream_id, recorded_status)
        for stream_id in ("ruby", "cpp3")
        for recorded_status in ("CERTIFIED", "expired", "BLOCKED", "FAILED")
    ],
    ids=[
        f"{stream_id}__{recorded_status}"
        for stream_id in ("ruby", "cpp3")
        for recorded_status in ("CERTIFIED", "expired", "BLOCKED", "FAILED")
    ],
)
def test_the_envelope_boundary_check_4_arm_does_not_fire_for_ruby_or_cpp3_on_any_recorded_status(
    stream_id: str, recorded_status: str
) -> None:
    """D10-09's declined repair, recorded as an enforced property. The arm is unreachable for
    ruby and cpp3 by design: making it reachable was considered and declined, because ruby's real
    recorded status token is `CERTIFIED` and carrying it in production source would defeat the
    D9-05 sweep BOUNDARY-02 forbids weakening (see `10-CONTEXT.md` D10-09, and the module
    docstring's own D9-09 paragraph). The four values are exactly the set W-2 measured
    (09-VERIFICATION.md `:312-314`). `is None` rather than merely "not
    CERTIFICATION_STREAM_BLOCKED" is the stronger and correct assertion here: the base envelope is
    otherwise clean, so any refusal at all would mean something other than check 4 fired."""
    envelope = _boundary_base_envelope(stream_id)
    envelope["stream_recorded_state"][0]["value"] = recorded_status
    assert _certification_refusal_for_stream(envelope, stream_id) is None, (
        f"{stream_id} recorded as {recorded_status!r} must not refuse -- check 4's arm is "
        f"unreachable for ruby and cpp3 by design (D10-09), and any refusal here would mean some "
        f"other check fired on an otherwise-clean envelope"
    )


# ---------------------------------------------------------------------------------------------
# D10-11's three-legged "sweep not weakened" regression (plan 10-04 Task 3). D9-05's verdict-token
# sweep is what forced BLOCKING_RECORDED_STATUS's empty tuples in the first place; this test pins
# it three ways so the repair above cannot have been bought by quietly weakening that sweep. Copy
# and scope (D10-07): everything here is imported from tests/test_portfolio_phase_governance.py --
# a *read*, permitted by D10-07 -- and nothing is added to that file
# (git diff --quiet -- tests/test_portfolio_phase_governance.py, asserted in this task's own
# <verify>).
# ---------------------------------------------------------------------------------------------

_ENVELOPE_BOUNDARY_REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]


def test_the_envelope_boundary_verdict_sweep_is_not_weakened() -> None:
    """D10-11's three legs, all pinned by one collected test."""
    # Leg (a) -- the tokens. Each fragment tuple pinned by `==`, then the assembly function's
    # output pinned as the concatenation of its own fragments -- so a fragment split rewritten to
    # assemble a *different*, harmless token is caught. A `==` pin on the fragments alone would
    # not catch a changed assembly function.
    assert _VERDICT_TOKEN_ONE_FRAGMENTS == ("PA", "SS")
    assert _VERDICT_TOKEN_TWO_FRAGMENTS == ("FA", "IL")
    assert _VERDICT_TOKEN_THREE_FRAGMENTS == ("AP", "PROV", "ED")
    assert _VERDICT_TOKEN_FOUR_FRAGMENTS == ("CER", "TIFI", "ED")

    assembled = _assembled_verdict_tokens()
    assert len(assembled) == 4, f"expected exactly four assembled verdict tokens, got {assembled}"
    assert assembled[0] == "".join(_VERDICT_TOKEN_ONE_FRAGMENTS)
    assert assembled[1] == "".join(_VERDICT_TOKEN_TWO_FRAGMENTS)
    assert assembled[2] == "".join(_VERDICT_TOKEN_THREE_FRAGMENTS)
    assert assembled[3] == "".join(_VERDICT_TOKEN_FOUR_FRAGMENTS)

    # Leg (b) -- the file-surface derivation. The new leg, and the point of D10-11: a sweep is
    # weakened as easily by narrowing its scope as by editing its tokens, and only this leg
    # catches that. An independently-derived oracle (a second, locally-written glob call) is
    # compared against the imported functions' own output, so the pin does not compare a
    # function's output to itself and trivially agree.
    oracle_module_names = {
        path.name
        for path in _ENVELOPE_BOUNDARY_REPO_ROOT.joinpath("src", "hayes_verify").glob(
            "portfolio_*.py"
        )
    }
    oracle_schema_names = {
        path.name
        for path in _ENVELOPE_BOUNDARY_REPO_ROOT.joinpath("schemas").glob("portfolio_*.json")
    }

    module_files = _portfolio_module_files()
    schema_files = _portfolio_schema_files()
    module_names = {path.name for path in module_files}
    schema_names = {path.name for path in schema_files}

    assert module_names == oracle_module_names, (
        f"the imported module-surface derivation ({module_names}) disagreed with an "
        f"independently-derived oracle glob ({oracle_module_names})"
    )
    assert schema_names == oracle_schema_names, (
        f"the imported schema-surface derivation ({schema_names}) disagreed with an "
        f"independently-derived oracle glob ({oracle_schema_names})"
    )

    assert module_names == {
        "portfolio_coverage_matrix.py",
        "portfolio_certification_gate.py",
    }, f"the module-surface derivation narrowed or widened: {module_names}"
    # Measured 2026-09-03 (this plan's own <measured_corrections_to_research>): the glob is
    # "portfolio_*.json", rooted at schemas/ -- the stream-envelope schema's own filename does
    # not match that pattern, so this derivation names two schemas, not the three
    # 10-RESEARCH.md originally claimed.
    assert schema_names == {
        "portfolio_certification_outcome.schema.json",
        "portfolio_coverage_matrix.schema.json",
    }, f"the schema-surface derivation narrowed or widened: {schema_names}"

    assert all(
        path.suffix == ".py" and path.parent.name == "hayes_verify" for path in module_files
    ), "every module-derivation path must be a .py file rooted at .../src/hayes_verify"
    assert all(
        path.suffix == ".json" and path.parent.name == "schemas" for path in schema_files
    ), "every schema-derivation path must be a .json file rooted at .../schemas"

    assert module_files, "the module-surface derivation must be non-empty"
    assert schema_files, "the schema-surface derivation must be non-empty"

    # Leg (c) -- the sweep still fires. Copies
    # test_the_verdict_token_detector_can_actually_fire's paired shape: a synthetic offender
    # containing all four assembled tokens, and a clean control containing none.
    synthetic_offender = (
        f"synthetic control sentence: the first check reported {assembled[0]}, the second "
        f"reported {assembled[1]}, a reviewer marked it {assembled[2]}, and the record now "
        f"reads {assembled[3]}."
    )
    assert _contains_a_verdict_token(synthetic_offender), (
        "non-vacuity control failed: the detector did not fire against a synthetic string built "
        "to contain every one of the four assembled verdict tokens"
    )
    synthetic_control = "this synthetic control sentence contains none of the scanned tokens."
    assert not _contains_a_verdict_token(synthetic_control), (
        "non-vacuity control failed: the detector fired against a synthetic string built to "
        "contain none of the four assembled verdict tokens"
    )

    # The real sweep, driven: every file from both derivations must contain none of the four
    # assembled tokens. This is what makes legs (a) and (b) load-bearing rather than decorative --
    # without it, the test would pin the sweep's definition without ever exercising it.
    offenders: dict[str, list[str]] = {}
    for path in (*module_files, *schema_files):
        text = path.read_text(encoding="utf-8")
        hits = [token for token in assembled if token in text]
        if hits:
            offenders[str(path)] = hits
    assert not offenders, f"verdict token(s) found in the swept surface: {offenders}"


# --- Plan 10-05/10-08: the decision-record citation-resolution gate (T-10-46/T-10-47/CR-04) -
#
# `10-BOUNDARY-DECISIONS.md` (D10-12) names shipped test functions as the enforcing check for
# each row -- most carry the `test_the_envelope_boundary_...` identifier, but three (10-REVIEW.md
# CR-04) live in a different file and carry no such prefix. A document naming a gate nobody wrote
# reads exactly like one naming a gate that exists -- Phase 1 shipped three such rows (CLAUDE.md
# § Threat models). This section makes that rule executable for a *document*, not just for a
# module: every `test_`-prefixed identifier is extracted, real module stems named in prose
# (e.g. "`test_portfolio_certification_gate`") are subtracted using a set derived from the
# `tests/` directory's own glob -- never hand-written -- so a bare filename is not mistaken for a
# cited function, and every remaining name is resolved against the union of the two files named in
# `_CITATION_SOURCE_FILES`. Four non-vacuity legs prove: an invented prefixed name is reported
# unresolved; a real prefixed name is not; an invented *unprefixed* name is still extracted and
# reported unresolved (proving the widening from the old prefixed-only regex is real); and a
# stem-versus-function pair in one synthetic document discriminates correctly (the function name
# is kept, the module stem is dropped). 10-REVIEW.md CR-04 is the finding this replaces.

_CITATION_SOURCE_FILES: Final[tuple[Path, ...]] = (
    Path(__file__).resolve(),
    _PHASE_9_GATE_TEST_FILE,
)
# Why exactly these two: the decision record's 12 measured citations (this plan's own
# <measured_facts> block) resolve entirely within them -- 9 in this file, 3 in
# `_PHASE_9_GATE_TEST_FILE`. A third file would be added the day a citation needs it, not
# pre-emptively; this tuple is the single place that day's edit would touch.


def _test_module_stems() -> frozenset[str]:
    """Every real `tests/test_*.py` module stem, derived from the tree rather than hand-written
    -- the "derive from a glob, assert it non-empty" discipline `_portfolio_module_files()`
    already uses. A bare module name mentioned in the decision record's prose (e.g. this test
    file's own stem, named as the file containing the gate itself) must not be mistaken for a
    cited test function."""
    stems = frozenset(p.stem for p in _ENVELOPE_BOUNDARY_REPO_ROOT.joinpath("tests").glob("test_*.py"))
    assert stems, "test module stem derivation found nothing -- vacuous derivation"
    return stems


def _cited_test_names(document_text: str, module_stems: frozenset[str]) -> frozenset[str]:
    """Every `test_[a-z0-9_]+` identifier named in `document_text`, regardless of how many times
    a given name repeats, minus `module_stems` -- so a bare module filename mentioned in prose is
    not mistaken for a cited test function. `module_stems` is always derived from the real
    `tests/` directory (`_test_module_stems()`), never hand-written."""
    raw = frozenset(re.findall(r"\btest_[a-z0-9_]+", document_text))
    return raw - module_stems


def _collected_test_function_names(source_text: str) -> frozenset[str]:
    """Every top-level `def test_...`/`async def test_...` name in `source_text`, found by
    parsing the AST rather than by grepping for the substring `def test_` -- which would also
    match a `test_` name mentioned inside a string literal or a comment."""
    tree = ast.parse(source_text)
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith(
            "test_"
        ):
            names.add(node.name)
    return frozenset(names)


def test_the_envelope_boundary_decision_record_cites_only_tests_that_exist() -> None:
    """T-10-46/T-10-47/CR-04's enforcing check. Locates `10-BOUNDARY-DECISIONS.md` by a path
    derived from `_ENVELOPE_BOUNDARY_REPO_ROOT` and asserts it exists -- ROADMAP criterion 1's
    'written down' depends on it, so its absence is a test failure, not a silent gap. Derives the
    real module-stem set, extracts every `test_`-prefixed identifier the document names minus
    those stems, and asserts the extracted set is non-empty and carries at least 12 names -- a
    regression that narrows the regex back to the `test_the_envelope_boundary_`-only subset fails
    on the count alone (T-10-85: never an equality pin on the total). Asserts the three names
    CR-04 measured as invisible are present by name, that at least 3 cited names do not carry the
    `test_the_envelope_boundary_` prefix (proving the widening is real and cannot be silently
    reverted), and that the cited set and the stem set are disjoint. Collects every top-level
    `test_` function name from the union of `_CITATION_SOURCE_FILES`, then asserts every name the
    document cites resolves against that union, naming any that do not. The four in-body legs
    below are D10-14's mandatory non-vacuity controls."""
    decision_record_path = _ENVELOPE_BOUNDARY_REPO_ROOT.joinpath(
        ".planning",
        "phases",
        "10-envelope-boundary-agreement",
        "10-BOUNDARY-DECISIONS.md",
    )
    assert decision_record_path.is_file(), (
        f"the decision record does not exist at {decision_record_path} -- ROADMAP § Phase 10 "
        f"criterion 1's 'written down' is undischarged"
    )
    document_text = decision_record_path.read_text(encoding="utf-8")

    stems = _test_module_stems()
    assert len(stems) >= 3, f"expected at least 3 real test module stems, found {len(stems)}"

    cited = _cited_test_names(document_text, stems)
    assert cited, (
        "extracted zero test citations from the decision record -- a vacuous extraction would "
        "let this gate pass over an empty or renamed document"
    )
    assert len(cited) >= 12, (
        f"expected at least 12 distinct test citations (measured 2026-09-04), found "
        f"{len(cited)}: {sorted(cited)} -- a regression narrowing the regex back to the "
        f"`test_the_envelope_boundary_`-only subset must fail on this count alone"
    )

    cr_04_names = frozenset(
        {
            "test_the_gate_accepts_a_synthetic_fully_clean_stream",
            "test_the_gate_refuses_the_real_portfolio_as_measured",
            "test_the_non_refusing_arm_is_reachable_at_all",
        }
    )
    assert cr_04_names <= cited, (
        f"CR-04's three unprefixed, cross-file citations must be extracted: missing "
        f"{cr_04_names - cited}"
    )

    unprefixed = {name for name in cited if not name.startswith("test_the_envelope_boundary_")}
    assert len(unprefixed) >= 3, (
        f"expected at least 3 cited names outside the `test_the_envelope_boundary_` prefix, "
        f"found {len(unprefixed)}: {sorted(unprefixed)} -- the widening from the old prefixed "
        f"regex must not be silently reverted"
    )

    assert stems & cited == frozenset(), (
        f"a module stem was not correctly excluded from the cited set: {stems & cited}"
    )

    collected = frozenset().union(
        *(
            _collected_test_function_names(path.read_text(encoding="utf-8"))
            for path in _CITATION_SOURCE_FILES
        )
    )
    assert collected, (
        "collected zero test_ functions from `_CITATION_SOURCE_FILES` -- the collector itself "
        "is broken"
    )

    unresolved = cited - collected
    assert not unresolved, (
        f"the decision record cites test name(s) that do not resolve to a collected test across "
        f"{[str(p) for p in _CITATION_SOURCE_FILES]}: {sorted(unresolved)}"
    )

    # Non-vacuity leg 1: a synthetic document citing an invented, prefixed name must be reported
    # unresolved -- the detector must actually be able to fire, not merely never have fired yet.
    invented_name = "test_the_envelope_boundary_this_name_was_never_shipped_anywhere"
    synthetic_offender = f"this synthetic record cites `{invented_name}` as its enforcing check."
    offender_cited = _cited_test_names(synthetic_offender, stems)
    assert offender_cited == frozenset({invented_name}), offender_cited
    offender_unresolved = offender_cited - collected
    assert offender_unresolved == frozenset({invented_name}), (
        "non-vacuity control failed: an invented citation was not reported as unresolved -- the "
        f"detector cannot fire (got {offender_unresolved})"
    )

    # Non-vacuity leg 2: a synthetic document citing a real, shipped name must not be reported --
    # the detector must not fire on a name that genuinely resolves, or it would be useless noise.
    real_name = "test_the_envelope_boundary_predicates_both_accept_a_clean_envelope"
    assert real_name in collected, f"{real_name} must itself be a real, shipped test in this file"
    synthetic_clean = f"this synthetic record cites `{real_name}`, which genuinely exists."
    clean_cited = _cited_test_names(synthetic_clean, stems)
    clean_unresolved = clean_cited - collected
    assert clean_unresolved == frozenset(), (
        "non-vacuity control failed: a real, shipped citation was reported as unresolved "
        f"(got {clean_unresolved})"
    )

    # Non-vacuity leg 3: an invented *unprefixed* name must still be extracted and reported
    # unresolved -- without this leg, the widening from the prefixed-only regex to `\btest_`
    # would itself be unproven (a narrower regex would also correctly ignore an invented name).
    invented_unprefixed = "test_the_gate_this_name_was_never_shipped_anywhere"
    synthetic_unprefixed_offender = (
        f"this synthetic record cites `{invented_unprefixed}` as its enforcing check."
    )
    unprefixed_cited = _cited_test_names(synthetic_unprefixed_offender, stems)
    assert unprefixed_cited == frozenset({invented_unprefixed}), unprefixed_cited
    unprefixed_unresolved = unprefixed_cited - collected
    assert unprefixed_unresolved == frozenset({invented_unprefixed}), (
        "non-vacuity control failed: an invented unprefixed citation was not reported as "
        f"unresolved -- the widening cannot fire (got {unprefixed_unresolved})"
    )

    # Non-vacuity leg 4: a document naming both a real cross-file function and the module stem
    # it lives in must yield a cited set containing the function name and not the stem --
    # proving the stem exclusion discriminates rather than over-reaching.
    stem_and_function = (
        "tests/test_portfolio_certification_gate.py::"
        "test_the_gate_refuses_the_real_portfolio_as_measured"
    )
    stem_and_function_cited = _cited_test_names(stem_and_function, stems)
    assert "test_the_gate_refuses_the_real_portfolio_as_measured" in stem_and_function_cited, (
        stem_and_function_cited
    )
    assert "test_portfolio_certification_gate" not in stem_and_function_cited, (
        stem_and_function_cited
    )


# --- Plan 10-10: the line-citation ban and the module-symbol resolution gate (WR-04) --------
#
# Eighteen line-number cross-citations between the two portfolio modules and their test files
# (plus this decision record) went stale mid-phase -- Phase 10's own insertions moved the lines
# some of them had been written against, several invalidated by a *later* plan in this same phase
# (10-10-PLAN.md's own <measured_facts>, measured against the shipped tree). This repository
# treats a citation as load-bearing, and the section above builds an executable gate for
# *test-name* citations; this section builds the analogous gate for the *line-number* shape
# (banning it outright) and the *module-symbol* shape Task 1 converted all eighteen sites to
# (resolving each one against the real module). CLAUDE.md § Threat models: a claim can be made
# structurally true instead of periodically re-verified.

_CITATION_SCANNED_FILES: Final[tuple[Path, ...]] = (
    _ENVELOPE_BOUNDARY_REPO_ROOT.joinpath("src", "hayes_verify", "portfolio_coverage_matrix.py"),
    _ENVELOPE_BOUNDARY_REPO_ROOT.joinpath(
        "src", "hayes_verify", "portfolio_certification_gate.py"
    ),
    _PHASE_9_GATE_TEST_FILE,
    Path(__file__).resolve(),
    _ENVELOPE_BOUNDARY_REPO_ROOT.joinpath(
        ".planning", "phases", "10-envelope-boundary-agreement", "10-BOUNDARY-DECISIONS.md"
    ),
)


def _line_citation_pattern() -> re.Pattern[str]:
    """Compiled fresh per call rather than memoised at import time -- five short files, cheap to
    scan, and a caller need not know about caching. Matches `<module-or-test-stem>.py:<digits>`,
    the exact shape all eighteen stale citations this plan converts carried. The pattern's own
    source contains the substring `.py:` immediately followed by `\\d+` (a regex escape, not a
    digit), so this file scanning itself never matches its own pattern definition."""
    return re.compile(
        r"\b(?:portfolio_coverage_matrix|portfolio_certification_gate|test_portfolio_[a-z0-9_]+)"
        r"\.py:\d+"
    )


def test_the_envelope_boundary_cross_module_citations_name_a_symbol_not_a_line() -> None:
    """WR-04's enforcing check. A line-number cross-citation reads exactly like an accurate one
    right up until the next insertion moves the line it names out from under it -- this phase's
    own eighteen stale citations (10-10-PLAN.md's `<measured_facts>`) are the measured proof.
    Scans every file in `_CITATION_SCANNED_FILES` for `_line_citation_pattern()` and asserts zero
    matches, naming any offender as `(file, line number)` only -- the assertion message must never
    itself embed a worked citation, or this gate would report itself the next time it runs."""
    pattern = _line_citation_pattern()
    offenders: list[tuple[str, int]] = []
    for path in _CITATION_SCANNED_FILES:
        assert path.is_file(), (
            f"expected {path} to exist -- a rename must not silently empty the scanned surface"
        )
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if pattern.search(line):
                offenders.append((path.name, line_number))
    assert not offenders, f"line-number cross-citation(s) found: {offenders}"

    # Non-vacuity leg 1 (D10-14): the pattern must be proven able to fire before it is trusted to
    # report zero matches. Built by concatenating fragments at run time -- never one contiguous
    # literal -- purely so this gate's own offender fixture does not trip its own pattern on a
    # future re-run (mirroring D9-08's fragment-assembly technique one section above; no
    # production source is involved, only a synthetic string this leg builds and discards).
    offender_fragments = ("portfolio_coverage_matrix", ".py", ":", "42")
    synthetic_offender_line = "".join(offender_fragments)
    assert pattern.search(synthetic_offender_line), (
        "non-vacuity control failed: the line-citation pattern did not fire against a synthetic "
        "string built to contain exactly the banned shape"
    )

    # Non-vacuity leg 2: a symbol-form citation -- the replacement shape Task 1 converted all
    # eighteen sites to -- must not match, or this gate would reject the very citations it exists
    # to require.
    symbol_fragments = ("portfolio_coverage_matrix", ".", "_envelope_boundary_ok")
    synthetic_symbol_line = "".join(symbol_fragments)
    assert not pattern.search(synthetic_symbol_line), (
        "non-vacuity control failed: the line-citation pattern fired against a symbol-form "
        "citation, which must be permitted"
    )


def _module_level_names(source_text: str) -> frozenset[str]:
    """Every module-level `FunctionDef`/`AsyncFunctionDef`/`ClassDef` name, plus every
    `Assign`/`AnnAssign` target `Name`, from `source_text`'s own top-level statements -- read by
    parsing the AST directly, never by importing the module: the two portfolio modules' exact
    `{__future__, typing}` import-closure purity must not be exercised merely to check a
    citation."""
    tree = ast.parse(source_text)
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
        elif isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    names.add(target.id)
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            names.add(node.target.id)
    return frozenset(names)


# `(?!py\b)` excludes the bare-filename mention `portfolio_coverage_matrix.py` (no digits, no
# further symbol) that appears throughout both modules' own docstrings -- without it, every one of
# those mentions would capture the meaningless symbol `py` and be reported unresolved. It does not
# exclude `portfolio_coverage_matrix.schema.json`, whose captured symbol is `schema`, not `py` --
# that false positive (measured in three places across this scanned surface) is instead caught by
# the immediately-following-`.json`-or-`.py` check inside the test below.
_MODULE_SYMBOL_CITATION_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"\bportfolio_(coverage_matrix|certification_gate)\.(?!py\b)([A-Za-z_][A-Za-z0-9_]*)"
)


def test_the_envelope_boundary_cited_module_symbols_all_resolve() -> None:
    """T-10-A1's enforcing check, one namespace over from the test-name citation gate above: every
    `portfolio_coverage_matrix.<symbol>` / `portfolio_certification_gate.<symbol>` citation across
    `_CITATION_SCANNED_FILES` must name a real module-level definition, read from that module's
    own source via `_portfolio_module_files()` (never by importing it). Skips any match
    immediately followed by `.json` or `.py` -- the `portfolio_coverage_matrix.schema.json`
    filename shape matches the naive pattern and is not a symbol citation. Asserts the total
    resolved-citation count is at least 12, so this gate cannot pass over a surface from which
    Task 1's symbol conversions were removed wholesale."""
    module_paths = {path.stem: path for path in _portfolio_module_files()}
    assert {"portfolio_coverage_matrix", "portfolio_certification_gate"} <= set(module_paths), (
        f"expected both portfolio modules in _portfolio_module_files(), found "
        f"{sorted(module_paths)}"
    )
    module_level_names = {
        stem: _module_level_names(path.read_text(encoding="utf-8"))
        for stem, path in module_paths.items()
    }

    resolved_count = 0
    skipped_count = 0
    unresolved: list[tuple[str, str]] = []
    for path in _CITATION_SCANNED_FILES:
        assert path.is_file(), (
            f"expected {path} to exist -- a rename must not silently empty the scanned surface"
        )
        text = path.read_text(encoding="utf-8")
        for match in _MODULE_SYMBOL_CITATION_PATTERN.finditer(text):
            tail = text[match.end() : match.end() + 5]
            if tail.startswith((".json", ".py")):
                skipped_count += 1
                continue
            module_stem = f"portfolio_{match.group(1)}"
            symbol = match.group(2)
            if symbol in module_level_names[module_stem]:
                resolved_count += 1
            else:
                unresolved.append((path.name, f"{module_stem}.{symbol}"))

    assert not unresolved, f"cited module symbol(s) do not resolve: {unresolved}"
    assert resolved_count >= 12, (
        f"expected at least 12 resolved module-symbol citations across "
        f"{[p.name for p in _CITATION_SCANNED_FILES]}, found {resolved_count} -- a regression "
        f"emptying Task 1's symbol conversions must fail on this count alone"
    )

    # Non-vacuity leg 1 (D10-14): an invented symbol, assembled from fragments at run time for the
    # same self-inclusion reason `_line_citation_pattern`'s own legs give, must be reported
    # unresolved.
    invented_fragments = ("portfolio_coverage_matrix", ".", "_this_symbol_was_never_shipped")
    invented_line = "".join(invented_fragments)
    invented_matches = list(_MODULE_SYMBOL_CITATION_PATTERN.finditer(invented_line))
    assert len(invented_matches) == 1, invented_matches
    invented_symbol = invented_matches[0].group(2)
    assert invented_symbol not in module_level_names["portfolio_coverage_matrix"], (
        "non-vacuity control failed: the invented symbol must not already exist"
    )

    # Non-vacuity leg 2: a real symbol -- the module-level predicate name each module actually
    # defines -- must resolve.
    assert "_envelope_boundary_ok" in module_level_names["portfolio_coverage_matrix"]
    assert "_certification_refusal_for_stream" in module_level_names["portfolio_certification_gate"]

    # Non-vacuity leg 3: a `.schema.json` filename string must be skipped, proving the exclusion
    # is deliberate rather than accidental.
    schema_json_line = "portfolio_coverage_matrix.schema.json"
    schema_matches = [
        match
        for match in _MODULE_SYMBOL_CITATION_PATTERN.finditer(schema_json_line)
        if not schema_json_line[match.end() : match.end() + 5].startswith((".json", ".py"))
    ]
    assert not schema_matches, (
        f"non-vacuity control failed: the .schema.json filename shape must be skipped entirely, "
        f"got {schema_matches}"
    )
