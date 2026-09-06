"""Per-capability tests for `aa4_fixture_evidence_provider.py`: contract conformance of every
assembled record, the two distinct provenance shapes, digest determinism, fixture-source
confinement with a synthetic `github:` offender control, path-traversal refusal paired against a
reach, the absent-versus-unparsable authorization distinction, malformed-fixture classification
instead of propagation, clock canonicalisation, both-suffix normalization with the naive-
comparison counterexample asserted, the zero-argument seam signature gate with its own offender
control, and the network-capable import sweep with its control.
"""

from __future__ import annotations

import ast
import hashlib
import inspect
from pathlib import Path

import pytest

from hayes_verify import aa4_evidence_contract, aa4_fixture_evidence_provider

REPO_ROOT = Path(__file__).resolve().parents[1]

_NETWORK_CAPABLE_MODULES = frozenset(
    {
        "subprocess",
        "socket",
        "http",
        "urllib",
        "requests",
        "httpx",
        "ftplib",
        "telnetlib",
        "smtplib",
        "asyncio",
    }
)
_FIRST_PARTY_FORBIDDEN = frozenset(
    {
        "hayes_verify.contracts",
        "hayes_verify.provenance",
        "hayes_verify.pilots.github_collectors",
    }
)

_SEAM_CLASSES = (
    aa4_fixture_evidence_provider.UtcClock,
    aa4_fixture_evidence_provider.CommittedAuthorizationSource,
    aa4_fixture_evidence_provider.FixtureAuthorizationSource,
    aa4_fixture_evidence_provider.FixtureEvidenceSource,
    aa4_fixture_evidence_provider.GovernedProvenanceSource,
)

_CONTRACTS_PROVENANCE_KEYS = {
    "collector",
    "collector_version",
    "repository_path_or_url",
    "repository_commit_sha",
    "collected_at_utc",
    "command_or_method",
    "tool_versions",
}
_GOVERNED_PROVENANCE_KEYS = {
    "collector",
    "collector_version",
    "repository_commit_sha",
    "collected_at_utc",
    "command_or_method",
}


def _import_targets(source_text: str) -> set[str]:
    """Every `Import`/`ImportFrom` target string in `source_text` (mirrors
    `tests/test_aa4_evidence_contract.py:86-101`)."""
    tree = ast.parse(source_text)
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                targets.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            targets.add(node.module)
            for alias in node.names:
                if alias.name != "*":
                    targets.add(f"{node.module}.{alias.name}")
    return targets


def _network_capable_offenders(targets: set[str]) -> set[str]:
    """The offender predicate for the import sweep (T-3-21). Reused by the real assertion and its
    inline synthetic control so the two cannot drift apart."""
    offenders: set[str] = set()
    for target in targets:
        head = target.split(".")[0]
        if head in _NETWORK_CAPABLE_MODULES or target in _FIRST_PARTY_FORBIDDEN:
            offenders.add(target)
    return offenders


def _call_signature_is_zero_argument(cls: type) -> bool:
    """The offender predicate for T-3-19's seam-signature gate (D3-18). Reused by the real
    assertion and its inline synthetic offender control."""
    return list(inspect.signature(cls.__call__).parameters) == ["self"]


def _source_is_offending(source: str) -> bool:
    """`True` if `source` is not a `fixture:`-prefixed path resolving inside the evidence fixture
    directory (T-3-20). Reused by the real assertion and its inline synthetic `github:` control."""
    prefix = aa4_fixture_evidence_provider.FIXTURE_SOURCE_PREFIX
    if not source.startswith(prefix):
        return True
    if "github:" in source or "http" in source:
        return True
    remainder = source[len(prefix) :]
    candidate = (REPO_ROOT / remainder).resolve()
    fixture_dir = aa4_fixture_evidence_provider.EVIDENCE_FIXTURE_DIR.resolve()
    if not candidate.exists():
        return True
    return not (candidate == fixture_dir or fixture_dir in candidate.parents)


def _default_evidence_source(
    **overrides: object,
) -> aa4_fixture_evidence_provider.FixtureEvidenceSource:
    kwargs: dict[str, object] = {
        "request_id": "REQ-FIXTURE-001",
        "collected_at_utc": "2026-08-28T00:00:00+00:00",
        "repository_commit_sha": "0" * 40,
    }
    kwargs.update(overrides)
    return aa4_fixture_evidence_provider.FixtureEvidenceSource(**kwargs)  # type: ignore[arg-type]


def test_assembled_records_validate_against_the_contracts_evidence_schema():
    records = _default_evidence_source()()["records"]
    assert records, "no records were assembled -- this test would pass vacuously"
    for record in records:
        assert aa4_evidence_contract.evidence_record_errors(record) == []


def test_every_record_carries_a_seven_key_contracts_provenance():
    records = _default_evidence_source()()["records"]
    assert records
    for record in records:
        provenance = record["provenance"]
        assert isinstance(provenance, dict)
        assert set(provenance) == _CONTRACTS_PROVENANCE_KEYS
        assert aa4_evidence_contract.contracts_provenance_errors(provenance) == []


def test_governed_provenance_omits_repository_path_or_url():
    source = aa4_fixture_evidence_provider.GovernedProvenanceSource(
        collected_at_utc="2026-08-28T00:00:00+00:00",
        repository_commit_sha="0" * 40,
    )
    provenance = source()
    assert set(provenance) == _GOVERNED_PROVENANCE_KEYS
    assert "repository_path_or_url" not in provenance


def test_record_sha256_is_deterministic_across_calls():
    fixture_path = aa4_fixture_evidence_provider.EVIDENCE_FIXTURE_DIR / "evidence_workflow_ci.json"
    build = aa4_fixture_evidence_provider.build_fixture_evidence_record
    first = build(
        fixture_path=fixture_path,
        request_id="REQ-A",
        collected_at_utc="2026-08-28T00:00:00+00:00",
        repository_commit_sha="0" * 40,
    )
    second = build(
        fixture_path=fixture_path,
        request_id="REQ-A",
        collected_at_utc="2026-08-28T00:00:00+00:00",
        repository_commit_sha="0" * 40,
    )
    assert first["sha256"] == second["sha256"]
    assert first["observation"] == second["observation"]
    assert first["sha256"] == hashlib.sha256(first["observation"].encode("utf-8")).hexdigest()


def test_every_record_source_names_a_committed_file_in_the_fixture_directory():
    records = _default_evidence_source()()["records"]
    assert records
    for record in records:
        assert not _source_is_offending(record["source"]), record["source"]

    # Inline non-vacuity control: a synthetic live source must be reported as an offender.
    assert _source_is_offending("github:OscarMackJr/bluto") is True


def test_fixture_path_outside_the_evidence_directory_is_refused():
    outside_path = REPO_ROOT / "schemas" / "aa4_one_run_authorization.json"
    with pytest.raises(aa4_fixture_evidence_provider.FixturePathOutsideEvidenceDirectoryError):
        aa4_fixture_evidence_provider.FixtureAuthorizationSource(outside_path)

    # Reach control: a path inside the fixture directory is accepted, proving the refusal above
    # is not merely "the constructor always raises."
    inside_path = (
        aa4_fixture_evidence_provider.EVIDENCE_FIXTURE_DIR
        / "authorization_synthetic_active_NOT_A_REAL_GRANT.json"
    )
    source = aa4_fixture_evidence_provider.FixtureAuthorizationSource(inside_path)
    assert source()["authorization_present"] is True


def test_committed_authorization_source_returns_the_expired_record_of_record():
    result = aa4_fixture_evidence_provider.CommittedAuthorizationSource()()
    assert result["authorization_present"] is True
    assert result["parse_error"] is None
    assert result["artifact_path"] == "schemas/aa4_one_run_authorization.json"
    authorization = result["authorization"]
    assert authorization["authorization_id"] == "AA4-BLUTO-ONE-RUN-002"
    assert authorization["status"] == "expired"
    assert authorization["granted_to"] is None


def test_absent_and_unparsable_authorization_are_distinguishable(tmp_path):
    absent = aa4_fixture_evidence_provider.CommittedAuthorizationSource(
        tmp_path / "does_not_exist.json"
    )()
    assert absent["authorization_present"] is False
    assert absent["parse_error"] is None

    malformed_path = tmp_path / "malformed.json"
    malformed_path.write_text("{not valid json", encoding="utf-8")
    malformed = aa4_fixture_evidence_provider.CommittedAuthorizationSource(malformed_path)()
    assert malformed["authorization_present"] is True
    assert malformed["authorization"] is None
    assert isinstance(malformed["parse_error"], str) and malformed["parse_error"]


def test_malformed_fixture_is_classified_not_raised(tmp_path, monkeypatch):
    fixture_dir = tmp_path / "aa4_evidence"
    fixture_dir.mkdir()
    (fixture_dir / "evidence_broken.json").write_text("{not valid json", encoding="utf-8")
    # Redirect the module's confinement boundary to the scratch directory, so the failure
    # observed below is genuinely the JSON parse error this test names -- not a
    # FixturePathOutsideEvidenceDirectoryError from _require_in_fixture_dir refusing a path
    # outside the real EVIDENCE_FIXTURE_DIR, which every fixture read is confined to (T-3-25).
    monkeypatch.setattr(aa4_fixture_evidence_provider, "EVIDENCE_FIXTURE_DIR", fixture_dir)

    source = aa4_fixture_evidence_provider.FixtureEvidenceSource(
        request_id="REQ-BROKEN",
        collected_at_utc="2026-08-28T00:00:00+00:00",
        repository_commit_sha="0" * 40,
        fixture_dir=fixture_dir,
    )
    result = source()
    assert result["records"] == []
    assert result["read_error"] == "JSONDecodeError"


def test_clock_returns_one_canonical_normalized_form():
    instant = aa4_fixture_evidence_provider.UtcClock()()
    assert len(instant) == 25
    assert instant.endswith("+00:00")
    assert aa4_fixture_evidence_provider.normalize_utc_instant(instant) == instant


def test_normalize_utc_instant_maps_both_suffix_forms_to_one_value():
    zulu = "2026-08-27T17:29:37Z"
    offset = "2026-08-27T17:29:37+00:00"

    # The naive-comparison counterexample this function exists to make unnecessary (D3-09):
    # the two raw suffix forms differ, and 'Z' (0x5A) sorts above '+' (0x2B) at the character
    # level, so a naive lexicographic comparison of the two raw strings is wrong here.
    assert zulu != offset
    assert ord("Z") > ord("+")

    normalize = aa4_fixture_evidence_provider.normalize_utc_instant
    assert normalize(zulu) == normalize(offset) == offset

    assert normalize("NOT-A-DATE") is None
    assert normalize("") is None
    assert normalize("   ") is None
    assert normalize("2026-08-27T17:29:37+00:0") is None


def test_every_seam_call_signature_is_zero_argument():
    for cls in _SEAM_CLASSES:
        assert _call_signature_is_zero_argument(cls), cls.__name__

    class _OffendingSeam:
        def __call__(self, path):  # pragma: no cover -- offender control only
            return path

    assert _call_signature_is_zero_argument(_OffendingSeam) is False


def test_provider_imports_nothing_network_capable():
    module_path = REPO_ROOT / "src" / "hayes_verify" / "aa4_fixture_evidence_provider.py"
    source = module_path.read_text(encoding="utf-8")
    offenders = _network_capable_offenders(_import_targets(source))
    assert offenders == set(), f"network-capable or forbidden first-party import found: {offenders}"

    # Inline non-vacuity control: a synthetic source containing a forbidden import is reported.
    assert "subprocess" in _network_capable_offenders(_import_targets("import subprocess\n"))
