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
import inspect
import json
import os
import re
import subprocess
import sys
import time
from datetime import UTC, datetime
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
from hayes_verify import demo1a_assessment_package_writer as writer
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_git_reader as git_reader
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


@pytest.fixture(autouse=True)
def _redirect_run_output_root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """R26-02 (plan 26-13): every package the entry point seals lands under its run-output root,
    so no test in this file may seal into the real tree through that seam. This redirects the
    root to the test's own `tmp_path`, which every existing run root already sits under.

    The one documented exception is
    `test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file`: a real child
    process, which no monkeypatch can reach, and which cleans up after itself."""
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", tmp_path)


# ---------------------------------------------------------------------------------------------
# Shared fixture-run composition
# ---------------------------------------------------------------------------------------------


def _fixture_seams(tmp_path: Path, *, contract: dict, registry: dict) -> dict:
    """The two evidence seams `run_assessment` still takes from its caller, over the real
    fixture-repository registration -- the same composition
    `tests/test_demo1a_evidence_acquisition.py::_real_seams` uses, narrowed to this file's own
    imports (D25-04's own composition, reused by call shape rather than by import).

    The profile seam and the target seam are no longer the caller's to supply (CR-01, plan 26-09):
    `_run_pipeline` builds both from the documents the two gates returned, and derives the
    applicability records from the gated profile's own EMS pin."""
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    registration = registry[FIXTURE_REPOSITORY_NAME]
    repository_name = contract["repository"]["repository_name"]
    commit_sha = contract["repository"]["commit_sha"]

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
    seams = _fixture_seams(tmp_path, contract=contract, registry=registry)

    return entrypoint.run_assessment(
        target_contract=contract,
        profile=profile,
        registry=registry,
        run_root=tmp_path / "run",
        clock=FixedInstantClock(_FIXED_INSTANT),
        ems_repository_root=EMS_ROOT,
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
    """In-process `capsys` does no newline translation, so this test cannot see CR-04. The real
    byte-identity control is the real-subprocess
    `test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file`."""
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
    seams = _fixture_seams(tmp_path, contract=contract, registry=registry)

    result = entrypoint.run_assessment(
        target_contract=contract,
        profile=profile,
        registry=registry,
        run_root=tmp_path / "run",
        clock=FixedInstantClock(_FIXED_INSTANT),
        ems_repository_root=EMS_ROOT,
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
    seams = _fixture_seams(tmp_path, contract=contract, registry=registry)

    result = entrypoint.run_assessment(
        target_contract=contract,
        profile=profile,
        registry=registry,
        run_root=tmp_path / "run",
        clock=FixedInstantClock(_FIXED_INSTANT),
        ems_repository_root=EMS_ROOT,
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
    """T-26-105 (plan 26-10): the whole exit-code vocabulary, pinned by exact value."""
    codes = (
        entrypoint.EXIT_OK,
        entrypoint.EXIT_TARGET_REFUSED,
        entrypoint.EXIT_PROFILE_REFUSED,
        entrypoint.EXIT_SEAL_REFUSED,
        entrypoint.EXIT_EVALUATION_INCOMPLETE,
        entrypoint.EXIT_RUN_CLOCK_REFUSED,
    )
    assert len(set(codes)) == len(codes)
    assert entrypoint.EXIT_OK == 0
    assert codes == (0, 6, 7, 8, 9, 10), codes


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


def _fixture_set(fixture_root: Path) -> tuple[dict, dict, dict, dict]:
    """Build the fixture repository **once** under `fixture_root`, returning everything a run
    needs: `(contract, registry, profile, seams)`. Applicability records are no longer part of it:
    the pipeline derives them from the gated profile (CR-01, plan 26-09).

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
    seams = _fixture_seams(fixture_root, contract=contract, registry=registry)
    return contract, registry, profile, seams


def _drive_fixture_set(fixture_set: tuple, *, clock, run_root: Path) -> dict:
    """Run `run_assessment` once over an already-built `_fixture_set`, at `run_root`, under
    `clock`."""
    contract, registry, profile, seams = fixture_set
    return entrypoint.run_assessment(
        target_contract=contract,
        profile=profile,
        registry=registry,
        run_root=run_root,
        clock=clock,
        ems_repository_root=EMS_ROOT,
        **seams,
    )


def _seal_and_seams(fixture_root: Path, *, run_root: Path, instant: str) -> tuple[dict, dict, dict]:
    """Build one real fixture run, returning the sealed package alongside the registry and the two
    evidence seams that produced it -- so a replay test reuses the exact same seams (the same
    physical fixture repository) rather than rebuilding a second, divergent one."""
    contract, registry, profile, seams = _fixture_set(fixture_root)
    sealed = entrypoint.run_assessment(
        target_contract=contract,
        profile=profile,
        registry=registry,
        run_root=run_root,
        clock=FixedInstantClock(instant),
        ems_repository_root=EMS_ROOT,
        **seams,
    )["package"]
    return sealed, registry, seams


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


def _committer_instant_of(repository_root: Path, commit_sha: str) -> str:
    """The contracted commit's committer instant, measured test-side and independently of
    `demo1a_git_reader`: a read-only `git log -1 --format=%ct` under `_test_git_env()`, formatted
    to the frozen `utc_timestamp` shape in UTC."""
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(repository_root),
            "log",
            "-1",
            "--format=%ct",
            commit_sha,
        ],
        check=True,
        capture_output=True,
        cwd=repository_root,
        env=_test_git_env(),
        text=True,
    )
    epoch = int(completed.stdout.strip())
    return datetime.fromtimestamp(epoch, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist(
    tmp_path: Path, capsysbinary: pytest.CaptureFixture[bytes]
) -> None:
    """The acceptance test PACKAGE-03 literally asks for, over the surface the phase ships (CR-05,
    plan 26-11): the module-execution surface's `main`, called twice over one set of unchanged
    fixtures, with the production clock and **no** injected clock and **no** injected evidence
    timestamp. Nothing here reaches `run_assessment` directly or pins `recorded_at_utc`.

    The two runs start at least 1.1 s apart, so the run clock genuinely differs between them and
    the allowlist is exercised rather than vacuous: `started_at_utc` must differ. Once D3's three
    pointers are stripped, the two sealed packages must agree byte for byte.

    D26-05 (`26-DECISION-RUN-ID.md`, option A, "Digest suffix, clock prefix"): the `run_id` clock
    prefix varies, and its digest suffix is taken from the run's inputs, so over unchanged
    fixtures the suffix must be equal. Every evidence record carries the contracted commit's
    committer instant, measured here independently with a read-only git read."""
    paths = _write_main_inputs(tmp_path, repository_name=FIXTURE_REPOSITORY_NAME)
    del paths["--run-root"]
    run_a = tmp_path / "run_a"
    run_b = tmp_path / "run_b"

    exit_a = entrypoint.main([*_argv_of(paths), "--run-root", str(run_a)])
    capsysbinary.readouterr()
    time.sleep(1.1)
    exit_b = entrypoint.main([*_argv_of(paths), "--run-root", str(run_b)])
    capsysbinary.readouterr()

    assert exit_a == entrypoint.EXIT_OK
    assert exit_b == entrypoint.EXIT_OK
    left = json.loads((run_a / "package.json").read_bytes().decode("utf-8"))
    right = json.loads((run_b / "package.json").read_bytes().decode("utf-8"))

    left_instants = sorted({record["recorded_at_utc"] for record in left["evidence_records"]})
    right_instants = sorted({record["recorded_at_utc"] for record in right["evidence_records"]})
    assert entrypoint.packages_agree_except_volatile(left, right) is True, (
        f"run a evidence recorded_at_utc {left_instants}; "
        f"run b evidence recorded_at_utc {right_instants}"
    )
    assert left["run_manifest"]["started_at_utc"] != right["run_manifest"]["started_at_utc"]
    assert (
        left["run_manifest"]["run_id"].split("-")[2]
        == right["run_manifest"]["run_id"].split("-")[2]
    )

    contract = json.loads(paths["--target-contract"].read_bytes().decode("utf-8"))
    registry_document = json.loads(paths["--registry"].read_bytes().decode("utf-8"))
    fixture_root = Path(registry_document[FIXTURE_REPOSITORY_NAME]["repository_root"])
    expected_instant = _committer_instant_of(fixture_root, contract["repository"]["commit_sha"])
    assert right["evidence_records"], "the run produced no evidence records to check"
    for record in right["evidence_records"]:
        assert record["recorded_at_utc"] == expected_instant, (
            record["evidence_record_id"],
            record["recorded_at_utc"],
            expected_instant,
        )


def test_no_evidence_timestamp_is_read_from_the_run_clock() -> None:
    """CR-05's structural gate (T-26-108): the entry point never calls `default_clock` itself.
    The run clock is referenced exactly once, uncalled, as `clock=default_clock` -- the clock that
    drives D3's three pointers and nothing else."""
    tree = ast.parse(ENTRY_POINT_SOURCE.read_text(encoding="utf-8"))
    calls = [
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and (
            (isinstance(node.func, ast.Name) and node.func.id == "default_clock")
            or (isinstance(node.func, ast.Attribute) and node.func.attr == "default_clock")
        )
    ]
    assert calls == [], f"default_clock is called at lines {calls}"
    clock_keywords = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.keyword)
        and node.arg == "clock"
        and isinstance(node.value, ast.Name)
        and node.value.id == "default_clock"
    ]
    assert len(clock_keywords) == 1, [node.lineno for node in clock_keywords]


def test_an_unresolvable_evidence_instant_never_yields_a_plausible_timestamp(
    tmp_path: Path,
) -> None:
    """T-26-111: an unreadable contracted commit yields `None`, never a fabricated instant, and the
    sentinel `main` substitutes for it can never pass the frozen `utc_timestamp` pattern, so a
    record carrying it can never be schema-valid."""
    assert (
        entrypoint.fixture_evidence_recorded_at_utc(repository_root=tmp_path, commit_sha="0" * 40)
        is None
    )
    defs = json.loads(
        (REPO_ROOT / "schemas" / "demo1a_contract_defs.schema.json").read_bytes().decode("utf-8")
    )
    pattern = defs["$defs"]["utc_timestamp"]["pattern"]
    assert re.fullmatch(pattern, "2026-09-24T00:00:00Z"), pattern
    assert re.fullmatch(pattern, entrypoint.UNRESOLVED_EVIDENCE_INSTANT) is None


def test_the_phase_twenty_six_pin_revision_discriminates_a_path_this_phase_changed() -> None:
    """WR-11 (T-26-114): the byte-unchanged pin's own revision, through the same helper, reports a
    difference for a path Phase 26 modified -- so `_git_diff_quiet(PHASE_TWENTY_SIX_PIN_REVISION,
    ...)` is proven able to fail, and the pin is non-vacuous. The pin must also be an ancestor of
    HEAD, read-only, under `_test_git_env()`. This test never skips."""
    changed = ("src/hayes_verify/demo1a_profile_ancestry.py",)
    assert _git_diff_quiet(PHASE_TWENTY_SIX_PIN_REVISION, changed) != 0
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(REPO_ROOT),
            "merge-base",
            "--is-ancestor",
            PHASE_TWENTY_SIX_PIN_REVISION,
            "HEAD",
        ],
        check=False,
        capture_output=True,
        cwd=REPO_ROOT,
        env=_test_git_env(),
    )
    assert completed.returncode == 0, completed.stderr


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
    sealed, registry, seams = _seal_and_seams(
        tmp_path / "fixtures", run_root=tmp_path / "sealed-run", instant=_FIXED_INSTANT
    )

    replayed = entrypoint.replay_sealed_package(
        sealed,
        run_root=tmp_path / "replay-run",
        clock=FixedInstantClock("2026-09-23T00:00:10Z"),
        registry=registry,
        ems_repository_root=EMS_ROOT,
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
    sealed, registry, seams = _seal_and_seams(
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
        ems_repository_root=EMS_ROOT,
        **seams,
    )

    assert calls, "replay never reached evaluate_every_control -- it would have re-read instead"


def test_replay_reproduces_the_input_digest_component_of_the_run_id(tmp_path: Path) -> None:
    """A stricter addition D26-04 permits, never a substitute for PACKAGE-03's stripped comparison
    above: the replayed package's `run_id` digest suffix (D26-05) reproduces the sealed one's, even
    though the two runs' `started_at_utc` timestamps differ and so their full `run_id`s do not."""
    sealed, registry, seams = _seal_and_seams(
        tmp_path / "fixtures", run_root=tmp_path / "sealed-run", instant=_FIXED_INSTANT
    )

    replayed = entrypoint.replay_sealed_package(
        sealed,
        run_root=tmp_path / "replay-run",
        clock=FixedInstantClock("2026-09-23T00:00:20Z"),
        registry=registry,
        ems_repository_root=EMS_ROOT,
        **seams,
    )["package"]

    sealed_suffix = sealed["run_manifest"]["run_id"].split("-")[-1]
    replayed_suffix = replayed["run_manifest"]["run_id"].split("-")[-1]
    assert sealed_suffix == replayed_suffix
    assert sealed["run_manifest"]["started_at_utc"] != replayed["run_manifest"]["started_at_utc"]


# ---------------------------------------------------------------------------------------------
# CR-01 and WR-07 (plan 26-09): the pipeline runs on exactly what the gates approved
# ---------------------------------------------------------------------------------------------
#
# Every test below is a STRUCTURAL control. The orchestrator measured no outcome difference for a
# forged profile seam, a forged target seam or forced applicability: all three sealed packages
# identical at every top-level key, because every control at the current EMS pin resolves
# APPLICABILITY_UNRESOLVED (and EMS-CTRL-009 is UNSUPPORTED either way). So no test here asserts an
# outcome difference. They assert instead that a disagreeing seam cannot be supplied at all, and
# that the seams the collectors and evaluators actually receive derive from the gated documents.

_CALLER_SEAM_KEYWORDS: Final[tuple[str, ...]] = (
    "profile_provider",
    "target_provider",
    "applicability_records",
    "repository_root",
)
_REMOVED_CONTROL_ID: Final[str] = "EMS-CTRL-009"


def _profile_without(profile: dict, control_id: str) -> dict:
    """A deep copy of `profile` with `control_id`'s entry removed, asserting one entry actually
    went -- so the disagreeing seam genuinely disagrees rather than being a silent copy."""
    altered = copy.deepcopy(profile)
    altered["controls"] = [
        control for control in altered["controls"] if control.get("control_id") != control_id
    ]
    assert len(altered["controls"]) == len(profile["controls"]) - 1, control_id
    return altered


def test_the_entry_point_accepts_no_caller_supplied_profile_target_or_applicability_seam() -> None:
    """CR-01 (T-26-88/89/90): `run_assessment` has no parameter through which a caller could supply
    a profile seam, a target seam, applicability records or the authority anchor, and it does take
    the EMS repository root the pipeline derives applicability from."""
    parameters = inspect.signature(entrypoint.run_assessment).parameters
    present = sorted(name for name in _CALLER_SEAM_KEYWORDS if name in parameters)
    assert present == [], present
    assert "ems_repository_root" in parameters, sorted(parameters)


def test_replay_accepts_no_caller_supplied_profile_target_or_applicability_seam() -> None:
    """CR-01/ENTRY-02 (T-26-91): `replay_sealed_package` has neither a named seam parameter nor a
    `**` catch-all through which one could be forwarded to the pipeline."""
    parameters = inspect.signature(entrypoint.replay_sealed_package).parameters
    present = sorted(name for name in _CALLER_SEAM_KEYWORDS if name in parameters)
    assert present == [], present
    variadic = sorted(
        name
        for name, parameter in parameters.items()
        if parameter.kind is inspect.Parameter.VAR_KEYWORD
    )
    assert variadic == [], variadic
    assert "ems_repository_root" in parameters, sorted(parameters)


def test_a_disagreeing_profile_or_target_seam_cannot_be_supplied(tmp_path: Path) -> None:
    """A structural control (CR-01, T-26-88/89/91), never an outcome claim.

    The orchestrator measured that a profile seam missing EMS-CTRL-009, and a target seam naming
    another repository, both sealed a package identical to the honest run at every top-level key.
    So this test does not, and must not, assert any difference in outcome. It asserts that such a
    seam cannot be handed to the entry point at all: each call below uses exactly the new signature
    plus one extra seam keyword, and the `TypeError` must name that keyword. The keyword-name
    assertion is what stops this test passing on an unrelated `TypeError`.

    The replay legs pass a minimal sealed document carrying only the two content inputs replay
    reads. The call is rejected at argument binding, before either input is read."""
    contract, registry, profile, seams = _fixture_set(tmp_path / "fixtures")
    altered = _profile_without(profile, _REMOVED_CONTROL_ID)
    forged_target = {
        "refusal": None,
        "repository_name": "demo1a-substituted-repository",
        "commit_sha": contract["repository"]["commit_sha"],
    }
    extra_seams = {
        "profile_provider": lambda: altered,
        "target_provider": lambda: forged_target,
    }
    sealed = {
        "target_binding": {"target_contract": contract},
        "authority_binding": {"supported_control_profile": profile},
    }

    messages: dict[str, str] = {}
    for keyword, seam in extra_seams.items():
        with pytest.raises(TypeError) as excinfo:
            entrypoint.run_assessment(
                target_contract=contract,
                profile=profile,
                registry=registry,
                run_root=tmp_path / f"run-{keyword}",
                clock=FixedInstantClock(_FIXED_INSTANT),
                ems_repository_root=EMS_ROOT,
                **seams,
                **{keyword: seam},
            )
        messages[f"run_assessment/{keyword}"] = str(excinfo.value)

        with pytest.raises(TypeError) as excinfo:
            entrypoint.replay_sealed_package(
                sealed,
                registry=registry,
                run_root=tmp_path / f"replay-{keyword}",
                clock=FixedInstantClock(_FIXED_INSTANT),
                ems_repository_root=EMS_ROOT,
                **seams,
                **{keyword: seam},
            )
        messages[f"replay_sealed_package/{keyword}"] = str(excinfo.value)

    for leg, message in messages.items():
        keyword = leg.split("/", 1)[1]
        assert keyword in message, messages


def test_the_collectors_receive_seams_built_from_the_gated_documents(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """CR-01 (T-26-88/89): the profile seam and the target seam `assemble_control_evidence` actually
    receives answer with the gated profile and the resolved contract's own identity, and the two
    evidence seams are the caller's own objects, passed through unchanged."""
    recorded: list[dict] = []
    real_assemble = entrypoint.collectors.assemble_control_evidence

    def _recording_assemble(**kwargs: object) -> dict:
        recorded.append(dict(kwargs))
        return real_assemble(**kwargs)

    monkeypatch.setattr(entrypoint.collectors, "assemble_control_evidence", _recording_assemble)

    fixture_set = _fixture_set(tmp_path / "fixtures")
    contract, _registry, profile, seams = fixture_set
    result = _drive_fixture_set(
        fixture_set, clock=FixedInstantClock(_FIXED_INSTANT), run_root=tmp_path / "run"
    )

    assert result["exit_code"] == entrypoint.EXIT_OK
    assert len(recorded) == 1, len(recorded)
    kwargs = recorded[0]
    assert contracts.canonical_json_bytes(kwargs["profile_provider"]()) == (
        contracts.canonical_json_bytes(profile)
    )
    assert kwargs["target_provider"]() == {
        "refusal": None,
        "repository_name": contract["repository"]["repository_name"],
        "commit_sha": contract["repository"]["commit_sha"],
    }
    assert kwargs["repository_evidence_provider"] is seams["repository_evidence_provider"]
    assert kwargs["platform_evidence_provider"] is seams["platform_evidence_provider"]


def test_the_evaluators_receive_applicability_derived_from_the_gated_profile_pin(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """CR-01 (T-26-90): the applicability records `evaluate_every_control` receives equal this
    file's own independent derivation from the gated profile's EMS pin, computed with `EMS_ROOT`.
    Non-vacuous: the expected tuple is asserted non-empty first."""
    recorded: list[object] = []
    real_evaluate = entrypoint.evaluators.evaluate_every_control

    def _recording_evaluate(**kwargs: object) -> dict:
        recorded.append(kwargs["applicability_records"])
        return real_evaluate(**kwargs)

    monkeypatch.setattr(entrypoint.evaluators, "evaluate_every_control", _recording_evaluate)

    fixture_set = _fixture_set(tmp_path / "fixtures")
    profile = fixture_set[2]
    expected = _applicability_records_for(profile)
    assert expected, "the independent derivation is empty -- this control would be vacuous"

    _drive_fixture_set(
        fixture_set, clock=FixedInstantClock(_FIXED_INSTANT), run_root=tmp_path / "run"
    )

    assert len(recorded) == 1, len(recorded)
    assert tuple(recorded[0]) == expected


def test_the_authority_anchor_is_pinned_to_this_repository(tmp_path: Path) -> None:
    """WR-07 (T-26-92): the module-execution surface offers no flag that chooses the Phase 23
    gate's trust anchor -- `--repository-root` is an argparse usage error (`SystemExit(2)`),
    raised before any named file is read -- and a library run records this repository's own HEAD
    as `hayes_commit`."""
    missing = tmp_path / "missing"
    with pytest.raises(SystemExit) as excinfo:
        entrypoint.main(
            [
                "--repository-root",
                str(tmp_path),
                "--target-contract",
                str(missing / "contract.json"),
                "--profile",
                str(missing / "profile.json"),
                "--registry",
                str(missing / "registry.json"),
                "--run-root",
                str(missing / "run"),
            ]
        )
    assert excinfo.value.code == 2

    fixture_root = tmp_path / "fixture-run"
    fixture_root.mkdir()
    package = _drive_fixture_run(fixture_root)["package"]
    assert package["run_manifest"]["hayes_commit"] == git_reader.resolve_head_commit(
        repository_root=entrypoint.REPOSITORY_ROOT
    )


# ---------------------------------------------------------------------------------------------
# CR-04, WR-04, WR-05 and WR-06 (plan 26-10): output bytes and the refusal paths
# ---------------------------------------------------------------------------------------------

_UNREGISTERED_REPOSITORY_NAME: Final[str] = "demo1a-not-a-registered-repository"
_SIMULATED_INPUT_PROBLEM: Final[str] = "simulated input problem: a bundle could not be evaluated"


def _write_main_inputs(tmp_path: Path, *, repository_name: str) -> dict[str, Path]:
    """The four input files `main` reads, exactly as
    `test_the_stdout_json_and_the_sealed_file_are_byte_identical` builds them, over a contract
    naming `repository_name`. Returns the four paths keyed by the flag they are passed under."""
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    contract = _contract_for(repository_name, shas[-1])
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
    paths = {
        "--target-contract": tmp_path / "contract.json",
        "--profile": tmp_path / "profile.json",
        "--registry": tmp_path / "registry.json",
        "--run-root": tmp_path / "run",
    }
    paths["--target-contract"].write_text(json.dumps(contract), encoding="utf-8")
    paths["--profile"].write_text(json.dumps(profile), encoding="utf-8")
    paths["--registry"].write_text(json.dumps(registry_document), encoding="utf-8")
    return paths


def _argv_of(paths: dict[str, Path]) -> list[str]:
    argv: list[str] = []
    for flag, path in paths.items():
        argv.extend([flag, str(path)])
    return argv


def _is_sealed_run_directory(entry: Path) -> bool:
    """True only for a plain directory -- no link, no junction -- whose one entry is a plain
    regular file named `package.json`. Anything else, a writer temporary file beside it included,
    is not a run directory this file's cleanup may remove."""
    if entry.is_symlink() or entry.is_junction() or not entry.is_dir():
        return False
    children = list(entry.iterdir())
    if len(children) != 1:
        return False
    only = children[0]
    return only.name == "package.json" and only.is_file() and not only.is_symlink()


def _remove_new_sealed_run_directories(
    runs: Path, *, before: set[Path], runs_existed: bool, evidence: Path, evidence_existed: bool
) -> None:
    """Remove every run directory under `runs` that is not in `before` and holds only
    `package.json`, with `os.unlink` then `os.rmdir` -- never a recursive delete, so a directory
    holding anything else can never be removed by accident. Then remove `runs` and `evidence` only
    if they did not exist before. A new entry of any other shape fails loudly and is left for a
    human to investigate; nothing is removed for it. Any `OSError` propagates."""
    new = sorted(set(runs.iterdir()) - before) if runs.exists() else []
    unexpected: list[Path] = []
    for entry in new:
        if _is_sealed_run_directory(entry):
            os.unlink(entry / "package.json")
            os.rmdir(entry)
        else:
            unexpected.append(entry)
    if unexpected:
        raise AssertionError(
            f"the real run-output root holds new entries that are not a sealed run directory; "
            f"left in place for a human to investigate: {unexpected}"
        )
    if not runs_existed and runs.exists():
        os.rmdir(runs)
    if not evidence_existed and evidence.exists():
        os.rmdir(evidence)


def test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file(
    tmp_path: Path,
) -> None:
    """CR-04 (T-26-98): the real byte-identity control. A real child process runs the module, and
    its stdout is captured as bytes -- no `text=True` -- so the platform's own newline translation,
    which the in-process `capsys` test cannot see, is inside what is compared. `sys.executable` is
    the bound interpreter, because this runner was launched from it (T-1-28).

    R26-02 (plan 26-13): the child is given no run root, so it exercises the shipped default and
    seals under the real, gitignored `evidence/demo1a_runs/<run_id>/`. This is the one test in the
    file that writes to the real tree, because no monkeypatch reaches a child process. Its cleanup
    is not optional: `tests/test_aa4_run_record_sink.py:127` asserts `evidence/` does not exist. So
    the run-output root is snapshotted first, and a `finally` that catches nothing -- it also runs
    after a timeout or a failed assertion -- removes only the new run directories holding exactly
    `package.json`, then the directories this test created. The roots are computed here, never
    read from the entry-point module, whose constant the autouse fixture has patched."""
    paths = _write_main_inputs(tmp_path, repository_name=FIXTURE_REPOSITORY_NAME)
    del paths["--run-root"]
    evidence = REPO_ROOT / "evidence"
    runs = evidence / "demo1a_runs"
    evidence_existed = evidence.exists()
    runs_existed = runs.exists()
    before = set(runs.iterdir()) if runs_existed else set()

    try:
        completed = subprocess.run(
            [sys.executable, "-m", "hayes_verify.demo1a_run_entrypoint", *_argv_of(paths)],
            cwd=REPO_ROOT,
            capture_output=True,
            check=False,
            timeout=600,
        )

        assert completed.returncode == entrypoint.EXIT_OK, completed.stderr
        run_id = json.loads(completed.stdout.decode("utf-8"))["run_manifest"]["run_id"]
        sealed_bytes = (runs / run_id / "package.json").read_bytes()
        cr_count = completed.stdout.count(b"\r")
        sealed_cr_count = sealed_bytes.count(b"\r")
        measurement = (
            f"stdout {len(completed.stdout)} bytes with {cr_count} CR; "
            f"sealed file {len(sealed_bytes)} bytes with {sealed_cr_count} CR"
        )
        assert completed.stdout == sealed_bytes, measurement
        assert b"\r" not in completed.stdout, measurement
    finally:
        _remove_new_sealed_run_directories(
            runs,
            before=before,
            runs_existed=runs_existed,
            evidence=evidence,
            evidence_existed=evidence_existed,
        )

    assert evidence.exists() is evidence_existed


def test_a_stage_refusal_followed_by_a_seal_refusal_keeps_the_stage_exit_code_and_prints_nothing(
    tmp_path: Path, capsysbinary: pytest.CaptureFixture[bytes]
) -> None:
    """WR-05 (T-26-99/100). A target-refused run whose run root already holds a planted
    `package.json`: the stage refuses TARGET_REPOSITORY_NOT_REGISTERED, then the seal refuses
    PACKAGE_ALREADY_SEALED. The stage's exit code governs; the seal refusal is reported beside it,
    the planted file is untouched, and nothing unsealed is printed as if it were sealed."""
    planted = b'{"planted": true}\n'

    # The library leg.
    registration, shas = _registration_for(tmp_path, FIXTURE_REPOSITORY_NAME)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    contract = _contract_for(_UNREGISTERED_REPOSITORY_NAME, shas[-1])
    seams = _fixture_seams(tmp_path, contract=contract, registry=registry)
    library_root = tmp_path / "library-run"
    library_root.mkdir()
    (library_root / "package.json").write_bytes(planted)

    result = entrypoint.run_assessment(
        target_contract=contract,
        profile=_approved_profile(),
        registry=registry,
        run_root=library_root,
        clock=FixedInstantClock(_FIXED_INSTANT),
        ems_repository_root=EMS_ROOT,
        **seams,
    )

    assert result["exit_code"] == entrypoint.EXIT_TARGET_REFUSED, result["exit_code"]
    assert result["sealed"] is False
    assert result["seal"]["refusal"] == writer.PACKAGE_ALREADY_SEALED
    assert (library_root / "package.json").read_bytes() == planted

    # The `main` leg, over the same construct.
    main_root = tmp_path / "main-inputs"
    main_root.mkdir()
    paths = _write_main_inputs(main_root, repository_name=_UNREGISTERED_REPOSITORY_NAME)
    paths["--run-root"].mkdir()
    (paths["--run-root"] / "package.json").write_bytes(planted)
    capsysbinary.readouterr()

    exit_code = entrypoint.main(_argv_of(paths))

    captured = capsysbinary.readouterr()
    assert exit_code == entrypoint.EXIT_TARGET_REFUSED, exit_code
    assert captured.out == b"", captured.out[:200]
    lines = captured.err.decode("utf-8").splitlines()
    assert len(lines) == 1, lines
    marker = json.loads(lines[0])
    assert marker["sealed"] is False, marker
    assert marker["stage_refusal"] == "TARGET_REPOSITORY_NOT_REGISTERED", marker
    assert marker["seal_refusal"] == "PACKAGE_ALREADY_SEALED", marker
    assert (paths["--run-root"] / "package.json").read_bytes() == planted


def _install_short_evaluation(
    monkeypatch: pytest.MonkeyPatch, *, add_input_problem: bool
) -> dict[str, int]:
    """Wrap the real `evaluate_every_control` so it drops its last control result and, when
    `add_input_problem`, reports one input problem. Returns a dict the wrapper fills with the
    real result count, so a test can name the collected-versus-evaluated counts."""
    real_evaluate = entrypoint.evaluators.evaluate_every_control
    observed: dict[str, int] = {}

    def _short_evaluate(**kwargs: object) -> dict:
        evaluated = dict(real_evaluate(**kwargs))
        results = tuple(evaluated["control_results"])
        assert results, "the real evaluation returned no results -- this control would be vacuous"
        observed["real_count"] = len(results)
        evaluated["control_results"] = results[:-1]
        problems = tuple(evaluated.get("input_problems") or ())
        if add_input_problem:
            problems = (*problems, _SIMULATED_INPUT_PROBLEM)
        evaluated["input_problems"] = problems
        return evaluated

    monkeypatch.setattr(entrypoint.evaluators, "evaluate_every_control", _short_evaluate)
    return observed


def _assert_evaluation_refused(result: dict, observed: dict[str, int]) -> str:
    assert result["exit_code"] == entrypoint.EXIT_EVALUATION_INCOMPLETE, result["exit_code"]
    package = result["package"]
    assert package["control_results"] == []
    assert package["run_status"] == "NO_CONTROL_RESOLVED"
    assert contracts.assessment_package_problems(package) == []
    matching = [
        item
        for item in package["known_limitations"]
        if item["limitation_code"] == "EVALUATION_INPUT_INCOMPLETE"
    ]
    assert len(matching) == 1, package["known_limitations"]
    statement = matching[0]["statement"]
    real_count = observed["real_count"]
    assert f"evaluated {real_count - 1} of {real_count}" in statement, statement
    assert result["sealed"] is True
    return statement


def test_an_evaluation_input_problem_refuses_the_run_instead_of_sealing_a_short_result_set(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR-06 (T-26-101): an evaluation reporting an input problem and returning a short result
    set refuses the run with its own exit code. A refused run still seals its governed record."""
    observed = _install_short_evaluation(monkeypatch, add_input_problem=True)
    result = _drive_fixture_run(tmp_path)

    statement = _assert_evaluation_refused(result, observed)
    assert _SIMULATED_INPUT_PROBLEM in statement, statement


def test_a_result_count_mismatch_refuses_the_run(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR-06 (T-26-101): the count check stands on its own. No input problem is reported, only
    one result is missing, and the run is still refused."""
    observed = _install_short_evaluation(monkeypatch, add_input_problem=False)
    result = _drive_fixture_run(tmp_path)

    _assert_evaluation_refused(result, observed)


class _TwoCallClock:
    """A clock whose first instant is valid and whose second is malformed."""

    def __init__(self) -> None:
        self._calls = 0

    def __call__(self) -> dict:
        self._calls += 1
        if self._calls == 1:
            return {"instant_utc": _FIXED_INSTANT}
        return {"instant_utc": "2026-09-23 00:00:01"}


@pytest.mark.parametrize(
    "make_clock",
    [
        pytest.param(lambda: FixedInstantClock("2026-09-23T00:00:00.5Z"), id="fractional-seconds"),
        # The clock is `dict` itself: calling it returns `{}`, a dict with no `instant_utc`.
        pytest.param(lambda: dict, id="no-instant"),
        pytest.param(_TwoCallClock, id="malformed-second-instant"),
    ],
)
def test_a_malformed_run_clock_is_refused_with_its_own_exit_code(
    tmp_path: Path, make_clock: object
) -> None:
    """WR-04 (T-26-102): a clock returning a malformed or missing instant is a named refusal. No
    schema-valid package can carry such an instant, so nothing is sealed and no seal is attempted;
    the refusal is reported under `run_refusal`, never under `seal`."""
    fixture_set = _fixture_set(tmp_path / "fixtures")
    run_root = tmp_path / "run"

    result = _drive_fixture_set(fixture_set, clock=make_clock(), run_root=run_root)

    assert result["exit_code"] == entrypoint.EXIT_RUN_CLOCK_REFUSED, result["exit_code"]
    assert result["package"] is None
    assert result["sealed"] is False
    assert result["seal"] is None
    assert result["run_refusal"] == "RUN_CLOCK_INVALID"
    written = sorted(p for p in run_root.rglob("*") if p.is_file()) if run_root.exists() else []
    assert written == [], written


def test_a_filesystem_write_failure_seals_nothing_and_exits_with_the_seal_code(
    tmp_path: Path,
) -> None:
    """WR-04 (T-26-103): a run root that is a regular file makes the seal's directory creation
    fail. That reaches the caller as `EXIT_SEAL_REFUSED` with `PACKAGE_WRITE_FAILED`, not as an
    escaping `OSError`."""
    fixture_set = _fixture_set(tmp_path / "fixtures")
    run_root = tmp_path / "run"
    run_root.write_bytes(b"a regular file, not a directory\n")

    result = _drive_fixture_set(
        fixture_set, clock=FixedInstantClock(_FIXED_INSTANT), run_root=run_root
    )

    assert result["exit_code"] == entrypoint.EXIT_SEAL_REFUSED, result["exit_code"]
    assert result["sealed"] is False
    assert result["seal"]["refusal"] == "PACKAGE_WRITE_FAILED"


def test_a_head_resolution_failure_raises_before_anything_is_written(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR-04 (T-26-104): a git failure resolving `hayes_commit` is the documented named pre-package
    failure. It propagates as `GitReadError` before anything is written, and is never swallowed
    into a governed refusal. The fixture set is built before the patch is installed."""
    fixture_set = _fixture_set(tmp_path / "fixtures")
    run_root = tmp_path / "run"

    def _failing_resolve(**_kwargs: object) -> str:
        raise git_reader.GitReadError("simulated", verb="rev-parse")

    monkeypatch.setattr(entrypoint.git_reader, "resolve_head_commit", _failing_resolve)

    with pytest.raises(git_reader.GitReadError):
        _drive_fixture_set(fixture_set, clock=FixedInstantClock(_FIXED_INSTANT), run_root=run_root)

    assert not run_root.exists() or not any(run_root.iterdir())


# ---------------------------------------------------------------------------------------------
# R26-02 (developer ruling, 26-CLOSE-RULINGS.md; plan 26-13, IN-05): the run-output root
# ---------------------------------------------------------------------------------------------


def _drive_fixture_set_by_default(fixture_set: tuple, *, clock) -> dict:
    """Run `run_assessment` once over an already-built `_fixture_set` with **no** run root, so the
    package seals at the run-output root's per-run default."""
    contract, registry, profile, seams = fixture_set
    return entrypoint.run_assessment(
        target_contract=contract,
        profile=profile,
        registry=registry,
        clock=clock,
        ems_repository_root=EMS_ROOT,
        **seams,
    )


def _make_junction(target: Path, link: Path) -> None:
    """`_winapi.CreateJunction(target, link)`, failing loudly -- the shape of
    `tests/test_demo1a_assessment_package_writer.py::_make_junction`, copied rather than imported
    so this file never imports another test module's link helpers."""
    import _winapi

    try:
        _winapi.CreateJunction(str(target), str(link))
    except Exception as exc:  # noqa: BLE001 -- reported via pytest.fail, never swallowed
        pytest.fail(f"could not create a junction {link} -> {target}: {exc!r}")


def test_a_run_without_a_run_root_seals_under_the_run_output_root_by_run_id(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """R26-02 (T-26-128): a library run given no run root seals at
    `<run-output root>/<run_id>/package.json`."""
    runs = tmp_path / "runs"
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", runs)
    fixture_set = _fixture_set(tmp_path / "fixtures")

    result = _drive_fixture_set_by_default(fixture_set, clock=FixedInstantClock(_FIXED_INSTANT))

    package = result["package"]
    run_id = package["run_manifest"]["run_id"]
    assert result["exit_code"] == entrypoint.EXIT_OK, result["seal"]
    assert result["seal"]["relative_path"] == f"{run_id}/package.json", result["seal"]
    sealed = runs / run_id / "package.json"
    assert sealed.read_bytes() == contracts.canonical_json_bytes(package)


def test_main_without_a_run_root_seals_under_the_run_output_root(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsysbinary: pytest.CaptureFixture[bytes]
) -> None:
    """R26-02 (T-26-128): the module-execution surface's `--run-root` is optional. Without it the
    package seals at `<run-output root>/<run_id>/package.json`, stdout carries exactly those bytes
    and stderr carries nothing (plan 26-10's contract, unchanged)."""
    runs = tmp_path / "runs"
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", runs)
    paths = _write_main_inputs(tmp_path, repository_name=FIXTURE_REPOSITORY_NAME)
    del paths["--run-root"]
    capsysbinary.readouterr()

    exit_code = entrypoint.main(_argv_of(paths))

    captured = capsysbinary.readouterr()
    assert exit_code == entrypoint.EXIT_OK, captured.err
    run_id = json.loads(captured.out.decode("utf-8"))["run_manifest"]["run_id"]
    assert captured.out == (runs / run_id / "package.json").read_bytes()
    assert captured.err == b""


@pytest.mark.parametrize(
    "parts",
    [
        pytest.param(("outside", "r"), id="sibling"),
        pytest.param(("runs", "..", "escaped"), id="traversal"),
        pytest.param(
            ("tracked-shape", "tests", "fixtures", "must-not-exist-26-13"), id="tracked-shape"
        ),
    ],
)
def test_a_run_root_outside_the_run_output_root_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, parts: tuple[str, ...]
) -> None:
    """R26-02 (T-26-126): a run root that does not resolve under the run-output root is refused
    `PATH_OUTSIDE_ROOT` with `EXIT_SEAL_REFUSED`, and nothing is created. The tracked-path shape is
    rebuilt under `tmp_path`, never pointed at the repository; the real tracked path is covered
    without I/O by `test_the_run_root_check_refuses_a_tracked_repository_path_without_io`."""
    runs = tmp_path / "runs"
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", runs)
    run_root = tmp_path.joinpath(*parts)
    fixture_set = _fixture_set(tmp_path / "fixtures")

    result = _drive_fixture_set(
        fixture_set, clock=FixedInstantClock(_FIXED_INSTANT), run_root=run_root
    )

    assert result["exit_code"] == entrypoint.EXIT_SEAL_REFUSED, result["seal"]
    assert result["sealed"] is False
    assert result["seal"].get("refusal") == writer.PATH_OUTSIDE_ROOT, result["seal"]
    assert result["stage_refusal"] is None, result["stage_refusal"]
    assert not run_root.exists(), run_root
    assert not (tmp_path / "escaped").exists()


def test_the_run_root_check_refuses_a_tracked_repository_path_without_io() -> None:
    """R26-02 (T-26-126): the containment check is lexical and does no filesystem I/O, so the real
    tracked-path shape is tested here, through the pure function, and never through a run."""
    candidate = REPO_ROOT / "tests" / "fixtures" / "must-not-exist-26-13"

    with pytest.raises(writer.PackageSealRefusedError) as excinfo:
        entrypoint._run_root_segments(
            candidate, output_root=REPO_ROOT / "evidence" / "demo1a_runs"
        )

    assert excinfo.value.code == writer.PATH_OUTSIDE_ROOT
    assert not candidate.exists(), candidate


def test_a_stage_refused_run_outside_the_run_output_root_keeps_the_stage_exit_code(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """R26-02 with WR-05's rule (T-26-131): a target-refused run whose run root is outside the
    run-output root keeps the stage's exit code; the outside-root seal refusal is reported beside
    it, and nothing is created."""
    runs = tmp_path / "runs"
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", runs)
    fixture_root = tmp_path / "fixtures"
    fixture_root.mkdir()
    registration, shas = _registration_for(fixture_root, FIXTURE_REPOSITORY_NAME)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    contract = _contract_for(_UNREGISTERED_REPOSITORY_NAME, shas[-1])
    seams = _fixture_seams(fixture_root, contract=contract, registry=registry)
    run_root = tmp_path / "outside" / "r"

    result = entrypoint.run_assessment(
        target_contract=contract,
        profile=_approved_profile(),
        registry=registry,
        run_root=run_root,
        clock=FixedInstantClock(_FIXED_INSTANT),
        ems_repository_root=EMS_ROOT,
        **seams,
    )

    assert result["exit_code"] == entrypoint.EXIT_TARGET_REFUSED, result["exit_code"]
    assert result["sealed"] is False
    assert result["seal"].get("refusal") == writer.PATH_OUTSIDE_ROOT, result["seal"]
    assert not run_root.exists(), run_root


def test_a_link_under_the_run_output_root_that_escapes_it_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """R26-02 (T-26-127): a junction under the run-output root that points outside it is refused
    `PATH_OUTSIDE_ROOT` by the writer's own confinement walk, because the writer's seal root is the
    run-output root itself. The junction is created under `tmp_path` and removed in `finally`."""
    runs = tmp_path / "runs"
    outside = tmp_path / "outside"
    runs.mkdir()
    outside.mkdir()
    link = runs / "escape"
    _make_junction(outside, link)
    try:
        monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", runs)
        fixture_set = _fixture_set(tmp_path / "fixtures")

        result = _drive_fixture_set(
            fixture_set, clock=FixedInstantClock(_FIXED_INSTANT), run_root=link / "r"
        )

        assert result["exit_code"] == entrypoint.EXIT_SEAL_REFUSED, result["seal"]
        assert result["seal"].get("refusal") == writer.PATH_OUTSIDE_ROOT, result["seal"]
        written = sorted(outside.rglob("*"))
        assert written == [], written
    finally:
        os.rmdir(link)


@pytest.mark.parametrize("upper_cased", [False, True], ids=["plain", "upper-cased"])
def test_a_run_root_inside_the_run_output_root_is_accepted(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, upper_cased: bool
) -> None:
    """R26-02's positive control (T-26-130): a run root under the run-output root seals, including
    a case-variant spelling of it, so the refusal is not a blanket ban."""
    runs = tmp_path / "runs"
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", runs)
    run_root = Path(str(runs / "explicit-case").upper()) if upper_cased else runs / "explicit"
    fixture_set = _fixture_set(tmp_path / "fixtures")

    result = _drive_fixture_set(
        fixture_set, clock=FixedInstantClock(_FIXED_INSTANT), run_root=run_root
    )

    assert result["exit_code"] == entrypoint.EXIT_OK, result["seal"]
    sealed = Path(os.path.abspath(run_root)) / "package.json"
    assert sealed.read_bytes() == contracts.canonical_json_bytes(result["package"])


def test_two_same_second_default_runs_collide_and_the_second_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """R26-02 with D26-05 (T-26-129): two default runs in the same clock second over the same
    inputs share a `run_id`, so they share a per-run directory. The second is refused
    `PACKAGE_ALREADY_SEALED` and the first package is untouched."""
    runs = tmp_path / "runs"
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", runs)
    fixture_set = _fixture_set(tmp_path / "fixtures")

    first = _drive_fixture_set_by_default(fixture_set, clock=FixedInstantClock(_FIXED_INSTANT))
    run_id = first["package"]["run_manifest"]["run_id"]
    sealed = runs / run_id / "package.json"
    first_bytes = sealed.read_bytes()
    second = _drive_fixture_set_by_default(fixture_set, clock=FixedInstantClock(_FIXED_INSTANT))

    assert first["exit_code"] == entrypoint.EXIT_OK, first["seal"]
    assert second["exit_code"] == entrypoint.EXIT_SEAL_REFUSED, second["seal"]
    assert second["seal"].get("refusal") == writer.PACKAGE_ALREADY_SEALED, second["seal"]
    assert second["package"]["run_manifest"]["run_id"] == run_id
    assert first_bytes == contracts.canonical_json_bytes(first["package"])
    assert sealed.read_bytes() == first_bytes


# ---------------------------------------------------------------------------------------------
# R26-05 (developer ruling, 26-CLOSE-RULINGS.md; plan 26-14): a linked run-output root
# ---------------------------------------------------------------------------------------------
#
# Every link below is created under `tmp_path`, points at `tmp_path / "outside"`, and is removed
# in a `finally` block: `os.rmdir` for a junction, `os.unlink` for a symlink. The autouse
# `_redirect_run_output_root` keeps the real `evidence/` out of reach; no test here names it.

_LINK_KINDS: Final[tuple[str, ...]] = ("junction", "symlink")


def _make_symlink(target: Path, link: Path) -> None:
    """`os.symlink(target, link, target_is_directory=True)`, failing loudly on `OSError` -- the
    shape of `tests/test_demo1a_assessment_package_writer.py::_make_symlink`, copied rather than
    imported. A skipped symlink leg would be a vacuous control, so it is never skipped."""
    try:
        os.symlink(target, link, target_is_directory=True)
    except OSError as exc:
        pytest.fail(f"could not create a symlink {link} -> {target}: {exc!r}")


def _make_link(kind: str, target: Path, link: Path) -> None:
    if kind == "junction":
        _make_junction(target, link)
    else:
        _make_symlink(target, link)


def _remove_link(kind: str, link: Path) -> None:
    """Remove only the link itself, never what it points at: `os.rmdir` for a junction,
    `os.unlink` for a symlink."""
    if not os.path.lexists(link):
        return
    if kind == "junction":
        os.rmdir(link)
    else:
        os.unlink(link)


def _written_under(outside: Path) -> list[Path]:
    return sorted(outside.rglob("*"))


def _assert_linked_root_refused(result: dict, outside: Path) -> None:
    written = _written_under(outside)
    assert result["exit_code"] == entrypoint.EXIT_SEAL_REFUSED, (result["seal"], written)
    assert result["sealed"] is False, (result["seal"], written)
    assert result["seal"].get("refusal") == writer.PATH_OUTSIDE_ROOT, result["seal"]
    assert result["stage_refusal"] is None, result["stage_refusal"]
    assert written == [], written


@pytest.mark.parametrize("mode", ["default", "explicit"])
@pytest.mark.parametrize("kind", _LINK_KINDS)
def test_a_linked_run_output_root_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, kind: str, mode: str
) -> None:
    """R26-05 (T-26-139): a run-output root that is itself a junction or a symlink to an outside
    folder is refused `PATH_OUTSIDE_ROOT` with `EXIT_SEAL_REFUSED`, for the default per-run
    directory and for an explicit run root under it, and nothing lands outside."""
    outside = tmp_path / "outside"
    outside.mkdir()
    runs = tmp_path / "runs"
    fixture_set = _fixture_set(tmp_path / "fixtures")
    _make_link(kind, outside, runs)
    try:
        monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", runs)
        clock = FixedInstantClock(_FIXED_INSTANT)
        if mode == "default":
            result = _drive_fixture_set_by_default(fixture_set, clock=clock)
        else:
            result = _drive_fixture_set(fixture_set, clock=clock, run_root=runs / "r")

        _assert_linked_root_refused(result, outside)
    finally:
        _remove_link(kind, runs)


@pytest.mark.parametrize("kind", _LINK_KINDS)
def test_a_run_output_root_under_a_linked_ancestor_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, kind: str
) -> None:
    """R26-05 (T-26-140): a run-output root whose ancestor is a link is refused, including when
    the root itself does not exist yet and the first seal would create it through the link."""
    outside = tmp_path / "outside"
    outside.mkdir()
    ancestor = tmp_path / "anc"
    fixture_set = _fixture_set(tmp_path / "fixtures")
    _make_link(kind, outside, ancestor)
    try:
        runs = ancestor / "runs"
        assert not os.path.lexists(runs), runs
        monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", runs)

        result = _drive_fixture_set_by_default(
            fixture_set, clock=FixedInstantClock(_FIXED_INSTANT)
        )

        _assert_linked_root_refused(result, outside)
    finally:
        _remove_link(kind, ancestor)


def test_a_stage_refused_run_under_a_linked_run_output_root_keeps_the_stage_exit_code(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """R26-05 with WR-05's rule (T-26-141): a target-refused run under a linked run-output root
    keeps the stage's exit code; the linked-root seal refusal is reported beside it, and nothing
    lands outside."""
    outside = tmp_path / "outside"
    outside.mkdir()
    runs = tmp_path / "runs"
    fixture_root = tmp_path / "fixtures"
    fixture_root.mkdir()
    registration, shas = _registration_for(fixture_root, FIXTURE_REPOSITORY_NAME)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    contract = _contract_for(_UNREGISTERED_REPOSITORY_NAME, shas[-1])
    seams = _fixture_seams(fixture_root, contract=contract, registry=registry)
    _make_junction(outside, runs)
    try:
        monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", runs)

        result = entrypoint.run_assessment(
            target_contract=contract,
            profile=_approved_profile(),
            registry=registry,
            clock=FixedInstantClock(_FIXED_INSTANT),
            ems_repository_root=EMS_ROOT,
            **seams,
        )

        written = _written_under(outside)
        assert result["exit_code"] == entrypoint.EXIT_TARGET_REFUSED, result["exit_code"]
        assert result["sealed"] is False, (result["seal"], written)
        assert result["seal"].get("refusal") == writer.PATH_OUTSIDE_ROOT, result["seal"]
        assert written == [], written
    finally:
        os.rmdir(runs)


def test_main_under_a_linked_run_output_root_refuses_and_prints_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsysbinary: pytest.CaptureFixture[bytes]
) -> None:
    """R26-05 (T-26-142): the module-execution surface under a linked run-output root exits 8,
    prints nothing to stdout, and writes one `sealed: false` marker naming `PATH_OUTSIDE_ROOT` to
    stderr (plan 26-10's contract, unchanged)."""
    outside = tmp_path / "outside"
    outside.mkdir()
    runs = tmp_path / "runs"
    inputs = tmp_path / "main-inputs"
    inputs.mkdir()
    paths = _write_main_inputs(inputs, repository_name=FIXTURE_REPOSITORY_NAME)
    del paths["--run-root"]
    _make_junction(outside, runs)
    try:
        monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", runs)
        capsysbinary.readouterr()

        exit_code = entrypoint.main(_argv_of(paths))

        captured = capsysbinary.readouterr()
        written = _written_under(outside)
        assert exit_code == entrypoint.EXIT_SEAL_REFUSED, (exit_code, written)
        assert captured.out == b"", captured.out[:200]
        lines = captured.err.decode("utf-8").splitlines()
        assert len(lines) == 1, lines
        marker = json.loads(lines[0])
        assert marker["sealed"] is False, marker
        assert marker["seal_refusal"] == "PATH_OUTSIDE_ROOT", marker
        assert written == [], written
    finally:
        os.rmdir(runs)


def test_replay_under_a_linked_run_output_root_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """R26-05 (T-26-143): replay seals through the same `_run_pipeline`, so a replay under a
    linked run-output root is refused alike, and nothing lands outside."""
    plain_runs = tmp_path / "plain-runs"
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", plain_runs)
    sealed, registry, seams = _seal_and_seams(
        tmp_path / "fixtures", run_root=plain_runs / "r", instant=_FIXED_INSTANT
    )
    assert (plain_runs / "r" / "package.json").is_file()

    outside = tmp_path / "outside"
    outside.mkdir()
    linked_runs = tmp_path / "linked-runs"
    _make_junction(outside, linked_runs)
    try:
        monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", linked_runs)

        result = entrypoint.replay_sealed_package(
            sealed,
            clock=FixedInstantClock("2026-09-23T00:00:10Z"),
            registry=registry,
            ems_repository_root=EMS_ROOT,
            **seams,
        )

        _assert_linked_root_refused(result, outside)
    finally:
        os.rmdir(linked_runs)


def test_the_output_root_link_check_refuses_without_writing(tmp_path: Path) -> None:
    """R26-05 (T-26-144's positive leg, T-26-139's negative leg): the pure check refuses a linked
    root with `PATH_OUTSIDE_ROOT`, and accepts a root whose missing components are skipped and
    whose existing ancestors are real. No seal is attempted and nothing is written."""
    outside = tmp_path / "outside"
    outside.mkdir()
    runs = tmp_path / "runs"
    _make_junction(outside, runs)
    try:
        with pytest.raises(writer.PackageSealRefusedError) as excinfo:
            entrypoint._require_unlinked_output_root(runs)
        assert excinfo.value.code == writer.PATH_OUTSIDE_ROOT
        assert _written_under(outside) == []
    finally:
        os.rmdir(runs)

    absent = tmp_path / "plain" / "absent"
    assert entrypoint._require_unlinked_output_root(absent) is None
    assert not (tmp_path / "plain").exists()


@pytest.mark.parametrize("state", ["existing", "absent"])
def test_a_plain_run_output_root_still_seals(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, state: str
) -> None:
    """R26-05's positive control (T-26-144): a plain, real run-output root still seals, whether it
    exists beforehand or is created by the first seal, so the refusal is not a blanket ban."""
    runs = tmp_path / "runs"
    if state == "existing":
        runs.mkdir()
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", runs)
    fixture_set = _fixture_set(tmp_path / "fixtures")

    result = _drive_fixture_set_by_default(fixture_set, clock=FixedInstantClock(_FIXED_INSTANT))

    assert result["exit_code"] == entrypoint.EXIT_OK, result["seal"]
    run_id = result["package"]["run_manifest"]["run_id"]
    sealed = runs / run_id / "package.json"
    assert sealed.read_bytes() == contracts.canonical_json_bytes(result["package"])
