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

from hayes_verify import demo0_summary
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


# ---------------------------------------------------------------------------------------------
# PACKAGE-03/ENTRY-02 (26-04): determinism, non-vacuity, the unsorted-order RED leg and replay
# ---------------------------------------------------------------------------------------------
#
# 26-DECISION-RUN-ID.md (D26-05, "A -- Digest suffix, clock prefix") is binding on every test
# below: `/run_manifest/run_id` carries a REAL clock-read prefix and varies between two runs
# started in different clock seconds. No test here asserts two runs produce an equal `run_id` --
# that assertion would be only conditionally true (flaky by construction) under this ruling. The
# byte-identity proof always STRIPS the three D3 pointers via `packages_agree_except_volatile`,
# never asserts `run_id` equality directly.


def _fixture_set(fixture_root: Path) -> tuple[dict, dict, dict, dict, tuple[dict, ...]]:
    """Build the fixture repository **once** under `fixture_root`, returning everything a run
    needs: `(contract, registry, profile, seams, applicability_records)`.

    Every test below that must drive the same fixtures more than once reuses one `_fixture_set`
    call rather than building a second, separate throwaway repository -- measured (26-04 Task 1's
    own RED observation): `_commit_files_in_throwaway`'s `commit-tree` embeds a real-clock
    author/committer timestamp (`_allowlisted_git_env`/`ALLOWED_GIT_ENV_NAMES` sets no
    `GIT_AUTHOR_DATE`/`GIT_COMMITTER_DATE`), so two independently built copies of the "same"
    recipe produce two different, real, non-deterministic commit SHAs and so two genuinely
    different `target_binding`s -- a fixture-building artifact, never a claim about
    `run_assessment`'s own determinism.

    `_init_throwaway` (`test_demo1a_profile_consumption_gate.py`) creates the fixture repository
    with a bare, non-`parents` `mkdir()`, so `fixture_root` itself must already exist -- pytest's
    own `tmp_path` does, but a subdirectory of it does not until created here."""
    fixture_root.mkdir(parents=True, exist_ok=True)
    registration, shas = _registration_for(fixture_root, FIXTURE_REPOSITORY_NAME)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1])
    profile = _approved_profile()
    seams = _fixture_seams(fixture_root, contract=contract, registry=registry, profile=profile)
    applicability_records = _applicability_records_for(profile)
    return contract, registry, profile, seams, applicability_records


def _drive_fixture_set(fixture_set: tuple, *, clock, run_root: Path) -> dict:
    """Run `run_assessment` once over an already-built `_fixture_set`, at `run_root`, under
    `clock`."""
    contract, registry, profile, seams, applicability_records = fixture_set
    return entrypoint.run_assessment(
        target_contract=contract,
        profile=profile,
        registry=registry,
        repository_root=REPO_ROOT,
        run_root=run_root,
        clock=clock,
        applicability_records=applicability_records,
        **seams,
    )


def _seal_and_seams(
    fixture_root: Path, *, run_root: Path, instant: str
) -> tuple[dict, dict, dict, tuple[dict, ...]]:
    """Build one real fixture run, returning the sealed package alongside the registry, provider
    seams and applicability records that produced it -- so a replay test reuses the exact same
    seams (the same physical fixture repository) rather than rebuilding a second, divergent one."""
    contract, registry, profile, seams, applicability_records = _fixture_set(fixture_root)
    sealed = entrypoint.run_assessment(
        target_contract=contract,
        profile=profile,
        registry=registry,
        repository_root=REPO_ROOT,
        run_root=run_root,
        clock=FixedInstantClock(instant),
        applicability_records=applicability_records,
        **seams,
    )["package"]
    return sealed, registry, seams, applicability_records


def test_the_volatile_pointer_tuple_is_exactly_the_three_D3_pointers() -> None:
    assert entrypoint.PACKAGE_VOLATILE_FIELD_POINTERS == frozenset(
        {
            "/run_manifest/run_id",
            "/run_manifest/started_at_utc",
            "/run_manifest/finished_at_utc",
        }
    )
    assert len(entrypoint.PACKAGE_VOLATILE_FIELD_POINTERS) == 3


def test_the_allowlist_is_non_vacuous_under_two_distinct_injected_instants(
    tmp_path: Path,
) -> None:
    """The mechanism test (T-26-36): the same fixture set, driven twice through two fixed, distinct
    injected instants one second apart, forces the allowlisted timestamps to genuinely differ. This
    is what makes the non-vacuity claim true by construction rather than by luck -- see
    `<the_non_vacuity_problem>` in 26-04-PLAN.md. All three legs live in one test so the claim
    cannot be read off a passing comparison alone: (a) the stripped comparison agrees, (b) the
    unstripped comparison genuinely disagrees, and (c) a named allowlisted pointer is the one that
    differed."""
    fixture_set = _fixture_set(tmp_path / "fixtures")
    left = _drive_fixture_set(
        fixture_set, clock=FixedInstantClock("2026-09-23T00:00:00Z"), run_root=tmp_path / "left"
    )["package"]
    right = _drive_fixture_set(
        fixture_set, clock=FixedInstantClock("2026-09-23T00:00:05Z"), run_root=tmp_path / "right"
    )["package"]

    assert entrypoint.packages_agree_except_volatile(left, right) is True
    assert contracts.canonical_json_bytes(left) != contracts.canonical_json_bytes(right)
    assert left["run_manifest"]["started_at_utc"] != right["run_manifest"]["started_at_utc"]


def test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist(
    tmp_path: Path,
) -> None:
    """The acceptance test PACKAGE-03 literally asks for: two real invocations over the same
    fixtures, under the production clock, canonical-JSON-byte-identical once the allowlist is
    stripped. This test is **not** the non-vacuity proof --
    `test_the_allowlist_is_non_vacuous_under_two_distinct_injected_instants` above is -- because two
    back-to-back real runs may land inside the same whole-second clock tick and so may never
    observe an allowlisted pointer differing."""
    fixture_set = _fixture_set(tmp_path / "fixtures")
    left = _drive_fixture_set(
        fixture_set, clock=entrypoint.default_clock, run_root=tmp_path / "left"
    )["package"]
    right = _drive_fixture_set(
        fixture_set, clock=entrypoint.default_clock, run_root=tmp_path / "right"
    )["package"]

    assert entrypoint.packages_agree_except_volatile(left, right) is True


def test_the_determinism_check_fires_against_an_unsorted_emission() -> None:
    """PACKAGE-03's required unsorted-order RED leg (T-26-39): the naive `json.dumps` of a
    key-reversed copy differs from the original's naive form (dict order is preserved, never
    sorted, without `sort_keys`), while `canonical_json_bytes` of the two agrees -- proving
    `sort_keys=True` is load-bearing rather than incidental."""
    left = {
        "run_manifest": {"run_id": "RUN-1", "started_at_utc": "x", "finished_at_utc": "y"},
        "control_results": [],
        "package_kind": "DEMO1A_ASSESSMENT_PACKAGE",
    }
    right = dict(reversed(list(left.items())))
    right["run_manifest"] = dict(reversed(list(left["run_manifest"].items())))

    assert (
        json.dumps(left, indent=2).encode("utf-8") != json.dumps(right, indent=2).encode("utf-8")
    )
    assert contracts.canonical_json_bytes(left) == contracts.canonical_json_bytes(right)


def test_stripping_raises_when_an_allowlisted_pointer_does_not_resolve(tmp_path: Path) -> None:
    """D3's negative control (T-26-38): deleting one allowlisted pointer from a valid package makes
    `packages_agree_except_volatile` propagate `Demo0SummaryInvalidError` rather than returning a
    verdict -- an unresolved pointer is a broken allowlist, never a silent disagreement."""
    package = _drive_fixture_run(tmp_path)["package"]
    broken = copy.deepcopy(package)
    del broken["run_manifest"]["started_at_utc"]

    with pytest.raises(demo0_summary.Demo0SummaryInvalidError):
        entrypoint.packages_agree_except_volatile(package, broken)


def test_replay_of_a_sealed_package_reproduces_it_under_the_byte_rule(tmp_path: Path) -> None:
    """ENTRY-02: replaying a sealed package under a third run root and a third distinct injected
    instant reproduces it under PACKAGE-03's byte rule."""
    sealed, registry, seams, applicability_records = _seal_and_seams(
        tmp_path / "fixtures", run_root=tmp_path / "sealed-run", instant=_FIXED_INSTANT
    )

    replayed = entrypoint.replay_sealed_package(
        sealed,
        run_root=tmp_path / "replay-run",
        clock=FixedInstantClock("2026-09-23T00:00:10Z"),
        registry=registry,
        repository_root=REPO_ROOT,
        applicability_records=applicability_records,
        **seams,
    )["package"]

    assert entrypoint.packages_agree_except_volatile(sealed, replayed) is True


def test_replay_re_executes_rather_than_re_reading_the_stored_results(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """D26-03's own leg (T-26-40): replay reaches `evaluate_every_control` itself, rather than
    merely re-reading the sealed package's stored `control_results`. A wrapper that records it was
    called and then delegates proves the pipeline was actually re-run; a replay that merely re-read
    stored results would never reach it."""
    sealed, registry, seams, applicability_records = _seal_and_seams(
        tmp_path / "fixtures", run_root=tmp_path / "sealed-run", instant=_FIXED_INSTANT
    )

    calls: list[bool] = []
    real_evaluate = entrypoint.evaluators.evaluate_every_control

    def _recording_evaluate(**kwargs: object) -> dict:
        calls.append(True)
        return real_evaluate(**kwargs)

    monkeypatch.setattr(entrypoint.evaluators, "evaluate_every_control", _recording_evaluate)

    entrypoint.replay_sealed_package(
        sealed,
        run_root=tmp_path / "replay-run",
        clock=FixedInstantClock("2026-09-23T00:00:10Z"),
        registry=registry,
        repository_root=REPO_ROOT,
        applicability_records=applicability_records,
        **seams,
    )

    assert calls, "replay never reached evaluate_every_control -- it would have re-read instead"


def test_replay_reproduces_the_input_digest_component_of_the_run_id(tmp_path: Path) -> None:
    """A stricter addition D26-04 permits, never a substitute for PACKAGE-03's stripped comparison
    above: the replayed package's `run_id` digest suffix (D26-05) reproduces the sealed one's, even
    though the two runs' `started_at_utc` timestamps differ and so their full `run_id`s do not."""
    sealed, registry, seams, applicability_records = _seal_and_seams(
        tmp_path / "fixtures", run_root=tmp_path / "sealed-run", instant=_FIXED_INSTANT
    )

    replayed = entrypoint.replay_sealed_package(
        sealed,
        run_root=tmp_path / "replay-run",
        clock=FixedInstantClock("2026-09-23T00:00:20Z"),
        registry=registry,
        repository_root=REPO_ROOT,
        applicability_records=applicability_records,
        **seams,
    )["package"]

    sealed_suffix = sealed["run_manifest"]["run_id"].split("-")[-1]
    replayed_suffix = replayed["run_manifest"]["run_id"].split("-")[-1]
    assert sealed_suffix == replayed_suffix
    assert sealed["run_manifest"]["started_at_utc"] != replayed["run_manifest"]["started_at_utc"]
