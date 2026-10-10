"""The command that runs the fixture entry under real EMS authority (D37-12, R37-P1).

Started as `./.venv/Scripts/python.exe -m hayes_verify.fixture_package_launcher --fixture-dir <dir>
--out-dir <dir>`. It is fixture-only. It performs a local, read-only git object read of the pinned
EMS authority document through the certified resolver, opens no network connection, reads no
credential and names no live target. It is not a live run (CLAUDE.md, Scope).

The only applicability it can supply is the one it resolves itself at the confirmed EMS pin and
stamps with the real-authority stamp. It accepts no applicability, no stamp and no control id from
its caller. It lives outside the `demo3_*` layer because the certified resolver reaches the
subprocess module through the git reader, which the layer sweep forbids inside that layer.

The output location is checked first. A refused location resolves no authority, reads no fixture
and writes nothing. Only a refusal code is ever printed: never a detail and never a path.

The resolved records are accepted only when every record cites the bound authority blob at the
confirmed pin and the bytes the repository returns for that blob hash to that blob id. A
repository that answers for the pin without holding the bound document is refused before the
entry is called.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Final

import hayes_verify.demo1a_applicability_resolution as resolution
import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators
import hayes_verify.demo3_fixture_run as entry
from hayes_verify import demo1a_assessment_package_writer as writer

MODULE_NAME: Final[str] = "fixture_package_launcher"
EXIT_OK: Final[int] = 0
EXIT_REFUSED: Final[int] = 2
REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parent.parent.parent
EMS_AUTHORITY_UNREADABLE: Final[str] = "EMS_AUTHORITY_UNREADABLE"
EMS_AUTHORITY_NOT_BOUND: Final[str] = "EMS_AUTHORITY_NOT_BOUND"
# The blob id bound in docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json at
# applicability_basis.authority_blob; a test compares the two.
BOUND_AUTHORITY_BLOB: Final[str] = "26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b"


def build_parser() -> argparse.ArgumentParser:
    """The argument surface: a fixture directory, an output directory and an optional EMS
    checkout root. Nothing here can carry applicability, a stamp, a control id or a target."""
    parser = argparse.ArgumentParser(
        prog="fixture_package_launcher",
        description="Run the fixture entry under real EMS authority and write one package.",
    )
    parser.add_argument("--fixture-dir", required=True, help="A committed fixture directory.")
    parser.add_argument("--out-dir", required=True, help="An existing, empty output directory.")
    parser.add_argument(
        "--ems-repository-root",
        default=None,
        help="The local EMS checkout (defaults to the sibling 'ems' directory).",
    )
    return parser


def _stamped(record: dict) -> dict:
    """The record with the real-authority stamp added. The one place the launcher stamps."""
    return dict(record, applicability_source=evaluators.EMS_AUTHORITY)


def _git_blob_id(data: bytes) -> str:
    """The 40-hex git blob object id of `data`."""
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + bytes(1) + data).hexdigest()


def _citations_bound(stamped: dict) -> bool:
    """True only when `stamped` is a non-empty mapping and every value carries exactly one
    citation: the confirmed pin, the authority path and the bound blob. Never raises."""
    if not isinstance(stamped, dict) or not stamped:
        return False
    wanted = {
        "ems_commit": resolution.CONFIRMED_EMS_PIN,
        "path": resolution.EMS_APPLICABILITY_AUTHORITY_PATH,
        "blob": BOUND_AUTHORITY_BLOB,
    }
    for record in stamped.values():
        if not isinstance(record, dict):
            return False
        citations = record.get("applicability_rule_citations")
        if not isinstance(citations, list) or len(citations) != 1 or citations[0] != wanted:
            return False
    return True


def _authority_bytes_bound(*, ems_repository_root: Path) -> bool:
    """True when the bytes the repository returns for the bound blob hash to the bound blob id."""
    try:
        data = resolution.reader.read_blob_bytes(
            BOUND_AUTHORITY_BLOB, repository_root=ems_repository_root
        )
    except (ValueError, RuntimeError, OSError):
        return False
    return globals()["_git_blob_id"](data) == BOUND_AUTHORITY_BLOB


def resolve_real_applicability(*, ems_repository_root: Path) -> dict:
    """The 21 stamped records, keyed by control id, resolved at the confirmed EMS pin."""
    stamped: dict = {}
    try:
        for binding in collectors.CONTROL_BINDINGS:
            control_id = binding[0]
            record = resolution.resolve_control_applicability(
                control_id,
                ems_commit=resolution.CONFIRMED_EMS_PIN,
                ems_repository_root=ems_repository_root,
                target_classification=None,
            )
            stamped[control_id] = globals()["_stamped"](record)
    except (ValueError, RuntimeError, OSError) as exc:
        raise entry.FixtureRunRefusedError(
            EMS_AUTHORITY_UNREADABLE, "the pinned EMS authority could not be read"
        ) from exc
    # CR37-C2 (plan 37-10): outside the `try` on purpose, so the refusal keeps its own code.
    if not globals()["_citations_bound"](stamped) or not globals()["_authority_bytes_bound"](
        ems_repository_root=ems_repository_root
    ):
        raise entry.FixtureRunRefusedError(
            EMS_AUTHORITY_NOT_BOUND, "the repository does not hold the bound authority document"
        )
    return stamped


def _refusal_line(code: object) -> None:
    sys.stderr.write(json.dumps({"refusal": code}, sort_keys=True) + "\n")


def main(argv: list[str] | None = None) -> int:
    """Check the output location, resolve real authority, run the entry, report the result."""
    args = globals()["build_parser"]().parse_args(argv)
    output_directory = Path(args.out_dir)
    code = entry.output_refusal(output_directory=output_directory, repository_root=REPOSITORY_ROOT)
    if code is not None:
        _refusal_line(code)
        return EXIT_REFUSED
    ems_root = (
        Path(args.ems_repository_root)
        if args.ems_repository_root is not None
        else REPOSITORY_ROOT.parent / "ems"
    )
    try:
        records = globals()["resolve_real_applicability"](ems_repository_root=ems_root)
        result = entry.run_fixture(
            fixture_directory=Path(args.fixture_dir),
            output_directory=output_directory,
            applicability_records=records,
            repository_root=REPOSITORY_ROOT,
        )
    except (entry.FixtureRunRefusedError, writer.PackageSealRefusedError) as exc:
        _refusal_line(exc.code)
        return EXIT_REFUSED
    sys.stdout.write(json.dumps(result, sort_keys=True) + "\n")
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
