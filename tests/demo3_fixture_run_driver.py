"""The tests-side driver for the test-only artifact (D37-01, D37-11). Not a test file.

Run as a script it supplies the test-only applicability stand-in, and only that, to the fixture
entry, and writes the test-only artifact. It lives under `tests/` because the stand-in must never
be imported by `src`. The package is produced by the launcher command in `src`, never by this
driver. Nothing here contacts a network, reads a credential or names a target.

Commands (never a bare interpreter, T-1-28; each is run from the repository root):
    PACKAGE_COMMAND and TEST_ONLY_COMMAND below.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Final

import demo3_applicability_seam as seam
import demo3_design_gate as gate
import demo3_field_measurement as measurement

import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_fixture_run as entry
from hayes_verify import demo1a_assessment_package_writer as writer

REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parent.parent
EXIT_OK: Final[int] = 0
EXIT_REFUSED: Final[int] = 2
PACKAGE_COMMAND: Final[str] = (
    "./.venv/Scripts/python.exe -m hayes_verify.fixture_package_launcher "
    "--fixture-dir tests/demo3_run_fixtures/clean --out-dir docs/demo3"
)
TEST_ONLY_COMMAND: Final[str] = (
    "./.venv/Scripts/python.exe tests/demo3_fixture_run_driver.py "
    "--fixture-dir tests/demo3_run_fixtures/clean --out-dir docs/demo3"
)
PACKAGE_GOLDEN_PATH: Final[Path] = REPOSITORY_ROOT / "docs" / "demo3" / entry.PACKAGE_FILE_NAME
TEST_ONLY_GOLDEN_PATH: Final[Path] = REPOSITORY_ROOT / "docs" / "demo3" / entry.TEST_ONLY_FILE_NAME
CONTROL_IDS: Final[tuple[str, ...]] = tuple(binding[0] for binding in collectors.CONTROL_BINDINGS)


def seam_records() -> dict:
    """The 21 test-only stand-in records, a fresh mapping per call."""
    return seam.seam_applicability_records(CONTROL_IDS)


def real_records() -> dict:
    """The 21 records resolved at the confirmed EMS pin and stamped with the real-authority stamp.
    For in-process tests only; the package command resolves its own through the launcher."""
    profile = measurement.approved_profile(repository_root=measurement.REPO_ROOT)
    return seam.ems_authority_records(gate.real_applicability_records(profile))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="demo3_fixture_run_driver",
        description="Run the fixture entry under the test-only stand-in and write one artifact.",
    )
    parser.add_argument("--fixture-dir", required=True, help="A committed fixture directory.")
    parser.add_argument("--out-dir", required=True, help="An existing, empty output directory.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        result = entry.run_fixture(
            fixture_directory=Path(args.fixture_dir),
            output_directory=Path(args.out_dir),
            applicability_records=seam_records(),
            repository_root=REPOSITORY_ROOT,
        )
    except (entry.FixtureRunRefusedError, writer.PackageSealRefusedError) as exc:
        sys.stderr.write(json.dumps({"refusal": exc.code}, sort_keys=True) + "\n")
        return EXIT_REFUSED
    sys.stdout.write(json.dumps(result, sort_keys=True) + "\n")
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
