"""D21-16, amended by D21-16a: proves, rather than asserts, that the repository-wide credential
sweep reaches the proposed golden package location, with a planted-marker negative control.

**D21-16a ruling, verbatim (2026-09-17).** Research measured that
`tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository` sweeps only the fixed
13-file Phase-1 tuple `PHASE_FILES_OWNED` and cannot reach a new directory. Asked which sweep
D21-16's coverage test binds to, the developer selected: **"Repo-wide sweep (Recommended)."** This
module therefore binds to `tests/test_aa4_suite_credential_sweep.py`'s own
`test_no_real_credential_or_key_material_in_the_repository` -- never to the Phase-1 test or its
`PHASE_FILES_OWNED` tuple, both of which stay byte-unchanged (D21-16a; CLAUDE.md's closed-surface
override 15).

**Why the Phase-1 test is not used.** `PHASE_FILES_OWNED` is a fixed, asserted-length-13 tuple of
file paths (`tests/test_aa4_launcher_purity.py:303-318`, `assert len(PHASE_FILES_OWNED) == 13`). A
new golden-package directory is not, and structurally cannot become, a member of a closed tuple
whose own length is pinned -- widening it would be an edit to a closed surface this phase forbids.
The repository-wide sweep's `_scanned_surface()`, by contrast, is derived at call time from two
read-only `git ls-files` invocations, so a new tracked-or-untracked-not-ignored path is reached
without any edit to the sweep itself.

**Why the negative control runs in a throwaway repository.** Planting a real token-shaped marker
inside this worktree would turn the real sweep red for everyone until removed, and would itself be
exactly the kind of stray scratch file CLAUDE.md's protected-worktree override forbids. Instead
`test_a_marker_planted_in_the_golden_directory_fails_the_repository_wide_sweep` builds a throwaway
repository under `tmp_path`, copies this repository's own `.gitignore` bytes into it so ignore
semantics match, writes the golden fixture and a planted marker at the same relative paths, points
the sweep module's `REPO_ROOT` at the throwaway root, and calls the real test function.
`_run_git_ls_files` and `_scan_surface_collecting_skips` both read the module-global `REPO_ROOT`,
so the patched run exercises the exact code path the real sweep runs, not a reimplementation of it.

**Why the offender message is asserted, not just the exception.** The real test's later assertion
compares the observed skipped-path set against `_PINNED_UNREADABLE_PATHS` (nine `.vs/` files that
do not exist in a throwaway repository). In a throwaway repository that later assertion fails too,
so a bare `pytest.raises(AssertionError)` would pass even if the offender scan found nothing at
all. Every test below that expects the real function to raise therefore also asserts the message
text: the offender-substring prefix `_OFFENDER_MESSAGE_PREFIX` and the specific path expected to
appear (or, for the negative/boundary leg, that the prefix is absent).

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_golden_package_sweep_coverage.py \\
        tests/test_aa4_suite_credential_sweep.py tests/test_aa4_launcher_purity.py
"""

from __future__ import annotations

import contextlib
import json
from collections.abc import Iterator
from pathlib import Path
from typing import Final

import pytest
import test_aa4_suite_credential_sweep as sweep
import test_demo1a_readonly_proof as readonly_proof_tests
from test_demo1a_evidence_acquisition import _approved_profile
from test_demo1a_profile_consumption_gate import _init_throwaway
from test_demo1a_target_resolution import (
    FIXTURE_REPOSITORY_NAME,
    SUBSTITUTED_REPOSITORY_NAME,
    _build_fixture_repository,
    _contract_for,
    _recipe_entry,
    _registration_for,
)

from hayes_verify import demo0_summary, demo1a_contracts
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_platform_evidence_provider as platform_evidence_provider
from hayes_verify import demo1a_repository_evidence_provider as repository_evidence_provider
from hayes_verify import demo1a_run_entrypoint as entrypoint
from hayes_verify.aa4_run_record_sink import FixedInstantClock

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

GOLDEN_PACKAGE_ROOT: Final[str] = "tests/fixtures/demo1a/golden/"
EXPECTED_GOLDEN_FILES: Final[tuple[str, ...]] = (
    "tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json",
    "tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json",
    "tests/fixtures/demo1a/golden/phase26-substituted-repository-run/package.json",
    "tests/fixtures/demo1a/golden/phase26-target-not-registered-refusal/package.json",
)
IGNORED_RUN_ROOT: Final[str] = "evidence/demo1a_runs/"
_OFFENDER_MESSAGE_PREFIX: Final[str] = (
    "credential/key-material pattern(s) found outside the pinned exclusion set"
)


@pytest.fixture(autouse=True)
def _redirect_run_output_root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """R26-02 (plan 26-13): every package the entry point seals lands under its run-output root,
    so no test in this file may seal into the real tree through that seam. This redirects the
    root to the test's own `tmp_path`, which every golden builder's run root already sits under.
    The one real-process test that does write to the real, gitignored root lives in
    `tests/test_demo1a_run_entrypoint.py` and cleans up after itself."""
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", tmp_path, raising=False)


def _planted_marker_json() -> bytes:
    """A token-shaped marker built from fragments at call time -- this file's own source never
    holds a contiguous, real-shaped token (D21-16's own prohibition, and the same discipline
    `test_aa4_suite_credential_sweep.py` applies to its mandatory controls)."""
    value = "gh" + "p_" + "A" * 36
    return json.dumps({"planted": value}).encode("utf-8")


def _throwaway_with_gitignore(tmp_path: Path) -> Path:
    """A bare throwaway repository (`_init_throwaway`, 21-02) carrying this repository's own
    `.gitignore` bytes, so the throwaway's ignore semantics match this repository's -- the golden
    directory is not ignored, `evidence/` is."""
    repo = _init_throwaway(tmp_path, "sweep")
    (repo / ".gitignore").write_bytes((REPO_ROOT / ".gitignore").read_bytes())
    return repo


# ---- Task 1: the golden fixture's place on the repository-wide sweep surface --------------------


def test_the_golden_package_root_holds_exactly_the_pinned_fixture_files() -> None:
    """The set of files actually on disk under `GOLDEN_PACKAGE_ROOT` equals `EXPECTED_GOLDEN_FILES`
    exactly -- a stray or missing file under the golden root is caught here rather than only by the
    membership test below silently checking fewer files than exist."""
    golden_dir = REPO_ROOT / GOLDEN_PACKAGE_ROOT
    assert golden_dir.is_dir(), f"golden package root does not exist: {golden_dir}"
    found = tuple(
        sorted(
            path.relative_to(REPO_ROOT).as_posix()
            for path in golden_dir.rglob("*")
            if path.is_file()
        )
    )
    assert found == EXPECTED_GOLDEN_FILES, (
        f"golden package root holds an unexpected file set: found {found}, "
        f"expected {EXPECTED_GOLDEN_FILES}"
    )


def test_every_golden_package_file_is_on_the_credential_sweep_surface() -> None:
    """Every file `EXPECTED_GOLDEN_FILES` names is a member of the real sweep's own
    `_scanned_surface()`, is neither a pinned exclusion nor a pinned unreadable path, and is
    actually read (not skipped) with zero offender matches -- the coverage claim measured directly
    against the real sweep module, never reimplemented."""
    surface = set(sweep._scanned_surface())
    for golden_file in EXPECTED_GOLDEN_FILES:
        assert golden_file in surface, (
            "golden package file is not on the credential sweep's scanned surface: "
            f"{golden_file}"
        )
        assert golden_file not in sweep._PINNED_EXCLUDED_FILES, (
            f"golden package file is in the sweep's pinned exclusion set: {golden_file}"
        )
        assert golden_file not in sweep._PINNED_UNREADABLE_PATHS, (
            f"golden package file is in the sweep's pinned unreadable set: {golden_file}"
        )

    offenders, skipped = sweep._scan_surface_collecting_skips(EXPECTED_GOLDEN_FILES)
    assert offenders == {}, offenders
    assert skipped == (), skipped


def test_the_golden_fixture_package_is_schema_valid() -> None:
    """Every golden `EXPECTED_GOLDEN_FILES` names is a schema- and semantically-valid assessment
    package with no problems. `tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json` is
    never the output of a run (D21-16's own prohibition); the three phase-26 goldens are a
    deliberate, narrower exception D26-01 asks for -- see `_GOLDEN_SCENARIO_BUILDERS` below."""
    for relative_path in EXPECTED_GOLDEN_FILES:
        document = json.loads((REPO_ROOT / relative_path).read_bytes().decode("utf-8"))
        assert demo1a_contracts.assessment_package_problems(document) == [], relative_path


def test_a_marker_planted_in_the_golden_directory_fails_the_repository_wide_sweep(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The load-bearing negative control D21-16 requires: a token-shaped marker planted under the
    golden root of a throwaway repository makes the real sweep test function fail with its
    offender message naming the planted path, while the unmarked golden copy beside it is not
    named."""
    repo = _throwaway_with_gitignore(tmp_path)

    golden_relative = EXPECTED_GOLDEN_FILES[0]
    golden_bytes = (REPO_ROOT / golden_relative).read_bytes()
    golden_target = repo / golden_relative
    golden_target.parent.mkdir(parents=True, exist_ok=True)
    golden_target.write_bytes(golden_bytes)

    planted_relative = "tests/fixtures/demo1a/golden/planted-marker/package.json"
    planted_target = repo / planted_relative
    planted_target.parent.mkdir(parents=True, exist_ok=True)
    planted_target.write_bytes(_planted_marker_json())

    monkeypatch.setattr(sweep, "REPO_ROOT", repo)

    surface = sweep._scanned_surface()
    assert golden_relative in surface, f"golden path not on throwaway surface: {golden_relative}"
    assert planted_relative in surface, (
        f"planted-marker path not on throwaway surface: {planted_relative}"
    )

    with pytest.raises(AssertionError) as excinfo:
        sweep.test_no_real_credential_or_key_material_in_the_repository()

    message = str(excinfo.value)
    assert _OFFENDER_MESSAGE_PREFIX in message, message
    assert planted_relative in message, message
    assert golden_relative not in message, message


# ---- Task 2: the boundary that makes the golden-location coverage claim mean something ----------


def test_a_marker_under_the_ignored_run_root_is_off_the_sweep_surface(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The converse of the planted-marker control above: a marker planted under the *ignored* run
    root (`evidence/demo1a_runs/`, `.gitignore:12`) is not on the derived surface at all, and the
    real sweep does not report the offender substring for it -- the boundary that makes the golden
    location's own coverage claim meaningful, rather than trivially true because the sweep would
    catch anything anywhere. This is also a disclosure: ignored run output is never covered by this
    sweep (T-21-45, accepted by design -- start ruling Q11)."""
    repo = _throwaway_with_gitignore(tmp_path)

    marker_relative = f"{IGNORED_RUN_ROOT}planted-marker/package.json"
    marker_target = repo / marker_relative
    marker_target.parent.mkdir(parents=True, exist_ok=True)
    marker_target.write_bytes(_planted_marker_json())

    monkeypatch.setattr(sweep, "REPO_ROOT", repo)

    surface = sweep._scanned_surface()
    assert marker_relative not in surface, (
        f"a marker planted under the ignored run root was on the scanned surface: {marker_relative}"
    )

    try:
        sweep.test_no_real_credential_or_key_material_in_the_repository()
    except AssertionError as exc:
        assert _OFFENDER_MESSAGE_PREFIX not in str(exc), str(exc)


# ---- Plan 26-05 Task 1: the three phase-26 goldens, and proof each reproduces --------------------
#
# D26-01 (locked): three goldens, one per fixture target repository (`demo1a-fixture-repository`,
# `demo1a-substituted-repository`) plus one for a deliberately refused run
# (`TARGET_REPOSITORY_NOT_REGISTERED`). Every one of the three below is produced by driving the
# real `demo1a_run_entrypoint.run_assessment` over fixture inputs -- this file's own D21-16
# prohibition on a golden being "the output of a run" does not apply to these three; D26-01 asks
# for exactly that, in a narrower and deliberate exception
# `test_the_golden_fixture_package_is_schema_valid`'s own docstring names.

_FIXED_GOLDEN_INSTANT: Final[str] = "2026-09-23T00:00:00Z"
_EMS_ROOT: Final[Path] = REPO_ROOT.parent / "ems"

# 2026-09-23T00:00:00Z, in epoch seconds: the author and committer instant every Phase 26 fixture
# rebuild is pinned to (WR-08, plan 26-12).
_PINNED_FIXTURE_COMMIT_EPOCH: Final[int] = 1790121600


@contextlib.contextmanager
def _pinned_fixture_commit_clock(*, epoch: int = _PINNED_FIXTURE_COMMIT_EPOCH) -> Iterator[None]:
    """Pin the throwaway fixture builder's author/committer date and identity, for this context
    only (WR-08, plan 26-12), so a rebuilt recipe commits to the same SHAs every time.

    **Why the pin is scoped to this file.** `_commit_files_in_throwaway` lives in
    `tests/test_demo1a_profile_consumption_gate.py` and is reached, directly or through
    `_build_fixture_repository`/`_registration_for`, by nine test files across Phases 21 to 26.
    Pinning inside the shared builder would make every same-recipe rebuild in eight other files
    identical, and whether any of them depends on distinct SHAs was never measured. So the pin is
    applied only inside this context manager, and
    `test_the_pinned_commit_clock_is_scoped_to_its_context` proves it is gone on exit.

    **Why ambient variables cannot pin anything.** Every throwaway git call goes through
    `test_demo1a_readonly_proof._throwaway_git`, which builds the child environment with
    `_allowlisted_git_env()`. That environment is *rebuilt* from
    `demo1a_git_reader.ALLOWED_GIT_ENV_NAMES` and admits no `GIT_*_DATE` or identity variable, so
    `monkeypatch.setenv("GIT_COMMITTER_DATE", ...)` is silently dropped. This context therefore
    replaces `_allowlisted_git_env` on the `test_demo1a_readonly_proof` module object, which
    `_throwaway_git` resolves through its own module globals at call time. `_throwaway_git`'s
    redirect assertion rejects only `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE` and
    `GIT_COMMON_DIR`, so the date and identity variables pass it."""
    original = readonly_proof_tests._allowlisted_git_env
    stamp = f"@{epoch} +0000"

    def _pinned_env() -> dict[str, str]:
        env = original()
        env["GIT_AUTHOR_DATE"] = stamp
        env["GIT_COMMITTER_DATE"] = stamp
        env["GIT_AUTHOR_NAME"] = "Throwaway Author"
        env["GIT_COMMITTER_NAME"] = "Throwaway Author"
        env["GIT_AUTHOR_EMAIL"] = "throwaway@example.invalid"
        env["GIT_COMMITTER_EMAIL"] = "throwaway@example.invalid"
        return env

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(readonly_proof_tests, "_allowlisted_git_env", _pinned_env)
        yield


# The one extra `known_limitations` entry every phase-26 golden carries, beyond what a real run of
# `run_assessment` produces on its own. Appended once, after the real pipeline has run and before
# the writer seals the result -- both golden generation and `test_each_phase_twenty_six_golden_
# reproduces_from_a_fresh_run` below read this identical tuple, so the two can never drift into
# differently-worded copies of the same disclosure. The seal's own residual is no longer disclosed
# here: after plan 26-07's hard-link publish it is `PACKAGE_SEAL_DIRECTORY_SWAP_RESIDUAL_ACCEPTED`,
# carried by every real package from `demo1a_run_entrypoint._BASE_KNOWN_LIMITATIONS` (WR-01).
_PHASE_TWENTY_SIX_GOLDEN_KNOWN_LIMITATIONS: Final[tuple[dict, ...]] = (
    {
        "limitation_code": "FIXTURE_RUN_NOT_A_REAL_ASSESSMENT",
        "statement": (
            "This package was sealed from a fixture-only run over an authored recipe "
            "repository (mirrors tests/fixtures/aa4_runs/golden_sealed_run_002_FIXTURE_NOT_A_"
            "REAL_RUN.json's own naming convention); it acquired nothing live and stands for "
            "no real target's actual state."
        ),
    },
)


def _golden_fixture_seams(recipe_repository_name: str, *, contract: dict, registry: dict) -> dict:
    """The two evidence seams `run_assessment` still takes from its caller, over
    `recipe_repository_name`'s own recipe entry -- mirrors
    `tests/test_demo1a_run_entrypoint.py::_fixture_seams`, generalised to a caller-named recipe
    entry so this file can drive either fixture repository, or the refusal contract's own
    unregistered name, without a third copy of this composition. The profile seam, the target seam
    and the applicability records are built inside the pipeline from the gated documents (CR-01,
    plan 26-09), so this file no longer supplies them.

    The evidence instant is the production derivation `main` uses (CR-05, plan 26-11): the
    contracted commit's committer instant, never an injected constant (plan 26-12)."""
    entry = _recipe_entry(recipe_repository_name)
    registration = registry[recipe_repository_name]
    repository_name = contract["repository"]["repository_name"]
    commit_sha = contract["repository"]["commit_sha"]
    recorded_at_utc = entrypoint.fixture_evidence_recorded_at_utc(
        repository_root=registration.repository_root, commit_sha=commit_sha
    )
    if recorded_at_utc is None:
        raise AssertionError(
            f"no committer instant for the contracted commit {commit_sha!r} in "
            f"{registration.repository_root}"
        )

    repository_seam = repository_evidence_provider.RepositoryEvidenceSource(
        repository_root=registration.repository_root,
        commit_sha=commit_sha,
        repository_name=repository_name,
        acquisition_paths=tuple(entry["evidence_paths"]),
        recorded_at_utc=recorded_at_utc,
    )
    platform_seam = platform_evidence_provider.PlatformEvidenceSource(
        recorded_at_utc=recorded_at_utc
    )

    return {
        "repository_evidence_provider": repository_seam,
        "platform_evidence_provider": platform_seam,
    }


def _golden_fixture_repository_run(fixture_root: Path, run_root: Path) -> dict:
    """D26-01's first golden: the positive path over `demo1a-fixture-repository`."""
    fixture_root.mkdir(parents=True, exist_ok=True)
    registration, shas = _registration_for(fixture_root, FIXTURE_REPOSITORY_NAME)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    contract = _contract_for(FIXTURE_REPOSITORY_NAME, shas[-1])
    profile = _approved_profile()
    seams = _golden_fixture_seams(FIXTURE_REPOSITORY_NAME, contract=contract, registry=registry)
    return entrypoint.run_assessment(
        target_contract=contract,
        profile=profile,
        registry=registry,
        run_root=run_root,
        clock=FixedInstantClock(_FIXED_GOLDEN_INSTANT),
        ems_repository_root=_EMS_ROOT,
        **seams,
    )["package"]


def _golden_substituted_repository_run(fixture_root: Path, run_root: Path) -> dict:
    """D26-01's second golden: the positive path over `demo1a-substituted-repository`'s own
    registration -- whatever the real pipeline produces for it (a planner decision, not a developer
    ruling; 26-05-PLAN.md's own binding decision forbids pre-asserting the outcome)."""
    fixture_root.mkdir(parents=True, exist_ok=True)
    registration, shas = _registration_for(fixture_root, SUBSTITUTED_REPOSITORY_NAME)
    registry = {SUBSTITUTED_REPOSITORY_NAME: registration}
    contract = _contract_for(SUBSTITUTED_REPOSITORY_NAME, shas[-1])
    profile = _approved_profile()
    seams = _golden_fixture_seams(SUBSTITUTED_REPOSITORY_NAME, contract=contract, registry=registry)
    return entrypoint.run_assessment(
        target_contract=contract,
        profile=profile,
        registry=registry,
        run_root=run_root,
        clock=FixedInstantClock(_FIXED_GOLDEN_INSTANT),
        ems_repository_root=_EMS_ROOT,
        **seams,
    )["package"]


def _golden_target_not_registered_refusal_run(fixture_root: Path, run_root: Path) -> dict:
    """D26-01's third golden: `TARGET_REPOSITORY_NOT_REGISTERED`, reached through the real entry
    point by a contract naming a repository absent from the registry -- no new fixture content, and
    it does not collide with `demo1a-substituted-repository`'s own job above (26-05-PLAN.md's own
    binding decision)."""
    fixture_root.mkdir(parents=True, exist_ok=True)
    registration, shas = _registration_for(fixture_root, FIXTURE_REPOSITORY_NAME)
    registry = {FIXTURE_REPOSITORY_NAME: registration}
    contract = _contract_for("demo1a-not-a-registered-repository", shas[-1])
    profile = _approved_profile()
    seams = _golden_fixture_seams(FIXTURE_REPOSITORY_NAME, contract=contract, registry=registry)
    return entrypoint.run_assessment(
        target_contract=contract,
        profile=profile,
        registry=registry,
        run_root=run_root,
        clock=FixedInstantClock(_FIXED_GOLDEN_INSTANT),
        ems_repository_root=_EMS_ROOT,
        **seams,
    )["package"]


def _with_golden_known_limitations(package: dict) -> dict:
    """A copy of `package` with `_PHASE_TWENTY_SIX_GOLDEN_KNOWN_LIMITATIONS` appended -- the one
    place both golden generation and this file's own reproduction check apply the amendment, so
    they can never drift into two differently-worded copies."""
    amended = dict(package)
    amended["known_limitations"] = list(package["known_limitations"]) + list(
        _PHASE_TWENTY_SIX_GOLDEN_KNOWN_LIMITATIONS
    )
    return amended


# The scenario builder for each of the three new goldens, keyed by the golden's own relative path.
_GOLDEN_SCENARIO_BUILDERS: Final[dict] = {
    "tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json": (
        _golden_fixture_repository_run
    ),
    "tests/fixtures/demo1a/golden/phase26-substituted-repository-run/package.json": (
        _golden_substituted_repository_run
    ),
    "tests/fixtures/demo1a/golden/phase26-target-not-registered-refusal/package.json": (
        _golden_target_not_registered_refusal_run
    ),
}

# `demo0_summary.strip_volatile_fields`'s pointer set for this file's OWN cross-session
# reproduction claim -- wider than `demo1a_run_entrypoint.PACKAGE_VOLATILE_FIELD_POINTERS` (D3's
# exact three, used for every *within-session* determinism claim elsewhere in this phase) because a
# committed golden is compared against a run built in a **separate process, possibly much later**.
# Two measured sources of divergence D3's pointer set was never asked to cover:
#
# 1. The fixture commit clock -- now fixed at its source, not stripped (WR-08, plan 26-12). The
#    throwaway fixture repository this file rebuilds (`_registration_for` ->
#    `_build_fixture_repository` -> `_commit_files_in_throwaway`) commits its recipe through
#    `git commit-tree`, which used to stamp the real committer clock, so two rebuilds of the
#    identical recipe produced two different leaf commit SHAs. Every rebuild in this file now runs
#    inside `_pinned_fixture_commit_clock`, so the target commit SHA and `target_contract_sha256`
#    are deterministic and are compared: the target identity binding is exactly what a golden
#    exists to pin.
# 2. `/run_manifest/hayes_commit`: this repository's own HEAD at run time, which necessarily
#    advances with every commit this very plan makes -- including its own. A golden sealed today and
#    reproduced next week, over an unrelated later commit, is never reproduced by
#    `packages_agree_except_volatile` alone; that function's D3 pointer set was written for two runs
#    inside one test session, never for a fixture committed to history and re-verified later.
#
# The one added pointer is not added to `PACKAGE_VOLATILE_FIELD_POINTERS` itself: D3 is locked at
# exactly three pointers (`_require_pointer_cardinality`'s own pin in `demo1a_run_entrypoint.py`),
# and the addition here is specific to this file's cross-session claim, never to PACKAGE-03's
# within-session one. `test_the_golden_reproduction_ignores_exactly_four_pointers` pins the set.
_GOLDEN_REPRODUCTION_IGNORED_POINTERS: Final[frozenset[str]] = frozenset(
    entrypoint.PACKAGE_VOLATILE_FIELD_POINTERS | {"/run_manifest/hayes_commit"}
)


def _golden_reproduces(golden: dict, fresh: dict) -> bool:
    """`golden` and a freshly-rebuilt `fresh` agree once `_GOLDEN_REPRODUCTION_IGNORED_POINTERS` is
    stripped from each -- this file's own cross-session widening of PACKAGE-03's byte rule, reusing
    `demo0_summary.strip_volatile_fields` by import exactly as `packages_agree_except_volatile`
    does, never restating the pointer walker."""
    stripped_golden = demo0_summary.strip_volatile_fields(
        golden, pointers=_GOLDEN_REPRODUCTION_IGNORED_POINTERS
    )
    stripped_fresh = demo0_summary.strip_volatile_fields(
        fresh, pointers=_GOLDEN_REPRODUCTION_IGNORED_POINTERS
    )
    return demo1a_contracts.canonical_json_bytes(
        stripped_golden
    ) == demo1a_contracts.canonical_json_bytes(stripped_fresh)


def test_each_phase_twenty_six_golden_reproduces_from_a_fresh_run(tmp_path: Path) -> None:
    """T-26-50: each of the three phase-26 goldens reproduces from an independent, freshly-rebuilt
    run of the same scenario -- proof the golden is evidence rather than a snapshot of nothing.

    Compared via `_golden_reproduces`, this file's own cross-session widening of
    `packages_agree_except_volatile` (see that helper's own docstring for exactly what it adds and
    why). `_with_golden_known_limitations` applies the same one-entry amendment golden generation
    itself applied, from the one shared tuple, so the comparison is never fooled by a static
    annotation neither run's own pipeline produced. Each rebuild runs inside
    `_pinned_fixture_commit_clock`, so the target commit SHA is compared, not stripped (WR-08).
    """
    for relative_path, builder in _GOLDEN_SCENARIO_BUILDERS.items():
        golden = json.loads((REPO_ROOT / relative_path).read_bytes().decode("utf-8"))
        scenario = Path(relative_path).parent.name
        with _pinned_fixture_commit_clock():
            fresh_raw = builder(tmp_path / f"{scenario}-fixtures", tmp_path / f"{scenario}-run")
        fresh = _with_golden_known_limitations(fresh_raw)
        assert _golden_reproduces(golden, fresh) is True, relative_path


# ---- Plan 26-12: WR-08's pinned commit clock, the four-pointer strip, WR-01's disclosures -------

_PHASE_TWENTY_SIX_GOLDEN_FILES: Final[tuple[str, ...]] = tuple(
    path for path in EXPECTED_GOLDEN_FILES if "/phase26-" in path
)


def _fixture_repository_shas(parent: Path) -> tuple[Path, tuple[str, ...]]:
    """Build the `demo1a-fixture-repository` recipe once, under its own fresh `parent`."""
    parent.mkdir(parents=True, exist_ok=False)
    return _build_fixture_repository(parent, FIXTURE_REPOSITORY_NAME)


def test_the_phase_twenty_six_fixture_rebuild_is_deterministic_under_the_pinned_commit_clock(
    tmp_path: Path,
) -> None:
    """T-26-118 (WR-08): two same-recipe rebuilds under `_pinned_fixture_commit_clock` produce the
    identical commit SHAs, the leaf carries the pinned committer epoch, and a rebuild one second
    later produces a different leaf -- so the pinned date is load-bearing, not incidental."""
    with _pinned_fixture_commit_clock():
        first_repo, first = _fixture_repository_shas(tmp_path / "first")
        _, second = _fixture_repository_shas(tmp_path / "second")
    assert first == second
    leaf = reader.read_commit(first[-1], repository_root=first_repo)
    assert leaf["committer_epoch"] == 1790121600

    with _pinned_fixture_commit_clock(epoch=1790121601):
        _, third = _fixture_repository_shas(tmp_path / "third")
    assert third[-1] != first[-1]


def test_the_pinned_commit_clock_is_scoped_to_its_context() -> None:
    """T-26-119 (WR-08 blast radius): the pin replaces `_allowlisted_git_env` only inside its own
    context; on exit the original function object is back and emits no `GIT_*_DATE` variable, so
    no other phase's fixture builder ever sees a pinned clock."""
    original = readonly_proof_tests._allowlisted_git_env
    with _pinned_fixture_commit_clock():
        pinned_env = readonly_proof_tests._allowlisted_git_env()
        assert pinned_env["GIT_COMMITTER_DATE"] == "@1790121600 +0000"
        assert pinned_env["GIT_AUTHOR_DATE"] == "@1790121600 +0000"
    assert readonly_proof_tests._allowlisted_git_env is original
    after = readonly_proof_tests._allowlisted_git_env()
    assert not [name for name in after if name.startswith("GIT_") and name.endswith("_DATE")]


def test_the_golden_reproduction_ignores_exactly_four_pointers() -> None:
    """T-26-117 (WR-08): the cross-session strip is D3's three plus `/run_manifest/hayes_commit`
    only; the target identity binding is compared, never stripped."""
    expected = entrypoint.PACKAGE_VOLATILE_FIELD_POINTERS | {"/run_manifest/hayes_commit"}
    assert _GOLDEN_REPRODUCTION_IGNORED_POINTERS == expected, sorted(
        _GOLDEN_REPRODUCTION_IGNORED_POINTERS
    )
    assert len(_GOLDEN_REPRODUCTION_IGNORED_POINTERS) == 4


def test_the_golden_only_limitation_tuple_holds_exactly_one_entry() -> None:
    """T-26-120 (WR-01): the golden-only amendment no longer carries the stale `os.replace`
    statement; only the fixture-run disclosure remains."""
    codes = tuple(item["limitation_code"] for item in _PHASE_TWENTY_SIX_GOLDEN_KNOWN_LIMITATIONS)
    assert codes == ("FIXTURE_RUN_NOT_A_REAL_ASSESSMENT",)


def test_the_base_limitations_disclose_the_seal_directory_swap_residual() -> None:
    """T-26-120 (WR-01): the residual the hard-link publish leaves is disclosed from
    `_BASE_KNOWN_LIMITATIONS`, so every real package carries it."""
    codes = tuple(item["limitation_code"] for item in entrypoint._BASE_KNOWN_LIMITATIONS)
    assert "PACKAGE_SEAL_DIRECTORY_SWAP_RESIDUAL_ACCEPTED" in codes, codes
    assert len(codes) == 2, codes


def test_every_real_package_discloses_the_seal_directory_swap_residual(tmp_path: Path) -> None:
    """T-26-120 (WR-01): a real fixture run's package carries the directory-swap disclosure, and no
    committed golden still carries the stale `os.replace` statement."""
    with _pinned_fixture_commit_clock():
        package = _golden_fixture_repository_run(tmp_path / "fixtures", tmp_path / "run")
    codes = {item["limitation_code"] for item in package["known_limitations"]}
    assert "PACKAGE_SEAL_DIRECTORY_SWAP_RESIDUAL_ACCEPTED" in codes, codes
    stale = [
        relative_path
        for relative_path in EXPECTED_GOLDEN_FILES
        if b"PACKAGE_SEAL_TOCTOU_RESIDUAL_ACCEPTED" in (REPO_ROOT / relative_path).read_bytes()
    ]
    assert stale == [], stale


def test_every_phase_twenty_six_golden_is_lf_and_ends_with_one_newline() -> None:
    """T-26-122 (T-26-52): each phase-26 golden holds no CR, ends with one LF, and not two."""
    assert len(_PHASE_TWENTY_SIX_GOLDEN_FILES) == 3, _PHASE_TWENTY_SIX_GOLDEN_FILES
    for relative_path in _PHASE_TWENTY_SIX_GOLDEN_FILES:
        raw = (REPO_ROOT / relative_path).read_bytes()
        assert b"\r" not in raw, relative_path
        assert raw.endswith(b"\n"), relative_path
        assert not raw.endswith(b"\n\n"), relative_path
