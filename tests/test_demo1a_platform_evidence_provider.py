"""ACQUIRE-02, D24-02, D24-03: the platform-evidence provider seam's own test file -- the two
committed recorded-response fixtures correspond to exactly the approved profile's two
`EMS_PLATFORM_EVIDENCE` controls, the seam returns one schema-valid record per fixture, every seam
takes only `self`, a fixture path outside the bound directory is refused, a fixture's own declared
digest is never trusted, a read failure is classified rather than raised, and two independent,
non-overlapping controls stand behind the "no network call is possible" claim (D24-03, T-24-41,
T-24-42, T-24-55).

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_platform_evidence_provider.py
"""

from __future__ import annotations

import ast
import hashlib
import inspect
import json
import types
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_platform_evidence_provider as provider
from hayes_verify import demo1a_profile_approval_gate as gate

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
_FIXED_RECORDED_AT_UTC: Final[str] = "2026-09-20T00:00:00Z"


# ---------------------------------------------------------------------------------------------
# Task 1 -- the committed fixtures and the seam's positive path
# ---------------------------------------------------------------------------------------------


def test_the_committed_platform_fixtures_are_the_two_platform_controls() -> None:
    """The committed fixture set corresponds to exactly the approved profile's two
    `EMS_PLATFORM_EVIDENCE` controls, derived from the profile rather than retyped -- so a fixture
    that stops corresponding to a platform control is red (T-24-47)."""
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    profile = gate.load_approved_profile(repository_root=REPO_ROOT, reachable_from=head)
    expected_control_ids = {
        control["control_id"]
        for control in profile["controls"]
        if control["evidence_source_classes"] == [provider.PLATFORM_EVIDENCE_SOURCE_CLASS]
    }
    assert expected_control_ids == {"EMS-CTRL-022", "EMS-CTRL-042"}

    fixture_paths = sorted(provider.PLATFORM_FIXTURE_DIR.glob(provider.PLATFORM_FIXTURE_GLOB))
    assert len(fixture_paths) == 2

    for fixture_path in fixture_paths:
        payload = json.loads(fixture_path.read_text(encoding="utf-8"))
        assert payload["control_id"] in expected_control_ids


def test_the_seam_returns_one_record_per_committed_fixture() -> None:
    """A `PlatformEvidenceSource` bound to the committed fixture directory returns two
    schema-valid records, one per fixture, in sorted order, each carrying the `fixture:` marker."""
    source = provider.PlatformEvidenceSource(recorded_at_utc=_FIXED_RECORDED_AT_UTC)
    result = source()

    assert result["read_error"] is None
    assert [record["evidence_record_id"] for record in result["records"]] == [
        "EV-1001",
        "EV-1002",
    ]
    for record in result["records"]:
        assert record["source"].startswith(provider.FIXTURE_SOURCE_PREFIX)
        errors = contracts.definition_errors(
            contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME, "evidence_record", record
        )
        assert errors == [], errors


# ---------------------------------------------------------------------------------------------
# Task 2 -- the capability controls: zero-argument seams, directory confinement, recomputed
# digests, and a read failure classified rather than raised
# ---------------------------------------------------------------------------------------------


def _zero_argument_offenders(module: object) -> list[str]:
    """Every public class defined directly on `module` whose `__call__` takes a parameter list
    other than exactly `("self",)`. Restricted to classes `module` itself defines -- via
    `__module__` equality against `module.__name__` -- so an imported class carried through the
    module's own namespace is never mistaken for one this module defines."""
    offenders: list[str] = []
    for name, obj in vars(module).items():
        if name.startswith("_") or not isinstance(obj, type):
            continue
        if obj.__module__ != getattr(module, "__name__", None):
            continue
        if "__call__" not in obj.__dict__:
            continue
        params = tuple(inspect.signature(obj.__dict__["__call__"]).parameters)
        if params != ("self",):
            offenders.append(name)
    return offenders


def test_every_platform_seam_call_signature_is_zero_argument() -> None:
    """T-24-43: every `__call__` this module declares takes only `self`. A seam typed
    `(path: Path)` would pass an import-closure check while holding full filesystem capability
    (the measured "probe R1" defect class) -- the zero-argument contract, not the import
    allowlist, is what makes the consuming orchestrator's purity claim true."""
    assert _zero_argument_offenders(provider) == []


def test_the_zero_argument_seam_check_fires_on_a_planted_one_argument_seam() -> None:
    """Non-vacuity leg for the check above: a throwaway class whose `__call__` takes a second
    parameter, run through the identical computation, is reported."""

    class PlantedSeam:
        def __call__(self, fixture_path: object) -> object:
            return fixture_path

    PlantedSeam.__module__ = "planted_module"
    fake_module = types.ModuleType("planted_module")
    fake_module.PlantedSeam = PlantedSeam  # type: ignore[attr-defined]
    assert _zero_argument_offenders(fake_module) == ["PlantedSeam"]


def test_a_fixture_path_outside_the_bound_directory_is_refused(tmp_path: Path) -> None:
    """T-24-44: a fixture path outside the bound directory is refused; the same call with
    `fixture_dir` set to the file's own directory succeeds -- the positive half, so the guard is
    not simply refusing everything."""
    outside_dir = tmp_path / "outside"
    outside_dir.mkdir()
    other_dir = tmp_path / "other"
    other_dir.mkdir()
    fixture_path = outside_dir / "platform_response_planted.json"
    fixture_path.write_text(
        json.dumps({"control_id": "PLANTED", "response": {"a": 1}}), encoding="utf-8"
    )

    with pytest.raises(provider.PlatformFixturePathOutsideDirectoryError) as exc_info:
        provider.build_platform_evidence_record(
            fixture_path=fixture_path,
            fixture_dir=other_dir,
            evidence_record_id="EV-9001",
            recorded_at_utc=_FIXED_RECORDED_AT_UTC,
        )
    assert fixture_path.name in str(exc_info.value)

    record = provider.build_platform_evidence_record(
        fixture_path=fixture_path,
        fixture_dir=outside_dir,
        evidence_record_id="EV-9001",
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )
    assert record["evidence_record_id"] == "EV-9001"


def test_the_declared_digest_field_is_never_read(tmp_path: Path) -> None:
    """ACQUIRE-03: a wrong-but-well-formed `declared_content_sha256` planted on a copy of a
    committed fixture is never trusted -- the produced `content_sha256` is the test's own
    recomputation, proven to differ from the planted value so the assertion cannot pass by
    coincidence."""
    committed = min(provider.PLATFORM_FIXTURE_DIR.glob(provider.PLATFORM_FIXTURE_GLOB))
    payload = json.loads(committed.read_text(encoding="utf-8"))
    payload["declared_content_sha256"] = "0" * 64

    planted_dir = tmp_path / "platform"
    planted_dir.mkdir()
    planted_path = planted_dir / committed.name
    planted_path.write_text(json.dumps(payload), encoding="utf-8")

    source = provider.PlatformEvidenceSource(
        recorded_at_utc=_FIXED_RECORDED_AT_UTC, fixture_dir=planted_dir
    )
    result = source()
    assert result["read_error"] is None
    assert len(result["records"]) == 1
    record = result["records"][0]

    expected_digest = hashlib.sha256(
        json.dumps(payload["response"], sort_keys=True).encode("utf-8")
    ).hexdigest()
    assert record["content_sha256"] == expected_digest
    assert record["content_sha256"] != payload["declared_content_sha256"]


def test_the_seam_classifies_a_read_failure_instead_of_raising(tmp_path: Path) -> None:
    """D-05: a fixture whose bytes are not valid JSON is classified through `read_error`, never
    raised through the seam -- a provider exception reaching a pure orchestrator is a defect."""
    bad_dir = tmp_path / "platform"
    bad_dir.mkdir()
    (bad_dir / "platform_response_bad.json").write_bytes(b"{not valid json")

    source = provider.PlatformEvidenceSource(
        recorded_at_utc=_FIXED_RECORDED_AT_UTC, fixture_dir=bad_dir
    )
    result = source()
    assert result["records"] == ()
    assert result["read_error"] is not None
    assert "JSONDecodeError" in result["read_error"]


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    """Every control in `CAPABILITY_CONTROL_GATES` resolves to a real attribute (or, for a
    dotted `Class.method` entry, a real bound method) of the provider module, and every gate a
    real top-level `def` in this file, found with `ast`; a planted pair whose gate does not exist
    is reported by the same computation."""
    tree = ast.parse(Path(__file__).resolve().read_text(encoding="utf-8"))
    defined = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}

    def _resolves(dotted: str) -> bool:
        target: object = provider
        for part in dotted.split("."):
            target = getattr(target, part, None)
            if target is None:
                return False
        return True

    def _missing(pairs: tuple[tuple[str, str], ...]) -> list[tuple[str, str]]:
        return [
            (control, name)
            for control, name in pairs
            if not (_resolves(control) and name in defined)
        ]

    assert len(provider.CAPABILITY_CONTROL_GATES) == 3
    assert _missing(provider.CAPABILITY_CONTROL_GATES) == []
    planted = (
        ("PlatformEvidenceSource.__call__", "test_a_planted_gate_that_does_not_exist_in_this_file"),
    )
    assert _missing(planted) == list(planted)
