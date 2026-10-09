"""Phase 37 plan 04: the fixture entry module's assembly half (D37-01, D37-02, D37-06).

Task 1 pins the module's surface and import closure, and shows that one code path serves both
document kinds. The document kind follows the stamps on the applicability records, which reach the
module only as an argument. Every closure and spelling check has a planted control in `tmp_path`.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_fixture_run_entry.py
"""

from __future__ import annotations

import ast
import copy
import itertools
import json
import re
import subprocess
from pathlib import Path

import demo3_applicability_seam as seam
import demo3_design_gate as gate
import demo3_field_measurement as measurement
import demo3_fixture_run_corpus as corpus
import demo3_fixture_run_schema_builder as builder
import pytest
from jsonschema import Draft202012Validator
from test_demo2_layer_confinement import network_reach_problems
from test_demo3_seam_isolation import marker_problems, name_spelling_problems, seam_reach_problems

import hayes_verify.demo2_evidence_acquisition as acquisition
import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators
import hayes_verify.demo3_fixture_run as entry

REPO_ROOT = Path(__file__).resolve().parent.parent
ENTRY_PATH = REPO_ROOT / "src" / "hayes_verify" / "demo3_fixture_run.py"
ENTRY_MODULE = "hayes_verify.demo3_fixture_run"
PRE_REGISTERED_TOPS = frozenset(
    {"__future__", "hashlib", "json", "pathlib", "typing", "jsonschema", "hayes_verify"}
)
CONTROL_IDS = tuple(binding[0] for binding in collectors.CONTROL_BINDINGS)
IMP = "im" + "port "
BANNED_NAMES = ("CONTROL_" + "OUTCOMES", "RESOLVED_" + "OUTCOMES", "UNRESOLVED_" + "OUTCOMES")
RESTATED_NAMES = (
    "PACKAGE_KIND",
    "TEST_ONLY_ARTIFACT_KIND",
    "FIXTURE_STATEMENT",
    "TEST_ONLY_STATEMENT",
    "DESIGN_RECORD_RELATIVE_PATH",
    "DESIGN_RULING_RELATIVE_PATH",
    "CRITERIA_RECORD_RELATIVE_PATH",
    "PACKAGE_SCHEMA_RELATIVE_PATH",
    "TEST_ONLY_SCHEMA_RELATIVE_PATH",
)
EXPECTED_CODES = (
    "FIXTURE_MANIFEST_UNUSABLE",
    "BOUND_INPUT_UNREADABLE",
    "APPLICABILITY_STAMPS_NOT_UNIFORM",
    "SOURCE_NAMES_NO_SINGLE_SLOT",
    "OBSERVATION_BINDING_BROKEN",
    "RESULT_COUNT_UNEXPECTED",
    "DOCUMENT_SCHEMA_INVALID",
)


def _direct_tops(source: str) -> set[str]:
    tops: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            tops.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            tops.add(node.module.split(".")[0])
    return tops


def _source() -> str:
    return ENTRY_PATH.read_bytes().decode("utf-8")


def _planted_copy(tmp_path: Path, name: str, extra: str) -> Path:
    path = tmp_path / name
    path.write_bytes((_source() + "\n" + extra).encode("utf-8"))
    return path


def entry_spelling_problems(path: Path) -> list[str]:
    """Outcome-token constants, the three outcome-set names and bare assertions in one file."""
    text = path.read_bytes().decode("utf-8")
    problems: list[str] = []
    outcomes = set(evaluators.OUTCOME_TOKENS)
    for node in ast.walk(ast.parse(text)):
        if isinstance(node, ast.Constant) and node.value in outcomes:
            problems.append(f"{path.name}:{node.lineno}: spells an outcome token")
        if isinstance(node, ast.Assert):
            problems.append(f"{path.name}:{node.lineno}: bare assert")
    problems.extend(f"{path.name}: names {name}" for name in BANNED_NAMES if name in text)
    return problems


def write_surface_problems(path: Path, exempt: tuple[str, ...] = ()) -> list[str]:
    """Calls that write: `open` in a write mode, `write_bytes`, `write_text`, `mkdir`, and
    `os.replace`. Calls inside a function named in `exempt` are not reported."""
    problems: list[str] = []
    tree = ast.parse(path.read_bytes().decode("utf-8"))
    skipped = {
        id(inner)
        for function in ast.walk(tree)
        if isinstance(function, ast.FunctionDef) and function.name in exempt
        for inner in ast.walk(function)
    }
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call) or id(node) in skipped:
            continue
        func = node.func
        if isinstance(func, ast.Name) and func.id == "open":
            modes = [a.value for a in node.args[1:2] if isinstance(a, ast.Constant)]
            modes += [k.value.value for k in node.keywords if k.arg == "mode"]
            if any(isinstance(mode, str) and set(mode) & set("wax+") for mode in modes):
                problems.append(f"{path.name}:{node.lineno}: open in a write mode")
        if isinstance(func, ast.Attribute):
            if func.attr in {"write_bytes", "write_text", "mkdir"}:
                problems.append(f"{path.name}:{node.lineno}: {func.attr}")
            owner = func.value
            if func.attr == "replace" and isinstance(owner, ast.Name) and owner.id == "os":
                problems.append(f"{path.name}:{node.lineno}: os.replace")
    return problems


# ---------------------------------------------------------------------------------------------
# Shared fixtures
# ---------------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def real_records() -> dict:
    profile = measurement.approved_profile(repository_root=measurement.REPO_ROOT)
    return seam.ems_authority_records(gate.real_applicability_records(profile))


@pytest.fixture(scope="module")
def seam_records() -> dict:
    return seam.seam_applicability_records(CONTROL_IDS)


@pytest.fixture(scope="module")
def documents(real_records: dict, seam_records: dict) -> dict:
    return {
        evaluators.EMS_AUTHORITY: entry.build_document(
            fixture_directory=corpus.CLEAN_DIRECTORY,
            applicability_records=real_records,
            repository_root=REPO_ROOT,
        ),
        evaluators.TEST_ONLY_SEAM: entry.build_document(
            fixture_directory=corpus.CLEAN_DIRECTORY,
            applicability_records=seam_records,
            repository_root=REPO_ROOT,
        ),
    }


def _errors(schema_relative: str, document: object) -> list:
    schema = json.loads((REPO_ROOT / schema_relative).read_bytes().decode("utf-8"))
    return list(Draft202012Validator(schema).iter_errors(document))


# ---------------------------------------------------------------------------------------------
# Task 1: surface and closure
# ---------------------------------------------------------------------------------------------


def test_the_entry_imports_only_its_pre_registered_tops(tmp_path: Path) -> None:
    assert _direct_tops(_source()) == set(PRE_REGISTERED_TOPS)
    planted = _planted_copy(tmp_path, "planted_entry.py", IMP + "socket\n")
    assert _direct_tops(planted.read_bytes().decode("utf-8")) != set(PRE_REGISTERED_TOPS)
    assert "socket" in _direct_tops(planted.read_bytes().decode("utf-8"))


def test_the_entry_closure_is_network_and_seam_free(tmp_path: Path) -> None:
    swept = [(ENTRY_PATH, ENTRY_MODULE)]
    assert network_reach_problems(swept) == []
    assert seam_reach_problems(swept) == []

    git_reader = "from hayes_verify " + IMP + "demo1a_git_reader\n"
    reaching = _planted_copy(tmp_path, "planted_network.py", git_reader)
    network = network_reach_problems([(reaching, "planted.planted_network")])
    assert network, "a closure reaching subprocess must be reported"
    assert "subprocess" in network[0], network

    seam_name = "demo3_applicability_" + "seam"
    seamed = _planted_copy(tmp_path, "planted_seam.py", IMP + seam_name + "\n")
    reported = seam_reach_problems([(seamed, "planted.planted_seam")])
    assert reported, "an import of a test-only module must be reported"
    assert seam_name in reported[0], reported


def test_the_entry_spells_no_marker_no_outcome_token_and_no_bare_assert(tmp_path: Path) -> None:
    assert marker_problems([ENTRY_PATH]) == []
    assert name_spelling_problems([ENTRY_PATH]) == []
    assert entry_spelling_problems(ENTRY_PATH) == []

    marker = "TEST_ONLY_" + "SEAM"
    stamped = _planted_copy(tmp_path, "planted_marker.py", f'STAMP = "{marker}"\n')
    assert marker_problems([stamped]), "the marker as a constant must be reported"
    word = _planted_copy(tmp_path, "demo3_planted_word.py", 'ROOT = "' + "te" + 'sts"\n')
    assert name_spelling_problems([word]), "the word for the test tree as a constant"
    token = evaluators.OUTCOME_TOKENS[0]
    spelled = _planted_copy(tmp_path, "planted_token.py", f'OUTCOME = "{token}"\n')
    assert entry_spelling_problems(spelled), "an outcome token as a constant"
    named = _planted_copy(tmp_path, "planted_name.py", f"{BANNED_NAMES[0]} = ()\n")
    assert entry_spelling_problems(named), "an outcome-set name"
    asserting = _planted_copy(tmp_path, "planted_assert.py", "def f(x):\n    assert x\n")
    assert entry_spelling_problems(asserting), "a bare assert"


def test_constants_equal_their_names_and_the_code_tuple_derives_from_the_chain() -> None:
    for code in EXPECTED_CODES:
        assert getattr(entry, code) == code, code
    assert entry.ASSEMBLY_REFUSAL_CODES == tuple(code for code, _name in entry._ASSEMBLY_CHECKS)
    assert entry.ASSEMBLY_REFUSAL_CODES == EXPECTED_CODES
    assert len(set(entry.ASSEMBLY_REFUSAL_CODES)) == len(entry.ASSEMBLY_REFUSAL_CODES) == 7
    for code, predicate_name in entry._ASSEMBLY_CHECKS:
        assert getattr(entry, code) == code
        assert callable(getattr(entry, predicate_name)), predicate_name
    assert entry.MODULE_NAME == "demo3_fixture_run"
    assert entry.SCHEMA_VERSION == "1"
    assert entry.MANIFEST_NAME == "manifest.json"


def test_the_restated_kinds_and_statements_equal_the_schema_builders() -> None:
    assert len(RESTATED_NAMES) == 9
    for name in RESTATED_NAMES:
        assert getattr(entry, name) == getattr(builder, name), name
    assert entry.SCHEMA_VERSION == builder.SCHEMA_VERSION


def test_the_corpus_digest_equals_the_tests_side_digest() -> None:
    for directory in (corpus.CLEAN_DIRECTORY, corpus.MISMATCH_DIRECTORY):
        loaded = entry.load_fixture(directory)
        assert loaded == corpus.load_manifest(directory)
        assert entry.fixture_corpus_sha256(loaded) == corpus.corpus_sha256(
            corpus.load_manifest(directory)
        )


def test_build_document_yields_21_results_valid_under_each_schema(documents: dict) -> None:
    package = documents[evaluators.EMS_AUTHORITY]
    artifact = documents[evaluators.TEST_ONLY_SEAM]
    assert package["record_kind"] == entry.PACKAGE_KIND
    assert artifact["record_kind"] == entry.TEST_ONLY_ARTIFACT_KIND
    assert _errors(entry.PACKAGE_SCHEMA_RELATIVE_PATH, package) == []
    assert _errors(entry.TEST_ONLY_SCHEMA_RELATIVE_PATH, artifact) == []
    assert _errors(entry.TEST_ONLY_SCHEMA_RELATIVE_PATH, package) != []
    assert _errors(entry.PACKAGE_SCHEMA_RELATIVE_PATH, artifact) != []
    for document in (package, artifact):
        assert [item["control_id"] for item in document["controls"]] == list(CONTROL_IDS)
        assert len(document["controls"]) == 21


def test_the_entry_document_equals_the_tests_side_reference(documents: dict) -> None:
    for regime in (evaluators.EMS_AUTHORITY, evaluators.TEST_ONLY_SEAM):
        assert documents[regime] == builder.sample_document(regime), regime


def _porcelain() -> str:
    result = subprocess.run(
        ["git", "status", "--porcelain"], cwd=REPO_ROOT, capture_output=True, check=True
    )
    return result.stdout.decode("utf-8")


def _files_under(root: Path) -> list[str]:
    return sorted(path.relative_to(root).as_posix() for path in root.rglob("*"))


def test_build_document_writes_nothing(tmp_path: Path, seam_records: dict) -> None:
    fixture = tmp_path / "fixture"
    fixture.mkdir()
    (fixture / entry.MANIFEST_NAME).write_bytes(
        (corpus.CLEAN_DIRECTORY / entry.MANIFEST_NAME).read_bytes()
    )
    before_files = _files_under(tmp_path)
    before_tree = _porcelain()
    document = entry.build_document(
        fixture_directory=fixture, applicability_records=seam_records, repository_root=REPO_ROOT
    )
    assert document["record_kind"] == entry.TEST_ONLY_ARTIFACT_KIND
    assert _files_under(tmp_path) == before_files
    assert _porcelain() == before_tree
    assert write_surface_problems(ENTRY_PATH, exempt=("seal_document",)) == []

    planted = _planted_copy(tmp_path, "planted_writer.py", "def f(p):\n    p.write_text('x')\n")
    assert write_surface_problems(planted, exempt=("seal_document",)), (
        "a writing call must be reported"
    )


# ---------------------------------------------------------------------------------------------
# Task 2: the refusal chain, one planted input and one load-bearing leg per code
# ---------------------------------------------------------------------------------------------

BOUND_RELATIVE_PATHS = (
    entry.DESIGN_RECORD_RELATIVE_PATH,
    entry.DESIGN_RULING_RELATIVE_PATH,
    entry.CRITERIA_RECORD_RELATIVE_PATH,
    entry.PACKAGE_SCHEMA_RELATIVE_PATH,
    entry.TEST_ONLY_SCHEMA_RELATIVE_PATH,
)
SLOT_PLANTS = {
    "zero_slots": "fixture:synthetic/none/EV-0001",
    "two_slots": "fixture:synthetic/s009_branch_protection/s010_branch_protection/EV-0001",
    "wrong_slot": "fixture:synthetic/s010_branch_protection/EV-0001",
    "no_prefix": "synthetic/s009_branch_protection/EV-0001",
}
_UNIQUE = itertools.count()
ABSOLUTE_PATH = re.compile(r"(?:[A-Za-z]:[\\/])|(?:(?:^|\s)/[^\s])")


def _case_directory(tmp_path: Path) -> Path:
    directory = tmp_path / f"case{next(_UNIQUE)}"
    directory.mkdir()
    return directory


def _fixture_copy(tmp_path: Path, mutate=None) -> Path:
    manifest = corpus.load_manifest(corpus.CLEAN_DIRECTORY)
    if mutate is not None:
        mutate(manifest)
    directory = _case_directory(tmp_path)
    (directory / entry.MANIFEST_NAME).write_bytes(corpus.canonical_bytes(manifest))
    return directory


def _root_copy(tmp_path: Path, omit: tuple = ()) -> Path:
    root = _case_directory(tmp_path)
    for relative in BOUND_RELATIVE_PATHS:
        if relative in omit:
            continue
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((REPO_ROOT / relative).read_bytes())
    return root


def _fresh_seam_records() -> dict:
    return seam.seam_applicability_records(CONTROL_IDS)


def _build(*, directory=None, records=None, root=None) -> dict:
    return entry.build_document(
        fixture_directory=corpus.CLEAN_DIRECTORY if directory is None else directory,
        applicability_records=_fresh_seam_records() if records is None else records,
        repository_root=REPO_ROOT if root is None else root,
    )


def _outcome(call) -> tuple[str, str]:
    """`(label, detail)`: the refusal code, the exception name or completion, and a refusal's
    detail."""
    try:
        call()
    except entry.FixtureRunRefusedError as refusal:
        return ("refused:" + refusal.code, refusal.detail)
    except Exception as error:  # noqa: BLE001 -- a leg records what follows a disarmed check
        return ("raised:" + type(error).__name__, "")
    return ("completed", "")


def _planted(replacements: list, call) -> tuple[str, str]:
    """Run `call` with module attributes rebound by a private patcher, so a leg's own
    `monkeypatch.undo()` never lifts the plant."""
    with pytest.MonkeyPatch.context() as plant:
        for module, name, replacement in replacements:
            plant.setattr(module, name, replacement)
        return _outcome(call)


def _neutralised(*_arguments: object, **_keywords: object) -> bool:
    return True


def _with_source(source: str):
    def mutate(manifest: dict) -> None:
        assert manifest["records"][0]["evidence_record_id"] == "EV-0001"
        manifest["records"][0]["source"] = source

    return mutate


def _drive_fixture_manifest_unusable(tmp_path: Path, planted: bool = True) -> tuple[str, str]:
    def extra_key(manifest: dict) -> None:
        manifest["unexpected_key"] = 1

    directory = _fixture_copy(tmp_path, extra_key if planted else None)
    return _outcome(lambda: _build(directory=directory))


def _drive_missing_manifest(tmp_path: Path, planted: bool = True) -> tuple[str, str]:
    directory = _case_directory(tmp_path)
    return _outcome(lambda: _build(directory=directory))


def _drive_bound_input_unreadable(tmp_path: Path, planted: bool = True) -> tuple[str, str]:
    omit = (entry.CRITERIA_RECORD_RELATIVE_PATH,) if planted else ()
    root = _root_copy(tmp_path, omit)
    return _outcome(lambda: _build(root=root))


def _drive_applicability_stamps_not_uniform(
    tmp_path: Path, planted: bool = True
) -> tuple[str, str]:
    records = _fresh_seam_records()
    if planted:
        records[CONTROL_IDS[0]]["applicability_source"] = evaluators.EMS_AUTHORITY
    return _outcome(lambda: _build(records=records))


def _drive_source_names_no_single_slot(tmp_path: Path, planted: bool = True) -> tuple[str, str]:
    mutate = _with_source(SLOT_PLANTS["two_slots"]) if planted else None
    directory = _fixture_copy(tmp_path, mutate)
    return _outcome(lambda: _build(directory=directory))


def _drive_observation_binding_broken(tmp_path: Path, planted: bool = True) -> tuple[str, str]:
    real = acquisition.acquire_six_class_evidence
    first_class = acquisition.SIX_EVIDENCE_SOURCE_CLASSES[0]

    def altered(**arguments: object) -> dict:
        output = copy.deepcopy(real(**arguments))
        output["classes"][first_class]["observations"][0]["content_sha256"] = "0" * 64
        if acquisition.observation_binding_problems(output) == []:
            raise AssertionError("the plant did not break the observation binding")
        return output

    replacements = [(acquisition, "acquire_six_class_evidence", altered)] if planted else []
    return _planted(replacements, _build)


def _drive_result_count_unexpected(tmp_path: Path, planted: bool = True) -> tuple[str, str]:
    real = evaluators.evaluate_every_control

    def short(*arguments: object, **keywords: object) -> list:
        return real(*arguments, **keywords)[:20]

    replacements = [(evaluators, "evaluate_every_control", short)] if planted else []
    return _planted(replacements, _build)


def _drive_document_schema_invalid(tmp_path: Path, planted: bool = True) -> tuple[str, str]:
    real = entry._assemble

    def widened(**arguments: object) -> dict:
        document = real(**arguments)
        document["undeclared_root_key"] = 1
        return document

    replacements = [(entry, "_assemble", widened)] if planted else []
    return _planted(replacements, _build)


def _slot_driver(label: str):
    def driver(tmp_path: Path, planted: bool = True) -> tuple[str, str]:
        directory = _fixture_copy(tmp_path, _with_source(SLOT_PLANTS[label]))
        return _outcome(lambda: _build(directory=directory))

    return driver


# (code, label, driver, whether the same call without the plant completes)
FIRING_CASES = (
    ("FIXTURE_MANIFEST_UNUSABLE", "extra_key", _drive_fixture_manifest_unusable, True),
    ("FIXTURE_MANIFEST_UNUSABLE", "missing_manifest", _drive_missing_manifest, False),
    ("BOUND_INPUT_UNREADABLE", "criteria_absent", _drive_bound_input_unreadable, True),
    (
        "APPLICABILITY_STAMPS_NOT_UNIFORM",
        "one_flipped",
        _drive_applicability_stamps_not_uniform,
        True,
    ),
    ("SOURCE_NAMES_NO_SINGLE_SLOT", "two_slots", _drive_source_names_no_single_slot, True),
    ("OBSERVATION_BINDING_BROKEN", "zeroed_digest", _drive_observation_binding_broken, True),
    ("RESULT_COUNT_UNEXPECTED", "twenty_results", _drive_result_count_unexpected, True),
    ("DOCUMENT_SCHEMA_INVALID", "undeclared_root_key", _drive_document_schema_invalid, True),
)
FIRING_CASES += tuple(
    ('SOURCE_NAMES_NO_SINGLE_SLOT', label, _slot_driver(label), False)
    for label in SLOT_PLANTS
    if label != 'two_slots'
)
ASSEMBLY_LEGS = tuple(
    (code, predicate_name, globals()["_drive_" + code.lower()])
    for code, predicate_name in entry._ASSEMBLY_CHECKS
)


def test_the_firing_table_covers_every_assembly_code() -> None:
    assert {case[0] for case in FIRING_CASES} == set(entry.ASSEMBLY_REFUSAL_CODES)


@pytest.mark.parametrize(
    ("code", "label", "driver", "clean_completes"),
    FIRING_CASES,
    ids=[f"{case[0]}-{case[1]}" for case in FIRING_CASES],
)
def test_each_assembly_refusal_fires_on_its_planted_input(
    tmp_path: Path, code: str, label: str, driver, clean_completes: bool
) -> None:
    assert driver(tmp_path)[0] == "refused:" + code, (code, label)
    if clean_completes:
        assert driver(tmp_path, planted=False)[0] == "completed", (code, label)


def test_source_naming_exactly_one_slot_is_enforced(tmp_path: Path) -> None:
    for label in SLOT_PLANTS:
        found = _slot_driver(label)(tmp_path)
        assert found[0] == "refused:SOURCE_NAMES_NO_SINGLE_SLOT", (label, found)
    assert _drive_source_names_no_single_slot(tmp_path, planted=False)[0] == "completed"

    manifest = corpus.load_manifest(corpus.CLEAN_DIRECTORY)
    other = {"S009_BRANCH_PROTECTION": "s010_branch_protection"}
    agreed: list[tuple[bool, bool]] = []
    for record in manifest["records"]:
        slot_id, record_id = record["slot_id"], record["evidence_record_id"]
        second = other.get(slot_id, "s009_branch_protection")
        sources = [
            record["source"],
            f"fixture:synthetic/none/{record_id}",
            f"fixture:synthetic/{slot_id.lower()}/{second}/{record_id}",
            f"fixture:synthetic/{second}/{record_id}",
            f"synthetic/{slot_id.lower()}/{record_id}",
        ]
        for source in sources:
            planted = dict(record, source=source)
            clean = entry.source_slot_problems({"records": [planted]}) == []
            bound = collectors._slot_is_bound(slot_id, {"source": source}, {}, False)
            assert clean == bound, (record_id, source)
            agreed.append((clean, bound))
    assert (True, True) in agreed
    assert (False, False) in agreed
    assert entry.source_slot_problems(manifest) == []


def test_the_slot_naming_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    directory = _fixture_copy(tmp_path, _with_source(SLOT_PLANTS["two_slots"]))
    before = _outcome(lambda: _build(directory=directory))
    assert before[0] == "refused:SOURCE_NAMES_NO_SINGLE_SLOT", before

    bundles: dict = {}
    real_collect = collectors.collect_every_control

    def recording(acquisition_output: object, observed_content: object) -> dict:
        found = real_collect(acquisition_output, observed_content)
        bundles.update(found)
        return found

    monkeypatch.setattr(entry, "_sources_name_one_slot", _neutralised)
    monkeypatch.setattr(collectors, "collect_every_control", recording)
    after = _outcome(lambda: _build(directory=directory))
    problems = list(bundles["EMS-CTRL-009"]["problems"])
    monkeypatch.undo()
    restored = _outcome(lambda: _build(directory=directory))
    print("LEG SOURCE_NAMES_NO_SINGLE_SLOT", before[0], after[0], problems, restored[0])

    assert after[0] != before[0], after
    assert collectors.SLOT_RECORD_MISMATCH in problems, problems
    assert restored[0] == before[0], restored


def test_entry_document_kind_follows_the_stamps(
    tmp_path: Path, documents: dict, real_records: dict, seam_records: dict
) -> None:
    assert entry.document_kind_of(real_records) == entry.PACKAGE_KIND
    assert documents[evaluators.EMS_AUTHORITY]["record_kind"] == entry.PACKAGE_KIND
    assert entry.document_kind_of(seam_records) == entry.TEST_ONLY_ARTIFACT_KIND
    assert documents[evaluators.TEST_ONLY_SEAM]["record_kind"] == entry.TEST_ONLY_ARTIFACT_KIND

    def flipped(records: dict) -> dict:
        records[CONTROL_IDS[3]]["applicability_source"] = evaluators.EMS_AUTHORITY
        return records

    def removed(records: dict) -> dict:
        del records[CONTROL_IDS[3]]["applicability_source"]
        return records

    def unrecognised(records: dict) -> dict:
        records[CONTROL_IDS[3]]["applicability_source"] = "SOMETHING_ELSE"
        return records

    def not_a_mapping(records: dict) -> dict:
        records[CONTROL_IDS[3]] = "not a mapping"
        return records

    def short(records: dict) -> dict:
        del records[CONTROL_IDS[20]]
        return records

    def all_unrecognised(records: dict) -> dict:
        for record in records.values():
            record["applicability_source"] = "SOMETHING_ELSE"
        return records

    def real_one_flipped(records: dict) -> dict:
        records[CONTROL_IDS[0]]["applicability_source"] = evaluators.TEST_ONLY_SEAM
        return records

    variants = {
        "flipped": flipped(_fresh_seam_records()),
        "removed": removed(_fresh_seam_records()),
        "unrecognised": unrecognised(_fresh_seam_records()),
        "not_a_mapping": not_a_mapping(_fresh_seam_records()),
        "twenty_records": short(_fresh_seam_records()),
        "all_unrecognised": all_unrecognised(_fresh_seam_records()),
        "real_one_flipped": real_one_flipped(copy.deepcopy(real_records)),
    }
    for label, records in variants.items():
        assert entry.document_kind_of(records) is None, label
        found = _outcome(lambda records=records: _build(records=records))
        assert found[0] == "refused:APPLICABILITY_STAMPS_NOT_UNIFORM", (label, found)
    assert entry.document_kind_of(list(seam_records.values())) is None


def _leg_problems(legs: tuple) -> dict:
    declared = set(entry._ASSEMBLY_CHECKS)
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


@pytest.mark.parametrize(
    ("code", "predicate_name", "driver"),
    ASSEMBLY_LEGS,
    ids=[leg[0] for leg in ASSEMBLY_LEGS],
)
def test_each_assembly_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, code: str, predicate_name: str, driver
) -> None:
    assert (code, predicate_name) in entry._ASSEMBLY_CHECKS
    assert callable(getattr(entry, predicate_name)), predicate_name

    before = driver(tmp_path)[0]
    monkeypatch.setattr(entry, predicate_name, _neutralised)
    follow_on = driver(tmp_path)[0]
    monkeypatch.undo()
    restored = driver(tmp_path)[0]
    print("LEG", code, before, follow_on, restored)

    assert before == "refused:" + code, before
    assert follow_on != "refused:" + code, follow_on
    assert restored == "refused:" + code, restored


def test_every_assembly_code_has_exactly_one_load_bearing_leg() -> None:
    legs = ASSEMBLY_LEGS
    assert _clean_of_problems(_leg_problems(legs)), _leg_problems(legs)
    assert [leg[0] for leg in legs] == list(entry.ASSEMBLY_REFUSAL_CODES)
    assert len(legs) == 7

    duplicated = _leg_problems(legs + (legs[0],))
    assert duplicated["duplicated"] == [(legs[0][0], legs[0][1])], duplicated
    missing = _leg_problems(legs[1:])
    assert missing["unlegged"] == [(legs[0][0], legs[0][1])], missing
    assert not _clean_of_problems(duplicated)
    assert not _clean_of_problems(missing)


def test_no_refusal_detail_carries_a_filesystem_path(tmp_path: Path) -> None:
    cases = [(case[0], case[1], case[2]) for case in FIRING_CASES]
    assert len(cases) >= 8
    forms = {str(tmp_path), tmp_path.as_posix(), str(tmp_path).replace("\\", "/")}
    for code, label, driver in cases:
        found, detail = driver(tmp_path)
        assert found == "refused:" + code, (code, label, found)
        assert detail, (code, label)
        for form in forms:
            assert form not in detail, (code, label)
        assert ABSOLUTE_PATH.search(detail) is None, (code, label, detail)
