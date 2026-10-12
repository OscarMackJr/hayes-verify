"""Phase 38 plan 09: one committed sweep over every file Phase 38 adds (GATE-01, GATE-02).

`PHASE_38_FILES` pins the files the phase adds; `RULING_FILES` are the three a ruling commit would
add, and they are all present or all absent. The sweep is a chain of checks, each reached by name
through this module's namespace at call time so that a rebinding is observed. Nothing is written
under `src/`, `docs/`, `evidence/` or `generated/`, and nothing here is a developer ruling: every
ruled form is an in-memory text, or a `tmp_path` file, made by `apply_answers` with a test date.
This module is itself a member of the list, so every banned word it needs is built from fragments.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_run_request_hygiene.py
"""

from __future__ import annotations

import fnmatch
import shutil
import sys
from pathlib import Path
from typing import Final

import demo3_run_request_gate as g
import test_demo3_fixture_run_file_hygiene as phase_37

REPO_ROOT: Final[Path] = g.REPO_ROOT
THIS_MODULE = sys.modules[__name__]
MAX_COLUMNS: Final[int] = 100
PH: Final[str] = ".planning/phases/38-closing-gate-run-request-blocking-ruling"
TEST_DATE: Final[str] = "2026-01-01"

PHASE_38_FILES: tuple[str, ...] = (
    f"{PH}/38-CHECKPOINT-RUN-REQUEST-GATE.md",
    f"{PH}/38-REVIEW-PACKET.md",
    "docs/demo3/RUN_AUTHORIZATION_DRAFT_AMENDMENT.md",
    "docs/demo3/RUN_AUTHORIZATION_REQUEST.json",
    "docs/demo3/RUN_AUTHORIZATION_REQUEST.md",
    "docs/demo3/RUN_AUTHORIZATION_REQUEST.schema.json",
    "tests/demo3_run_request_builder.py",
    "tests/demo3_run_request_draft.py",
    "tests/demo3_run_request_endpoints.py",
    "tests/demo3_run_request_gate.py",
    "tests/demo3_run_request_imports.py",
    "tests/demo3_run_request_packet.py",
    "tests/demo3_run_request_ruling_builder.py",
    "tests/test_demo3_live_reachable_rule.py",
    "tests/test_demo3_run_request.py",
    "tests/test_demo3_run_request_draft.py",
    "tests/test_demo3_run_request_endpoints.py",
    "tests/test_demo3_run_request_gate.py",
    "tests/test_demo3_run_request_hygiene.py",
    "tests/test_demo3_run_request_packet.py",
    "tests/test_demo3_run_request_ruling_builder.py",
)

RULING_FILES: tuple[str, ...] = (
    "docs/demo3/RUN_REQUEST_RULING_RECORD.json",
    "docs/demo3/RUN_REQUEST_RULING_RECORD.schema.json",
    "tests/test_demo3_run_request_ruling_record.py",
)

DISCOVERY_PATTERNS_38: tuple[str, ...] = (
    "docs/demo3/RUN_*",
    "tests/demo3_run_request_*.py",
    "tests/test_demo3_run_request_*.py",
    "tests/test_demo3_live_reachable_rule.py",
    "tests/test_demo3_run_request.py",
    f"{PH}/38-REVIEW-PACKET.md",
    f"{PH}/38-CHECKPOINT-RUN-REQUEST-GATE.md",
)

AA4_PREFIXES: Final[tuple[str, ...]] = ("aa4_", "test_aa4_")

FILE_LIST_DIFFERS = "FILE_LIST_DIFFERS"
PHASE_37_GLOB_COLLISION = "PHASE_37_GLOB_COLLISION"
BANNED_TOKEN_OR_VALUE = "BANNED_TOKEN_OR_VALUE"
FILE_SHAPE_BROKEN = "FILE_SHAPE_BROKEN"
NETWORK_IMPORT_REACHED = "NETWORK_IMPORT_REACHED"


def expected_files(repository_root: Path) -> tuple[str, ...]:
    """The pinned list, plus the ruling files when all three of them exist."""
    if all((repository_root / relative).is_file() for relative in RULING_FILES):
        return PHASE_38_FILES + RULING_FILES
    return PHASE_38_FILES


def discover_38(repository_root: Path) -> set[str]:
    """The regular files under `repository_root` that `DISCOVERY_PATTERNS_38` match."""
    found: set[str] = set()
    for pattern in DISCOVERY_PATTERNS_38:
        for path in repository_root.glob(pattern):
            if path.is_file():
                found.add(path.relative_to(repository_root).as_posix())
    return found


def _ruling_files_all_or_none(repository_root: Path) -> bool:
    present = [(repository_root / relative).is_file() for relative in RULING_FILES]
    return all(present) or not any(present)


def _list_matches_38(listed: tuple[str, ...], repository_root: Path) -> bool:
    return discover_38(repository_root) == set(listed) and _ruling_files_all_or_none(
        repository_root
    )


def _collides_with_phase_37(relative: str) -> bool:
    name = relative.rsplit("/", 1)[-1]
    if name.startswith(AA4_PREFIXES):
        return True
    return any(fnmatch.fnmatch(relative, pattern) for pattern in phase_37.DISCOVERY_PATTERNS)


def _no_phase_37_collision(listed: tuple[str, ...], repository_root: Path) -> bool:
    if any(_collides_with_phase_37(relative) for relative in listed):
        return False
    return not (phase_37.discover(repository_root) & set(listed))


def _one_file_shape_holds(path: Path) -> bool:
    data = path.read_bytes()
    if b"\r" in data or not data.endswith(b"\n") or data.endswith(b"\n\n"):
        return False
    if path.suffix == ".py":
        if b"\t" in data:
            return False
        if any(len(line) > MAX_COLUMNS for line in data.decode("utf-8").split("\n")):
            return False
    return True


def _shape_holds_38(listed: tuple[str, ...], repository_root: Path) -> bool:
    paths = [repository_root / p for p in listed if (repository_root / p).is_file()]
    return all(_one_file_shape_holds(path) for path in paths)


# ---------------------------------------------------------------- stand-in roots and plants


def _stand_in(tmp_path: Path, name: str = "root") -> Path:
    root = tmp_path / name
    for relative in PHASE_38_FILES:
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO_ROOT / relative, target)
    return root


def _write(root: Path, relative: str, data: bytes) -> Path:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path


def _ruled_checkpoint(typed: str) -> str:
    return g.apply_answers(
        g.render_checkpoint_skeleton(), {"OWNER": ("Other", typed)}, asked_on=TEST_DATE
    )


# ---------------------------------------------------------------------------------- tests


def test_the_phase_38_file_list_is_complete(tmp_path: Path) -> None:
    assert list(PHASE_38_FILES) == sorted(PHASE_38_FILES)
    assert len(PHASE_38_FILES) == len(set(PHASE_38_FILES)) == 21
    assert len(RULING_FILES) == len(set(RULING_FILES)) == 3
    assert not set(PHASE_38_FILES) & set(RULING_FILES)
    assert f"{PH}/38-REVIEW-PACKET.md" == g.PACKET_RELATIVE_PATH
    assert f"{PH}/38-CHECKPOINT-RUN-REQUEST-GATE.md" == g.CHECKPOINT_RELATIVE_PATH
    assert discover_38(REPO_ROOT) == set(expected_files(REPO_ROOT))
    assert _list_matches_38(expected_files(REPO_ROOT), REPO_ROOT)

    control = _stand_in(tmp_path, "control")
    assert _list_matches_38(PHASE_38_FILES, control)

    extra = _stand_in(tmp_path, "extra")
    _write(extra, "docs/demo3/RUN_EXTRA.json", b"{}\n")
    assert not _list_matches_38(PHASE_38_FILES, extra)

    removed = _stand_in(tmp_path, "removed")
    (removed / PHASE_38_FILES[3]).unlink()
    assert not _list_matches_38(PHASE_38_FILES, removed)

    # A ruling record without its schema or without its binding test is a list failure.
    for index, lone in enumerate(RULING_FILES):
        partial = _stand_in(tmp_path, f"partial_{index}")
        _write(partial, lone, b"x\n")
        assert not _list_matches_38(expected_files(partial), partial), lone
        assert not _list_matches_38(PHASE_38_FILES + RULING_FILES, partial), lone

    # With the three ruling files present together the list holds, and only then.
    whole = _stand_in(tmp_path, "whole")
    for relative in RULING_FILES:
        _write(whole, relative, b"x\n")
    assert expected_files(whole) == PHASE_38_FILES + RULING_FILES
    assert _list_matches_38(expected_files(whole), whole)
    assert not _list_matches_38(PHASE_38_FILES, whole)


def test_no_phase_38_file_matches_a_phase_37_discovery_glob() -> None:
    every = PHASE_38_FILES + RULING_FILES
    assert not [relative for relative in every if _collides_with_phase_37(relative)]
    assert _no_phase_37_collision(every, REPO_ROOT)
    assert not phase_37.discover(REPO_ROOT) & set(every)

    fixture_word = "FIXTURE" + "_RUN"
    planted = (
        f"docs/demo3/{fixture_word}_REQUEST.json",
        f"tests/demo3_{fixture_word.lower()}_request.py",
        f"tests/test_demo3_{fixture_word.lower()}_request.py",
        "tests/aa4_request_helper.py",
        "tests/test_aa4_request_sweep.py",
    )
    for relative in planted:
        assert _collides_with_phase_37(relative), relative
        assert not _no_phase_37_collision(PHASE_38_FILES + (relative,), REPO_ROOT), relative


def test_every_phase_38_file_is_lf_only_and_within_width(tmp_path: Path) -> None:
    assert _shape_holds_38(expected_files(REPO_ROOT), REPO_ROOT)

    def planted(name: str, relative: str, edit) -> bool:
        root = _stand_in(tmp_path, name)
        path = root / relative
        path.write_bytes(edit(path.read_bytes()))
        return _shape_holds_38(PHASE_38_FILES, root)

    view = "docs/demo3/RUN_AUTHORIZATION_REQUEST.md"
    helper = "tests/demo3_run_request_builder.py"
    wide = b"#" + b"x" * (MAX_COLUMNS - 1) + b"\n"
    assert planted("at_width", helper, lambda d: d + wide)
    assert not planted("crlf", view, lambda d: d.replace(b"\n", b"\r\n", 1))
    assert not planted("no_final", view, lambda d: d[:-1])
    assert not planted("two_final", view, lambda d: d + b"\n")
    assert not planted("tab", helper, lambda d: d + b"#\tx\n")
    assert not planted("over_width", helper, lambda d: d + b"#" + b"x" * MAX_COLUMNS + b"\n")


def test_the_shape_check_holds_over_a_ruled_checkpoint_record(tmp_path: Path) -> None:
    ruled = _ruled_checkpoint("TEST INPUT first line\nTEST INPUT second line")
    assert "\r" not in ruled
    path = _write(tmp_path / "root", g.CHECKPOINT_RELATIVE_PATH, ruled.encode("utf-8"))
    assert _one_file_shape_holds(path)
    assert _shape_holds_38((g.CHECKPOINT_RELATIVE_PATH,), tmp_path / "root")
    # The line break is stored escaped: the typed text does not add a physical line.
    assert "TEST INPUT first line\nTEST INPUT second line" not in ruled
    broken = _write(tmp_path / "broken", g.CHECKPOINT_RELATIVE_PATH, ruled.encode("utf-8")[:-1])
    assert not _one_file_shape_holds(broken)
