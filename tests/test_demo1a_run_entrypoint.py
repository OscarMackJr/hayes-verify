"""ENTRY-01: the composed entry point's own test file -- composition, refusal-shortcut, dual-output
and byte-unchanged-pin tests.

Fixture-only (CLAUDE.md Scope): every run this file drives is over `demo1a-fixture-repository`, the
real approved supported-control profile (reached only through the Phase 23 gate, exactly as
`tests/test_demo1a_control_results_end_to_end.py` reaches it), and the real EMS sibling repository
at its pinned commit -- no live target, no network, no workflow dispatch.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_run_entrypoint.py
"""

from __future__ import annotations

import ast
import copy
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Final

import pytest
from test_demo1a_applicability_resolution import EMS_ROOT
from test_demo1a_evidence_acquisition import _approved_profile
from test_demo1a_target_allowlist_pins import _REVISION_RE, _git_diff_quiet
from test_demo1a_target_resolution import (
    FIXTURE_REPOSITORY_NAME,
    _contract_for,
    _recipe_entry,
    _registration_for,
)

from hayes_verify import demo1a_applicability_resolution as resolution
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_platform_evidence_provider as platform_provider
from hayes_verify import demo1a_profile_consumption_gate as consumption_gate
from hayes_verify import demo1a_repository_evidence_provider as repository_provider
from hayes_verify import demo1a_run_entrypoint as entrypoint
from hayes_verify import demo1a_target_resolution as target
from hayes_verify.aa4_run_record_sink import FixedInstantClock

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
ENTRY_POINT_SOURCE: Final[Path] = REPO_ROOT / "src" / "hayes_verify" / "demo1a_run_entrypoint.py"

# The repository HEAD measured at plan-writing time on 2026-09-23, strictly before this phase's
# first code commit (26-03-PLAN.md's own pin). A bare, no-revision `git diff --quiet` is never used
# here: it compares the working tree to the index and passes vacuously the moment a change is
# committed (the same override 28 rationale `test_demo1a_target_allowlist_pins.py` states).
PHASE_TWENTY_SIX_PIN_REVISION: Final[str] = "0e49dc43a7dc79f74b7e582b3a3f1a99187c2c9d"
PINNED_ENTRY_POINT_PATHS: Final[tuple[str, ...]] = (
    "src/hayes_verify/cli.py",
    "src/hayes_verify/orchestration.py",
)

_FIXED_RECORDED_AT_UTC: Final[str] = "2026-09-23T00:00:00Z"
_FIXED_INSTANT: Final[str] = "2026-09-23T00:00:00Z"


def _test_git_env() -> dict[str, str]:
    """The child git's environment for this file's own read-only revision-deriving calls (D20-17/
    D20-18's test-code latitude) -- inherited, then forced over with the same three overrides
    `demo1a_git_reader._git_env` forces, so a local git config or credential helper can never affect
    a read this control's soundness depends on."""
    env = dict(os.environ)
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_OPTIONAL_LOCKS"] = "0"
    return env


def _git_rev_parse_or_none(revision_expr: str) -> str | None:
    """Hardened `git rev-parse`, returning `None` rather than raising when the ref does not
    resolve -- e.g. `<root-commit>^`, which has no parent. Used only to derive the planted
    revision for the load-bearing leg below; the named check itself never calls this."""
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), "rev-parse", revision_expr],
        check=False,
        capture_output=True,
        cwd=REPO_ROOT,
        env=_test_git_env(),
        text=True,
    )
    if completed.returncode != 0:
        return None
    return completed.stdout.strip()


def _git_log_commits_touching(path: str) -> tuple[str, ...]:
    """Every commit SHA that touched `path`, most recent first. Used only to derive the planted
    revision for the load-bearing leg below."""
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), "log", "--format=%H", "--", path],
        check=True,
        capture_output=True,
        cwd=REPO_ROOT,
        env=_test_git_env(),
        text=True,
    )
    return tuple(line.strip() for line in completed.stdout.splitlines() if line.strip())


# ---------------------------------------------------------------------------------------------
# Shared fixture-run composition
# ---------------------------------------------------------------------------------------------


def _fixture_seams(tmp_path: Path, *, contract: dict, registry: dict, profile: dict) -> dict:
    """The four zero-argument seams `run_assessment` needs, over the real fixture-repository
    registration and the real approved profile -- the same composition
    `tests/test_demo1a_evidence_acquisition.py::_real_seams` uses, narrowed to this file's own
    imports (D25-04's own composition, reused by call shape rather than by import)."""
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    registration = registry[FIXTURE_REPOSITORY_NAME]
    repository_name = contract["repository"]["repository_name"]
    commit_sha = contract["repository"]["commit_sha"]

    def profile_seam() -> dict:
        return profile

    def target_seam() -> dict:
        return {
            "refusal": target.target_resolution_refusal(contract, registry=registry),
            "repository_name": repository_name,
            "commit_sha": commit_sha,
        }

    repository_seam = repository_provider.RepositoryEvidenceSource(
        repository_root=registration.repository_root,
        commit_sha=commit_sha,
        repository_name=repository_name,
        acquisition_paths=tuple(entry["evidence_paths"]),
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )
    platform_seam = platform_provider.PlatformEvidenceSource(
        recorded_at_utc=_FIXED_RECORDED_AT_UTC
    )

    return {
        "profile_provider": profile_seam,
        "target_provider": target_seam,
        "repository_evidence_provider": repository_seam,
        "platform_evidence_provider": platform_seam,
    }


def _applicability_records_for(profile: dict) -> tuple[dict, ...]:
    """The real sweep at the approved profile's own pinned EMS commit, filtered to the profiled
    control ids -- never retyped (mirrors `test_demo1a_control_results_end_to_end.py`'s own
    composition)."""
    profiled_ids = {control["control_id"] for control in profile["controls"]}
    ems_commit = profile["ems_pin"]["ems_commit"]
    all_records = resolution.resolve_every_control(
        ems_commit=ems_commit, ems_repository_root=EMS_ROOT
    )
    return tuple(record for record in all_records if record.get("control_id") in profiled_ids)


def _drive_fixture_run(tmp_path: Path) -> dict:
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1])
    profile = _approved_profile()
    seams = _fixture_seams(tmp_path, contract=contract, registry=registry, profile=profile)
    applicability_records = _applicability_records_for(profile)

    return entrypoint.run_assessment(
        target_contract=contract,
        profile=profile,
        registry=registry,
        repository_root=REPO_ROOT,
        run_root=tmp_path / "run",
        clock=FixedInstantClock(_FIXED_INSTANT),
        applicability_records=applicability_records,
        **seams,
    )


# ---------------------------------------------------------------------------------------------
# The byte-unchanged pin (T-26-23/T-26-24)
# ---------------------------------------------------------------------------------------------


def test_the_entry_point_surface_leaves_cli_and_orchestration_byte_unchanged() -> None:
    assert _REVISION_RE.fullmatch(PHASE_TWENTY_SIX_PIN_REVISION), PHASE_TWENTY_SIX_PIN_REVISION
    for path in PINNED_ENTRY_POINT_PATHS:
        assert (REPO_ROOT / path).is_file(), path
    assert _git_diff_quiet(PHASE_TWENTY_SIX_PIN_REVISION, PINNED_ENTRY_POINT_PATHS) == 0


def test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed() -> None:
    """The load-bearing leg: `_git_diff_quiet` reports a real difference rather than always
    returning 0. Derived mechanically from each path's own oldest commit's parent, never a second
    hard-coded literal. Both `cli.py` and `orchestration.py` were introduced in this repository's
    root commit and have never been touched since (measured 2026-09-23), so this skips with an
    explicit reason rather than passing vacuously -- mirroring the sibling module's own
    `test_the_byte_unchanged_pin_fires_on_a_planted_revision` skip leg."""
    for path in PINNED_ENTRY_POINT_PATHS:
        commits = _git_log_commits_touching(path)
        assert commits, f"{path} has no commit history -- this control would be vacuous"
        oldest = commits[-1]

        parent = _git_rev_parse_or_none(f"{oldest}^")
        if parent is None:
            pytest.skip(
                f"{oldest} is a root commit for {path}; no parent revision to plant against"
            )
        assert _REVISION_RE.fullmatch(parent), parent

        assert _git_diff_quiet(parent, (path,)) != 0

        # The clean leg, in the same test: the real pin still reports no difference for the same
        # one path, so the control discriminates rather than refusing everything it is shown.
        assert _git_diff_quiet(PHASE_TWENTY_SIX_PIN_REVISION, (path,)) == 0


# ---------------------------------------------------------------------------------------------
# The composed happy path (T-26-30)
# ---------------------------------------------------------------------------------------------


def test_a_fixture_run_seals_a_schema_valid_package(tmp_path: Path) -> None:
    result = _drive_fixture_run(tmp_path)

    assert contracts.assessment_package_problems(result["package"]) == []
    assert result["seal"]["written"] is True
    assert result["exit_code"] == entrypoint.EXIT_OK


def test_the_stdout_json_and_the_sealed_file_are_byte_identical(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1])
    profile = _approved_profile()
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)

    registry_document = {
        FIXTURE_REPOSITORY_NAME: {
            "repository_root": str(registration.repository_root),
            "root_commit_sha": registration.root_commit_sha,
            "identity_refname": registration.identity_refname,
            "evidence_paths": list(entry["evidence_paths"]),
        }
    }
    contract_path = tmp_path / "contract.json"
    profile_path = tmp_path / "profile.json"
    registry_path = tmp_path / "registry.json"
    run_root = tmp_path / "run"
    contract_path.write_text(json.dumps(contract), encoding="utf-8")
    profile_path.write_text(json.dumps(profile), encoding="utf-8")
    registry_path.write_text(json.dumps(registry_document), encoding="utf-8")

    exit_code = entrypoint.main(
        [
            "--target-contract",
            str(contract_path),
            "--profile",
            str(profile_path),
            "--registry",
            str(registry_path),
            "--run-root",
            str(run_root),
        ]
    )

    captured = capsys.readouterr()
    sealed_bytes = (run_root / "package.json").read_bytes()
    assert captured.out.encode("utf-8") == sealed_bytes
    assert b"\r" not in sealed_bytes
    assert exit_code == entrypoint.EXIT_OK


# ---------------------------------------------------------------------------------------------
# The refusal shortcut (T-26-26)
# ---------------------------------------------------------------------------------------------


def test_a_target_resolution_refusal_seals_a_package_instead_of_raising(tmp_path: Path) -> None:
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    contract = _contract_for("demo1a-not-a-registered-repository", shas[-1])
    profile = _approved_profile()
    seams = _fixture_seams(tmp_path, contract=contract, registry=registry, profile=profile)

    result = entrypoint.run_assessment(
        target_contract=contract,
        profile=profile,
        registry=registry,
        repository_root=REPO_ROOT,
        run_root=tmp_path / "run",
        clock=FixedInstantClock(_FIXED_INSTANT),
        **seams,
    )

    assert result["exit_code"] == entrypoint.EXIT_TARGET_REFUSED
    assert result["package"]["run_status"] == "NO_CONTROL_RESOLVED"
    assert result["package"]["control_results"] == []
    codes = {item["limitation_code"] for item in result["package"]["known_limitations"]}
    assert target.TARGET_REPOSITORY_NOT_REGISTERED in codes
    assert contracts.assessment_package_problems(result["package"]) == []


def test_a_profile_consumption_refusal_seals_a_package_instead_of_raising(tmp_path: Path) -> None:
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1])
    profile = copy.deepcopy(_approved_profile())
    profile["approval"] = {
        "approval_kind": "FIXTURE_APPROVAL_MARKER",
        "approved_on": "2026-09-23",
        "fixture_marker": consumption_gate.FIXTURE_APPROVAL_MARKER,
    }
    seams = _fixture_seams(tmp_path, contract=contract, registry=registry, profile=profile)

    result = entrypoint.run_assessment(
        target_contract=contract,
        profile=profile,
        registry=registry,
        repository_root=REPO_ROOT,
        run_root=tmp_path / "run",
        clock=FixedInstantClock(_FIXED_INSTANT),
        **seams,
    )

    assert result["exit_code"] == entrypoint.EXIT_PROFILE_REFUSED
    assert result["package"]["run_status"] == "NO_CONTROL_RESOLVED"
    assert result["package"]["control_results"] == []
    codes = {item["limitation_code"] for item in result["package"]["known_limitations"]}
    assert "PROFILE_APPROVAL_IS_FIXTURE_MARKER" in codes
    assert contracts.assessment_package_problems(result["package"]) == []


# ---------------------------------------------------------------------------------------------
# Structural and surface controls (T-26-27, T-26-28/29/32, T-26-35)
# ---------------------------------------------------------------------------------------------


def test_the_composition_never_catches_a_bare_exception() -> None:
    tree = ast.parse(ENTRY_POINT_SOURCE.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.ExceptHandler):
            assert node.type is not None, "a bare `except:` clause is forbidden"
            named = {name.id for name in ast.walk(node.type) if isinstance(name, ast.Name)}
            assert not (named & {"Exception", "BaseException"}), named


def test_the_entry_point_module_carries_no_bare_assert() -> None:
    tree = ast.parse(ENTRY_POINT_SOURCE.read_text(encoding="utf-8"))
    asserts = [node.lineno for node in ast.walk(tree) if isinstance(node, ast.Assert)]
    assert asserts == [], asserts


def test_the_module_is_runnable_as_python_dash_m() -> None:
    """`sys.executable` here IS the bound interpreter, because pytest itself was launched from
    `./.venv/Scripts/python.exe` (T-1-28)."""
    completed = subprocess.run(
        [sys.executable, "-m", "hayes_verify.demo1a_run_entrypoint", "--help"],
        cwd=REPO_ROOT,
        capture_output=True,
        check=False,
        text=True,
    )
    assert completed.returncode == 0
    assert "demo1a_run_entrypoint" in completed.stdout


def test_the_named_exit_codes_are_distinct_and_pinned() -> None:
    codes = (
        entrypoint.EXIT_OK,
        entrypoint.EXIT_TARGET_REFUSED,
        entrypoint.EXIT_PROFILE_REFUSED,
        entrypoint.EXIT_SEAL_REFUSED,
    )
    assert len(set(codes)) == len(codes)
    assert entrypoint.EXIT_OK == 0


# ---------------------------------------------------------------------------------------------
# run_id, D26-05 (T-26-31)
# ---------------------------------------------------------------------------------------------


def test_the_run_id_matches_the_frozen_schema_pattern(tmp_path: Path) -> None:
    result = _drive_fixture_run(tmp_path)
    run_manifest = result["package"]["run_manifest"]
    run_id = run_manifest["run_id"]
    assert re.fullmatch(r"^RUN-[0-9]{8}T[0-9]{6}Z-[0-9a-f]{8}$", run_id)

    # D26-05 selected option A ("Digest suffix, clock prefix"): the compacted form of
    # started_at_utc equals the run_id's own timestamp component. Option B ("fully deterministic
    # run_id") was not selected, so its assertion (two different injected clocks producing the
    # same run_id) is deliberately not written here -- 26-DECISION-RUN-ID.md names that omission.
    compacted = run_manifest["started_at_utc"].replace("-", "").replace(":", "")
    parts = run_id.split("-")
    assert len(parts) == 3
    assert parts[1] == compacted


def test_the_run_id_derivation_cites_a_recorded_developer_ruling() -> None:
    assert "D26-05" in (entrypoint.build_run_id.__doc__ or "")
    decision_path = (
        REPO_ROOT
        / ".planning"
        / "phases"
        / "26-assessment-package-orchestration-entry-point"
        / "26-DECISION-RUN-ID.md"
    )
    assert decision_path.is_file()
    assert "## NOT YET RULED" not in decision_path.read_text(encoding="utf-8")
