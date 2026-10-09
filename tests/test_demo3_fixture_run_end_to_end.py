"""Phase 37 plan 05, task 2: the SC1 end-to-end test and the checks beside it (D37-01, D37-04,
D37-05, D37-08, R37-P3).

Four runs are made once per module through `tmp_path_factory`: clean and mismatch fixtures, each
under real authority records and under the test-only stand-in. Each run writes into a directory of
its own; the real `evidence/` and `generated/` trees are never an output location.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_fixture_run_end_to_end.py
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

import demo3_applicability_seam as seam
import demo3_design_gate as gate
import demo3_field_measurement as measurement
import demo3_fixture_run_corpus as corpus
import pytest
from jsonschema import Draft202012Validator

import hayes_verify.demo2_evidence_acquisition as acquisition
import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators
import hayes_verify.demo3_fixture_run as entry

REPO_ROOT = Path(__file__).resolve().parent.parent
CONTROL_IDS = tuple(binding[0] for binding in collectors.CONTROL_BINDINGS)
PINNED_DIGESTS = {
    entry.DESIGN_RECORD_RELATIVE_PATH: (
        "275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60"
    ),
    entry.DESIGN_RULING_RELATIVE_PATH: (
        "b18c3250c5ed63e061e198d4914c62478d94b2f667302e2227e99bf5f1ca54e9"
    ),
    entry.CRITERIA_RECORD_RELATIVE_PATH: (
        "91659faecbc2c177258b270265cc82ec19e8d63014606ed81b1a3408852822b6"
    ),
}
EXPECTED_MISMATCH_FAILS = ("EMS-CTRL-009", "EMS-CTRL-013", "EMS-CTRL-042")
CONTROL_ITEM_KEYS = {"control_id", "evaluator_output", "cited_records"}
WITHHELD_KEYS = ("observed", "slots", "problems")
MINIMUM_CONTENT_LENGTH = 10


# ---------------------------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------------------------


def _schema(relative: str) -> dict:
    return json.loads((REPO_ROOT / relative).read_bytes().decode("utf-8"))


def schema_errors(relative: str, document: object) -> list:
    return list(Draft202012Validator(_schema(relative)).iter_errors(document))


def _manifest_contents(manifest: dict) -> dict[str, str]:
    """Record id to the manifest content text: plain content and supplied artifact text."""
    found = {entry_["evidence_record_id"]: entry_["content_text"] for entry_ in manifest["records"]}
    found.update(
        {item["evidence_record_id"]: item["artifact_text"] for item in manifest["supplied"]}
    )
    return found


def citation_problems(document: dict, manifest: dict) -> list[str]:
    """Per control: the cited ids must equal the result's citations in order, and each cited
    digest must equal the sha256 of the manifest content that id names."""
    contents = _manifest_contents(manifest)
    problems: list[str] = []
    for item in document["controls"]:
        result = item["evaluator_output"]["control_result"]
        expected = [] if result is None else list(result["evidence_citations"])
        cited = item["cited_records"]
        if [record["evidence_record_id"] for record in cited] != expected:
            problems.append(f"{item['control_id']}: cited ids differ from the result's citations")
        for record in cited:
            text = contents.get(record["evidence_record_id"])
            digest = None if text is None else hashlib.sha256(text.encode("utf-8")).hexdigest()
            if record["content_sha256"] != digest:
                problems.append(f"{item['control_id']}: {record['evidence_record_id']} digest")
    return problems


def _keys_outside_results(value: object, under_detail: bool = False) -> set[str]:
    """Every mapping key, except those inside a frozen `mismatch_detail` definition."""
    found: set[str] = set()
    if isinstance(value, dict):
        for key, item in value.items():
            if not under_detail:
                found.add(key)
            found |= _keys_outside_results(item, under_detail or key == "mismatch_detail")
    elif isinstance(value, list):
        for item in value:
            found |= _keys_outside_results(item, under_detail)
    return found


def _sealed_into(factory: pytest.TempPathFactory, name: str, directory: Path, records: dict):
    out = factory.mktemp(name)
    result = entry.run_fixture(
        fixture_directory=directory,
        output_directory=out,
        applicability_records=copy.deepcopy(records),
        repository_root=REPO_ROOT,
    )
    data = (out / result["file_name"]).read_bytes()
    return {
        "result": result,
        "directory": out,
        "bytes": data,
        "document": json.loads(data.decode("utf-8")),
    }


@pytest.fixture(scope="module")
def real_records() -> dict:
    profile = measurement.approved_profile(repository_root=measurement.REPO_ROOT)
    return seam.ems_authority_records(gate.real_applicability_records(profile))


@pytest.fixture(scope="module")
def seam_records() -> dict:
    return seam.seam_applicability_records(CONTROL_IDS)


@pytest.fixture(scope="module")
def runs(tmp_path_factory: pytest.TempPathFactory, real_records: dict, seam_records: dict) -> dict:
    plan = (
        ("clean", "real", corpus.CLEAN_DIRECTORY, real_records),
        ("clean", "seam", corpus.CLEAN_DIRECTORY, seam_records),
        ("mismatch", "seam", corpus.MISMATCH_DIRECTORY, seam_records),
        ("mismatch", "real", corpus.MISMATCH_DIRECTORY, real_records),
    )
    return {
        (fixture, regime): _sealed_into(tmp_path_factory, f"{fixture}_{regime}", directory, records)
        for fixture, regime, directory, records in plan
    }


# ---------------------------------------------------------------------------------------------
# SC1
# ---------------------------------------------------------------------------------------------


def test_the_entry_runs_all_21_controls_into_a_valid_package(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, real_records: dict
) -> None:
    calls = {"acquire": 0, "collect": 0, "evaluate": 0}
    received: dict = {}
    real_acquire = acquisition.acquire_six_class_evidence
    real_collect = collectors.collect_every_control
    real_evaluate = evaluators.evaluate_every_control

    def acquire_spy(*args, **kwargs):
        calls["acquire"] += 1
        return real_acquire(*args, **kwargs)

    def collect_spy(*args, **kwargs):
        calls["collect"] += 1
        return real_collect(*args, **kwargs)

    def evaluate_spy(bundles, *args, **kwargs):
        calls["evaluate"] += 1
        received["bundle_count"] = len(bundles)
        return real_evaluate(bundles, *args, **kwargs)

    monkeypatch.setattr(acquisition, "acquire_six_class_evidence", acquire_spy)
    monkeypatch.setattr(collectors, "collect_every_control", collect_spy)
    monkeypatch.setattr(evaluators, "evaluate_every_control", evaluate_spy)

    out = tmp_path / "out"
    out.mkdir()
    result = entry.run_fixture(
        fixture_directory=corpus.CLEAN_DIRECTORY,
        output_directory=out,
        applicability_records=copy.deepcopy(real_records),
        repository_root=REPO_ROOT,
    )
    written = out / entry.PACKAGE_FILE_NAME
    assert written.is_file()
    assert sorted(path.name for path in out.iterdir()) == [entry.PACKAGE_FILE_NAME]
    data = written.read_bytes()
    document = json.loads(data.decode("utf-8"))

    assert schema_errors(entry.PACKAGE_SCHEMA_RELATIVE_PATH, document) == []
    assert document["record_kind"] == entry.PACKAGE_KIND
    assert [item["control_id"] for item in document["controls"]] == list(CONTROL_IDS)
    assert len(document["controls"]) == 21
    for item in document["controls"]:
        assert item["evaluator_output"]["control_id"] == item["control_id"]
    assert result["sha256"] == hashlib.sha256(data).hexdigest()
    assert result["file_name"] == entry.PACKAGE_FILE_NAME
    assert result["byte_count"] == len(data)

    assert calls == {"acquire": 1, "collect": 1, "evaluate": 1}, calls
    assert received["bundle_count"] == 21, received

    shortened = copy.deepcopy(document)
    del shortened["controls"][7]
    shortened_errors = schema_errors(entry.PACKAGE_SCHEMA_RELATIVE_PATH, shortened)
    print("NEGATIVE_CONTROL controls", len(shortened["controls"]), "errors", len(shortened_errors))
    assert len(shortened["controls"]) == 20
    assert shortened_errors != []


def test_the_same_entry_writes_the_test_only_artifact_under_supplied_seam_records(
    runs: dict,
) -> None:
    run = runs[("clean", "seam")]
    assert run["result"]["file_name"] == entry.TEST_ONLY_FILE_NAME
    assert sorted(path.name for path in run["directory"].iterdir()) == [entry.TEST_ONLY_FILE_NAME]
    assert not (run["directory"] / entry.PACKAGE_FILE_NAME).exists()
    assert run["document"]["record_kind"] == entry.TEST_ONLY_ARTIFACT_KIND
    assert schema_errors(entry.TEST_ONLY_SCHEMA_RELATIVE_PATH, run["document"]) == []
    assert schema_errors(entry.PACKAGE_SCHEMA_RELATIVE_PATH, run["document"]) != []
    package = runs[("clean", "real")]
    assert package["result"]["file_name"] == entry.PACKAGE_FILE_NAME
    assert not (package["directory"] / entry.TEST_ONLY_FILE_NAME).exists()


def test_real_authority_results_cite_nothing_in_process(runs: dict) -> None:
    for fixture in ("clean", "mismatch"):
        document = runs[(fixture, "real")]["document"]
        assert len(document["controls"]) == 21
        for item in document["controls"]:
            result = item["evaluator_output"]["control_result"]
            assert result is not None, item["control_id"]
            assert item["cited_records"] == [], item["control_id"]
            assert result["evidence_citations"] == [], item["control_id"]


def test_cited_records_bind_ids_to_acquired_digests(runs: dict) -> None:
    for fixture in ("clean", "mismatch"):
        document = runs[(fixture, "seam")]["document"]
        manifest = corpus.load_manifest(
            corpus.CLEAN_DIRECTORY if fixture == "clean" else corpus.MISMATCH_DIRECTORY
        )
        assert citation_problems(document, manifest) == [], fixture
        total = sum(len(item["cited_records"]) for item in document["controls"])
        assert total > 0, fixture

        altered = copy.deepcopy(document)
        target = next(item for item in altered["controls"] if item["cited_records"])
        flipped = "0" if target["cited_records"][0]["content_sha256"][0] != "0" else "1"
        target["cited_records"][0]["content_sha256"] = (
            flipped + target["cited_records"][0]["content_sha256"][1:]
        )
        reported = citation_problems(altered, manifest)
        print("ALTERED_DIGEST", fixture, "unaltered", 0, "altered", len(reported))
        assert len(reported) == 1, reported

        reordered = copy.deepcopy(document)
        multi = next(item for item in reordered["controls"] if len(item["cited_records"]) > 1)
        multi["cited_records"].reverse()
        assert citation_problems(reordered, manifest) != []

        dropped = copy.deepcopy(document)
        next(item for item in dropped["controls"] if item["cited_records"])["cited_records"].pop()
        assert citation_problems(dropped, manifest) != []


def test_the_written_documents_hold_no_content_bundle_or_observation(runs: dict) -> None:
    directories = (("clean", corpus.CLEAN_DIRECTORY), ("mismatch", corpus.MISMATCH_DIRECTORY))
    for fixture, directory in directories:
        manifest = corpus.load_manifest(directory)
        texts = [
            text
            for text in _manifest_contents(manifest).values()
            if len(text) >= MINIMUM_CONTENT_LENGTH
        ]
        assert len(texts) >= 24, (fixture, len(texts))
        for regime in ("real", "seam"):
            run = runs[(fixture, regime)]
            data = run["bytes"]
            for text in texts:
                assert text.encode("utf-8") not in data, (fixture, regime)
                assert json.dumps(text)[1:-1].encode("utf-8") not in data, (fixture, regime)
            keys = _keys_outside_results(run["document"])
            assert [key for key in WITHHELD_KEYS if key in keys] == [], (fixture, regime)
            for item in run["document"]["controls"]:
                assert set(item) == CONTROL_ITEM_KEYS, item["control_id"]


def test_the_written_bindings_equal_recomputed_digests(runs: dict) -> None:
    recomputed = {
        relative: hashlib.sha256((REPO_ROOT / relative).read_bytes()).hexdigest()
        for relative in PINNED_DIGESTS
    }
    assert recomputed == PINNED_DIGESTS

    def commit(relative: str) -> str:
        record = json.loads((REPO_ROOT / relative).read_bytes().decode("utf-8"))
        return record["checkpoint"]["ruling_commit"]

    pin = json.loads(
        (REPO_ROOT / entry.DESIGN_RECORD_RELATIVE_PATH).read_bytes().decode("utf-8")
    )["ems_pin"]
    for key, fixture_directory in (("clean", corpus.CLEAN_DIRECTORY),
                                   ("mismatch", corpus.MISMATCH_DIRECTORY)):
        corpus_digest = corpus.corpus_sha256(corpus.load_manifest(fixture_directory))
        for regime in ("real", "seam"):
            bindings = runs[(key, regime)]["document"]["bindings"]
            assert bindings["design_record"] == {
                "path": entry.DESIGN_RECORD_RELATIVE_PATH,
                "sha256": recomputed[entry.DESIGN_RECORD_RELATIVE_PATH],
            }, (key, regime)
            assert bindings["design_ruling_record"] == {
                "path": entry.DESIGN_RULING_RELATIVE_PATH,
                "sha256": recomputed[entry.DESIGN_RULING_RELATIVE_PATH],
                "ruling_commit": commit(entry.DESIGN_RULING_RELATIVE_PATH),
            }, (key, regime)
            assert bindings["criteria_record"] == {
                "path": entry.CRITERIA_RECORD_RELATIVE_PATH,
                "sha256": recomputed[entry.CRITERIA_RECORD_RELATIVE_PATH],
                "ruling_commit": commit(entry.CRITERIA_RECORD_RELATIVE_PATH),
            }, (key, regime)
            assert bindings["ems_pin"] == pin, (key, regime)
            assert bindings["fixture_corpus_sha256"] == corpus_digest, (key, regime)


def test_the_mismatch_fixture_reaches_fail_end_to_end(runs: dict) -> None:
    mismatch = runs[("mismatch", "seam")]
    clean = runs[("clean", "seam")]
    assert mismatch["result"]["file_name"] == entry.TEST_ONLY_FILE_NAME
    assert schema_errors(entry.TEST_ONLY_SCHEMA_RELATIVE_PATH, mismatch["document"]) == []

    def failing(document: dict) -> list[str]:
        return [
            item["control_id"]
            for item in document["controls"]
            if item["evaluator_output"]["control_result"]["outcome"] == evaluators.FAIL
        ]

    observed = failing(mismatch["document"])
    print("MISMATCH_FAIL_SET", observed)
    for item in mismatch["document"]["controls"]:
        result = item["evaluator_output"]["control_result"]
        print("MISMATCH_CONTROL", item["control_id"], result["outcome"],
              result["rationale"]["condition_codes"])
    assert observed == list(EXPECTED_MISMATCH_FAILS), observed
    for item in mismatch["document"]["controls"]:
        wrapper = item["evaluator_output"]
        if item["control_id"] in EXPECTED_MISMATCH_FAILS:
            assert wrapper["mismatch_detail"] is not None, item["control_id"]
    assert failing(clean["document"]) == []
    assert (
        mismatch["document"]["bindings"]["fixture_corpus_sha256"]
        != clean["document"]["bindings"]["fixture_corpus_sha256"]
    )
    assert failing(runs[("mismatch", "real")]["document"]) == []
