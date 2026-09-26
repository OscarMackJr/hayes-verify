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

import argparse
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Final

import pytest
from test_demo1a_golden_package_sweep_coverage import (
    _EMS_ROOT,
    _GOLDEN_REPRODUCTION_IGNORED_POINTERS,
    _PHASE_TWENTY_SIX_GOLDEN_KNOWN_LIMITATIONS,
    EXPECTED_GOLDEN_FILES,
    _golden_fixture_seams,
    _golden_reproduces,
    _pinned_fixture_commit_clock,
    _with_golden_known_limitations,
)
from test_demo1a_target_resolution import (
    FIXTURE_REPOSITORY_NAME,
    SUBSTITUTED_REPOSITORY_NAME,
    _registration_for,
)

import hayes_verify
from hayes_verify import demo0_summary
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_run_entrypoint as entrypoint

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

# D27-15: each entry is (golden path, recipe repository name). The fixture-run and refusal
# goldens both replay over the fixture recipe; the substituted-run golden replays over the
# substituted recipe -- exactly the recipe each golden's own builder used in
# `test_demo1a_golden_package_sweep_coverage.py`. Sorted by path (the tuple's own first element).
CERTIFICATION_REPLAY_SCENARIOS: Final[tuple[tuple[str, str], ...]] = tuple(
    sorted(
        (
            (
                "tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json",
                FIXTURE_REPOSITORY_NAME,
            ),
            (
                "tests/fixtures/demo1a/golden/phase26-substituted-repository-run/package.json",
                SUBSTITUTED_REPOSITORY_NAME,
            ),
            (
                "tests/fixtures/demo1a/golden/phase26-target-not-registered-refusal/package.json",
                FIXTURE_REPOSITORY_NAME,
            ),
        )
    )
)


def _hayes_verify_origin_in_repository() -> bool:
    """T-1-28: whether the imported `hayes_verify` resolves under this repository's own `src/` --
    never a sibling worktree's shadow (CLAUDE.md's Interpreter binding invariant, measured)."""
    origin = Path(hayes_verify.__file__).resolve()
    return origin.is_relative_to(REPO_ROOT / "src")


def run_certification_replay(*, fixture_parent: Path) -> dict:
    """D27-15's own driver: replays each of `CERTIFICATION_REPLAY_SCENARIOS` through
    `entrypoint.replay_sealed_package`, over a fixture repository rebuilt fresh under
    `fixture_parent` inside `_pinned_fixture_commit_clock()` (so the rebuilt commit SHAs equal the
    goldens' own), and reports whether each reproduces under `_golden_reproduces`, the goldens'
    own cross-session rule.

    `entrypoint.replay_sealed_package` is resolved through the module attribute at call time
    (`entrypoint.replay_sealed_package(...)`, never a name bound at import time), so a caller that
    monkeypatches it -- this file's own `test_the_driver_reports_a_non_reproducing_replay` -- is
    observed. `default_clock` is used, never a fixed instant: this is a fresh run (design
    decision 2, `27-04-PLAN.md`)."""
    scenarios: list[dict] = []

    for golden_path, recipe in CERTIFICATION_REPLAY_SCENARIOS:
        golden = json.loads((REPO_ROOT / golden_path).read_bytes().decode("utf-8"))
        scenario_root = fixture_parent / Path(golden_path).parent.name
        scenario_root.mkdir(parents=True, exist_ok=True)

        with _pinned_fixture_commit_clock():
            registration, _shas = _registration_for(scenario_root, recipe)
            registry = {recipe: registration}
            seams = _golden_fixture_seams(
                recipe,
                contract=golden["target_binding"]["target_contract"],
                registry=registry,
            )

        result = entrypoint.replay_sealed_package(
            golden,
            registry=registry,
            run_root=None,
            clock=entrypoint.default_clock,
            ems_repository_root=_EMS_ROOT,
            **seams,
        )
        package = result["package"]
        amended = _with_golden_known_limitations(package)

        golden_stripped_sha256 = contracts.document_sha256(
            demo0_summary.strip_volatile_fields(
                golden, pointers=_GOLDEN_REPRODUCTION_IGNORED_POINTERS
            )
        )
        replayed_stripped_sha256 = contracts.document_sha256(
            demo0_summary.strip_volatile_fields(
                amended, pointers=_GOLDEN_REPRODUCTION_IGNORED_POINTERS
            )
        )
        reproduces = _golden_reproduces(golden, amended)

        scenarios.append(
            {
                "golden_path": golden_path,
                "golden_canonical_sha256": contracts.document_sha256(golden),
                "replay_exit_code": result["exit_code"],
                "sealed": result["sealed"],
                "run_id": package["run_manifest"]["run_id"],
                "sealed_path_under_run_output_root": result["seal"]["relative_path"],
                "replayed_canonical_sha256": contracts.document_sha256(package),
                "golden_stripped_sha256": golden_stripped_sha256,
                "replayed_stripped_sha256": replayed_stripped_sha256,
                "reproduces": reproduces,
            }
        )

    all_reproduce = bool(scenarios) and all(scenario["reproduces"] for scenario in scenarios)

    return {
        "record_type": "DEMO1A_CERTIFICATION_REPLAY",
        "hayes_verify_origin_in_repository": _hayes_verify_origin_in_repository(),
        "ignored_pointers": sorted(_GOLDEN_REPRODUCTION_IGNORED_POINTERS),
        "scenarios": scenarios,
        "all_reproduce": all_reproduce,
    }


# R27-01 (a): `main`'s own refusal runs first, before any replay -- a shadowed `hayes_verify`
# (T-1-28) must never seal a package, and a caller's fake `run_certification_replay` (this file's
# own `test_main_exits_non_zero_under_a_shadowed_hayes_verify`) is never even called. The origin
# check is `main`'s own (`_hayes_verify_origin_in_repository()`), independent of whatever a
# returned record claims about itself.
# R27-01 (b): after the replay, `all_reproduce` alone is not proof. `main` also requires a
# non-empty scenario set, every scenario `reproduces` and `sealed`, and the record's own
# `hayes_verify_origin_in_repository` -- each checked independently, so a record that fakes any
# one field alone still cannot read as a certifying pass.
def main(argv: list[str] | None = None) -> int:
    """The certifying command's own entry point (D27-15): a fresh replay of the three Phase 26
    goldens over a throwaway fixture parent outside the repository, printed as one line of
    canonical JSON. Never run against the real run root in this plan -- 27-06 owns that act.
    `run_certification_replay` is called through the module global, so a caller that
    monkeypatches it observes the substitution."""
    argparse.ArgumentParser(
        description="Replay the three Phase 26 goldens at the certifying commit (D27-15)."
    ).parse_args(argv)

    if not _hayes_verify_origin_in_repository():
        refusal_record = {
            "record_type": "DEMO1A_CERTIFICATION_REPLAY",
            "hayes_verify_origin_in_repository": False,
            "refusal": "HAYES_VERIFY_ORIGIN_OUTSIDE_REPOSITORY",
            "scenarios": [],
            "all_reproduce": False,
        }
        sys.stdout.buffer.write(contracts.canonical_json_bytes(refusal_record) + b"\n")
        return 2

    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as fixture_parent:
        record = run_certification_replay(fixture_parent=Path(fixture_parent))
    sys.stdout.buffer.write(contracts.canonical_json_bytes(record) + b"\n")

    ok = (
        record["hayes_verify_origin_in_repository"]
        and bool(record["scenarios"])
        and all(scenario["reproduces"] and scenario["sealed"] for scenario in record["scenarios"])
        and record["all_reproduce"]
    )
    return 0 if ok else 1


def _without_golden_known_limitations(package: dict) -> dict:
    """WR-01 (27-12 Task 2, GREEN): the real removal of exactly the entries of
    `_PHASE_TWENTY_SIX_GOLDEN_KNOWN_LIMITATIONS` -- the one amendment `_with_golden_known_
    limitations` re-applies unconditionally -- undoing exactly that duplication, never more, so a
    genuinely different limitation stays reported."""
    remaining = list(package.get("known_limitations", []))
    for entry in _PHASE_TWENTY_SIX_GOLDEN_KNOWN_LIMITATIONS:
        remaining.remove(entry)
    return {**package, "known_limitations": remaining}


def _reproducing_scenario(path: str) -> dict:
    """A minimal per-scenario shape sufficient for `main`'s own refusal checks below -- these
    fakes replace `run_certification_replay` outright, so no real replay ever runs."""
    return {"golden_path": path, "reproduces": True, "sealed": True}


def _stripped_fake_replay(*, marker: bool):
    """WR-01: a fake `entrypoint.replay_sealed_package` that starts from `sealed` (the golden
    itself, the parameter name `replay_sealed_package` and the existing `_fake_replay` both use)
    with the golden-only amendment stripped by `_without_golden_known_limitations`. With
    `marker=True`, `PLANTED_NON_REPRODUCTION_MARKER` is appended after the strip -- the one planted
    difference the negative control must be the cause of."""

    def _fake(sealed: dict, **_kwargs: object) -> dict:
        package = _without_golden_known_limitations(copy.deepcopy(sealed))
        if marker:
            package["known_limitations"] = [
                *package.get("known_limitations", []),
                {
                    "limitation_code": "PLANTED_NON_REPRODUCTION_MARKER",
                    "statement": "WR-01's own negative control -- never a real limitation.",
                },
            ]
        run_id = "wr01-0000000000000000000000000000000000000000"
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

    return _fake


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
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsysbinary: pytest.CaptureFixture[bytes]
) -> None:
    """The certifying command's own contract: `main` writes exactly
    `canonical_json_bytes(record) + b"\\n"` to `sys.stdout.buffer`, and returns 0 or 1 by
    `all_reproduce` -- never a partial write, never an exit code the record itself disagrees
    with."""
    # WR-07: the patch goes through `main.__globals__` without `raising=False` (a lookup that
    # silently created a new attribute would leave `main` running the real replay against the
    # un-redirected run root, H11); `RUN_OUTPUT_ROOT` is redirected as defence in depth. R27-01
    # (b, design decision 3): this record is exactly R27-01(b)'s defect shape under today's fix,
    # so it is rebuilt reproducing and sealed -- three scenarios, not zero.
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", tmp_path / "runs")
    reproducing_record = {
        "record_type": "DEMO1A_CERTIFICATION_REPLAY",
        "hayes_verify_origin_in_repository": True,
        "all_reproduce": True,
        "scenarios": [
            {"golden_path": path, "reproduces": True, "sealed": True}
            for path, _recipe in CERTIFICATION_REPLAY_SCENARIOS
        ],
    }
    monkeypatch.setitem(
        main.__globals__, "run_certification_replay", lambda **_kwargs: reproducing_record
    )

    exit_code = main([])
    captured = capsysbinary.readouterr()
    assert captured.out == contracts.canonical_json_bytes(reproducing_record) + b"\n"
    assert exit_code == 0

    failing_record = {**reproducing_record, "all_reproduce": False}
    monkeypatch.setitem(
        main.__globals__, "run_certification_replay", lambda **_kwargs: failing_record
    )
    assert main([]) == 1


def test_main_exits_non_zero_under_a_shadowed_hayes_verify(tmp_path: Path) -> None:
    """R27-01 (a), the actual defect (T-1-28's shape, design decision 1, `27-12-PLAN.md`): a real
    subprocess whose import path is shadowed by a copy of `src/hayes_verify` and `schemas/`, placed
    first via `PYTHONPATH` -- never a simulation. `sys.executable` is this suite's bound
    interpreter; the unbound spelling is never written (H1). Today, `main([])` calls the replay and
    returns `0` without ever refusing."""
    shadow_src = tmp_path / "shadow" / "src"
    shutil.copytree(REPO_ROOT / "src" / "hayes_verify", shadow_src / "hayes_verify")
    shutil.copytree(REPO_ROOT / "schemas", tmp_path / "shadow" / "schemas")
    run_root = tmp_path / "runs"

    wrapper_lines = (
        "import sys",
        f"sys.path.insert(0, {str(REPO_ROOT / 'tests')!r})",
        "import test_demo1a_certification_replay as m",
        f"m.entrypoint.RUN_OUTPUT_ROOT = __import__('pathlib').Path({str(run_root)!r})",
        "def _fake(**_kwargs):",
        "    sys.stderr.write('FAKE-REPLAY-CALLED')",
        "    scenarios = [",
        "        {'golden_path': p, 'reproduces': True, 'sealed': True}",
        "        for p, _recipe in m.CERTIFICATION_REPLAY_SCENARIOS",
        "    ]",
        "    return {",
        "        'record_type': 'DEMO1A_CERTIFICATION_REPLAY',",
        "        'hayes_verify_origin_in_repository': True,",
        "        'ignored_pointers': [],",
        "        'scenarios': scenarios,",
        "        'all_reproduce': True,",
        "    }",
        "m.main.__globals__['run_certification_replay'] = _fake",
        "raise SystemExit(m.main([]))",
    )
    completed = subprocess.run(
        [sys.executable, "-c", "\n".join(wrapper_lines)],
        cwd=REPO_ROOT,
        env={**os.environ, "PYTHONPATH": str(shadow_src)},
        capture_output=True,
        text=True,
        check=False,
    )

    assert completed.returncode != 0
    record = json.loads(completed.stdout)
    assert record["hayes_verify_origin_in_repository"] is False
    assert "FAKE-REPLAY-CALLED" not in completed.stderr
    assert run_root.exists() is False
    assert (REPO_ROOT / "evidence").exists() is False


def test_main_exits_non_zero_on_an_empty_scenario_set(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsysbinary: pytest.CaptureFixture[bytes],
) -> None:
    """R27-01 (b), the actual defect: the real `run_certification_replay` runs over zero
    scenarios (`all_reproduce` starts `True`), and `main` must not read that as proof."""
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", tmp_path / "runs")
    monkeypatch.setitem(main.__globals__, "CERTIFICATION_REPLAY_SCENARIOS", ())

    exit_code = main([])
    captured = capsysbinary.readouterr()
    record = json.loads(captured.out)

    assert exit_code != 0
    assert record["scenarios"] == []


def test_main_exits_non_zero_when_hayes_verify_resolves_outside_src_in_process(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """R27-01 (a), in-process: `main`'s own origin check must fire even when the record a
    (patched) replay returns claims a reproducing, in-repository run."""
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", tmp_path / "runs")
    shadow_init = tmp_path / "shadow" / "src" / "hayes_verify" / "__init__.py"
    monkeypatch.setattr(hayes_verify, "__file__", str(shadow_init))
    reproducing_scenarios = [
        _reproducing_scenario(path) for path, _recipe in CERTIFICATION_REPLAY_SCENARIOS
    ]
    reproducing_record = {
        "record_type": "DEMO1A_CERTIFICATION_REPLAY",
        "hayes_verify_origin_in_repository": True,
        "ignored_pointers": [],
        "scenarios": reproducing_scenarios,
        "all_reproduce": True,
    }
    monkeypatch.setitem(
        main.__globals__, "run_certification_replay", lambda **_kwargs: reproducing_record
    )

    assert main([]) != 0


def test_main_exits_non_zero_when_a_scenario_is_not_sealed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """R27-01, `main`'s own per-scenario check: `all_reproduce` alone is not enough -- an
    unsealed scenario is a real replay that never reached the run root."""
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", tmp_path / "runs")
    scenarios = [
        _reproducing_scenario(path) for path, _recipe in CERTIFICATION_REPLAY_SCENARIOS
    ]
    scenarios[0] = {**scenarios[0], "sealed": False}
    unsealed_record = {
        "record_type": "DEMO1A_CERTIFICATION_REPLAY",
        "hayes_verify_origin_in_repository": True,
        "ignored_pointers": [],
        "scenarios": scenarios,
        "all_reproduce": True,
    }
    monkeypatch.setitem(
        main.__globals__, "run_certification_replay", lambda **_kwargs: unsealed_record
    )

    assert main([]) != 0


def test_main_exits_non_zero_when_the_record_reports_an_outside_origin(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """R27-01, `main`'s own record-origin check: `all_reproduce` alone is not enough -- a record
    that itself reports an outside origin must not read as proof."""
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", tmp_path / "runs")
    reproducing_scenarios = [
        _reproducing_scenario(path) for path, _recipe in CERTIFICATION_REPLAY_SCENARIOS
    ]
    outside_record = {
        "record_type": "DEMO1A_CERTIFICATION_REPLAY",
        "hayes_verify_origin_in_repository": False,
        "ignored_pointers": [],
        "scenarios": reproducing_scenarios,
        "all_reproduce": True,
    }
    monkeypatch.setitem(
        main.__globals__, "run_certification_replay", lambda **_kwargs: outside_record
    )

    assert main([]) != 0


def test_an_unplanted_fake_replay_reproduces_every_golden(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR-01: with the golden-only amendment removed and no marker planted, an unmodified fake
    reproduces every golden -- the control the existing non-reproduction test never proved."""
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", tmp_path / "runs")
    monkeypatch.setattr(entrypoint, "replay_sealed_package", _stripped_fake_replay(marker=False))

    record = run_certification_replay(fixture_parent=tmp_path / "fixtures")

    assert record["all_reproduce"] is True
    for scenario in record["scenarios"]:
        assert scenario["reproduces"] is True, scenario["golden_path"]


def test_a_planted_marker_alone_makes_the_stripped_fake_not_reproduce(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR-01: the same stripped fake, with only the planted marker appended, must not reproduce --
    the marker is what the control proves, not incidental duplication."""
    monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", tmp_path / "runs")
    monkeypatch.setattr(entrypoint, "replay_sealed_package", _stripped_fake_replay(marker=True))

    record = run_certification_replay(fixture_parent=tmp_path / "fixtures")

    assert record["all_reproduce"] is False
    for scenario in record["scenarios"]:
        assert scenario["reproduces"] is False, scenario["golden_path"]


if __name__ == "__main__":
    raise SystemExit(main())
