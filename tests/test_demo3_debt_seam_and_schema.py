"""D39-01 / D39-02 (TD-02): the tests-side `demo3_*` banned set is derived, not hand-kept.

D39-01 (G4). `tests/test_demo3_seam_isolation.py` keeps a hand-written `TEST_ONLY_TOPS` literal that
names five tops, while `tests/` holds 28 `demo3_*.py` modules. That literal is NOT edited here and
still names five tops. This file enforces the derived set instead: `seam.TEST_ONLY_TOPS` plus the
stem of every `tests/demo3_*.py` file found on disk at run time, through the seam file's own
`seam_reach_problems` and `name_spelling_problems`. `swept_banned_set()` is the one value both
sweep tests and the per-stem planting loop use. The stems are listed a second, independent way
(`os.listdir`) so the check is not a subset test against itself, and each stem is planted and
must be reported.

D39-02 (I4). The acquisition output the Phase 37 entry actually produces (captured by a spy on
the acquisition call inside `build_document`) is validated against
`docs/demo3/ACQUISITION_OUTPUT.schema.json` for the clean and the mismatch fixture, and an
undeclared key is refused.

Not checked here: the contents of any tests-side module, or whether the schema itself is
complete beyond its closed root.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_debt_seam_and_schema.py
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Final

import demo3_fixture_run_corpus as corpus
import demo3_fixture_run_driver as driver
import demo3_schema_checks as checks
import pytest
import test_demo3_seam_isolation as seam
from jsonschema import Draft202012Validator
from test_demo3_fixture_run_launcher import LAUNCHER_MODULE, LAUNCHER_PATH

import hayes_verify.demo2_evidence_acquisition as acquisition
import hayes_verify.demo3_fixture_run as entry

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
TESTS_DIR: Final[Path] = REPO_ROOT / "tests"
SCHEMA_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "ACQUISITION_OUTPUT.schema.json"
STEM_FLOOR: Final[int] = 28
STEM_PREFIX: Final[str] = "demo3_"
STEM_SUFFIX: Final[str] = ".py"
PHASE_37_STEM: Final[str] = "demo3_fixture_run_driver"
PHASE_38_STEM: Final[str] = "demo3_run_request_ruling_builder"
ROOT_REQUIRED: Final[tuple[str, ...]] = ("classes", "mode", "module", "run", "schema_version")
UNDECLARED_KEY: Final[str] = "un" + "declared_" + "key"


def side_demo3_stems(tests_dir: Path) -> frozenset[str]:
    """The stem of every `demo3_*.py` file directly under `tests_dir`."""
    return frozenset(path.stem for path in tests_dir.glob("demo3_*.py"))


def enforced_banned_set(tests_dir: Path) -> frozenset[str]:
    """The hand-kept tops plus every tests-side `demo3_*` stem found in `tests_dir`."""
    return seam.TEST_ONLY_TOPS | side_demo3_stems(tests_dir)


def swept_banned_set() -> frozenset[str]:
    """The one set handed to the sweeps and to the per-stem planting loop."""
    return enforced_banned_set(TESTS_DIR)


def banned_set_problems(stems: frozenset[str], banned: frozenset[str]) -> list[str]:
    """One sorted message per stem that is not in `banned`."""
    return sorted(f"{stem}: not in the banned set" for stem in stems if stem not in banned)


def listed_a_second_way() -> frozenset[str]:
    """The stems on disk, listed with `os.listdir` and not with the function under test."""
    return frozenset(
        name[: -len(STEM_SUFFIX)]
        for name in os.listdir(TESTS_DIR)
        if name.startswith(STEM_PREFIX) and name.endswith(STEM_SUFFIX)
    )


def unenforced_stems(stems: frozenset[str], tmp_path: Path) -> list[str]:
    """Stems whose planted import is not reported when the sweeps' own set is used."""
    missed: list[str] = []
    for stem in sorted(stems):
        planted = seam._plant(tmp_path, seam.IMP + stem + "\n", "plant_" + stem)
        problems = seam.seam_reach_problems(planted, swept_banned_set())
        if not problems or stem not in problems[0]:
            missed.append(stem)
    return missed


def test_every_tests_side_demo3_module_is_in_the_banned_set(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    stems = listed_a_second_way()
    assert len(stems) >= STEM_FLOOR, sorted(stems)
    assert stems == side_demo3_stems(TESTS_DIR)
    assert unenforced_stems(stems, tmp_path) == []

    dropped = PHASE_38_STEM
    assert dropped in stems
    this_module = sys.modules[__name__]
    monkeypatch.setattr(
        this_module,
        "side_demo3_stems",
        lambda tests_dir: frozenset(path.stem for path in tests_dir.glob("demo3_*.py")) - {dropped},
    )
    assert unenforced_stems(stems, tmp_path) == [dropped]
    monkeypatch.undo()
    assert unenforced_stems(stems, tmp_path) == []


def test_no_src_closure_reaches_any_tests_side_demo3_module() -> None:
    swept = seam.demo3_modules() + [(LAUNCHER_PATH, LAUNCHER_MODULE)]
    assert len(swept) >= 5
    assert seam.seam_reach_problems(swept, swept_banned_set()) == []


def test_no_src_file_spells_any_tests_side_demo3_module_name(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    names = swept_banned_set() - {seam.TESTS_WORD}
    assert len(names) >= STEM_FLOOR
    monkeypatch.setattr(seam, "SEAM_MODULE_NAMES", names)
    swept = sorted(seam.SRC.rglob("*.py"))
    assert len(swept) > 50
    assert seam.name_spelling_problems(swept) == []


@pytest.mark.parametrize("stem", [PHASE_37_STEM, PHASE_38_STEM])
def test_a_module_missing_from_the_banned_set_is_reported(stem: str) -> None:
    stems = side_demo3_stems(TESTS_DIR)
    assert stem in stems
    banned = enforced_banned_set(TESTS_DIR)
    assert banned_set_problems(stems, banned) == []
    problems = banned_set_problems(stems, banned - {stem})
    assert problems, stem
    assert problems == [f"{stem}: not in the banned set"]


def test_the_hand_kept_list_alone_misses_a_planted_later_module(tmp_path: Path) -> None:
    text = seam.IMP + PHASE_38_STEM + "\n"
    planted = seam._plant(tmp_path, text, "later_module")
    assert PHASE_38_STEM not in seam.TEST_ONLY_TOPS
    assert seam.seam_reach_problems(planted) == []
    reported = seam.seam_reach_problems(planted, swept_banned_set())
    assert reported
    assert PHASE_38_STEM in reported[0]


# ---------------------------------------------------------------------------------------------
# D39-02: the entry's own acquisition output against its schema
# ---------------------------------------------------------------------------------------------


def _schema() -> dict:
    return json.loads(SCHEMA_PATH.read_bytes().decode("utf-8"))


def schema_error_messages(output: object) -> list[str]:
    """Schema errors after a JSON round trip, because the output holds tuples."""
    document = json.loads(json.dumps(output))
    validator = Draft202012Validator(_schema())
    return [error.message for error in validator.iter_errors(document)]


def entry_acquisition_output(
    monkeypatch: pytest.MonkeyPatch, fixture_directory: Path
) -> tuple[dict, int]:
    """What the entry's own acquisition call returned, and how many calls were made."""
    captured: list[dict] = []
    real_acquire = acquisition.acquire_six_class_evidence

    def acquire_spy(*args, **kwargs):
        value = real_acquire(*args, **kwargs)
        captured.append(value)
        return value

    monkeypatch.setattr(acquisition, "acquire_six_class_evidence", acquire_spy)
    entry.build_document(
        fixture_directory=fixture_directory,
        applicability_records=driver.seam_records(),
        repository_root=REPO_ROOT,
    )
    assert captured, "the entry never reached its acquisition call"
    return captured[-1], len(captured)


@pytest.mark.parametrize(
    "fixture_directory",
    [
        pytest.param(corpus.CLEAN_DIRECTORY, id="clean"),
        pytest.param(corpus.MISMATCH_DIRECTORY, id="mismatch"),
    ],
)
def test_the_entry_acquisition_output_is_valid_under_its_schema(
    monkeypatch: pytest.MonkeyPatch, fixture_directory: Path
) -> None:
    output, calls = entry_acquisition_output(monkeypatch, fixture_directory)
    assert calls == 1
    assert schema_error_messages(output) == []


def test_an_undeclared_key_in_the_entry_acquisition_output_is_refused(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    output, calls = entry_acquisition_output(monkeypatch, corpus.CLEAN_DIRECTORY)
    assert calls == 1
    assert schema_error_messages(output) == []
    document = json.loads(json.dumps(output))
    node_paths = checks.dict_node_paths(document)
    assert () in node_paths
    class_paths = [path for path in node_paths if len(path) == 2 and path[0] == "classes"]
    assert class_paths, node_paths
    for path in ((), class_paths[0]):
        mutated = checks.inject_at(document, path, UNDECLARED_KEY, "x")
        assert schema_error_messages(mutated), path


def test_the_schema_under_test_is_the_committed_closed_one() -> None:
    schema = _schema()
    assert schema.get("additionalProperties") is False
    assert sorted(schema.get("required", [])) == sorted(ROOT_REQUIRED)
