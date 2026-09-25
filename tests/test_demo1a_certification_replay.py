"""D27-15: a Phase-27-owned replay driver, proven here over fixtures only, that replays each of
the three Phase 26 goldens through `demo1a_run_entrypoint.replay_sealed_package` and reports
whether each reproduces under the goldens' own cross-session rule.

**Design decision 1 (`27-04-PLAN.md`).** The driver is test code, not a `src/` module: the goldens
are replayable only over fixture repositories rebuilt by test helpers under a pinned commit clock
(`_registration_for`, `_golden_fixture_seams`, `_pinned_fixture_commit_clock`, all in `tests/`), and
a shipped module cannot import them. Keeping the driver in `tests/` also leaves the `src/` surface
untouched: the `demo1a_*.py` module pin stays at 19, the Phase 23 boundary sweeps see nothing new,
and the Phase 15 discovery-token hazard cannot fire. The Phase 26 entry point is not edited.

The **certifying command** (27-06 runs this exact command, unmodified, over the real run root):

    ./.venv/Scripts/python.exe tests/test_demo1a_certification_replay.py

Run by path, the file's own directory is first on `sys.path`, so its `from test_... import` lines
resolve without a package-relative import.

**Design decision 2, replay semantics.** For each golden, the driver rebuilds its recipe
repository inside `_pinned_fixture_commit_clock()`, so the commit SHAs equal the goldens' own. It
builds the registry and seams exactly as `_golden_fixture_seams` does, and calls
`replay_sealed_package(golden, registry=..., run_root=None, clock=entrypoint.default_clock,
ems_repository_root=<the golden module's EMS root constant>, **seams)` -- `default_clock`, so this
is a fresh run, never a copy of the goldens' own fixed instant. It compares
`_with_golden_known_limitations(replayed package)` against the golden through `_golden_reproduces`,
the goldens' own cross-session rule (ignores D3's three volatile pointers plus
`/run_manifest/hayes_commit`). The refusal golden's registry holds the fixture recipe, while its
contract names an unregistered repository, exactly as `_golden_target_not_registered_refusal_run`
builds it.

**Design decision 3, where the sealed output goes.** In-suite, every test in this file redirects
`demo1a_run_entrypoint.RUN_OUTPUT_ROOT` to `tmp_path`, as every entry-point test does -- the real
`evidence/` stays absent (H11; `tests/test_aa4_run_record_sink.py`). In 27-06, `main()` uses the
real run root; 27-06 owns the removal window. This file's own tests never call `main()` against the
real run root, and this file is never executed as a script here.

**Never import the golden module's autouse fixture by name.** Importing
`test_demo1a_golden_package_sweep_coverage._redirect_run_output_root` would activate it here (it is
`autouse=True` in its own module); every test in this file instead redirects
`entrypoint.RUN_OUTPUT_ROOT` inline, through its own `monkeypatch` call.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_certification_replay.py
"""

from __future__ import annotations

import copy
import sys
from pathlib import Path
from typing import Final

import pytest
from test_demo1a_golden_package_sweep_coverage import EXPECTED_GOLDEN_FILES

from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_run_entrypoint as entrypoint

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]


def test_the_scenarios_are_exactly_the_three_phase_twenty_six_goldens() -> None:
    """T-27-26: the scenario set is exactly the three Phase 26 goldens, sorted by path -- a
    dropped scenario would make the proof cover fewer than three."""
    paths = [path for path, _recipe in CERTIFICATION_REPLAY_SCENARIOS]
    assert paths == sorted(path for path in EXPECTED_GOLDEN_FILES if "/phase26-" in path)


def test_each_golden_replays_through_the_entry_point_and_reproduces(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """T-27-23/T-27-24/T-27-25: every scenario reproduces, seals under the redirected run root
    (never the real one), the driver reports `all_reproduce`, and the imported `hayes_verify`
    resolves to this repository's own `src/` -- never a sibling worktree's shadow (T-1-28)."""
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", tmp_path / "runs")

    record = run_certification_replay(fixture_parent=tmp_path / "fixtures")

    assert record["all_reproduce"] is True
    assert record["hayes_verify_origin_in_repository"] is True
    for scenario in record["scenarios"]:
        assert scenario["reproduces"] is True, scenario["golden_path"]
        assert scenario["sealed"] is True, scenario["golden_path"]
        sealed_path = tmp_path / "runs" / scenario["sealed_path_under_run_output_root"]
        assert sealed_path.is_file(), scenario["golden_path"]

    assert (REPO_ROOT / "evidence").exists() is False


def test_the_driver_reports_a_non_reproducing_replay(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """T-27-23: a replay that disagrees with its golden is reported `reproduces is False`, never
    silently accepted -- the proof that the driver actually compares, rather than always
    asserting agreement."""
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", tmp_path / "runs")

    def _fake_replay(sealed: dict, **_kwargs: object) -> dict:
        package = copy.deepcopy(sealed)
        # A non-volatile field every golden carries, altered so the comparison must disagree --
        # never one of D3's three volatile pointers or `/run_manifest/hayes_commit`.
        package["known_limitations"] = [
            *package.get("known_limitations", []),
            {
                "limitation_code": "PLANTED_NON_REPRODUCTION_MARKER",
                "statement": "T-27-23's own negative control -- never a real limitation.",
            },
        ]
        run_id = "planted-0000000000000000000000000000000000000000"
        return {
            "package": package,
            "seal": {
                "written": True,
                "relative_path": f"{run_id}/package.json",
                "package_sha256": "0" * 64,
                "byte_count": 0,
                "refusal": None,
                "refusal_detail": None,
            },
            "sealed": True,
            "exit_code": entrypoint.EXIT_OK,
            "stage_refusal": None,
            "run_refusal": None,
            "run_refusal_detail": None,
        }

    monkeypatch.setattr(entrypoint, "replay_sealed_package", _fake_replay)

    record = run_certification_replay(fixture_parent=tmp_path / "fixtures")

    assert record["all_reproduce"] is False
    for scenario in record["scenarios"]:
        assert scenario["reproduces"] is False, scenario["golden_path"]


def test_main_prints_canonical_json_and_returns_by_all_reproduce(
    monkeypatch: pytest.MonkeyPatch, capsysbinary: pytest.CaptureFixture[bytes]
) -> None:
    """The certifying command's own contract: `main` writes exactly
    `canonical_json_bytes(record) + b"\\n"` to `sys.stdout.buffer`, and returns 0 or 1 by
    `all_reproduce` -- never a partial write, never an exit code the record itself disagrees
    with."""
    this_module = sys.modules[__name__]
    reproducing_record = {
        "record_type": "DEMO1A_CERTIFICATION_REPLAY",
        "all_reproduce": True,
        "scenarios": [],
    }
    monkeypatch.setattr(
        this_module, "run_certification_replay", lambda **_kwargs: reproducing_record,
        raising=False,
    )

    exit_code = main([])
    captured = capsysbinary.readouterr()
    assert captured.out == contracts.canonical_json_bytes(reproducing_record) + b"\n"
    assert exit_code == 0

    failing_record = {**reproducing_record, "all_reproduce": False}
    monkeypatch.setattr(
        this_module, "run_certification_replay", lambda **_kwargs: failing_record,
        raising=False,
    )
    assert main([]) == 1
