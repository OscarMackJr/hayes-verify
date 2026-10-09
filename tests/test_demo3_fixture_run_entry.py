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
import json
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


def write_surface_problems(path: Path) -> list[str]:
    """Calls that write: `open` in a write mode, `write_bytes`, `write_text`, `mkdir`, and
    `os.replace`."""
    problems: list[str] = []
    for node in ast.walk(ast.parse(path.read_bytes().decode("utf-8"))):
        if not isinstance(node, ast.Call):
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
    assert write_surface_problems(ENTRY_PATH) == []

    planted = _planted_copy(tmp_path, "planted_writer.py", "def f(p):\n    p.write_text('x')\n")
    assert write_surface_problems(planted), "a writing call must be reported"
