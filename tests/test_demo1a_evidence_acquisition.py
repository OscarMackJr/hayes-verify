"""ACQUIRE-01, ACQUIRE-03: the pure evidence-acquisition orchestrator's own test file.

The orchestrator under test composes plan 24-06's repository seam and plan 24-04's platform seam
through injected zero-argument callables, and reaches the approved profile only through the Phase
23 gate -- which this test module imports and the pure module never can.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_evidence_acquisition.py
"""

from __future__ import annotations

from typing import Final

from hayes_verify import demo1a_evidence_acquisition as acquisition

_EXPECTED_ACQUISITION_CODES: Final[tuple[str, ...]] = (
    "EVIDENCE_TARGET_NOT_RESOLVED",
    "EVIDENCE_PROFILE_UNUSABLE",
    "EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE",
    "EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE",
    "EVIDENCE_RECORD_NOT_FIXTURE_MARKED",
    "EVIDENCE_RECORD_MALFORMED",
    "EVIDENCE_RECORD_ID_NOT_UNIQUE",
)


def test_the_declared_acquisition_codes_are_derived_from_the_enforced_chain() -> None:
    """T-24-96 (IN-01): the declared code tuple is the enforced chain's own order, derived by
    comprehension rather than retyped, so the two cannot drift. Every code's value equals its own
    name, and every named predicate resolves to a callable on the module."""
    assert acquisition.ACQUISITION_REFUSAL_CODES == tuple(
        code for code, _predicate in acquisition._ACQUISITION_CHECKS
    )
    assert acquisition.ACQUISITION_REFUSAL_CODES == _EXPECTED_ACQUISITION_CODES
    assert len(set(acquisition.ACQUISITION_REFUSAL_CODES)) == 7
    for code, predicate_name in acquisition._ACQUISITION_CHECKS:
        assert getattr(acquisition, code) == code
        assert callable(getattr(acquisition, predicate_name))

    assert acquisition.ACQUIRED_EVIDENCE_SOURCE_CLASSES == (
        "EMS_REPOSITORY_EVIDENCE",
        "EMS_PLATFORM_EVIDENCE",
    )
