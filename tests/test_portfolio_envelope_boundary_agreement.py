"""Phase 10's single new test file (D10-07). Closes v2.0 audit GAP-1 and verifier W-2:
`portfolio_coverage_matrix._envelope_boundary_ok` and
`portfolio_certification_gate._certification_refusal_for_stream` must reach the same
accept/refuse verdict on every envelope field either one reads, and that agreement is proven
by a test rather than asserted in prose (BOUNDARY-01/02/03).

**What this file holds, and when.** This plan (10-01) adds the 8x5 degradation table, the
agreement harness that drives both boundary predicates over one envelope, the clean-envelope
control, and the harness's own non-vacuity control -- and records the pre-fix RED this plan's
own SUMMARY carries verbatim. Plan 10-02 turns that RED green by extending both production
modules under D10-01's strict-union rule. Plan 10-03 adds the AST field-set gate (D10-06) to
this same file. Plan 10-04 adds the check-4 unreachability legs (D10-09/D10-10) and the
verdict-sweep-not-weakened regression (D10-11). Neither later section exists yet; do not expect
`field_set`, `unreachab`, `sweep`, or `surface` selectors to collect anything from this plan.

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
from pathlib import Path
from typing import Any, Final

import pytest
from test_portfolio_certification_gate import _durable_anchor, _status_entry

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
    and the gate did too (any reason code)."""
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
# Test 3 -- the harness non-vacuity control (D10-13/D10-14). An empty-set assertion over a
# broken harness passes exactly as loudly as over a genuinely agreeing pair, so the harness is
# first proven able to report a disagreement before it is trusted to assert an agreement over
# the real predicates. Every offender below is built in this test's own body -- no `tmp_path`,
# no file on disk, and neither real module is ever mutated.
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
# Test 5 -- the fixture-coverage gate (T-10-16, plan 10-02 Task 3). D10-16 named three sites in
# tests/test_portfolio_certification_gate.py whose clean-envelope dict literals needed repair once
# the gate started reading `identity`/`citations`. This gate keeps that three-site scope enforced
# rather than remembered: a sixth clean-envelope literal appearing later without `identity`/
# `citations` fails here rather than silently reintroducing the fixture gap D10-16 closed.
# ---------------------------------------------------------------------------------------------

_PHASE_9_GATE_TEST_FILE: Final[Path] = Path(__file__).resolve().with_name(
    "test_portfolio_certification_gate.py"
)


def _dict_literal_string_keys(node: ast.Dict) -> set[str]:
    """The set of string-constant keys a `ast.Dict` node's literal carries at its top level."""
    return {
        key.value
        for key in node.keys
        if isinstance(key, ast.Constant) and isinstance(key.value, str)
    }


def _schema_version_dict_literals(source_text: str) -> list[ast.Dict]:
    """Parse `source_text` and return every `ast.Dict` node whose literal keys include the string
    constant `"schema_version"` -- the envelope-shaped dict literals this gate is scoped to."""
    tree = ast.parse(source_text)
    return [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Dict) and "schema_version" in _dict_literal_string_keys(node)
    ]


def test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_the_phase_nine_gate_file() -> (
    None
):
    """AST-walks `tests/test_portfolio_certification_gate.py` for every dict literal carrying a
    `"schema_version"` key, requires each to also carry `"identity"` and `"citations"`, and pins
    the literal count at exactly 5 (D10-16's three-site repair: `_clean_envelope`,
    `test_the_gate_accepts_a_synthetic_fully_clean_stream`,
    `test_the_non_refusing_arm_is_reachable_at_all`'s three literals)."""
    source_text = _PHASE_9_GATE_TEST_FILE.read_text(encoding="utf-8")
    literals = _schema_version_dict_literals(source_text)
    assert len(literals) == 5, (
        f"expected exactly 5 schema_version-carrying dict literals in "
        f"{_PHASE_9_GATE_TEST_FILE.name}, found {len(literals)} -- a sixth appeared unrepaired "
        f"or one of the original five was removed"
    )
    offenders = [
        node for node in literals if not {"identity", "citations"} <= _dict_literal_string_keys(node)
    ]
    assert not offenders, (
        f"{len(offenders)} of {len(literals)} schema_version-carrying dict literals in "
        f"{_PHASE_9_GATE_TEST_FILE.name} are missing 'identity' and/or 'citations'"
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
    assert not {"identity", "citations"} <= _dict_literal_string_keys(offender_literals[0]), (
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
    assert {"identity", "citations"} <= _dict_literal_string_keys(clean_literals[0]), (
        "non-vacuity control failed: the detector fired on a synthetic literal that already "
        "carries identity and citations"
    )
