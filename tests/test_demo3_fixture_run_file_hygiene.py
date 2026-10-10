"""Phase 37 plan 09: one committed sweep over every file Phase 37 added (EVAL-04, T-37-84..86).

`PHASE_37_FILES` pins the 26 files; `file_problems` runs three checks over them, and each check
has one load-bearing leg: a plant in a stand-in root under `tmp_path`, the named predicate
rebound to a stub that always holds, and the plant again after the undo. Nothing is written
under `src/`, `docs/`, `tests/demo3_run_fixtures/` or `evidence/`. This module is itself a
member of the list, so every banned token it needs is built from fragments. Nothing here is a
developer ruling.
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

import demo3_fixture_run_hygiene as hygiene
import demo3_w1_builder as w1_builder
import pytest
import test_demo2_layer_confinement as confinement

REPO_ROOT = Path(__file__).resolve().parent.parent
THIS_MODULE = sys.modules[__name__]
MAX_COLUMNS = 100

PHASE_37_FILES: tuple[str, ...] = (
    "docs/demo3/FIXTURE_RUN_COMPARISON.json",
    "docs/demo3/FIXTURE_RUN_COMPARISON.md",
    "docs/demo3/FIXTURE_RUN_COMPARISON.schema.json",
    "docs/demo3/FIXTURE_RUN_PACKAGE.json",
    "docs/demo3/FIXTURE_RUN_PACKAGE.schema.json",
    "docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json",
    "docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json",
    "src/hayes_verify/demo3_fixture_run.py",
    "src/hayes_verify/fixture_package_launcher.py",
    "tests/demo3_fixture_run_comparison_builder.py",
    "tests/demo3_fixture_run_corpus.py",
    "tests/demo3_fixture_run_driver.py",
    "tests/demo3_fixture_run_hygiene.py",
    "tests/demo3_fixture_run_schema_builder.py",
    "tests/demo3_run_fixtures/clean/manifest.json",
    "tests/demo3_run_fixtures/mismatch/manifest.json",
    "tests/test_demo3_fixture_run_comparison.py",
    "tests/test_demo3_fixture_run_corpus.py",
    "tests/test_demo3_fixture_run_end_to_end.py",
    "tests/test_demo3_fixture_run_entry.py",
    "tests/test_demo3_fixture_run_file_hygiene.py",
    "tests/test_demo3_fixture_run_goldens.py",
    "tests/test_demo3_fixture_run_launcher.py",
    "tests/test_demo3_fixture_run_replay.py",
    "tests/test_demo3_fixture_run_schemas.py",
    "tests/test_demo3_fixture_run_seal.py",
)

DISCOVERY_PATTERNS: tuple[str, ...] = (
    "src/hayes_verify/demo3_fixture_run.py",
    "src/hayes_verify/fixture_package_launcher.py",
    "docs/demo3/FIXTURE_RUN_*",
    "tests/demo3_run_fixtures/**/*",
    "tests/demo3_fixture_run_*.py",
    "tests/test_demo3_fixture_run_*.py",
)

FILE_LIST_DIFFERS = "FILE_LIST_DIFFERS"
BANNED_TOKEN_OR_VALUE = "BANNED_TOKEN_OR_VALUE"
FILE_SHAPE_BROKEN = "FILE_SHAPE_BROKEN"

EXISTING_SWEEP_MODULES = (
    "tests/test_demo3_layer_hygiene.py",
    "tests/test_aa4_suite_credential_sweep.py",
    "tests/test_aa4_suite_offline.py",
    "tests/test_aa4_run_record_sink.py",
)


def discover(repository_root: Path) -> set[str]:
    """The regular files under `repository_root` that `DISCOVERY_PATTERNS` match."""
    found: set[str] = set()
    for pattern in DISCOVERY_PATTERNS:
        for path in repository_root.glob(pattern):
            if path.is_file():
                found.add(path.relative_to(repository_root).as_posix())
    return found


def _list_matches(listed: tuple[str, ...], repository_root: Path) -> bool:
    return discover(repository_root) == set(listed)


def _tokens_absent(listed: tuple[str, ...], repository_root: Path) -> bool:
    present = [repository_root / p for p in listed if (repository_root / p).is_file()]
    return hygiene.hygiene_problems(present) == []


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


def _shape_holds(listed: tuple[str, ...], repository_root: Path) -> bool:
    paths = [repository_root / p for p in listed if (repository_root / p).is_file()]
    return all(_one_file_shape_holds(path) for path in paths)


_FILE_CHECKS: tuple[tuple[str, str], ...] = (
    (FILE_LIST_DIFFERS, "_list_matches"),
    (BANNED_TOKEN_OR_VALUE, "_tokens_absent"),
    (FILE_SHAPE_BROKEN, "_shape_holds"),
)
FILE_CHECK_CODES: tuple[str, ...] = tuple(code for code, _name in _FILE_CHECKS)


def file_problems(listed: tuple[str, ...], repository_root: Path) -> list[str]:
    """The code of every check that does not hold, in chain order. Each predicate is reached
    by name through this module's namespace at call time, so a rebinding is observed. A listed
    file that is absent is the list check's finding; the other two skip it."""
    return [
        code for code, name in _FILE_CHECKS if not globals()[name](listed, repository_root)
    ]


# ---------------------------------------------------------------- stand-in roots and plants


def _stand_in(tmp_path: Path, name: str = "root") -> Path:
    root = tmp_path / name
    for relative in PHASE_37_FILES:
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO_ROOT / relative, target)
    return root


def _append(root: Path, relative: str, data: bytes) -> Path:
    path = root / relative
    path.write_bytes(path.read_bytes() + data)
    return path


VIEW = "docs/demo3/FIXTURE_RUN_COMPARISON.md"
HELPER = "tests/demo3_fixture_run_corpus.py"

BANNED_PLANTS: dict[str, str] = {
    "discovery": "applicability" + "_state\n",
    "bare_word": "a sup" + "ported thing\n",
    "hayes_value": "HAYES_HYPO" + "THETICAL_X\n",
    "synthetic": hygiene.SYNTHETIC_PREFIX + "TAG\n",
}
# The source each class reads at call time, and the value that makes it never fire.
BANNED_DISARMS: dict[str, tuple[object, str, object]] = {
    "discovery": (confinement, "DISCOVERY_TOKENS", ()),
    "bare_word": (confinement, "BARE_WORD", re.compile("(?!)")),
    "hayes_value": (w1_builder, "HAYES_EMS_VALUE_PATTERNS", ()),
    "synthetic": (hygiene, "SYNTHETIC_PREFIX", "ZZ" + "_NOT_PRESENT_"),
}


def _plant_file_list_differs(root: Path) -> None:
    extra = root / "tests" / "test_demo3_fixture_run_extra.py"
    extra.write_bytes(b"VALUE = 1\n")


def _plant_banned_token_or_value(root: Path) -> None:
    _append(root, VIEW, BANNED_PLANTS["discovery"].encode("utf-8"))


def _plant_file_shape_broken(root: Path) -> None:
    path = root / VIEW
    path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n", 1))


LEG_TABLE: tuple[tuple[str, object], ...] = (
    (FILE_LIST_DIFFERS, _plant_file_list_differs),
    (BANNED_TOKEN_OR_VALUE, _plant_banned_token_or_value),
    (FILE_SHAPE_BROKEN, _plant_file_shape_broken),
)


def _leg_problems(keys: tuple[str, ...], codes: tuple[str, ...]) -> dict[str, list[str]]:
    """Codes with no leg, legs naming no declared code, and codes with two legs."""
    return {
        "missing": sorted(set(codes) - set(keys)),
        "undeclared": sorted(set(keys) - set(codes)),
        "duplicated": sorted({key for key in keys if keys.count(key) > 1}),
    }


# ---------------------------------------------------------------------------------- tests


def test_the_phase_37_file_list_is_complete(tmp_path: Path) -> None:
    assert list(PHASE_37_FILES) == sorted(PHASE_37_FILES)
    assert len(PHASE_37_FILES) == 26
    assert len(set(PHASE_37_FILES)) == 26
    assert discover(REPO_ROOT) == set(PHASE_37_FILES)
    # R37-P1: exactly two Phase 37 modules under src.
    assert sum(1 for p in PHASE_37_FILES if p.startswith("src/")) == 2
    assert all(p.startswith("src/hayes_verify/") for p in PHASE_37_FILES if p.startswith("src/"))

    control = _stand_in(tmp_path, "control")
    assert file_problems(PHASE_37_FILES, control) == []

    extra = _stand_in(tmp_path, "extra")
    _plant_file_list_differs(extra)
    assert file_problems(PHASE_37_FILES, extra) == [FILE_LIST_DIFFERS]

    removed = _stand_in(tmp_path, "removed")
    (removed / PHASE_37_FILES[0]).unlink()
    assert file_problems(PHASE_37_FILES, removed) == [FILE_LIST_DIFFERS]


def test_no_phase_37_file_carries_a_banned_token_or_value(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    assert BANNED_TOKEN_OR_VALUE not in file_problems(PHASE_37_FILES, REPO_ROOT)
    assert hygiene.hygiene_problems([REPO_ROOT / p for p in PHASE_37_FILES]) == []

    assert sorted(BANNED_PLANTS) == sorted(BANNED_DISARMS)
    for kind, text in BANNED_PLANTS.items():
        root = _stand_in(tmp_path, kind)
        target = _append(root, VIEW, text.encode("utf-8"))
        assert len(hygiene.hygiene_problems([target])) == 1, kind
        armed = BANNED_TOKEN_OR_VALUE in file_problems(PHASE_37_FILES, root)

        owner, attribute, disarmed_value = BANNED_DISARMS[kind]
        monkeypatch.setattr(owner, attribute, disarmed_value)
        disarmed = BANNED_TOKEN_OR_VALUE in file_problems(PHASE_37_FILES, root)
        monkeypatch.undo()
        restored = BANNED_TOKEN_OR_VALUE in file_problems(PHASE_37_FILES, root)

        print("class leg", kind, "(reported, not reported, reported):", armed, disarmed, restored)
        assert (armed, disarmed, restored) == (True, False, True), kind


def test_every_phase_37_file_is_lf_only_and_within_width(tmp_path: Path) -> None:
    assert FILE_SHAPE_BROKEN not in file_problems(PHASE_37_FILES, REPO_ROOT)

    def planted(name: str, relative: str, edit) -> list[str]:
        root = _stand_in(tmp_path, name)
        path = root / relative
        path.write_bytes(edit(path.read_bytes()))
        return file_problems(PHASE_37_FILES, root)

    wide = b"#" + b"x" * (MAX_COLUMNS - 1) + b"\n"
    assert planted("at_width", HELPER, lambda d: d + wide) == []
    assert planted("crlf", VIEW, lambda d: d.replace(b"\n", b"\r\n", 1)) == [FILE_SHAPE_BROKEN]
    assert planted("no_final", VIEW, lambda d: d[:-1]) == [FILE_SHAPE_BROKEN]
    assert planted("two_final", VIEW, lambda d: d + b"\n") == [FILE_SHAPE_BROKEN]
    assert planted("tab", HELPER, lambda d: d + b"#\tx\n") == [FILE_SHAPE_BROKEN]
    assert planted("over_width", HELPER, lambda d: d + b"#" + b"x" * MAX_COLUMNS + b"\n") == [
        FILE_SHAPE_BROKEN
    ]


def test_the_real_tree_has_no_file_problem() -> None:
    assert file_problems(PHASE_37_FILES, REPO_ROOT) == []


@pytest.mark.parametrize("code", FILE_CHECK_CODES)
def test_each_file_check_is_load_bearing(
    code: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    planter = dict(LEG_TABLE)[code]
    predicate_name = dict(_FILE_CHECKS)[code]
    root = _stand_in(tmp_path)
    planter(root)

    armed = code in file_problems(PHASE_37_FILES, root)
    monkeypatch.setattr(THIS_MODULE, predicate_name, lambda listed, repository_root: True)
    disarmed = code in file_problems(PHASE_37_FILES, root)
    monkeypatch.undo()
    restored = code in file_problems(PHASE_37_FILES, root)

    print("file check leg", code, "(reported, not reported, reported):", armed, disarmed, restored)
    assert (armed, disarmed, restored) == (True, False, True)


def test_every_file_check_has_exactly_one_leg() -> None:
    keys = tuple(code for code, _planter in LEG_TABLE)
    problems = _leg_problems(keys, FILE_CHECK_CODES)
    assert problems == {"missing": [], "undeclared": [], "duplicated": []}, problems
    assert set(keys) == set(FILE_CHECK_CODES)
    assert len(keys) == len(FILE_CHECK_CODES) == 3

    duplicated = _leg_problems(keys + (keys[0],), FILE_CHECK_CODES)
    assert duplicated["duplicated"] == [keys[0]], duplicated
    missing = _leg_problems(keys[1:], FILE_CHECK_CODES)
    assert missing["missing"] == [keys[0]], missing
    undeclared = _leg_problems(keys + ("NO_SUCH_CODE",), FILE_CHECK_CODES)
    assert undeclared["undeclared"] == ["NO_SUCH_CODE"], undeclared


def test_the_codes_equal_their_names_and_the_tuple_derives_from_the_chain() -> None:
    assert FILE_CHECK_CODES == tuple(code for code, _name in _FILE_CHECKS)
    assert len(set(FILE_CHECK_CODES)) == len(FILE_CHECK_CODES)
    for code, predicate_name in _FILE_CHECKS:
        assert getattr(THIS_MODULE, code) == code
        assert callable(getattr(THIS_MODULE, predicate_name)), predicate_name
        assert predicate_name.startswith("_")
    assert [name for _code, name in _FILE_CHECKS] == [
        "_list_matches",
        "_tokens_absent",
        "_shape_holds",
    ]


def test_the_existing_layer_hygiene_module_is_untouched_by_phase_37() -> None:
    names = {Path(p).name for p in PHASE_37_FILES}
    for existing in EXISTING_SWEEP_MODULES:
        assert existing not in PHASE_37_FILES, existing
        assert Path(existing).name not in names, existing
        assert (REPO_ROOT / existing).is_file(), existing
