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

import json
from pathlib import Path
from typing import Final

import pytest
import test_aa4_suite_credential_sweep as sweep
from test_demo1a_profile_consumption_gate import _init_throwaway

from hayes_verify import demo1a_contracts

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

GOLDEN_PACKAGE_ROOT: Final[str] = "tests/fixtures/demo1a/golden/"
EXPECTED_GOLDEN_FILES: Final[tuple[str, ...]] = (
    "tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json",
)
IGNORED_RUN_ROOT: Final[str] = "evidence/demo1a_runs/"
_OFFENDER_MESSAGE_PREFIX: Final[str] = (
    "credential/key-material pattern(s) found outside the pinned exclusion set"
)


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
    """The golden fixture is a schema- and semantically-valid assessment package with no problems
    -- never the output of a run (D21-16's own prohibition)."""
    document = json.loads((REPO_ROOT / EXPECTED_GOLDEN_FILES[0]).read_bytes().decode("utf-8"))
    assert demo1a_contracts.assessment_package_problems(document) == []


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
