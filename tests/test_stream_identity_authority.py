"""Behavioural fixture suite for `hayes_verify.stream_identity_authority`, IDENT-03's authority
predicate (D8-10 through D8-13).

**The fixture-only ruling (`<planner_ruling>`, PLAN 08-06), restated here so it lives with the
tests rather than only in a planning document.**

Measured this session: RB6G18's record carries exactly one cross-stream assertion; CPP3's record
declares none; AA4's record declares none. So only the Ruby arm has a live failing input against
real data. Fabricating a cross-stream assertion into any stream's record to manufacture a second
one is forbidden and would be a D7-11 violation.

Fixture-only arms are acceptable for CPP3 and AA4 because the asymmetry is a true property of
those records rather than a gap in this phase's work, and because the alternative is either
fabrication or leaving two thirds of the predicate untested. The acceptance is conditional on
three things, all of which this file implements:

1. **The Ruby arm is live.** The canonical refusal is driven against the real Ruby envelope built
   through the real provider against the real object store. No fixture stands in for it.
2. **Each fixture-only arm is proven capable of firing.** Every fixture-driven refusal is observed
   red against a deliberately permissive test-local variant of the predicate -- one that skips the
   declared-versus-derived comparison entirely -- so the arm's capacity to refuse is measured, not
   assumed.
3. **The absence of live inputs is itself asserted, not narrated.** A test asserts that the real
   CPP3 and AA4 envelopes carry an empty `cross_stream_assertions` list. The claim "no live input
   exists for these two arms" therefore turns red the day either stream starts declaring one,
   rather than sitting in a plan document as prose nobody re-checks.

Condition 3 is the one that converts this ruling from an excuse into a monitored fact, and it is
the reason this ruling is acceptable at all.

Follows the no-shared-pytest-fixture-file, no-package-init convention (D-20): every helper below
is module-local. No field value from any stream's record is written into this file beyond the one
RB6G18 assertion D8-12 requires this suite to drive live -- in particular nothing from
`review_authorization.approver`.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from test_aa4_suite_offline import _import_targets
from test_stream_portfolio_reader import _derived_reason_prefix

from hayes_verify import stream_adapter_aa4, stream_adapter_cpp3, stream_adapter_ruby
from hayes_verify.stream_git_object_provider import StreamObjectSnapshotProvider
from hayes_verify.stream_identity_authority import (
    CLAIM_AUTHORITY_STREAM_UNKNOWN,
    CLAIM_DECLARED_AUTHORITY_DIVERGES_FROM_DERIVED,
    CLAIM_ENVELOPE_AUTHORITY_UNDERIVABLE,
    CLAIM_RESTS_ON_ANOTHER_STREAMS_ASSERTION,
    MODULE_NAME_BY_STREAM,
    REASON_PREFIX_BY_STREAM,
    STREAM_IDS,
    Claim,
    Verdict,
    derive_authority_stream,
    evaluate_claim,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = REPO_ROOT / "schemas" / "stream_manifest.json"


def _manifest_data() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8-sig"))


def _fixture_envelope(
    *,
    stream_id: str,
    module_name: str,
    reasons: tuple[str, ...] = (),
    primary_reason: str | None = None,
    cross_stream_assertions: tuple[dict, ...] = (),
) -> dict:
    """A minimal envelope shape carrying only the fields `derive_authority_stream` and
    `evaluate_claim` ever read -- deliberately not a full schema-conformant envelope, since this
    predicate is testable without git, a provider, or the object store (D8-13)."""
    return {
        "stream_id": stream_id,
        "module": module_name,
        "reasons": [{"code": code} for code in reasons],
        "primary_reason": primary_reason,
        "cross_stream_assertions": list(cross_stream_assertions),
    }


def _real_seam(stream_module, *, citations: tuple = ()):
    """Wraps the real `StreamObjectSnapshotProvider` and injects the two manifest-pinned anchor
    fields the provider itself cannot derive -- the same shape
    `tests/test_stream_adapter_{aa4,ruby,cpp3}.py::_real_seam` each build, copied here rather than
    imported across test files."""
    provider = StreamObjectSnapshotProvider(
        stream_id=stream_module.STREAM_ID,
        commit=stream_module.PINNED_COMMIT,
        artifact_paths=stream_module.ARTIFACT_PATHS,
        citations=citations,
    )
    manifest_anchor = _manifest_data()["streams"][stream_module.STREAM_ID]["anchor"]

    def _seam() -> dict:
        snapshot = provider()
        anchor = dict(snapshot["anchor"])
        anchor["anchoring_worktree"] = manifest_anchor["anchoring_worktree"]
        anchor["anchoring_worktree_measured_utc"] = manifest_anchor["measured_utc"]
        snapshot["anchor"] = anchor
        return snapshot

    return _seam


def _real_aa4_envelope() -> dict:
    return stream_adapter_aa4.build_aa4_stream_envelope(
        snapshot_seam=_real_seam(stream_adapter_aa4)
    )


def _real_cpp3_envelope() -> dict:
    return stream_adapter_cpp3.build_cpp3_stream_envelope(
        snapshot_seam=_real_seam(stream_adapter_cpp3, citations=stream_adapter_cpp3.CITATIONS)
    )


def _real_ruby_envelope() -> dict:
    return stream_adapter_ruby.build_ruby_stream_envelope(
        snapshot_seam=_real_seam(stream_adapter_ruby, citations=stream_adapter_ruby.CITATIONS)
    )


def _evaluate_claim_permissive(claim: Claim) -> Verdict:
    """Condition 2 of the ruling above, made executable: a test-local variant of `evaluate_claim`
    that performs checks 1 and 2 (declared stream is known; envelope authority is derivable) but
    skips the declared-versus-derived comparison entirely -- both its generic form (check 4) and
    its named substitution special case (check 3), since check 3 is itself a specific instance of
    the same underlying comparison ordered first for legibility. Never trusted as a predicate
    itself; used only to prove that a refusal under test comes from that comparison and not from
    something incidental to the input."""
    if claim.declared_authority_stream not in STREAM_IDS:
        return Verdict(
            upheld=False,
            reason=CLAIM_AUTHORITY_STREAM_UNKNOWN,
            derived_authority_stream=None,
            detail={},
        )
    derived_stream = derive_authority_stream(claim.sourced_envelope)
    if derived_stream is None:
        return Verdict(
            upheld=False,
            reason=CLAIM_ENVELOPE_AUTHORITY_UNDERIVABLE,
            derived_authority_stream=None,
            detail={},
        )
    return Verdict(upheld=True, reason=None, derived_authority_stream=derived_stream, detail={})


# ---- Table cross-checks (T-8-50) ---------------------------------------------------------------


def test_the_stream_tables_match_the_adapters():
    """The module's three duplicated tables (`STREAM_IDS`, `MODULE_NAME_BY_STREAM`,
    `REASON_PREFIX_BY_STREAM`) equal the three adapters' own constants by equality -- the same
    duplicate-then-cross-check discipline `PINNED_COMMIT`/`ARTIFACT_PATHS` already carry.

    D11-03 leg 3: `REASON_PREFIX_BY_STREAM`'s leg was `startswith`-only until this change: a
    per-code totality check rather than an equality pin against the table. It is now pinned by
    `==` to the same `::_derived_reason_prefix` (tests/test_stream_portfolio_reader.py, plan 11-01)
    the reader module's own prefix table is pinned against, so a change to the derivation moves
    every pin at once. This is a deliberate *strengthening* of a Phase 8 test -- not a widening to
    accommodate new work -- because CONTROL-01's criterion is "not merely present, but equal", and
    11-08's decision record discloses this strengthening as such. The non-vacuity control this pin
    inherits from the shared derivation is
    `tests/test_stream_portfolio_reader.py::test_the_prefix_derivation_fires_on_a_mutated_adapter_reason_code`.
    The cross-stream non-membership loop below is retained unchanged: it asserts a different
    property (no adapter's codes start with another stream's prefix) that equality does not
    imply."""
    adapters = {
        stream_adapter_aa4.STREAM_ID: stream_adapter_aa4,
        stream_adapter_ruby.STREAM_ID: stream_adapter_ruby,
        stream_adapter_cpp3.STREAM_ID: stream_adapter_cpp3,
    }
    assert set(STREAM_IDS) == set(adapters)
    assert MODULE_NAME_BY_STREAM == {
        stream_id: adapter.MODULE_NAME for stream_id, adapter in adapters.items()
    }
    assert REASON_PREFIX_BY_STREAM == {
        stream_id: _derived_reason_prefix(adapter.PRIMARY_REASON_PRECEDENCE)
        for stream_id, adapter in adapters.items()
    }

    for stream_id, adapter in adapters.items():
        for other_stream_id, other_prefix in REASON_PREFIX_BY_STREAM.items():
            if other_stream_id == stream_id:
                continue
            assert not any(
                code.startswith(other_prefix) for code in adapter.PRIMARY_REASON_PRECEDENCE
            )


# ---- Envelope-authority derivation (T-8-46) -----------------------------------------------------


@pytest.mark.parametrize(
    "envelope",
    [
        pytest.param(
            _fixture_envelope(stream_id="aa4", module_name=stream_adapter_ruby.MODULE_NAME),
            id="module_names_a_different_stream_than_stream_id",
        ),
        pytest.param(
            _fixture_envelope(
                stream_id="aa4",
                module_name=stream_adapter_aa4.MODULE_NAME,
                reasons=("PORT_RB_PROVIDER_UNAVAILABLE",),
            ),
            id="reason_code_from_another_streams_namespace",
        ),
        pytest.param(
            _fixture_envelope(stream_id="mars", module_name=stream_adapter_aa4.MODULE_NAME),
            id="unrecognised_stream_id",
        ),
    ],
)
def test_an_envelope_whose_three_signals_disagree_has_no_derivable_authority(envelope):
    """Three fixture cases, each making one of the three signals disagree with the other two.
    Each must make `derive_authority_stream` return `None`, and each must make `evaluate_claim`
    refuse with `CLAIM_ENVELOPE_AUTHORITY_UNDERIVABLE` (T-8-46)."""
    assert derive_authority_stream(envelope) is None

    verdict = evaluate_claim(Claim("x", True, "aa4", envelope))
    assert verdict.upheld is False
    assert verdict.reason == CLAIM_ENVELOPE_AUTHORITY_UNDERIVABLE
    assert verdict.derived_authority_stream is None


# ---- Claim-level refusals -----------------------------------------------------------------------


@pytest.mark.parametrize(
    "envelope",
    [
        pytest.param(None, id="none"),
        pytest.param("not-a-dict", id="str"),
        pytest.param(42, id="int"),
        pytest.param([], id="list"),
        pytest.param(("aa4",), id="tuple"),
        pytest.param(
            {"stream_id": "aa4", "module": stream_adapter_aa4.MODULE_NAME, "reasons": 7},
            id="reasons_is_not_a_sequence",
        ),
    ],
)
def test_a_malformed_envelope_is_refused_rather_than_raising(envelope):
    """08-REVIEW.md CR-03's enforcing check, named by this module's own docstring and by both
    public functions' docstrings. All three assert, unconditionally, that neither function ever
    raises for a malformed or contaminating input -- and until this test existed no test drove
    either of them with anything but a well-formed dict, so the claim was prose asserting a
    control. A `derive_authority_stream` that raises gives Phase 9's certification gate an
    `AttributeError` where it needs a `Verdict`, which is no refusal record at all.

    The last case is the reason this is not only an `isinstance(envelope, dict)` guard: a mapping
    whose `reasons` is not a sequence is just as malformed, `for x in 7` raises just as loudly as
    `None.get`, and malformation refuses rather than contributing no signal -- coercing it to "no
    reason codes" would let a contaminated envelope derive an authority it has not earned.
    """
    assert derive_authority_stream(envelope) is None

    verdict = evaluate_claim(Claim("x", True, "aa4", envelope))
    assert verdict.upheld is False
    assert verdict.reason == CLAIM_ENVELOPE_AUTHORITY_UNDERIVABLE
    assert verdict.derived_authority_stream is None
    # The refusal still carries an inspectable detail dict rather than blowing up on the way to
    # building one -- that detail is the whole point of returning a Verdict instead of raising.
    assert set(verdict.detail) == {"stream_id", "module"}


def test_a_non_sequence_cross_stream_assertions_field_does_not_raise():
    """`cross_stream_assertions` is read only by `evaluate_claim`, never by
    `derive_authority_stream`, so it gets its own test rather than an arm of the parametrized set
    above. It carries no authority signal, so the correct handling is to iterate nothing and let
    check 4 decide -- the substituted claim is still refused, and the faithful one is still
    upheld."""
    envelope = {
        "stream_id": "aa4",
        "module": stream_adapter_aa4.MODULE_NAME,
        "reasons": [],
        "primary_reason": None,
        "cross_stream_assertions": 7,
    }
    assert derive_authority_stream(envelope) == "aa4"

    substituted = evaluate_claim(Claim("x", True, "cpp3", envelope))
    assert substituted.upheld is False
    assert substituted.reason == CLAIM_DECLARED_AUTHORITY_DIVERGES_FROM_DERIVED

    faithful = evaluate_claim(Claim("x", True, "aa4", envelope))
    assert faithful.upheld is True


def test_the_malformed_envelope_control_is_not_vacuous():
    """The paired positive control: a well-formed envelope of the same shape the parametrized cases
    above malform *is* derivable, so those refusals come from the malformation and not from a
    predicate that refuses every input it is handed."""
    well_formed = _fixture_envelope(
        stream_id="aa4", module_name=stream_adapter_aa4.MODULE_NAME
    )
    assert derive_authority_stream(well_formed) == "aa4"
    assert evaluate_claim(Claim("x", True, "aa4", well_formed)).upheld is True


def test_a_claim_naming_an_unknown_authority_stream_is_refused():
    envelope = _fixture_envelope(stream_id="aa4", module_name=stream_adapter_aa4.MODULE_NAME)
    verdict = evaluate_claim(Claim("x", True, "mars", envelope))
    assert verdict.upheld is False
    assert verdict.reason == CLAIM_AUTHORITY_STREAM_UNKNOWN
    assert verdict.derived_authority_stream is None


def test_a_cpp3_sourced_claim_declaring_aa4_authority_is_refused():
    """Fixture-only arm 1 of 2 (T-8-45): CPP3 declares no cross-stream assertion, so this claim is
    refused via the generic declared-versus-derived divergence, never the named substitution
    case."""
    envelope = _fixture_envelope(stream_id="cpp3", module_name=stream_adapter_cpp3.MODULE_NAME)
    verdict = evaluate_claim(Claim("x", True, "aa4", envelope))
    assert verdict.upheld is False
    assert verdict.reason == CLAIM_DECLARED_AUTHORITY_DIVERGES_FROM_DERIVED
    assert verdict.derived_authority_stream == "cpp3"


def test_an_aa4_sourced_claim_declaring_cpp3_authority_is_refused():
    """Fixture-only arm 2 of 2 (T-8-45)."""
    envelope = _fixture_envelope(stream_id="aa4", module_name=stream_adapter_aa4.MODULE_NAME)
    verdict = evaluate_claim(Claim("x", True, "cpp3", envelope))
    assert verdict.upheld is False
    assert verdict.reason == CLAIM_DECLARED_AUTHORITY_DIVERGES_FROM_DERIVED
    assert verdict.derived_authority_stream == "aa4"


def test_the_fixture_only_arms_are_capable_of_firing():
    """Condition 2 of the ruling above, made executable (T-8-47): both fixture-only refusals are
    observed to come from the declared-versus-derived comparison itself, never from something
    incidental to the fixtures -- the permissive variant upholds both of the same inputs."""
    cpp3_envelope = _fixture_envelope(stream_id="cpp3", module_name=stream_adapter_cpp3.MODULE_NAME)
    aa4_envelope = _fixture_envelope(stream_id="aa4", module_name=stream_adapter_aa4.MODULE_NAME)

    cpp3_claim = Claim("x", True, "aa4", cpp3_envelope)
    aa4_claim = Claim("x", True, "cpp3", aa4_envelope)

    assert _evaluate_claim_permissive(cpp3_claim).upheld is True
    assert _evaluate_claim_permissive(aa4_claim).upheld is True


def test_neither_cpp3_nor_aa4_declares_a_cross_stream_assertion_today():
    """Condition 3 of the ruling above, made executable (T-8-48): this is what makes the
    fixture-only ruling a monitored fact rather than a prose claim. If this test ever fails, the
    correct response is to add a live arm for that stream, never to relax this assertion."""
    assert _real_cpp3_envelope()["cross_stream_assertions"] == []
    assert _real_aa4_envelope()["cross_stream_assertions"] == []


def test_a_claim_correctly_naming_its_own_sourcing_stream_is_upheld():
    """The positive control: using the real Ruby envelope's own cross-stream assertion, declared
    as Ruby's own authority, is upheld -- so the refusal tests above are demonstrably not passing
    because the predicate refuses everything."""
    envelope = _real_ruby_envelope()
    assertion = envelope["cross_stream_assertions"][0]
    verdict = evaluate_claim(
        Claim(assertion["key"], assertion["value"], "ruby", envelope)
    )
    assert verdict.upheld is True
    assert verdict.derived_authority_stream == "ruby"


# ---- D8-12: the canonical refusal, live against the real Ruby envelope --------------------------


def test_a_claim_resting_on_rb6g18s_aa4_assertion_as_aa4_authority_is_refused():
    """"Phase 7 makes it visible; Phase 8 makes it fail" (07-CONTEXT.md). The input here is the
    real Ruby record's real content, carried byte-verbatim under D7-11 -- never a fixture and
    never quarantined into a separate envelope section. A claim citing RB6G18's own assertion that
    AA4's state remains frozen, declared as AA4 authority, is refused (T-8-44)."""
    envelope = _real_ruby_envelope()
    assertion = envelope["cross_stream_assertions"][0]
    assert assertion == {
        "asserted_by_stream": "ruby",
        "about_stream": "aa4",
        "key": "negative_invariants.aa4_state_remains_frozen",
        "value": True,
    }

    verdict = evaluate_claim(Claim(assertion["key"], assertion["value"], "aa4", envelope))
    assert verdict.upheld is False
    assert verdict.reason == CLAIM_RESTS_ON_ANOTHER_STREAMS_ASSERTION
    assert verdict.derived_authority_stream == "ruby"
    assert verdict.detail["asserted_by_stream"] == "ruby"
    assert verdict.detail["about_stream"] == "aa4"


def test_assertion_value_is_carried_for_the_caller_and_never_consulted():
    """08-REVIEW.md WR-01's enforcing check, named by `Claim`'s own docstring. `Claim` splits the
    assertion into a key and a value, and the value is referenced nowhere in the module: check 3
    matches on the key alone. Every other test in this file passes the *matching* value
    (`assertion["value"]`), so nothing would notice if that stopped being true -- and a field
    carried in a typed contract and never read creates the strong impression of a check that does
    not exist.

    This pins the deliberateness in both directions, against the real Ruby envelope: a fabricated
    value neither rescues a substituted claim nor breaks a faithful one. If a future change starts
    consulting `assertion_value`, this test goes red and `Claim`'s docstring has to be revisited
    rather than quietly becoming wrong.
    """
    envelope = _real_ruby_envelope()
    assertion = envelope["cross_stream_assertions"][0]
    fabricated = "this value appears nowhere in the sourced envelope"
    assert assertion["value"] != fabricated

    # Ruby authority, faithful value versus fabricated value: both upheld, identically.
    faithful = evaluate_claim(Claim(assertion["key"], assertion["value"], "ruby", envelope))
    fabricated_verdict = evaluate_claim(Claim(assertion["key"], fabricated, "ruby", envelope))
    assert faithful == fabricated_verdict
    assert fabricated_verdict.upheld is True

    # AA4 authority, same pair: both refused by the substitution check, identically. The value is
    # not what the refusal turns on -- the key and the about_stream are.
    faithful_refusal = evaluate_claim(Claim(assertion["key"], assertion["value"], "aa4", envelope))
    fabricated_refusal = evaluate_claim(Claim(assertion["key"], fabricated, "aa4", envelope))
    assert faithful_refusal == fabricated_refusal
    assert fabricated_refusal.reason == CLAIM_RESTS_ON_ANOTHER_STREAMS_ASSERTION


def test_the_same_assertion_claimed_as_ruby_authority_is_upheld():
    """The paired positive control for the canonical refusal above: the identical assertion,
    declared as Ruby authority, is upheld. This is what separates "the layer refuses
    substitution" from "the layer refuses cross-stream assertions" -- the Ruby record is entitled
    to say what it says, and only the substitution of whose authority it carries is refused
    (T-8-51)."""
    envelope = _real_ruby_envelope()
    assertion = envelope["cross_stream_assertions"][0]
    verdict = evaluate_claim(Claim(assertion["key"], assertion["value"], "ruby", envelope))
    assert verdict.upheld is True
    assert verdict.derived_authority_stream == "ruby"


def test_the_canonical_refusal_is_not_produced_by_a_permissive_predicate():
    """The live arm's own non-vacuity control (T-8-47), matching the discipline the two
    fixture-only arms already carry: the same live claim, run through the permissive variant, is
    upheld -- proving the canonical refusal above comes from the predicate's comparison, not from
    something incidental to the real envelope."""
    envelope = _real_ruby_envelope()
    assertion = envelope["cross_stream_assertions"][0]
    verdict = _evaluate_claim_permissive(
        Claim(assertion["key"], assertion["value"], "aa4", envelope)
    )
    assert verdict.upheld is True


# ---- D11-08: the absence of a production caller, pinned rather than narrated -------------------


def _production_modules_other_than_the_identity_authority() -> tuple[Path, ...]:
    """The derived surface D11-08's absence pin sweeps: every `src/hayes_verify/*.py` file except
    `stream_identity_authority.py` itself. Non-empty and more than one entry is asserted here so a
    sweep that reached almost nothing cannot pass silently."""
    src_root = REPO_ROOT / "src" / "hayes_verify"
    discovered = tuple(
        sorted(
            path
            for path in src_root.glob("*.py")
            if path.is_file() and path.name != "stream_identity_authority.py"
        )
    )
    assert discovered, "production module derivation found nothing -- vacuous derivation"
    return discovered


def test_no_production_module_imports_the_stream_identity_authority():
    """D11-08's enforcing check. GAP-2 is a contradiction between two Phase 9 documents about
    whether `evaluate_claim` has a production caller -- it does not, and D11-05 chose to record
    that as deliberate rather than manufacture one. A claim about an absence is exactly the shape
    this phase closes, so the absence gets its own named enforcing test rather than being narrated
    in a docstring nobody re-checks.

    If a production caller is ever added deliberately, this test turns the suite red on that same
    change, and the canonical statement in `stream_identity_authority.py`'s module docstring must
    be updated in the same change rather than being left quietly false."""
    discovered = _production_modules_other_than_the_identity_authority()
    assert len(discovered) > 1, (
        f"production module derivation found only {discovered!r} -- a sweep that reached "
        "almost nothing cannot be trusted to assert an absence over the real surface"
    )

    offenders: dict[str, frozenset[str]] = {}
    for path in discovered:
        source_text = path.read_text(encoding="utf-8")
        targets = _import_targets(source_text)
        found = frozenset(
            target
            for target in targets
            if target == "hayes_verify.stream_identity_authority"
            or target.startswith("hayes_verify.stream_identity_authority.")
        )
        if found:
            offenders[path.name] = found

    assert offenders == {}, (
        f"the following production module(s) import hayes_verify.stream_identity_authority, "
        f"which D11-05/D11-08 record as deliberately absent: {offenders}. If this production "
        "caller is being added deliberately, stream_identity_authority.py's module docstring "
        "canonical CONTROL-02 paragraph must be updated in the same change rather than left "
        "quietly false."
    )


def test_the_identity_authority_import_sweep_fires_on_a_synthetic_importer():
    """The required non-vacuity leg for the absence pin above (T-11-06-b): the sweep is proven
    capable of firing before it is trusted to assert an absence over the real surface. Drives
    `_import_targets` over two in-test source strings -- no files written (D11-13) -- one that does
    import `stream_identity_authority` and one that does not."""
    importing_source = "from hayes_verify.stream_identity_authority import evaluate_claim\n"
    non_importing_source = "import hayes_verify.stream_portfolio_reader\n"

    assert "hayes_verify.stream_identity_authority" in _import_targets(importing_source)
    assert "hayes_verify.stream_identity_authority" not in _import_targets(non_importing_source)
