"""Phase 37 plan 05, task 1: sealing and output confinement in the fixture entry (D37-09, D37-12).

Every driver that names a protected tree (`evidence` or `generated`) builds a fake repository root
under `tmp_path` and passes it as `repository_root`; the real trees are only read, through
`hygiene.real_evidence_state()`. A disarm leg rebinds one named predicate, shows what follows,
undoes the rebinding and shows the refusal again.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_fixture_run_seal.py
"""

from __future__ import annotations

import ast
import copy
import inspect
import itertools
import json
import os
import re
import sys
from pathlib import Path

import demo3_applicability_seam as seam
import demo3_design_gate as gate
import demo3_field_measurement as measurement
import demo3_fixture_run_corpus as corpus
import demo3_fixture_run_hygiene as hygiene
import pytest
from test_demo3_fixture_run_entry import ASSEMBLY_LEGS

import hayes_verify.demo1a_assessment_package_writer as writer
import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_fixture_run as entry
from hayes_verify.aa4_run_record_sink import serialize_record

REPO_ROOT = Path(__file__).resolve().parent.parent
ENTRY_PATH = REPO_ROOT / "src" / "hayes_verify" / "demo3_fixture_run.py"
CONTROL_IDS = tuple(binding[0] for binding in collectors.CONTROL_BINDINGS)
BOUND_RELATIVE_PATHS = (
    entry.DESIGN_RECORD_RELATIVE_PATH,
    entry.DESIGN_RULING_RELATIVE_PATH,
    entry.CRITERIA_RECORD_RELATIVE_PATH,
    entry.PACKAGE_SCHEMA_RELATIVE_PATH,
    entry.TEST_ONLY_SCHEMA_RELATIVE_PATH,
)
BANNED_CLOCK_IMPORTS = frozenset(
    {"time", "datetime", "os", "tempfile", "uuid", "random", "socket", "getpass", "platform"}
)
EXPECTED_OUTPUT_CODES = (
    "OUTPUT_UNDER_PROTECTED_TREE",
    "OUTPUT_ROOT_ABSENT",
    "OUTPUT_ROOT_IS_A_LINK",
)
RESULT_KEYS = {"file_name", "record_kind", "sha256", "byte_count"}
VOLATILE_KEY = re.compile(
    r"(?i)timestamp|wall_clock|run_root|run_id|hostname|output_dir|created_at|sealed_at|written_at"
)
_UNIQUE = itertools.count()
_JUNCTIONS: list[Path] = []


# ---------------------------------------------------------------------------------------------
# Shared fixtures and helpers
# ---------------------------------------------------------------------------------------------


@pytest.fixture(autouse=True)
def _remove_junctions():
    yield
    while _JUNCTIONS:
        link = _JUNCTIONS.pop()
        try:
            os.rmdir(link)
        except OSError:
            pass


@pytest.fixture(scope="module")
def seam_records() -> dict:
    return seam.seam_applicability_records(CONTROL_IDS)


@pytest.fixture(scope="module")
def real_records() -> dict:
    profile = measurement.approved_profile(repository_root=measurement.REPO_ROOT)
    return seam.ems_authority_records(gate.real_applicability_records(profile))


def _fresh_seam_records() -> dict:
    return seam.seam_applicability_records(CONTROL_IDS)


def _case(tmp_path: Path) -> Path:
    case = tmp_path / f"case{next(_UNIQUE)}"
    case.mkdir()
    return case


def _fake_root(case: Path) -> Path:
    """A repository root of its own under `case`, holding copies of the bound files the entry
    reads. Nothing here is the real `evidence/` or `generated/`."""
    root = case / "root"
    for relative in BOUND_RELATIVE_PATHS:
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((REPO_ROOT / relative).read_bytes())
    return root


def _make_junction(target: Path, link: Path) -> None:
    import _winapi

    try:
        _winapi.CreateJunction(str(target), str(link))
    except OSError as exc:
        pytest.fail(f"could not create a junction {link} -> {target}: {exc!r}")
    _JUNCTIONS.append(link)


def _listing(root: Path) -> list[str]:
    found: list[str] = []
    for current, directories, files in os.walk(root):
        base = Path(current)
        found.extend((base / name).relative_to(root).as_posix() for name in directories + files)
    return sorted(found)


def _outcome(call) -> str:
    try:
        call()
    except entry.FixtureRunRefusedError as refusal:
        return "refused:" + refusal.code
    except writer.PackageSealRefusedError as refusal:
        return "sealrefused:" + refusal.code
    except Exception as error:  # noqa: BLE001 -- a leg records what follows a disarmed check
        return "raised:" + type(error).__name__
    return "completed"


def _attempt(case: Path, root: Path, output, records, chdir_to: Path | None = None) -> str:
    """One `run_fixture` call; the label gains `+changed` when anything appeared under `case`."""
    before = _listing(case)

    def call() -> dict:
        return entry.run_fixture(
            fixture_directory=corpus.CLEAN_DIRECTORY,
            output_directory=output,
            applicability_records=records,
            repository_root=root,
        )

    if chdir_to is None:
        label = _outcome(call)
    else:
        with pytest.MonkeyPatch.context() as working_directory:
            working_directory.chdir(chdir_to)
            label = _outcome(call)
    return label + ("+changed" if _listing(case) != before else "")


# ---------------------------------------------------------------------------------------------
# The protected-tree variants: (output directory, directory to change into or None)
# ---------------------------------------------------------------------------------------------


def _v_nested(root: Path, present: bool):
    out = root / "evidence" / "demo1a_runs" / "x"
    if present:
        out.mkdir(parents=True)
    return out, None


def _v_equal_evidence(root: Path, present: bool):
    out = root / "evidence"
    if present:
        out.mkdir(parents=True)
    return out, None


def _v_equal_generated(root: Path, present: bool):
    out = root / "generated"
    if present:
        out.mkdir(parents=True)
    return out, None


def _v_nested_generated(root: Path, present: bool):
    out = root / "generated" / "wave" / "x"
    if present:
        out.mkdir(parents=True)
    return out, None


def _v_relative_nested(root: Path, present: bool):
    if present:
        (root / "evidence" / "demo1a_runs" / "x").mkdir(parents=True)
    return Path("evidence/demo1a_runs/x"), root


def _v_relative_equal(root: Path, present: bool):
    if present:
        (root / "generated").mkdir(parents=True)
    return Path("generated"), root


def _v_dotdot_absolute(root: Path, present: bool):
    if present:
        (root / "evidence" / "x").mkdir(parents=True)
    return root / "docs" / ".." / "evidence" / "x", None


def _v_dotdot_relative(root: Path, present: bool):
    if present:
        (root / "generated" / "x").mkdir(parents=True)
    return Path("docs/../generated/x"), root


def _v_case_nested(root: Path, present: bool):
    if present:
        (root / "evidence" / "x").mkdir(parents=True)
    return root / "EVIDENCE" / "x", None


def _v_case_equal(root: Path, present: bool):
    if present:
        (root / "generated").mkdir(parents=True)
    return root / "Generated", None


PROTECTED_VARIANTS = {
    "nested": _v_nested,
    "equal_evidence": _v_equal_evidence,
    "equal_generated": _v_equal_generated,
    "nested_generated": _v_nested_generated,
    "relative_nested": _v_relative_nested,
    "relative_equal": _v_relative_equal,
    "dotdot_absolute": _v_dotdot_absolute,
    "dotdot_relative": _v_dotdot_relative,
    "case_nested": _v_case_nested,
    "case_equal": _v_case_equal,
}
LEG_VARIANTS = ("nested", "relative_nested", "dotdot_absolute", "case_nested")


def _protected_attempt(tmp_path: Path, label: str, present: bool, records) -> str:
    case = _case(tmp_path)
    root = _fake_root(case)
    output, chdir_to = PROTECTED_VARIANTS[label](root, present)
    return _attempt(case, root, output, records, chdir_to)


def _junction_into_protected(tmp_path: Path, records) -> str:
    case = _case(tmp_path)
    root = _fake_root(case)
    (root / "evidence").mkdir()
    link = case / "link"
    _make_junction(root / "evidence", link)
    return _attempt(case, root, link, records)


def _junction_to_ordinary(tmp_path: Path, records, symlink: bool = False) -> str:
    case = _case(tmp_path)
    root = _fake_root(case)
    target = case / "ordinary"
    target.mkdir()
    link = case / "link"
    if symlink:
        os.symlink(target, link, target_is_directory=True)
    else:
        _make_junction(target, link)
    return _attempt(case, root, link, records)


def _drive_output_under_protected_tree(tmp_path: Path) -> tuple[str, ...]:
    records = _fresh_seam_records()
    labels = [_protected_attempt(tmp_path, name, False, records) for name in LEG_VARIANTS]
    labels.append(_junction_into_protected(tmp_path, records))
    return tuple(labels)


def _drive_output_root_absent(tmp_path: Path) -> tuple[str, ...]:
    case = _case(tmp_path)
    root = _fake_root(case)
    output = case / "absent"
    label = _attempt(case, root, output, _fresh_seam_records())
    return (label, "file_written" if (output / entry.TEST_ONLY_FILE_NAME).is_file() else "no_file")


def _drive_output_root_is_a_link(tmp_path: Path) -> tuple[str, ...]:
    case = _case(tmp_path)
    root = _fake_root(case)
    target = case / "ordinary"
    target.mkdir()
    link = case / "link"
    _make_junction(target, link)
    label = _attempt(case, root, link, _fresh_seam_records())
    return (label, "file_written" if (target / entry.TEST_ONLY_FILE_NAME).is_file() else "no_file")


OUTPUT_LEGS = tuple(
    (code, predicate_name, globals()["_drive_" + code.lower()])
    for code, predicate_name in entry._OUTPUT_CHECKS
)
REFUSED_READINGS = {
    "OUTPUT_UNDER_PROTECTED_TREE": ("refused:OUTPUT_UNDER_PROTECTED_TREE",) * 5,
    "OUTPUT_ROOT_ABSENT": ("refused:OUTPUT_ROOT_ABSENT", "no_file"),
    "OUTPUT_ROOT_IS_A_LINK": ("refused:OUTPUT_ROOT_IS_A_LINK", "no_file"),
}
DISARMED_READINGS = {
    "OUTPUT_UNDER_PROTECTED_TREE": ("refused:OUTPUT_ROOT_ABSENT",) * 4
    + ("refused:OUTPUT_ROOT_IS_A_LINK",),
    "OUTPUT_ROOT_ABSENT": ("completed+changed", "file_written"),
    "OUTPUT_ROOT_IS_A_LINK": ("completed+changed", "file_written"),
}


def leg_problems(legs: tuple, declared: set) -> dict:
    """What is wrong with a leg table: positions with no leg, legs naming no declared position,
    positions with two legs, and drivers not named `_drive_<code lower>`."""
    keys = [(code, predicate) for code, predicate, _driver in legs]
    return {
        "unlegged": sorted(declared - set(keys)),
        "undeclared": sorted(set(keys) - declared),
        "duplicated": sorted({key for key in keys if keys.count(key) > 1}),
        "misnamed": sorted(
            code for code, _predicate, driver in legs if driver.__name__ != "_drive_" + code.lower()
        ),
    }


def _clean_of_problems(problems: dict) -> bool:
    return all(not found for found in problems.values())


def state_change_problems(before: tuple, after: tuple) -> list[str]:
    """The sorted relative paths added, removed or changed between two `tree_state` readings."""
    old, new = dict(before), dict(after)
    changed = {path for path in old.keys() & new.keys() if old[path] != new[path]}
    return sorted((old.keys() ^ new.keys()) | changed)


@pytest.fixture(scope="module")
def seam_document() -> dict:
    return entry.build_document(
        fixture_directory=corpus.CLEAN_DIRECTORY,
        applicability_records=_fresh_seam_records(),
        repository_root=REPO_ROOT,
    )


# ---------------------------------------------------------------------------------------------
# The certified writer's two helpers
# ---------------------------------------------------------------------------------------------


def test_the_certified_writer_helpers_keep_their_signatures(tmp_path: Path) -> None:
    confined = inspect.signature(writer._confined_target)
    assert list(confined.parameters) == ["segments", "root"]
    assert confined.parameters["root"].kind is inspect.Parameter.KEYWORD_ONLY
    atomic = inspect.signature(writer._atomic_write_bytes)
    assert list(atomic.parameters) == ["data", "output_path", "root"]
    assert atomic.parameters["output_path"].kind is inspect.Parameter.KEYWORD_ONLY
    assert atomic.parameters["root"].kind is inspect.Parameter.KEYWORD_ONLY

    payload = b"round trip \xc3\xa9\n"
    target = writer._confined_target(("probe.bin",), root=tmp_path)
    writer._atomic_write_bytes(payload, output_path=target, root=writer._normalised(tmp_path))
    assert (tmp_path / "probe.bin").read_bytes() == payload


# ---------------------------------------------------------------------------------------------
# Output confinement (D37-12)
# ---------------------------------------------------------------------------------------------


def test_out_dir_confinement_refusals(tmp_path: Path, seam_records: dict) -> None:
    protected = "refused:OUTPUT_UNDER_PROTECTED_TREE"
    for label in PROTECTED_VARIANTS:
        for present in (False, True):
            found = _protected_attempt(tmp_path, label, present, seam_records)
            assert found == protected, (label, present, found)
    assert _junction_into_protected(tmp_path, seam_records) == protected

    # The working directory is the fake root, so each relative form resolves under it and under
    # nothing else; the process's real working directory is restored when the context exits.
    for relative in ("evidence/demo1a_runs/x", "generated", "docs/../evidence/x", "Generated"):
        relative_case = _case(tmp_path)
        relative_root = _fake_root(relative_case)
        listed = _listing(relative_case)
        with pytest.MonkeyPatch.context() as working_directory:
            working_directory.chdir(relative_root)
            direct = _outcome(
                lambda target=relative, top=relative_root: entry.run_fixture(
                    fixture_directory=corpus.CLEAN_DIRECTORY,
                    output_directory=Path(target),
                    applicability_records=seam_records,
                    repository_root=top,
                )
            )
        assert direct == protected, (relative, direct)
        assert _listing(relative_case) == listed, relative

    case = _case(tmp_path)
    absent = _attempt(case, _fake_root(case), case / "absent", seam_records)
    assert absent == "refused:OUTPUT_ROOT_ABSENT", absent
    assert not (case / "absent").exists()

    assert _junction_to_ordinary(tmp_path, seam_records) == "refused:OUTPUT_ROOT_IS_A_LINK"
    try:
        symlinked = _junction_to_ordinary(tmp_path, seam_records, symlink=True)
    except OSError:
        symlinked = None
    print("SYMLINK", symlinked)
    assert symlinked in (None, "refused:OUTPUT_ROOT_IS_A_LINK"), symlinked

    control = _case(tmp_path)
    root = _fake_root(control)
    (control / "out").mkdir()
    relative = _attempt(control, root, Path("out"), seam_records, chdir_to=control)
    assert relative == "completed+changed", relative
    assert (control / "out" / entry.TEST_ONLY_FILE_NAME).is_file()

    sibling = _case(tmp_path)
    sibling_root = _fake_root(sibling)
    (sibling_root / "evidence_notes").mkdir()
    named = _attempt(sibling, sibling_root, sibling_root / "evidence_notes", seam_records)
    assert named == "completed+changed", named
    assert (sibling_root / "evidence_notes" / entry.TEST_ONLY_FILE_NAME).is_file()


@pytest.mark.parametrize(
    ("code", "predicate_name", "driver"), OUTPUT_LEGS, ids=[leg[0] for leg in OUTPUT_LEGS]
)
def test_each_output_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, code: str, predicate_name: str, driver
) -> None:
    assert (code, predicate_name) in entry._OUTPUT_CHECKS
    assert callable(getattr(entry, predicate_name)), predicate_name
    assert predicate_name not in {"output_refusal", "_first_output_refusal"}

    before = driver(tmp_path)
    monkeypatch.setattr(entry, predicate_name, lambda *_a, **_k: True)
    follow_on = driver(tmp_path)
    monkeypatch.undo()
    restored = driver(tmp_path)
    print("LEG", code, before, follow_on, restored)

    assert before == REFUSED_READINGS[code], before
    assert follow_on == DISARMED_READINGS[code], follow_on
    assert restored == REFUSED_READINGS[code], restored


def test_every_refusal_code_has_exactly_one_load_bearing_leg() -> None:
    legs = tuple(ASSEMBLY_LEGS) + tuple(OUTPUT_LEGS)
    declared = set(entry._ASSEMBLY_CHECKS) | set(entry._OUTPUT_CHECKS)
    assert _clean_of_problems(leg_problems(legs, declared)), leg_problems(legs, declared)
    assert [leg[0] for leg in legs] == list(entry.ASSEMBLY_REFUSAL_CODES) + list(
        entry.OUTPUT_REFUSAL_CODES
    )
    assert {leg[0] for leg in legs} == set(entry.RUN_REFUSAL_CODES)
    assert len(legs) == len(entry.RUN_REFUSAL_CODES) == 10

    duplicated = leg_problems(legs + (legs[0],), declared)
    assert duplicated["duplicated"] == [(legs[0][0], legs[0][1])], duplicated
    missing = leg_problems(legs[1:], declared)
    assert missing["unlegged"] == [(legs[0][0], legs[0][1])], missing
    both = leg_problems(legs[1:] + (legs[-1],), declared)
    assert both["unlegged"] and both["duplicated"], both
    assert not _clean_of_problems(duplicated)
    assert not _clean_of_problems(missing)


def test_the_output_constants_equal_their_names_and_the_tuples_derive_from_the_chains() -> None:
    for code in EXPECTED_OUTPUT_CODES:
        assert getattr(entry, code) == code, code
    assert entry.OUTPUT_REFUSAL_CODES == EXPECTED_OUTPUT_CODES
    assert entry.OUTPUT_REFUSAL_CODES == tuple(code for code, _name in entry._OUTPUT_CHECKS)
    assert entry.RUN_REFUSAL_CODES == entry.OUTPUT_REFUSAL_CODES + entry.ASSEMBLY_REFUSAL_CODES
    assert len(set(entry.RUN_REFUSAL_CODES)) == len(entry.RUN_REFUSAL_CODES) == 10
    for code, predicate_name in entry._OUTPUT_CHECKS:
        assert callable(getattr(entry, predicate_name)), predicate_name
        parameters = list(inspect.signature(getattr(entry, predicate_name)).parameters)
        assert parameters == ["output_directory", "repository_root"], predicate_name
    assert entry.PROTECTED_DIRECTORY_NAMES == ("evidence", "generated")
    assert entry.PACKAGE_FILE_NAME == "FIXTURE_RUN_PACKAGE.json"
    assert entry.TEST_ONLY_FILE_NAME == "FIXTURE_RUN_TEST_ONLY_ARTIFACT.json"
    assert list(inspect.signature(entry.output_refusal).parameters) == [
        "output_directory",
        "repository_root",
    ]


def test_output_refusal_returns_the_first_failing_code_or_none(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, seam_records: dict
) -> None:
    calls = {"load_fixture": 0, "build_document": 0}
    real_load, real_build = entry.load_fixture, entry.build_document

    def counting_load(*args, **kwargs):
        calls["load_fixture"] += 1
        return real_load(*args, **kwargs)

    def counting_build(*args, **kwargs):
        calls["build_document"] += 1
        return real_build(*args, **kwargs)

    monkeypatch.setattr(entry, "load_fixture", counting_load)
    monkeypatch.setattr(entry, "build_document", counting_build)

    case = _case(tmp_path)
    root = _fake_root(case)
    existing = case / "existing"
    existing.mkdir()
    listing = _listing(case)
    assert entry.output_refusal(output_directory=existing, repository_root=root) is None
    assert entry._first_output_refusal(output_directory=existing, repository_root=root) is None

    for label, variant in PROTECTED_VARIANTS.items():
        for present in (False, True):
            fake_case = _case(tmp_path)
            fake = _fake_root(fake_case)
            output, chdir_to = variant(fake, present)
            with pytest.MonkeyPatch.context() as moved:
                if chdir_to is not None:
                    moved.chdir(chdir_to)
                public = entry.output_refusal(output_directory=output, repository_root=fake)
                private = entry._first_output_refusal(output_directory=output, repository_root=fake)
                refused = _outcome(
                    lambda out=output, top=fake: entry.run_fixture(
                        fixture_directory=corpus.CLEAN_DIRECTORY,
                        output_directory=out,
                        applicability_records=seam_records,
                        repository_root=top,
                    )
                )
            assert public == private == "OUTPUT_UNDER_PROTECTED_TREE", (label, present, public)
            assert refused == "refused:" + public, (label, present, refused)

    absent_case = _case(tmp_path)
    absent_root = _fake_root(absent_case)
    absent = absent_case / "absent"
    assert entry.output_refusal(output_directory=absent, repository_root=absent_root) == (
        "OUTPUT_ROOT_ABSENT"
    )
    assert entry._first_output_refusal(output_directory=absent, repository_root=absent_root) == (
        "OUTPUT_ROOT_ABSENT"
    )
    assert not absent.exists()

    link_case = _case(tmp_path)
    link_root = _fake_root(link_case)
    (link_case / "ordinary").mkdir()
    link = link_case / "link"
    _make_junction(link_case / "ordinary", link)
    assert entry.output_refusal(output_directory=link, repository_root=link_root) == (
        "OUTPUT_ROOT_IS_A_LINK"
    )
    assert _listing(case) == listing

    # Missing and wrong-typed inputs are refused, never waved through.
    for wrong in (None, 7, b"x", object()):
        found = entry.output_refusal(output_directory=wrong, repository_root=root)
        assert found == "OUTPUT_ROOT_ABSENT", (wrong, found)
        found = entry.output_refusal(output_directory=existing, repository_root=wrong)
        assert found == "OUTPUT_UNDER_PROTECTED_TREE", (wrong, found)
    assert entry.output_refusal(output_directory=None, repository_root=None) is not None
    assert _outcome(
        lambda: entry.run_fixture(
            fixture_directory=corpus.CLEAN_DIRECTORY,
            output_directory=None,
            applicability_records=seam_records,
            repository_root=root,
        )
    ) == "refused:OUTPUT_ROOT_ABSENT"

    assert calls == {"load_fixture": 0, "build_document": 0}, calls

    # Independence of the two names: rebinding the public one does not disarm run_fixture.
    independence_case = _case(tmp_path)
    independence_root = _fake_root(independence_case)
    missing = independence_case / "missing"
    with monkeypatch.context() as rebinding:
        rebinding.setattr(entry, "output_refusal", lambda **_keywords: None)
        assert entry.output_refusal(output_directory=missing, repository_root=root) is None
        reading = _outcome(
            lambda: entry.run_fixture(
                fixture_directory=corpus.CLEAN_DIRECTORY,
                output_directory=missing,
                applicability_records=seam_records,
                repository_root=independence_root,
            )
        )
    print("INDEPENDENCE", reading, missing.exists(), _listing(independence_case))
    assert reading == "refused:OUTPUT_ROOT_ABSENT", reading
    assert not missing.exists()
    assert [name for name in _listing(independence_case) if name.startswith("missing")] == []
    assert entry.output_refusal(output_directory=missing, repository_root=root) == (
        "OUTPUT_ROOT_ABSENT"
    )
    assert calls == {"load_fixture": 0, "build_document": 0}, calls


# ---------------------------------------------------------------------------------------------
# Sealing
# ---------------------------------------------------------------------------------------------


def test_the_seal_refuses_a_file_name_outside_the_root(tmp_path: Path, seam_document: dict) -> None:
    case = _case(tmp_path)
    root = case / "out"
    root.mkdir()
    before = _listing(case)
    for name in ("../x.json", "sub/x.json", str(tmp_path / "x.json"), "", "."):
        with pytest.raises(writer.PackageSealRefusedError) as raised:
            entry.seal_document(
                copy.deepcopy(seam_document), file_name=name, root=root, repository_root=REPO_ROOT
            )
        assert raised.value.code == writer.PATH_TRAVERSAL_SEGMENT, (name, raised.value.code)
        assert _listing(case) == before, name


def test_a_second_write_into_the_same_directory_is_refused(
    tmp_path: Path, seam_records: dict
) -> None:
    case = _case(tmp_path)
    root = _fake_root(case)
    out = case / "out"
    out.mkdir()

    def run() -> dict:
        return entry.run_fixture(
            fixture_directory=corpus.CLEAN_DIRECTORY,
            output_directory=out,
            applicability_records=_fresh_seam_records(),
            repository_root=root,
        )

    first = run()
    sealed = out / first["file_name"]
    original = sealed.read_bytes()
    with pytest.raises(writer.PackageSealRefusedError) as raised:
        run()
    assert raised.value.code == writer.PACKAGE_ALREADY_SEALED
    assert sealed.read_bytes() == original
    assert sorted(path.name for path in out.iterdir()) == [first["file_name"]]


def test_an_invalid_document_is_refused_before_any_write(
    tmp_path: Path, seam_document: dict
) -> None:
    case = _case(tmp_path)
    root = case / "out"
    root.mkdir()
    planted = copy.deepcopy(seam_document)
    planted["undeclared_root_key"] = 1
    wrong = [planted, {}, "not a mapping", None, [], copy.deepcopy(seam_document)]
    wrong[5]["record_kind"] = "NOT_A_KIND"
    for document in wrong:
        with pytest.raises(entry.FixtureRunRefusedError) as raised:
            entry.seal_document(
                document,
                file_name=entry.TEST_ONLY_FILE_NAME,
                root=root,
                repository_root=REPO_ROOT,
            )
        assert raised.value.code == entry.DOCUMENT_SCHEMA_INVALID
        assert _listing(case) == ["out"]


def test_the_seal_schema_refusal_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, seam_document: dict
) -> None:
    def seal_into(directory: Path) -> str:
        planted = copy.deepcopy(seam_document)
        planted["undeclared_root_key"] = 1
        return _outcome(
            lambda: entry.seal_document(
                planted,
                file_name=entry.TEST_ONLY_FILE_NAME,
                root=directory,
                repository_root=REPO_ROOT,
            )
        )

    first, second = tmp_path / "first", tmp_path / "second"
    first.mkdir()
    second.mkdir()
    refused = seal_into(first)
    assert _listing(first) == []
    monkeypatch.setattr(entry, "_document_valid", lambda *_a, **_k: True)
    written = seal_into(first)
    written_files = _listing(first)
    monkeypatch.undo()
    restored = seal_into(second)
    print("LEG SEAL_SCHEMA", refused, written, written_files, restored)

    assert refused == "refused:DOCUMENT_SCHEMA_INVALID", refused
    assert written == "completed", written
    assert written_files == [entry.TEST_ONLY_FILE_NAME], written_files
    assert restored == "refused:DOCUMENT_SCHEMA_INVALID", restored
    assert _listing(second) == []


def test_the_already_sealed_refusal_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    case = _case(tmp_path)
    root = _fake_root(case)
    out = case / "out"
    out.mkdir()

    def run() -> str:
        return _outcome(
            lambda: entry.run_fixture(
                fixture_directory=corpus.CLEAN_DIRECTORY,
                output_directory=out,
                applicability_records=_fresh_seam_records(),
                repository_root=root,
            )
        )

    writes: list[int] = []
    real_write = writer._atomic_write_bytes

    def spy(*args, **kwargs):
        writes.append(1)
        return real_write(*args, **kwargs)

    monkeypatch.setattr(writer, "_atomic_write_bytes", spy)
    assert run() == "completed"
    assert len(writes) == 1
    sealed = out / entry.TEST_ONLY_FILE_NAME
    original = sealed.read_bytes()

    start = len(writes)
    refused = run()
    refused_calls = len(writes) - start

    start = len(writes)
    with monkeypatch.context() as disarm:
        disarm.setattr(entry, "_target_absent", lambda _target: True)
        reached = run()
    reached_calls = len(writes) - start

    assert writer._atomic_write_bytes is spy
    start = len(writes)
    restored = run()
    restored_calls = len(writes) - start
    print("LEG ALREADY_SEALED", refused, refused_calls, reached, reached_calls, restored,
          restored_calls)

    assert refused == "sealrefused:PACKAGE_ALREADY_SEALED", refused
    assert reached == "sealrefused:PACKAGE_ALREADY_SEALED", reached
    assert restored == "sealrefused:PACKAGE_ALREADY_SEALED", restored
    assert (refused_calls, reached_calls, restored_calls) == (0, 1, 0)
    assert sealed.read_bytes() == original
    assert sorted(path.name for path in out.iterdir()) == [entry.TEST_ONLY_FILE_NAME]


# ---------------------------------------------------------------------------------------------
# Bytes: no clock, no run root, canonical (D37-09)
# ---------------------------------------------------------------------------------------------


def _imports_of(path: Path) -> set[str]:
    tops: set[str] = set()
    for node in ast.walk(ast.parse(path.read_bytes().decode("utf-8"))):
        if isinstance(node, ast.Import):
            tops.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            tops.add(node.module.split(".")[0])
    return tops


def _keys_of(value: object) -> set[str]:
    found: set[str] = set()
    if isinstance(value, dict):
        for key, item in value.items():
            found.add(key)
            found |= _keys_of(item)
    elif isinstance(value, list):
        for item in value:
            found |= _keys_of(item)
    return found


def _forms(path: Path) -> list[bytes]:
    texts = {str(path), path.as_posix(), str(path).replace("\\", "/")}
    texts |= {json.dumps(text)[1:-1] for text in set(texts)}
    return sorted(text.encode("utf-8") for text in texts)


def _sealed_run(tmp_path: Path, records: dict) -> tuple[dict, bytes, Path]:
    case = _case(tmp_path)
    root = _fake_root(case)
    out = case / "out"
    out.mkdir()
    result = entry.run_fixture(
        fixture_directory=corpus.CLEAN_DIRECTORY,
        output_directory=out,
        applicability_records=records,
        repository_root=root,
    )
    return result, (out / result["file_name"]).read_bytes(), case


def test_package_carries_no_clock_or_run_root_field(
    tmp_path: Path, real_records: dict, seam_records: dict
) -> None:
    banned_here = _imports_of(ENTRY_PATH) & BANNED_CLOCK_IMPORTS
    assert banned_here == set(), banned_here
    for regime, records in (("real", real_records), ("seam", seam_records)):
        first_result, first_bytes, first_case = _sealed_run(tmp_path, copy.deepcopy(records))
        second_result, second_bytes, second_case = _sealed_run(tmp_path, copy.deepcopy(records))
        assert first_case != second_case
        assert first_bytes == second_bytes, regime
        assert first_result == second_result, regime
        assert set(first_result) == RESULT_KEYS, regime
        assert first_result["sha256"] == second_result["sha256"], regime
        forbidden: list[Path] = [first_case, second_case, first_case / "out", second_case / "out"]
        forbidden += [corpus.CLEAN_DIRECTORY, Path(sys.executable), REPO_ROOT]
        for path in forbidden:
            for form in _forms(path):
                assert form not in first_bytes, (regime, form)
        for value in first_result.values():
            for path in (first_case, second_case):
                assert str(path) not in str(value) and path.as_posix() not in str(value)
        keys = _keys_of(json.loads(first_bytes.decode("utf-8")))
        assert [key for key in keys if VOLATILE_KEY.search(key)] == [], regime


def test_the_sealed_bytes_are_canonical(tmp_path: Path, seam_records: dict) -> None:
    _result, data, _case_dir = _sealed_run(tmp_path, copy.deepcopy(seam_records))
    assert data == serialize_record(json.loads(data.decode("utf-8"))).encode("utf-8")
    assert b"\r" not in data
    assert data.endswith(b"\n") and not data.endswith(b"\n\n")


# ---------------------------------------------------------------------------------------------
# The real evidence tree is only read (T-37-35)
# ---------------------------------------------------------------------------------------------


def test_no_seal_test_call_changes_the_real_evidence_tree(
    tmp_path: Path, real_records: dict, seam_records: dict
) -> None:
    before = hygiene.real_evidence_state()
    result, _data, _case_dir = _sealed_run(tmp_path, copy.deepcopy(real_records))
    assert result["record_kind"] == entry.PACKAGE_KIND

    absent_case = _case(tmp_path)
    absent_root = _fake_root(absent_case)
    assert _attempt(absent_case, absent_root, absent_case / "gone", seam_records) == (
        "refused:OUTPUT_ROOT_ABSENT"
    )
    assert _junction_to_ordinary(tmp_path, seam_records) == "refused:OUTPUT_ROOT_IS_A_LINK"
    for label in ("nested", "equal_evidence", "relative_nested", "case_equal", "dotdot_relative"):
        found = _protected_attempt(tmp_path, label, True, seam_records)
        assert found == "refused:OUTPUT_UNDER_PROTECTED_TREE", (label, found)
    assert _junction_into_protected(tmp_path, seam_records) == (
        "refused:OUTPUT_UNDER_PROTECTED_TREE"
    )

    sealed_case = _case(tmp_path)
    sealed_root = _fake_root(sealed_case)
    sealed_out = sealed_case / "out"
    sealed_out.mkdir()
    first = _attempt(sealed_case, sealed_root, sealed_out, copy.deepcopy(seam_records))
    again = _attempt(sealed_case, sealed_root, sealed_out, copy.deepcopy(seam_records))
    assert (first, again) == ("completed+changed", "sealrefused:PACKAGE_ALREADY_SEALED")

    after = hygiene.real_evidence_state()
    assert state_change_problems(before, after) == []

    stand_in = tmp_path / "stand_in"
    stand_in.mkdir()
    (stand_in / "kept.txt").write_bytes(b"kept\n")
    baseline = hygiene.tree_state(stand_in)
    assert state_change_problems(baseline, hygiene.tree_state(stand_in)) == []
    (stand_in / "planted.txt").write_bytes(b"planted\n")
    assert state_change_problems(baseline, hygiene.tree_state(stand_in)) == ["planted.txt"]
    (stand_in / "kept.txt").write_bytes(b"changed\n")
    assert state_change_problems(baseline, hygiene.tree_state(stand_in)) == [
        "kept.txt",
        "planted.txt",
    ]


# ---------------------------------------------------------------------------------------------
# CR37-C1 (plan 37-10): identity, share forms and network locations (D37-12, D37-17)
# ---------------------------------------------------------------------------------------------

PROTECTED_REFUSED = "refused:OUTPUT_UNDER_PROTECTED_TREE"


def _share_spelling(path: Path, host: str = "localhost") -> Path:
    """The administrative share spelling of an absolute drive-letter path."""
    text = str(path)
    if len(text) < 3 or text[1] != ":" or text[2] != "\\":
        raise ValueError(f"not an absolute drive-letter path: {text}")
    return Path("\\\\" + host + "\\" + text[0] + "$" + text[2:])


def _extended_share_spelling(path: Path, host: str = "localhost") -> Path:
    """The extended `\\\\?\\UNC\\` spelling of the same share path."""
    return Path("\\\\?\\UNC\\" + str(_share_spelling(path, host))[2:])


def share_form_reachable(path: Path) -> bool:
    """Whether the localhost share spelling of `path` is an existing directory."""
    try:
        return _share_spelling(path).is_dir()
    except (OSError, ValueError):
        return False


def _share_variant(*segments: str, host: str = "localhost", extended: bool = False):
    def build(root: Path, present: bool) -> Path:
        (root / "evidence").mkdir(parents=True, exist_ok=True)
        (root / "generated").mkdir(parents=True, exist_ok=True)
        plain = root.joinpath(*segments)
        if present:
            plain.mkdir(parents=True, exist_ok=True)
        if extended:
            return _extended_share_spelling(plain, host)
        return _share_spelling(plain, host)

    return build


SHARE_VARIANTS = {
    "nested": _share_variant("evidence", "demo1a_runs", "x"),
    "equal_evidence": _share_variant("evidence"),
    "equal_generated": _share_variant("generated"),
    "nested_generated": _share_variant("generated", "wave", "x"),
    "case_nested": _share_variant("EVIDENCE", "x"),
    "loopback_address": _share_variant("evidence", "demo1a_runs", "x", host="127.0.0.1"),
    "extended_share": _share_variant("evidence", "demo1a_runs", "x", extended=True),
}


def _try(case: Path, root: Path, output, chdir_to: Path | None = None) -> str:
    return _attempt(case, root, output, _fresh_seam_records(), chdir_to)


def _blind_text(patch: pytest.MonkeyPatch) -> None:
    """Make the text comparison unable to match anything, so that identity has to decide.
    Only `_folded_parts` is replaced; `writer._normalised` is left alone."""
    counter = itertools.count()
    patch.setattr(entry, "_folded_parts", lambda _path: ("blind", next(counter)))


def _case_and_root(tmp_path: Path) -> tuple[Path, Path]:
    case = _case(tmp_path)
    return case, _fake_root(case)


def _blind_nested(tmp_path: Path) -> tuple[str, Path]:
    case, root = _case_and_root(tmp_path)
    (root / "evidence" / "demo1a_runs" / "x").mkdir(parents=True)
    return _try(case, root, root / "evidence" / "demo1a_runs" / "x"), root


def _junction_below(tmp_path: Path) -> tuple[str, Path]:
    """A junction to `<root>/evidence/x` with the output `<junction>/sub`, which exists."""
    case, root = _case_and_root(tmp_path)
    (root / "evidence" / "x" / "sub").mkdir(parents=True)
    link = case / "below"
    _make_junction(root / "evidence" / "x", link)
    return _try(case, root, link / "sub"), root


def _symlink_form(tmp_path: Path) -> tuple[str, str | None]:
    """The checker's form: a directory symlink to the share spelling of `<root>/evidence/x`
    with the output `<link>/sub`. Returns the line to print and the reading, or None."""
    case, root = _case_and_root(tmp_path)
    (root / "evidence" / "x" / "sub").mkdir(parents=True)
    if not share_form_reachable(case):
        return "SYMLINK_FORM uncreatable (no share)", None
    link = case / "sym"
    try:
        os.symlink(_share_spelling(root / "evidence" / "x"), link, target_is_directory=True)
    except OSError as error:
        return f"SYMLINK_FORM uncreatable ({type(error).__name__})", None
    _JUNCTIONS.append(link)
    return "SYMLINK_FORM observed", _try(case, root, link / "sub")


def _blind_readings(tmp_path: Path) -> dict[str, str]:
    """Every plant the text comparison cannot decide. Call with the blind stub installed."""
    found: dict[str, str] = {}
    case, root = _case_and_root(tmp_path)
    (root / "evidence" / "demo1a_runs" / "x").mkdir(parents=True)
    found["nested_present"] = _try(case, root, root / "evidence" / "demo1a_runs" / "x")
    case, root = _case_and_root(tmp_path)
    (root / "evidence").mkdir()
    found["equal_evidence"] = _try(case, root, root / "evidence")
    case, root = _case_and_root(tmp_path)
    (root / "generated").mkdir()
    found["equal_generated"] = _try(case, root, root / "generated")
    case, root = _case_and_root(tmp_path)
    (root / "evidence" / "demo1a_runs" / "x").mkdir(parents=True)
    found["relative_nested"] = _try(case, root, Path("evidence/demo1a_runs/x"), chdir_to=root)
    case, root = _case_and_root(tmp_path)
    (root / "evidence").mkdir()
    found["absent_child"] = _try(case, root, root / "evidence" / "fresh_child")
    case, root = _case_and_root(tmp_path)
    (root / "evidence").mkdir()
    link = case / "to_evidence"
    _make_junction(root / "evidence", link)
    found["junction_to_evidence"] = _try(case, root, link)
    case, root = _case_and_root(tmp_path)
    (root / "evidence" / "x").mkdir(parents=True)
    link = case / "to_root"
    _make_junction(root, link)
    found["through_junction_to_root"] = _try(case, root, link / "evidence" / "x")
    found["junction_below"] = _junction_below(tmp_path)[0]
    return found


def _blind_controls(tmp_path: Path) -> tuple[str, str]:
    case, root = _case_and_root(tmp_path)
    (root / "evidence").mkdir()
    (root / "ordinary").mkdir()
    ordinary = _try(case, root, root / "ordinary")
    case, root = _case_and_root(tmp_path)
    (root / "evidence").mkdir()
    (root / "evidence_notes").mkdir()
    return ordinary, _try(case, root, root / "evidence_notes")


def _nonexistent_share_output() -> Path:
    name = "hv37q" + str(os.getpid()) + "z" + str(next(_UNIQUE))
    return Path("\\\\localhost\\" + name + "\\out")


def _network_plant(tmp_path: Path) -> str:
    """An output under a share name that does not exist, against a fake root with no protected
    directories (so the identity function returns at its first step)."""
    case, root = _case_and_root(tmp_path)
    return _try(case, root, _nonexistent_share_output())


def _share_ordinary(tmp_path: Path) -> tuple[str, Path]:
    case, root = _case_and_root(tmp_path)
    ordinary = root / "ordinary"
    ordinary.mkdir()
    return _try(case, root, _share_spelling(ordinary)), ordinary


def _share_present(tmp_path: Path, label: str = "nested") -> tuple[str, Path]:
    case, root = _case_and_root(tmp_path)
    return _try(case, root, SHARE_VARIANTS[label](root, True)), root


def _false(*_arguments, **_keywords) -> bool:
    return False


def test_a_share_spelling_of_a_protected_tree_is_refused(tmp_path: Path) -> None:
    before = hygiene.real_evidence_state()
    reachable = share_form_reachable(_case(tmp_path))
    print("SHARE_FORM observed" if reachable else "SHARE_FORM unreachable")
    if reachable:
        for label, variant in SHARE_VARIANTS.items():
            for present in (True, False):
                case, root = _case_and_root(tmp_path)
                output = variant(root, present)
                found = _try(case, root, output)
                assert found == PROTECTED_REFUSED, f"PLANT_ACCEPTED {label} {present} {found}"
                public = entry.output_refusal(output_directory=output, repository_root=root)
                private = entry._first_output_refusal(output_directory=output, repository_root=root)
                assert public == private == "OUTPUT_UNDER_PROTECTED_TREE", (label, public, private)
        case, root = _case_and_root(tmp_path)
        (root / "evidence" / "demo1a_runs" / "x").mkdir(parents=True)
        shared_root = _share_spelling(root)
        found = _try(case, shared_root, root / "evidence" / "demo1a_runs" / "x")
        assert found == PROTECTED_REFUSED, f"PLANT_ACCEPTED shared root {found}"
        case, root = _case_and_root(tmp_path)
        under_missing = _share_spelling(root / "evidence" / "demo1a_runs" / "x")
        found = _try(case, root, under_missing)
        assert found == PROTECTED_REFUSED, f"PLANT_ACCEPTED missing protected {found}"
        found, ordinary = _share_ordinary(tmp_path)
        assert found == PROTECTED_REFUSED, f"PLANT_ACCEPTED ordinary share {found}"
        assert not (ordinary / entry.TEST_ONLY_FILE_NAME).exists()
    else:
        with pytest.MonkeyPatch.context() as blind:
            _blind_text(blind)
            readings = _blind_readings(tmp_path)
        for label, reading in readings.items():
            assert reading == PROTECTED_REFUSED, f"PLANT_ACCEPTED {label} {reading}"
        network = _network_plant(tmp_path)
        assert network == PROTECTED_REFUSED, f"PLANT_ACCEPTED network {network}"
    assert hygiene.real_evidence_state() == before


def test_identity_refuses_a_protected_tree_when_the_text_comparison_is_blind(
    tmp_path: Path,
) -> None:
    before = hygiene.real_evidence_state()
    with pytest.MonkeyPatch.context() as blind:
        _blind_text(blind)
        readings = _blind_readings(tmp_path)
        line, symlinked = _symlink_form(tmp_path)
        controls = _blind_controls(tmp_path)
    print(line)
    for label, reading in readings.items():
        assert reading == PROTECTED_REFUSED, f"PLANT_ACCEPTED {label} {reading}"
    if symlinked is not None:
        assert symlinked == PROTECTED_REFUSED, f"PLANT_ACCEPTED symlink form {symlinked}"
    assert controls == ("completed+changed", "completed+changed"), controls
    assert hygiene.real_evidence_state() == before


def test_the_identity_check_is_load_bearing(tmp_path: Path) -> None:
    reachable = share_form_reachable(_case(tmp_path))
    share_readings: list[str] = []
    with pytest.MonkeyPatch.context() as blind:
        _blind_text(blind)
        armed, _armed_root = _blind_nested(tmp_path)
        assert armed == PROTECTED_REFUSED, f"PLANT_ACCEPTED armed {armed}"
        with pytest.MonkeyPatch.context() as disarm:
            disarm.setattr(entry, "_identity_reaches_protected", _false, raising=False)
            disarmed, disarmed_root = _blind_nested(tmp_path)
        written = (disarmed_root / "evidence" / "demo1a_runs" / "x" / entry.TEST_ONLY_FILE_NAME)
        restored, _restored_root = _blind_nested(tmp_path)
        if reachable:
            with pytest.MonkeyPatch.context() as network_off:
                network_off.setattr(entry, "_resolved_location_is_not_local", _false, raising=False)
                share_readings.append(_share_present(tmp_path)[0])
                with pytest.MonkeyPatch.context() as both_off:
                    both_off.setattr(entry, "_identity_reaches_protected", _false, raising=False)
                    both, both_root = _share_present(tmp_path)
                    share_readings.append(both)
                    share_written = (
                        both_root / "evidence" / "demo1a_runs" / "x" / entry.TEST_ONLY_FILE_NAME
                    )
                    share_file = share_written.is_file()
            share_readings.append(_share_present(tmp_path)[0])
    print("LEG IDENTITY", armed, disarmed, restored, share_readings)

    assert disarmed == "completed+changed", disarmed
    assert written.is_file()
    assert restored == PROTECTED_REFUSED, restored
    if reachable:
        assert share_readings == [PROTECTED_REFUSED, "completed+changed", PROTECTED_REFUSED]
        assert share_file


def test_the_resolved_form_walk_is_load_bearing(tmp_path: Path) -> None:
    def as_given_only(output_directory):
        return (Path(output_directory).absolute(),)

    with pytest.MonkeyPatch.context() as blind:
        _blind_text(blind)
        armed, _armed_root = _junction_below(tmp_path)
        assert armed == PROTECTED_REFUSED, f"PLANT_ACCEPTED armed {armed}"
        with pytest.MonkeyPatch.context() as disarm:
            disarm.setattr(entry, "_identity_walk_forms", as_given_only, raising=False)
            disarmed, disarmed_root = _junction_below(tmp_path)
        written = disarmed_root / "evidence" / "x" / "sub" / entry.TEST_ONLY_FILE_NAME
        restored, _restored_root = _junction_below(tmp_path)
        with pytest.MonkeyPatch.context() as network_off:
            network_off.setattr(entry, "_resolved_location_is_not_local", _false, raising=False)
            line, linked = _symlink_form(tmp_path)
    print(line)
    print("LEG RESOLVED_FORM", armed, disarmed, restored, linked)

    assert disarmed == "completed+changed", disarmed
    assert written.is_file()
    assert restored == PROTECTED_REFUSED, restored
    if linked is not None:
        assert linked == PROTECTED_REFUSED, linked


def test_the_network_location_refusal_is_load_bearing(tmp_path: Path) -> None:
    reachable = share_form_reachable(_case(tmp_path))
    armed = _network_plant(tmp_path)
    assert armed == PROTECTED_REFUSED, f"PLANT_ACCEPTED armed {armed}"
    with pytest.MonkeyPatch.context() as disarm:
        disarm.setattr(entry, "_resolved_location_is_not_local", _false, raising=False)
        disarmed = _network_plant(tmp_path)
    restored = _network_plant(tmp_path)

    share_readings: list[object] = []
    if reachable:
        with pytest.MonkeyPatch.context() as identity_off:
            identity_off.setattr(entry, "_identity_reaches_protected", _false, raising=False)
            share_readings.append(_share_present(tmp_path)[0])
            share_readings.append(_share_ordinary(tmp_path)[0])
            with pytest.MonkeyPatch.context() as both_off:
                both_off.setattr(entry, "_resolved_location_is_not_local", _false, raising=False)
                opened, opened_directory = _share_ordinary(tmp_path)
            share_readings.append(opened)
            share_file = (opened_directory / entry.TEST_ONLY_FILE_NAME).is_file()
            share_readings.append(_share_present(tmp_path)[0])
            share_readings.append(_share_ordinary(tmp_path)[0])
    print("LEG NETWORK", armed, disarmed, restored, share_readings)

    assert disarmed == "refused:OUTPUT_ROOT_ABSENT", disarmed
    assert restored == PROTECTED_REFUSED, restored
    if reachable:
        assert share_readings == [PROTECTED_REFUSED] * 2 + ["completed+changed"] + (
            [PROTECTED_REFUSED] * 2
        ), share_readings
        assert share_file

    case, root = _case_and_root(tmp_path)
    ordinary = root / "ordinary"
    ordinary.mkdir()
    rule = entry._resolved_location_is_not_local
    assert rule(ordinary) is False
    assert rule(Path("\\\\?\\" + str(ordinary))) is False
    assert rule(Path("relative_probe")) is False
    assert rule(_share_spelling(ordinary)) is True
    assert rule(_extended_share_spelling(ordinary)) is True

    # A rebinding in memory, not a real volume: the writer's resolution returns a path with no
    # drive at all, the shape a stripped volume-GUID form takes.
    counter = itertools.count()
    with pytest.MonkeyPatch.context() as no_drive:
        no_drive.setattr(
            writer, "_normalised", lambda _p: Path("volumeguid" + str(next(counter))) / "x"
        )
        driveless = rule(ordinary)
        driveless_reading = _try(case, root, ordinary)
    assert driveless is True
    assert driveless_reading == PROTECTED_REFUSED, driveless_reading
    assert not (ordinary / entry.TEST_ONLY_FILE_NAME).exists()
    assert rule(ordinary) is False


def test_an_identity_that_cannot_be_read_is_refused(tmp_path: Path) -> None:
    def plant() -> tuple[str, Path]:
        case, root = _case_and_root(tmp_path)
        (root / "evidence").mkdir()
        ordinary = root / "ordinary"
        ordinary.mkdir()
        return _try(case, root, ordinary), ordinary

    def unreadable(_path):
        raise PermissionError("identity unreadable")

    counter = itertools.count(1000)

    def zero_identity(_path):
        return (next(counter), 0)

    with pytest.MonkeyPatch.context() as raising:
        raising.setattr(entry, "_identity_of", unreadable, raising=False)
        raised, raised_directory = plant()
    with pytest.MonkeyPatch.context() as zero:
        zero.setattr(entry, "_identity_of", zero_identity, raising=False)
        zeroed, zero_directory = plant()
    assert raised == PROTECTED_REFUSED, f"PLANT_ACCEPTED unreadable identity {raised}"
    assert zeroed == PROTECTED_REFUSED, f"PLANT_ACCEPTED zero identity {zeroed}"
    assert not (raised_directory / entry.TEST_ONLY_FILE_NAME).exists()
    assert not (zero_directory / entry.TEST_ONLY_FILE_NAME).exists()

    with pytest.MonkeyPatch.context() as nothing:
        nothing.setattr(entry, "_identity_of", lambda _path: None, raising=False)
        none_reading, none_directory = plant()
    restored, restored_directory = plant()
    assert none_reading == "completed+changed", none_reading
    assert (none_directory / entry.TEST_ONLY_FILE_NAME).is_file()
    assert restored == "completed+changed", restored
    assert (restored_directory / entry.TEST_ONLY_FILE_NAME).is_file()


def test_a_zero_file_index_at_a_walked_location_is_refused(tmp_path: Path) -> None:
    """CR37G-W2. The stub in the test above gives every path a zero index, so the protected
    directory itself reads zero and the walk is never reached. Here the protected directory keeps
    its real identity and only the walked locations read a zero index, each with a distinct first
    member, so the refusal can come from nothing but the zero index found during the walk."""
    real_identity = entry._identity_of
    counter = itertools.count(5000)

    def plant(stub) -> tuple[str, Path]:
        case, root = _case_and_root(tmp_path)
        (root / "evidence").mkdir()
        ordinary = root / "ordinary"
        ordinary.mkdir()
        held = {root / name for name in entry.PROTECTED_DIRECTORY_NAMES}
        with pytest.MonkeyPatch.context() as partial:
            partial.setattr(entry, "_identity_of", lambda path: stub(path, held))
            return _try(case, root, ordinary), ordinary

    def zero_at_walked_locations(path, held):
        if Path(path) in held:
            return real_identity(path)
        return (next(counter), 0)

    def real_everywhere(path, _held):
        return real_identity(path)

    zeroed, zero_directory = plant(zero_at_walked_locations)
    control, control_directory = plant(real_everywhere)
    print("ZERO_INDEX_AT_WALK", zeroed, control)

    assert zeroed == PROTECTED_REFUSED, f"PLANT_ACCEPTED zero index at a walked location {zeroed}"
    assert not (zero_directory / entry.TEST_ONLY_FILE_NAME).exists()
    assert control == "completed+changed", control
    assert (control_directory / entry.TEST_ONLY_FILE_NAME).is_file()
