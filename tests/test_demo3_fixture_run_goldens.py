"""Phase 37 plan 07, task 1: the two committed goldens and the checks beside them (D37-01, D37-05,
D37-08, D37-11, R37-P3).

The package and the test-only artifact under `docs/demo3/` are the entry's own bytes. A fresh
in-process run into a `tmp_path` directory must equal each committed file byte for byte, and the
comparison helpers are shown to report a planted difference and to be the thing that fails. Every
output directory is under `tmp_path`; the real `evidence/` tree is only read, before and after.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_fixture_run_goldens.py
"""

from __future__ import annotations

import copy
import hashlib
import json
import sys
from pathlib import Path

import demo3_applicability_seam as seam
import demo3_fixture_run_corpus as corpus
import demo3_fixture_run_driver as driver
import demo3_fixture_run_hygiene as hygiene
import demo3_fixture_run_schema_builder as builder
import pytest
from jsonschema import Draft202012Validator

import hayes_verify.demo1a_applicability_resolution as resolution
import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators
import hayes_verify.demo3_fixture_run as entry
from hayes_verify import demo1a_git_reader as reader

THIS = sys.modules[__name__]
REPO_ROOT = Path(__file__).resolve().parent.parent
PACKAGE_GOLDEN = driver.PACKAGE_GOLDEN_PATH
TEST_ONLY_GOLDEN = driver.TEST_ONLY_GOLDEN_PATH
PACKAGE_SCHEMA = REPO_ROOT / entry.PACKAGE_SCHEMA_RELATIVE_PATH
TEST_ONLY_SCHEMA = REPO_ROOT / entry.TEST_ONLY_SCHEMA_RELATIVE_PATH
CONTROL_IDS = tuple(binding[0] for binding in collectors.CONTROL_BINDINGS)
DESIGN_RULING_COMMIT = "01bd6f1720c168d2c11f70d1167d8592062ff710"
CRITERIA_RULING_COMMIT = "268fca792c965df699d1f0ba7608faec8b421757"
RULING_COMMITS = {
    "design_ruling_record": DESIGN_RULING_COMMIT,
    "criteria_record": CRITERIA_RULING_COMMIT,
}
BOUND_FILES = (
    ("design_record", entry.DESIGN_RECORD_RELATIVE_PATH),
    ("design_ruling_record", entry.DESIGN_RULING_RELATIVE_PATH),
    ("criteria_record", entry.CRITERIA_RECORD_RELATIVE_PATH),
)
ROOT_KEYS = frozenset(
    {"record_kind", "schema_version", "fixture_statement", "bindings", "controls"}
)
ARTIFACT_ROOT_KEYS = ROOT_KEYS | {"test_only_statement"}
BINDING_KEYS = frozenset(
    {"design_record", "design_ruling_record", "criteria_record", "ems_pin", "fixture_corpus_sha256"}
)
CONTROL_ITEM_KEYS = frozenset({"control_id", "evaluator_output", "cited_records"})
MINIMUM_CONTENT_LENGTH = 10
PACKAGE_COMMAND_TEXT = (
    "./.venv/Scripts/python.exe -m hayes_verify.fixture_package_launcher "
    "--fixture-dir tests/demo3_run_fixtures/clean --out-dir docs/demo3"
)
TEST_ONLY_COMMAND_TEXT = (
    "./.venv/Scripts/python.exe tests/demo3_fixture_run_driver.py "
    "--fixture-dir tests/demo3_run_fixtures/clean --out-dir docs/demo3"
)
BINDING_ALTERATIONS = (
    ("design_record", "sha256"),
    ("design_record", "path"),
    ("design_ruling_record", "sha256"),
    ("design_ruling_record", "ruling_commit"),
    ("criteria_record", "sha256"),
    ("criteria_record", "ruling_commit"),
    ("ems_pin",),
    ("fixture_corpus_sha256",),
)


# ---------------------------------------------------------------------------------------------
# Helpers (the named predicates; each is looked up through THIS at call time)
# ---------------------------------------------------------------------------------------------


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _document(path: Path) -> dict:
    return json.loads(path.read_bytes().decode("utf-8"))


def _flip(text: str) -> str:
    return ("1" if text[0] == "0" else "0") + text[1:]


def _one_byte_altered(data: bytes) -> bytes:
    altered = bytearray(data)
    altered[len(altered) // 2] ^= 0x01
    return bytes(altered)


def golden_problems(committed: bytes, fresh: bytes) -> list[str]:
    """One problem when the two byte strings differ, naming the first differing offset."""
    if committed == fresh:
        return []
    shortest = min(len(committed), len(fresh))
    offset = next((i for i in range(shortest) if committed[i] != fresh[i]), shortest)
    return [
        (
            f"bytes differ at offset {offset}: committed {len(committed)} bytes "
            f"{_sha256(committed)}, fresh {len(fresh)} bytes {_sha256(fresh)}"
        )
    ]


def assert_golden_matches(committed: bytes, fresh: bytes) -> None:
    """The assertion the golden tests use; it reads the comparison helper at call time."""
    problems = THIS.golden_problems(committed, fresh)
    assert problems == [], problems


def empty_citation_controls(document: dict) -> list[str]:
    """The control ids, in document order, whose citation list and cited records are both empty."""
    found: list[str] = []
    for item in document["controls"]:
        result = item["evaluator_output"]["control_result"]
        listed = [] if result is None else result["evidence_citations"]
        if listed == [] and item["cited_records"] == []:
            found.append(item["control_id"])
    return found


def _binding_entry(bound: dict, name: str) -> dict:
    held = bound.get(name)
    return held if isinstance(held, dict) else {}


def binding_problems(document: dict) -> list[str]:
    """Recompute every binding of `document` from the committed files and the fixed constants."""
    problems: list[str] = []
    bound = document.get("bindings")
    if not isinstance(bound, dict):
        return ["bindings: absent"]
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    for name, relative in BOUND_FILES:
        held = _binding_entry(bound, name)
        if held.get("sha256") != _sha256((REPO_ROOT / relative).read_bytes()):
            problems.append(f"{name}: sha256 differs from the committed file")
        if held.get("path") != relative:
            problems.append(f"{name}: path differs from {relative}")
    for name, relative in BOUND_FILES[1:]:
        commit = _binding_entry(bound, name).get("ruling_commit")
        recorded = _document(REPO_ROOT / relative)["checkpoint"]["ruling_commit"]
        if commit != recorded:
            problems.append(f"{name}: ruling_commit differs from the record's own")
        if commit != RULING_COMMITS[name]:
            problems.append(f"{name}: ruling_commit differs from the pinned commit")
        try:
            ancestor = reader.is_ancestor(commit, head, repository_root=REPO_ROOT)
        except (RuntimeError, ValueError):
            ancestor = False
        if not ancestor:
            problems.append(f"{name}: ruling_commit is not an ancestor of HEAD")
    design = _document(REPO_ROOT / entry.DESIGN_RECORD_RELATIVE_PATH)
    if bound.get("ems_pin") != design["ems_pin"]:
        problems.append("ems_pin: differs from the design record's pin")
    if bound.get("ems_pin") != resolution.CONFIRMED_EMS_PIN:
        problems.append("ems_pin: differs from the confirmed pin")
    corpus_digest = entry.fixture_corpus_sha256(entry.load_fixture(corpus.CLEAN_DIRECTORY))
    if bound.get("fixture_corpus_sha256") != corpus_digest:
        problems.append("fixture_corpus_sha256: differs from the clean corpus digest")
    if document.get("fixture_statement") != builder.FIXTURE_STATEMENT:
        problems.append("fixture_statement: differs from the schema builder's constant")
    return problems


def leaked_texts(raw_text: str, texts: list[str]) -> list[str]:
    """Each fixture text of at least the minimum length that appears in `raw_text`, either as it
    is or in its JSON-escaped form."""
    return [
        text
        for text in texts
        if len(text) >= MINIMUM_CONTENT_LENGTH
        and (text in raw_text or json.dumps(text)[1:-1] in raw_text)
    ]


def _fixture_texts() -> list[str]:
    manifest = entry.load_fixture(corpus.CLEAN_DIRECTORY)
    texts = [record["content_text"] for record in manifest["records"]]
    return texts + [item["artifact_text"] for item in manifest["supplied"]]


def _schema_errors(schema_path: Path, document: object) -> list:
    return list(Draft202012Validator(_document(schema_path)).iter_errors(document))


def _altered_at(document: dict, keys: tuple[str, ...]) -> dict:
    copied = copy.deepcopy(document)
    holder = copied["bindings"]
    for key in keys[:-1]:
        holder = holder[key]
    holder[keys[-1]] = _flip(holder[keys[-1]])
    return copied


@pytest.fixture(scope="module")
def real_records() -> dict:
    """The 21 real-authority records, resolved once for the module (about 90 seconds)."""
    return driver.real_records()


# ---------------------------------------------------------------------------------------------
# D37-11: the goldens are the entry's bytes
# ---------------------------------------------------------------------------------------------


def test_committed_goldens_equal_a_fresh_run(tmp_path: Path, real_records: dict) -> None:
    before = hygiene.real_evidence_state()
    plan = (
        ("package", real_records, PACKAGE_GOLDEN),
        ("artifact", seam.seam_applicability_records(CONTROL_IDS), TEST_ONLY_GOLDEN),
    )
    problems: list[str] = []
    fresh_bytes: dict[str, bytes] = {}
    for label, records, golden in plan:
        out = tmp_path / label
        out.mkdir()
        result = entry.run_fixture(
            fixture_directory=corpus.CLEAN_DIRECTORY,
            output_directory=out,
            applicability_records=copy.deepcopy(records),
            repository_root=REPO_ROOT,
        )
        assert result["file_name"] == golden.name
        fresh_bytes[label] = (out / result["file_name"]).read_bytes()
        problems.extend(
            f"{label}: {problem}"
            for problem in THIS.golden_problems(golden.read_bytes(), fresh_bytes[label])
        )
    assert hygiene.real_evidence_state() == before
    assert problems == []
    for label, _records, golden in plan:
        committed = golden.read_bytes()
        assert THIS.golden_problems(committed, _one_byte_altered(committed)) != []
        assert THIS.golden_problems(committed, committed + b"\n") != []


def test_the_golden_comparison_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    committed = PACKAGE_GOLDEN.read_bytes()
    altered = _one_byte_altered(committed)
    assert_golden_matches(committed, committed)
    with pytest.raises(AssertionError):
        assert_golden_matches(committed, altered)
    monkeypatch.setattr(THIS, "golden_problems", lambda committed_bytes, fresh_bytes: [])
    assert_golden_matches(committed, altered)
    monkeypatch.undo()
    with pytest.raises(AssertionError):
        assert_golden_matches(committed, altered)


def test_the_goldens_validate_under_their_own_schema_and_fail_the_other() -> None:
    package, artifact = _document(PACKAGE_GOLDEN), _document(TEST_ONLY_GOLDEN)
    assert package["record_kind"] == entry.PACKAGE_KIND
    assert artifact["record_kind"] == entry.TEST_ONLY_ARTIFACT_KIND
    assert _schema_errors(PACKAGE_SCHEMA, package) == []
    assert _schema_errors(TEST_ONLY_SCHEMA, artifact) == []
    assert len(_schema_errors(TEST_ONLY_SCHEMA, package)) >= 1
    assert len(_schema_errors(PACKAGE_SCHEMA, artifact)) >= 1


def test_the_goldens_are_lf_only_and_end_with_one_newline() -> None:
    for path in (PACKAGE_GOLDEN, TEST_ONLY_GOLDEN):
        raw = path.read_bytes()
        assert b"\r" not in raw, path.name
        assert raw.endswith(b"\n") and not raw.endswith(b"\n\n"), path.name
        document = json.loads(raw.decode("utf-8"))
        canonical = json.dumps(document, indent=2, sort_keys=True) + "\n"
        assert raw == canonical.encode("utf-8"), path.name


# ---------------------------------------------------------------------------------------------
# R37-P3, D37-08, D37-05, D37-01
# ---------------------------------------------------------------------------------------------


def test_the_21_citation_lists_are_empty_under_real_authority() -> None:
    package, artifact = _document(PACKAGE_GOLDEN), _document(TEST_ONLY_GOLDEN)
    assert len(package["controls"]) == len(CONTROL_IDS) == 21
    assert THIS.empty_citation_controls(package) == list(CONTROL_IDS)
    for item in package["controls"]:
        assert item["evaluator_output"]["control_result"]["evidence_citations"] == []
        assert item["cited_records"] == []
    assert len(THIS.empty_citation_controls(artifact)) < 21
    planted = copy.deepcopy(package)
    planted["controls"][0]["cited_records"] = [
        {"evidence_record_id": "EV-0001", "content_sha256": "0" * 64}
    ]
    planted["controls"][0]["evaluator_output"]["control_result"]["evidence_citations"] = ["EV-0001"]
    assert len(THIS.empty_citation_controls(planted)) == 20


def test_every_binding_digest_is_recomputed_from_the_committed_files() -> None:
    package, artifact = _document(PACKAGE_GOLDEN), _document(TEST_ONLY_GOLDEN)
    assert THIS.binding_problems(package) == []
    assert THIS.binding_problems(artifact) == []
    bound = package["bindings"]
    assert bound["design_ruling_record"]["ruling_commit"] == DESIGN_RULING_COMMIT
    assert bound["criteria_record"]["ruling_commit"] == CRITERIA_RULING_COMMIT
    assert bound["ems_pin"] == resolution.CONFIRMED_EMS_PIN
    for keys in BINDING_ALTERATIONS:
        problems = THIS.binding_problems(_altered_at(package, keys))
        assert any(keys[0] in problem for problem in problems), (keys, problems)
    statement = copy.deepcopy(package)
    statement["fixture_statement"] = _flip(statement["fixture_statement"])
    assert any("fixture_statement" in p for p in THIS.binding_problems(statement))


def test_the_package_holds_results_and_references_only() -> None:
    raw_texts = {}
    for path, root_keys in ((PACKAGE_GOLDEN, ROOT_KEYS), (TEST_ONLY_GOLDEN, ARTIFACT_ROOT_KEYS)):
        document = _document(path)
        assert set(document) == root_keys, path.name
        assert set(document["bindings"]) == BINDING_KEYS, path.name
        for item in document["controls"]:
            assert set(item) == CONTROL_ITEM_KEYS, (path.name, item["control_id"])
        raw_texts[path.name] = path.read_bytes().decode("utf-8")
    texts = _fixture_texts()
    assert len([text for text in texts if len(text) >= MINIMUM_CONTENT_LENGTH]) >= 20
    for name, raw in raw_texts.items():
        assert THIS.leaked_texts(raw, texts) == [], name
    long_text = next(text for text in texts if len(text) >= MINIMUM_CONTENT_LENGTH)
    assert THIS.leaked_texts(raw_texts[PACKAGE_GOLDEN.name] + long_text, texts) == [long_text]
    escaped = raw_texts[PACKAGE_GOLDEN.name] + json.dumps(long_text)[1:-1]
    assert long_text in THIS.leaked_texts(escaped, texts)


def test_the_package_and_the_artifact_share_one_fixture_and_differ_in_authority() -> None:
    package, artifact = _document(PACKAGE_GOLDEN), _document(TEST_ONLY_GOLDEN)
    assert package["bindings"] == artifact["bindings"]
    package_sources = [
        item["evaluator_output"]["applicability_source"] for item in package["controls"]
    ]
    artifact_sources = [
        item["evaluator_output"]["applicability_source"] for item in artifact["controls"]
    ]
    assert len(package_sources) == len(artifact_sources) == 21
    assert all(source in (evaluators.EMS_AUTHORITY, None) for source in package_sources)
    assert set(artifact_sources) == {evaluators.TEST_ONLY_SEAM}
    assert "test_only_statement" in artifact and "test_only_statement" not in package
    assert artifact["test_only_statement"] == entry.TEST_ONLY_STATEMENT
    assert "PACKAGE" not in artifact["record_kind"]
    assert package["record_kind"] == entry.PACKAGE_KIND
    ids = [item["control_id"] for item in package["controls"]]
    assert ids == [item["control_id"] for item in artifact["controls"]] == list(CONTROL_IDS)


def test_the_driver_supplies_only_seam_records_and_lives_under_tests(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    location = Path(driver.__file__).resolve()
    assert REPO_ROOT / "tests" in location.parents
    assert REPO_ROOT / "src" not in location.parents
    assert not location.name.startswith("test_")
    seen: list[dict] = []

    def spy(**kwargs):
        seen.append(kwargs)
        return {"file_name": entry.TEST_ONLY_FILE_NAME, "byte_count": 0}

    monkeypatch.setattr(entry, "run_fixture", spy)
    status = driver.main(
        ["--fixture-dir", str(corpus.CLEAN_DIRECTORY), "--out-dir", str(tmp_path)]
    )
    assert status == driver.EXIT_OK == 0
    assert len(seen) == 1
    kwargs = seen[0]
    assert set(kwargs) == {
        "fixture_directory",
        "output_directory",
        "applicability_records",
        "repository_root",
    }
    records = kwargs["applicability_records"]
    assert records == seam.seam_applicability_records(CONTROL_IDS)
    assert len(records) == 21
    assert {record["applicability_source"] for record in records.values()} == {
        evaluators.TEST_ONLY_SEAM
    }
    assert kwargs["repository_root"] == REPO_ROOT
    assert driver.PACKAGE_COMMAND == PACKAGE_COMMAND_TEXT
    assert driver.TEST_ONLY_COMMAND == TEST_ONLY_COMMAND_TEXT
    actions = driver.build_parser()._actions
    options = {option for action in actions for option in action.option_strings}
    assert options == {"-h", "--help", "--fixture-dir", "--out-dir"}
