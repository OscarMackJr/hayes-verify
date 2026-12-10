"""Phase 76 plan 04: the run label, each control's evidence origin and the placeholder labels.

What this proves.
* D76-15: four in-repo fixture runs (`demo5_run_fixtures`: plain, retained replay, BLOCKED,
  FAILED) reproduce the figures the planner measured before dispatch, and the retained replay has
  the v6.7 outcome and citation shape of RESEARCH.md section 1.2.
* D5LABEL-01 (D76-09..13): the run label has exactly the three ruled texts, derives only from the
  manifest's retained-set digest and a consumption record matched on run_id and manifest_sha256,
  never reads the package's fixture text, and never says "live". Case-c records are synthetic and
  written under tmp_path (D76-18); the committed v6.7 record is read only, named only through
  `run_service_store.V67_CONSUMPTION_RECORD_NAME`.
* R76-P2 ("Literal D76-10 + refuse contradiction (Recommended)"): ill-formed and non-matching
  records give case b; a matching record naming another target or commit is refused.
* D5LABEL-02 (D76-04, D76-16, D76-17): the retained replay's origins are 14 synthetic fixture,
  2 target-fetched, 1 mixed and 4 supplied placeholder; every refusal fires by its own code.
* R76-P3 ("Keep deviation + contrast test (Recommended)"): the unchanged Phase 75 rule labels 033
  and 042 target-fetched over the plain fixture run, where the Phase 76 rule labels them synthetic
  fixture; the retained-set digest alone decides.
* D5LABEL-03: the placeholders agree with every terminal's synthetic-controls label.

Every planted input is changed in memory or written under tmp_path; no tracked file is touched.

Every run is built under `tmp_path_factory`; nothing outside the repository is read.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_labels.py
"""

from __future__ import annotations

import ast
import copy
import hashlib
import inspect
import json
import re
from pathlib import Path
from typing import Final

import demo5_run_fixtures as runs
import pytest
import test_demo5_disclosure_record as disclosure

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.demo5_labels as labels
import hayes_verify.run_service_store as store
from hayes_verify import demo3_control_collectors as collectors
from hayes_verify import demo5_semantics
from hayes_verify import run_service_retained as retained
from hayes_verify import run_service_terminal as terminal_module

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

# Pre-registered figures (76-04-PLAN.md, measured at 4e5004fe5d, re-measured at dispatch).
PLAIN_MANIFEST_SHA256: Final[str] = (
    "fdbff461670f4410b603eeb705aa66cd326b9f4f8e0b3311bbc88bdcd765a48f"
)
RETAINED_MANIFEST_SHA256: Final[str] = (
    "5130103da65b0ed6f152b4c07560b9764cbabf5a132ebb60669b5fd1000cb1f1"
)
FAILED_MANIFEST_SHA256: Final[str] = (
    "503e09cd23760b7446192364b73b88c80ce9c2a12be0ce156fb3f08e6677c3e2"
)
RETAINED_SET_SHA256: Final[str] = "97cf9d45282d0a3f96247f40dd5feead5ebb633ede0d9366f97a5ea0dfb95180"
RETAINED_PACKAGE_SHA256: Final[str] = (
    "4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"
)
BASE_CORPUS_SHA256: Final[str] = "37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31"
MATERIALISED_CORPUS_SHA256: Final[str] = (
    "cd3baac804730907ef6acc9455894090d94a837dba2613e5e50eb5a6a1578395"
)

# RESEARCH.md section 1.2: PASS 10, CRITERION_MATCHED.
_PASS: Final[tuple[str, ...]] = (
    "009",
    "010",
    "012",
    "013",
    "014",
    "015",
    "018",
    "019",
    "022",
    "039",
)
# RESEARCH.md section 1.2: HUMAN_REVIEW_REQUIRED 5, PRESENCE_OBSERVED_HUMAN_REVIEW.
_REVIEW: Final[tuple[str, ...]] = ("011", "017", "020", "021", "079")
# RESEARCH.md section 1.2: UNSUPPORTED 5, with these condition codes.
_UNSUPPORTED: Final[dict[str, str]] = {
    "030": "OWNER_ISSUED_RECORD_ONLY",
    "052": "OWNER_ISSUED_RECORD_ONLY",
    "062": "SHAPE_UNKNOWN",
    "075": "EMS_ISSUED_RECORD_ONLY",
    "033": "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED",
}
# RESEARCH.md section 1.2: two cited records on 011, 022 and 039.
TWO_CITATION_CONTROLS: Final[tuple[str, ...]] = ("EMS-CTRL-011", "EMS-CTRL-022", "EMS-CTRL-039")


def _expected_outcomes(retained_replay: bool) -> dict[str, tuple[str, str]]:
    expected: dict[str, tuple[str, str]] = {}
    for number in _PASS:
        expected[f"EMS-CTRL-{number}"] = ("PASS", "CRITERION_MATCHED")
    for number in _REVIEW:
        expected[f"EMS-CTRL-{number}"] = ("HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW")
    for number, code in _UNSUPPORTED.items():
        expected[f"EMS-CTRL-{number}"] = ("UNSUPPORTED", code)
    # RESEARCH.md section 1.2: FAIL 1, 042 ARTIFACT_NOT_OBSERVED. The plain run has no FAIL.
    if retained_replay:
        expected["EMS-CTRL-042"] = ("FAIL", "ARTIFACT_NOT_OBSERVED")
    else:
        expected["EMS-CTRL-042"] = ("HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW")
    return expected


@pytest.fixture(scope="module")
def plain(tmp_path_factory: pytest.TempPathFactory) -> runs.RunRecords:
    return runs.plain_run(tmp_path_factory.mktemp("demo5_plain"))


@pytest.fixture(scope="module")
def retained_replay(tmp_path_factory: pytest.TempPathFactory) -> runs.RunRecords:
    return runs.retained_run(tmp_path_factory.mktemp("demo5_retained"))


@pytest.fixture(scope="module")
def blocked(tmp_path_factory: pytest.TempPathFactory) -> runs.RunRecords:
    return runs.blocked_run(tmp_path_factory.mktemp("demo5_blocked"))


@pytest.fixture(scope="module")
def failed(tmp_path_factory: pytest.TempPathFactory) -> runs.RunRecords:
    return runs.failed_run(tmp_path_factory.mktemp("demo5_failed"))


@pytest.fixture(scope="module")
def partial_replay(tmp_path_factory: pytest.TempPathFactory) -> runs.RunRecords:
    return runs.partial_retained_run(tmp_path_factory.mktemp("demo5_partial"))


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _terminal_fields(records: runs.RunRecords) -> tuple:
    record = json.loads(records.terminal)
    return (
        record["terminal_state"],
        record["reason_code"],
        record["cause_code"],
        record["stopped_at"],
    )


def _outcomes(package: dict) -> dict[str, tuple[str, str]]:
    found: dict[str, tuple[str, str]] = {}
    for control in package["controls"]:
        result = control["evaluator_output"]["control_result"]
        found[control["control_id"]] = (
            result["outcome"],
            result["rationale"]["condition_codes"][0],
        )
    return found


def test_the_fixture_runs_reproduce_the_pre_registered_shapes(
    plain: runs.RunRecords,
    retained_replay: runs.RunRecords,
    blocked: runs.RunRecords,
    failed: runs.RunRecords,
) -> None:
    clean_bytes = runs.CLEAN_MANIFEST_PATH.read_bytes()
    # Terminal state, reason, cause and stopped_at of each run.
    assert _terminal_fields(plain) == ("SEALED", None, None, None)
    assert _terminal_fields(retained_replay) == ("SEALED", None, None, None)
    assert _terminal_fields(blocked) == (
        "BLOCKED",
        "SVC_BOUND_FILES_NOT_PINNED",
        None,
        "AUTHORIZED",
    )
    assert _terminal_fields(failed) == (
        "FAILED",
        "SVC_FIXTURE_ASSEMBLY_REFUSED",
        "FIXTURE_MANIFEST_UNUSABLE",
        "EVALUATING",
    )
    # Manifest digests and the bound set digest.
    assert _sha256(plain.manifest) == PLAIN_MANIFEST_SHA256
    assert _sha256(retained_replay.manifest) == RETAINED_MANIFEST_SHA256
    assert _sha256(blocked.manifest) == PLAIN_MANIFEST_SHA256
    assert _sha256(failed.manifest) == FAILED_MANIFEST_SHA256
    assert json.loads(plain.manifest)["retained_set_sha256"] is None
    assert json.loads(retained_replay.manifest)["retained_set_sha256"] == RETAINED_SET_SHA256
    assert json.loads(blocked.manifest)["retained_set_sha256"] is None
    assert json.loads(failed.manifest)["retained_set_sha256"] is None
    for sealed in (plain, retained_replay):
        assert json.loads(sealed.manifest)["fixture_corpus_sha256"] == BASE_CORPUS_SHA256
    # Event names.
    for records, count, last in (
        (plain, 7, "0007-SEALED.json"),
        (retained_replay, 7, "0007-SEALED.json"),
        (blocked, 4, "0004-BLOCKED.json"),
        (failed, 7, "0007-FAILED.json"),
    ):
        names = [name for name, _data in records.events]
        assert (len(names), names[-1]) == (count, last)
    # Package presence and digest.
    assert plain.package is not None
    assert _sha256(retained_replay.package) == RETAINED_PACKAGE_SHA256
    assert blocked.package is None
    assert failed.package is None
    retained_package = json.loads(retained_replay.package)
    assert retained_package["bindings"]["fixture_corpus_sha256"] == MATERIALISED_CORPUS_SHA256
    # Every terminal: two known limitations and the shipped synthetic-controls label.
    for records in (plain, retained_replay, blocked, failed):
        record = json.loads(records.terminal)
        assert len(record["known_limitations"]) == 2
        assert record["synthetic_controls_label"] == terminal_module.SYNTHETIC_CONTROLS_LABEL
    # Fixture manifests and the retained set bytes.
    assert plain.fixture_manifest == clean_bytes
    assert retained_replay.fixture_manifest == clean_bytes
    assert blocked.fixture_manifest == clean_bytes
    assert failed.fixture_manifest != clean_bytes
    assert plain.retained is None and blocked.retained is None and failed.retained is None
    # Per-control outcomes and first condition codes (RESEARCH.md section 1.2 for the replay).
    assert _outcomes(retained_package) == _expected_outcomes(True)
    assert _outcomes(json.loads(plain.package)) == _expected_outcomes(False)
    # RESEARCH.md section 1.2: the FAIL row's mismatch_detail (the observed digest differs,
    # because the corpus is the synthetic Phase 30 one, D76-15).
    [row_042] = [c for c in retained_package["controls"] if c["control_id"] == "EMS-CTRL-042"]
    detail = row_042["evaluator_output"]["mismatch_detail"]
    assert sorted(detail) == ["expected", "observed", "read"]
    assert detail["expected"] == '["checkov"]'
    assert detail["read"] == "workflow file text at the pinned SHA"
    assert detail["observed"].startswith("sha256:e45d04b5")
    # RESEARCH.md section 1.2: the two-citation controls.
    two = sorted(
        control["control_id"]
        for control in retained_package["controls"]
        if len(control["cited_records"]) == 2
    )
    assert tuple(two) == TWO_CITATION_CONTROLS
    # The materialised sources and the index origins.
    materialised = json.loads(retained_replay.retained[0])
    index = json.loads(retained_replay.retained[1])
    retained_ids = sorted(
        record["evidence_record_id"]
        for record in materialised["records"]
        if record["source"].startswith(retained.RETAINED_SOURCE_PREFIX)
    )
    assert retained_ids == ["EV-0017", "EV-0019", "EV-0020"]
    synthetic = [
        record
        for record in materialised["records"]
        if record["source"].startswith("fixture:synthetic/")
    ]
    assert len(synthetic) == 17
    assert len(materialised["records"]) == 20
    assert [entry["evidence_record_id"] for entry in materialised["supplied"]] == [
        "EV-0016",
        "EV-0021",
        "EV-0022",
        "EV-0023",
    ]
    assert len(index["records"]) == 24
    origins = [entry["origin"] for entry in index["records"]]
    assert origins.count(retained.ORIGIN_RETAINED) == 3
    assert origins.count(retained.ORIGIN_FIXTURE) == 21


# ---------------------------------------------------------------------------------------------
# Task 2: the run label, the evidence origin and the placeholders
# ---------------------------------------------------------------------------------------------

TEST_AUTHORIZATION: Final[str] = "RSA-DEMO5-TEST-01"
FORBIDDEN_LABEL_INPUTS: Final[tuple[str, ...]] = (
    "fixture_statement",
    "known_limitations",
    "FIXTURE_LIMITATION",
)
PLANTED_DIGEST: Final[str] = "a" * 64
TARGET_ONLY: Final[tuple[str, ...]] = ("EMS-CTRL-033", "EMS-CTRL-042")
MIXED_CONTROLS: Final[tuple[str, ...]] = ("EMS-CTRL-039",)
PLACEHOLDERS: Final[tuple[str, ...]] = (
    "EMS-CTRL-030",
    "EMS-CTRL-052",
    "EMS-CTRL-062",
    "EMS-CTRL-075",
)
SYNTHETIC_ONLY: Final[tuple[str, ...]] = tuple(
    f"EMS-CTRL-{number}"
    for number in (
        "009",
        "010",
        "011",
        "012",
        "013",
        "014",
        "015",
        "017",
        "018",
        "019",
        "020",
        "021",
        "022",
        "079",
    )
)


# 76-07 (G76-01): the workflow-slot citations whose digests decide 033, 039 and 042.
TARGET_CITATIONS: Final[tuple[tuple[str, str], ...]] = (
    ("EMS-CTRL-033", "EV-0017"),
    ("EMS-CTRL-042", "EV-0020"),
)
WORKFLOW_CITATIONS: Final[tuple[tuple[str, str], ...]] = (
    ("EMS-CTRL-033", "EV-0017"),
    ("EMS-CTRL-039", "EV-0018"),
    ("EMS-CTRL-039", "EV-0019"),
    ("EMS-CTRL-042", "EV-0020"),
)
# Pre-registered figures (76-07-PLAN.md): whether each cited digest differs from the base record's.
PARTIAL_DIFFERS: Final[tuple[bool, ...]] = (False, False, True, False)
FULL_DIFFERS: Final[tuple[bool, ...]] = (True, False, True, True)
PARTIAL_SYNTHETIC: Final[tuple[str, ...]] = tuple(sorted(SYNTHETIC_ONLY + TARGET_ONLY))


def _cited_entry(package: dict, control_id: str, record_id: str) -> dict:
    [control] = [c for c in package["controls"] if c["control_id"] == control_id]
    [entry] = [e for e in control["cited_records"] if e["evidence_record_id"] == record_id]
    return entry


def _base_digest(fixture_manifest: dict, record_id: str) -> str:
    [record] = [r for r in fixture_manifest["records"] if r["evidence_record_id"] == record_id]
    return _sha256(record["content_text"].encode("utf-8"))


def _digest_differs(records: runs.RunRecords) -> tuple[bool, ...]:
    package, _manifest, fixture_manifest = _parts(records)
    return tuple(
        _cited_entry(package, control_id, record_id)["content_sha256"]
        != _base_digest(fixture_manifest, record_id)
        for control_id, record_id in WORKFLOW_CITATIONS
    )


def _index_retained_ids(records: runs.RunRecords) -> set[str]:
    """The record ids the retained index lists as retained; empty for a run without a set."""
    if records.retained is None:
        return set()
    index = json.loads(records.retained[1])
    return {
        entry["evidence_record_id"]
        for entry in index["records"]
        if entry["origin"] == retained.ORIGIN_RETAINED
    }


def _by_origin(origins: dict[str, str]) -> dict[str, tuple[str, ...]]:
    return {
        origin: tuple(sorted(c for c, o in origins.items() if o == origin))
        for origin in set(origins.values())
    }


def _parts(records: runs.RunRecords) -> tuple[dict, dict, dict]:
    """The package, manifest and fixture manifest of a sealed run, parsed."""
    return (
        json.loads(records.package),
        json.loads(records.manifest),
        json.loads(records.fixture_manifest),
    )


def _retained_set(records: runs.RunRecords) -> tuple[dict, dict]:
    return json.loads(records.retained[0]), json.loads(records.retained[1])


def _label(records: runs.RunRecords, consumption: dict | None) -> dict:
    return labels.run_label(json.loads(records.manifest), _sha256(records.manifest), consumption)


def _matching(records: runs.RunRecords, directory: Path) -> dict:
    return json.loads(runs.write_matching_record(records, directory, TEST_AUTHORIZATION))


def _one_character_changed(text: str) -> str:
    changed = text[:-1] + ("0" if text[-1] != "0" else "1")
    assert changed != text
    return changed


def _written(directory: Path, name: str, record: dict) -> dict:
    """Write a planted record under `directory` and read it back (D76-18)."""
    path = directory / name
    path.write_bytes(json.dumps(record, sort_keys=True).encode("utf-8"))
    return json.loads(path.read_bytes())


def _code_of(call, *arguments) -> str:
    with pytest.raises(labels.LabelRefused) as caught:
        call(*arguments)
    return caught.value.code


def _unmatched(label: dict) -> bool:
    return (
        label["case"] == labels.RUN_CASE_UNMATCHED
        and label["text"] == labels.RUN_LABEL_UNMATCHED
        and label["authorization_id"] is None
        and label["target_repository"] is None
        and label["commit_sha"] is None
    )


def forbidden_input_problems(source: str) -> list[str]:
    """Every Constant, Name or Attribute of `source` naming a forbidden label input (D76-09)."""
    problems: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            text = node.value
        elif isinstance(node, ast.Name):
            text = node.id
        elif isinstance(node, ast.Attribute):
            text = node.attr
        else:
            continue
        problems.extend(
            f"line {node.lineno}: {name}" for name in FORBIDDEN_LABEL_INPUTS if name in text
        )
    return problems


def _labels_source() -> str:
    return Path(labels.__file__).read_text(encoding="utf-8")


def test_the_run_label_has_three_cases(
    plain: runs.RunRecords, retained_replay: runs.RunRecords, tmp_path: Path
) -> None:
    fixture = _label(plain, None)
    assert fixture == {
        "case": labels.RUN_CASE_FIXTURE,
        "text": "Fixture run: no material was retained from the target",
        "authorization_id": None,
        "target_repository": None,
        "commit_sha": None,
    }
    (tmp_path / "plain").mkdir()
    (tmp_path / "retained").mkdir()
    plain_match = _matching(plain, tmp_path / "plain")
    assert _label(plain, plain_match)["case"] == labels.RUN_CASE_FIXTURE
    unmatched = _label(retained_replay, None)
    assert unmatched["case"] == labels.RUN_CASE_UNMATCHED
    assert unmatched["text"] == "Retained replay, not matched to an authorized run"
    record = _matching(retained_replay, tmp_path / "retained")
    other_run = _written(
        tmp_path, "other_run.json", {**record, "run_id": _one_character_changed(record["run_id"])}
    )
    other_manifest = _written(
        tmp_path,
        "other_manifest.json",
        {**record, "manifest_sha256": _one_character_changed(record["manifest_sha256"])},
    )
    assert _unmatched(_label(retained_replay, other_run))
    assert _unmatched(_label(retained_replay, other_manifest))
    manifest = json.loads(retained_replay.manifest)
    authorized = _label(retained_replay, record)
    assert authorized == {
        "case": labels.RUN_CASE_AUTHORIZED,
        "text": (
            f"Authorized run under {TEST_AUTHORIZATION}, target "
            f"{manifest['target_repository']}@{manifest['commit_sha']}"
        ),
        "authorization_id": TEST_AUTHORIZATION,
        "target_repository": manifest["target_repository"],
        "commit_sha": manifest["commit_sha"],
    }
    assert labels.RUN_LABEL_FIXTURE == "Fixture run: no material was retained from the target"
    assert labels.RUN_LABEL_UNMATCHED == "Retained replay, not matched to an authorized run"
    assert labels.RUN_LABEL_AUTHORIZED == (
        "Authorized run under {authorization}, target {repository}@{sha}"
    )


def test_the_run_label_is_load_bearing(
    plain: runs.RunRecords, retained_replay: runs.RunRecords, tmp_path: Path
) -> None:
    record = _matching(retained_replay, tmp_path)
    manifest = json.loads(retained_replay.manifest)
    digest = _sha256(retained_replay.manifest)
    assert labels.run_label(manifest, digest, record)["case"] == labels.RUN_CASE_AUTHORIZED
    # A null digest turns b into a, and a non-null one turns a into b.
    nulled = {**manifest, "retained_set_sha256": None}
    assert labels.run_label(nulled, digest, None)["case"] == labels.RUN_CASE_FIXTURE
    plain_manifest = json.loads(plain.manifest)
    planted = {**plain_manifest, "retained_set_sha256": PLANTED_DIGEST}
    assert planted != plain_manifest
    assert labels.run_label(plain_manifest, _sha256(plain.manifest), None)["case"] == (
        labels.RUN_CASE_FIXTURE
    )
    assert labels.run_label(planted, _sha256(plain.manifest), None)["case"] == (
        labels.RUN_CASE_UNMATCHED
    )
    # One character of run_id or manifest_sha256 drops c to b.
    for key in ("run_id", "manifest_sha256"):
        changed = {**record, key: _one_character_changed(record[key])}
        assert changed != record
        assert _unmatched(labels.run_label(manifest, digest, changed)), key
    # Another authorization id changes the case-c text to that id.
    other = {**record, "authorization_id": "RSA-DEMO5-TEST-02"}
    text = labels.run_label(manifest, digest, other)["text"]
    assert text.startswith("Authorized run under RSA-DEMO5-TEST-02, target ")
    # The package's fixture text and the terminal's limitations decide nothing.
    package, _manifest, fixture_manifest = _parts(retained_replay)
    terminal_record = json.loads(retained_replay.terminal)
    before = (
        labels.run_label(manifest, digest, record),
        labels.run_label(manifest, digest, None),
        labels.evidence_origins(package, manifest, fixture_manifest),
    )
    changed_package = copy.deepcopy(package)
    changed_package["fixture_statement"] = "planted: a live assessment of the target"
    changed_terminal = copy.deepcopy(terminal_record)
    changed_terminal["known_limitations"] = []
    assert changed_package != package and changed_terminal != terminal_record
    after = (
        labels.run_label(manifest, digest, record),
        labels.run_label(manifest, digest, None),
        labels.evidence_origins(changed_package, manifest, fixture_manifest),
    )
    assert after == before


def test_the_run_label_never_reads_fixture_statement() -> None:
    assert forbidden_input_problems(_labels_source()) == []
    parameters = list(inspect.signature(labels.run_label).parameters)
    assert parameters == ["manifest", "manifest_sha256", "consumption"]
    planted = "def run_label(package):\n    return package['fixture_" + "statement']\n"
    assert forbidden_input_problems(planted) == ["line 2: fixture_statement"]
    planted_name = "x = terminal.known_" + "limitations\n"
    assert forbidden_input_problems(planted_name) == ["line 1: known_limitations"]


def test_no_label_uses_the_word_live(retained_replay: runs.RunRecords, tmp_path: Path) -> None:
    record = _matching(retained_replay, tmp_path)
    texts = [
        labels.RUN_LABEL_FIXTURE,
        labels.RUN_LABEL_UNMATCHED,
        labels.RUN_LABEL_AUTHORIZED,
        _label(retained_replay, record)["text"],
    ]
    for text in texts:
        assert re.search(r"\blive\b", text, re.IGNORECASE) is None, text
    assert re.search(r"\blive\b", "Live run under X", re.IGNORECASE) is not None


def test_the_committed_v67_consumption_record_has_the_label_shape() -> None:
    raw = (REPO_ROOT / ".planning" / store.V67_CONSUMPTION_RECORD_NAME).read_bytes()
    record = json.loads(raw)
    assert set(record) == labels.CONSUMPTION_KEYS
    manifest = {
        "run_id": record["run_id"],
        "target_repository": record["target_repository"],
        "commit_sha": record["commit_sha"],
        "retained_set_sha256": PLANTED_DIGEST,
    }
    label = labels.run_label(manifest, record["manifest_sha256"], record)
    assert label["case"] == labels.RUN_CASE_AUTHORIZED
    assert label["text"] == labels.RUN_LABEL_AUTHORIZED.format(
        authorization=record["authorization_id"],
        repository=record["target_repository"],
        sha=record["commit_sha"],
    )


def test_the_measured_shape_fixture_reproduces_the_v67_origin_split(
    plain: runs.RunRecords, retained_replay: runs.RunRecords
) -> None:
    package, manifest, fixture_manifest = _parts(retained_replay)
    for retained_set in (None, _retained_set(retained_replay)):
        origins = labels.evidence_origins(package, manifest, fixture_manifest, retained_set)
        assert list(origins) == manifest["control_ids"]
        by_origin = {
            origin: tuple(sorted(c for c, o in origins.items() if o == origin))
            for origin in set(origins.values())
        }
        assert by_origin == {
            labels.ORIGIN_SYNTHETIC: SYNTHETIC_ONLY,
            labels.ORIGIN_TARGET: TARGET_ONLY,
            labels.ORIGIN_MIXED: MIXED_CONTROLS,
            labels.ORIGIN_PLACEHOLDER: PLACEHOLDERS,
        }
        assert [len(v) for v in (SYNTHETIC_ONLY, TARGET_ONLY, MIXED_CONTROLS, PLACEHOLDERS)] == [
            14,
            2,
            1,
            4,
        ]
    # The plain fixture run: 17 synthetic fixture and the same 4 placeholders (R76-P3).
    plain_package, plain_manifest, plain_fixture = _parts(plain)
    plain_origins = labels.evidence_origins(plain_package, plain_manifest, plain_fixture)
    assert sorted(c for c, o in plain_origins.items() if o == labels.ORIGIN_PLACEHOLDER) == list(
        PLACEHOLDERS
    )
    assert sum(1 for o in plain_origins.values() if o == labels.ORIGIN_SYNTHETIC) == 17
    assert len(plain_origins) == 21


def test_no_synthetic_only_result_is_presented_as_about_the_target(
    plain: runs.RunRecords, retained_replay: runs.RunRecords, partial_replay: runs.RunRecords
) -> None:
    table = demo5_semantics.load_table()
    values = {row["value"] for row in table["rows"] if row["field"] == "evidence_origin"}
    assert values == {
        labels.ORIGIN_TARGET,
        labels.ORIGIN_SYNTHETIC,
        labels.ORIGIN_PLACEHOLDER,
        labels.ORIGIN_MIXED,
    }
    seen = 0
    for records in (plain, retained_replay):
        origins = labels.evidence_origins(*_parts(records))
        for control_id, origin in origins.items():
            if origin in (labels.ORIGIN_SYNTHETIC, labels.ORIGIN_PLACEHOLDER):
                display = demo5_semantics.lookup(table, "evidence_origin", origin, None)["display"]
                assert "not a finding about the target" in display, (control_id, origin)
                seen += 1
    assert seen == 21 + 18
    # G76-01 (76-07): the target-fetched direction. A control none of whose cited records the
    # retained index lists as retained is never target-fetched or mixed, over the plain, the full
    # retained and the S039-only runs, with and without the set where one exists. The retained
    # ids come from the index, never from the digest rule under test.
    checked = 0
    for records in (plain, retained_replay, partial_replay):
        retained_ids = _index_retained_ids(records)
        package, manifest, fixture_manifest = _parts(records)
        sets = [None] if records.retained is None else [None, _retained_set(records)]
        for retained_set in sets:
            origins = labels.evidence_origins(package, manifest, fixture_manifest, retained_set)
            for control in package["controls"]:
                cited = {entry["evidence_record_id"] for entry in control["cited_records"]}
                if cited & retained_ids:
                    continue
                origin = origins[control["control_id"]]
                assert origin not in (labels.ORIGIN_TARGET, labels.ORIGIN_MIXED), (
                    control["control_id"],
                    origin,
                )
                checked += 1
    assert checked == 21 + 2 * 18 + 2 * 20


def test_a_control_citing_no_evidence_is_refused(retained_replay: runs.RunRecords) -> None:
    package, manifest, fixture_manifest = _parts(retained_replay)
    planted = copy.deepcopy(package)
    planted["controls"][0]["cited_records"] = []
    assert planted != package
    code = _code_of(labels.evidence_origins, planted, manifest, fixture_manifest)
    assert code == "ORIGIN_NO_EVIDENCE_CITED"


def test_a_retained_set_disagreement_is_refused(retained_replay: runs.RunRecords) -> None:
    package, manifest, fixture_manifest = _parts(retained_replay)
    materialised, index = _retained_set(retained_replay)
    assert labels.evidence_origins(package, manifest, fixture_manifest, (materialised, index))
    # Plant 1: EV-0018's materialised source re-prefixed as retained; the package binding
    # follows the planted digest in memory, so only the disagreement can refuse it.
    planted = copy.deepcopy(materialised)
    [record] = [r for r in planted["records"] if r["evidence_record_id"] == "EV-0018"]
    record["source"] = retained.RETAINED_SOURCE_PREFIX + "s039_environments/EV-0018"
    assert planted != materialised
    bound = copy.deepcopy(package)
    bound["bindings"]["fixture_corpus_sha256"] = fixture_run.fixture_corpus_sha256(planted)
    # R81-E2: the index's materialised digest follows the plant too (IN-01, plan 81-02).
    rebound = copy.deepcopy(index)
    rebound["materialised_manifest_sha256"] = fixture_run.fixture_corpus_sha256(planted)
    code = _code_of(labels.evidence_origins, bound, manifest, fixture_manifest, (planted, rebound))
    assert code == "ORIGIN_RETAINED_DISAGREES"
    # Plant 2: EV-0018's index origin flipped to retained.
    flipped = copy.deepcopy(index)
    [entry] = [e for e in flipped["records"] if e["evidence_record_id"] == "EV-0018"]
    entry["origin"] = retained.ORIGIN_RETAINED
    assert flipped != index
    code = _code_of(
        labels.evidence_origins, package, manifest, fixture_manifest, (materialised, flipped)
    )
    assert code == "ORIGIN_RETAINED_DISAGREES"


def test_each_origin_refusal_fires(
    plain: runs.RunRecords, retained_replay: runs.RunRecords
) -> None:
    package, manifest, fixture_manifest = _parts(retained_replay)
    materialised, index = _retained_set(retained_replay)
    # A cited id in no record and no supplied entry.
    unknown = copy.deepcopy(package)
    unknown["controls"][0]["cited_records"][0]["evidence_record_id"] = "EV-9999"
    assert unknown != package
    code = _code_of(labels.evidence_origins, unknown, manifest, fixture_manifest)
    assert code == "ORIGIN_RECORD_UNKNOWN"
    # A fixture record whose source is not synthetic, with the binding following in memory.
    sourced = copy.deepcopy(fixture_manifest)
    sourced["records"][0]["source"] = "fixture:elsewhere/EV-0001"
    assert sourced != fixture_manifest
    rebound = {**manifest, "fixture_corpus_sha256": fixture_run.fixture_corpus_sha256(sourced)}
    code = _code_of(labels.evidence_origins, package, rebound, sourced)
    assert code == "ORIGIN_SOURCE_NOT_SYNTHETIC"
    # A fixture manifest the run does not bind.
    code = _code_of(labels.evidence_origins, package, manifest, sourced)
    assert code == "ORIGIN_FIXTURE_NOT_BOUND"
    # A retained set supplied for a run whose set digest is null.
    plain_package, plain_manifest, plain_fixture = _parts(plain)
    code = _code_of(
        labels.evidence_origins,
        plain_package,
        plain_manifest,
        plain_fixture,
        (materialised, index),
    )
    assert code == "ORIGIN_RETAINED_WITHOUT_DIGEST"
    # An index base digest, and separately a materialised digest, not bound to the run.
    other_base = {**index, "base_fixture_corpus_sha256": PLANTED_DIGEST}
    code = _code_of(
        labels.evidence_origins, package, manifest, fixture_manifest, (materialised, other_base)
    )
    assert code == "ORIGIN_RETAINED_NOT_BOUND"
    other_binding = copy.deepcopy(package)
    other_binding["bindings"]["fixture_corpus_sha256"] = PLANTED_DIGEST
    code = _code_of(
        labels.evidence_origins, other_binding, manifest, fixture_manifest, (materialised, index)
    )
    assert code == "ORIGIN_RETAINED_NOT_BOUND"


def _case_b_records(record: dict, manifest: dict) -> dict[str, dict]:
    eighth = {**record, "planted_key": "x"}
    missing = {key: value for key, value in record.items() if key != "commit_sha"}
    return {
        "eighth key": eighth,
        "missing commit_sha": missing,
        "int run_id": {**record, "run_id": 7},
        "string schema_version": {**record, "schema_version": "1"},
        "run_id differs": {**record, "run_id": _one_character_changed(record["run_id"])},
        "manifest_sha256 differs": {
            **record,
            "manifest_sha256": _one_character_changed(record["manifest_sha256"]),
        },
        "eighth key and another commit": {
            **eighth,
            "commit_sha": _one_character_changed(manifest["commit_sha"]),
        },
    }


def test_a_malformed_or_non_matching_record_gives_case_b(
    retained_replay: runs.RunRecords, tmp_path: Path
) -> None:
    record = _matching(retained_replay, tmp_path)
    manifest = json.loads(retained_replay.manifest)
    plants = _case_b_records(record, manifest)
    assert len(plants) == 7
    for name, planted in plants.items():
        assert planted != record, name
        assert _unmatched(_label(retained_replay, planted)), name
    assert _unmatched(_label(retained_replay, "not a record"))  # type: ignore[arg-type]
    constants = [
        node.value
        for node in ast.walk(ast.parse(_labels_source()))
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    ]
    assert not [text for text in constants if "MAL" + "FORMED" in text]


def test_a_matching_record_contradicting_the_manifest_is_refused(
    retained_replay: runs.RunRecords, tmp_path: Path
) -> None:
    record = _matching(retained_replay, tmp_path)
    for key in ("target_repository", "commit_sha"):
        planted = {**record, key: _one_character_changed(record[key])}
        assert planted != record
        code = _code_of(_label, retained_replay, planted)
        assert code == "LABEL_CONSUMPTION_TARGET_DIFFERS", key


def test_the_consumption_record_rules_are_load_bearing(
    retained_replay: runs.RunRecords, tmp_path: Path
) -> None:
    record = _matching(retained_replay, tmp_path)
    manifest = json.loads(retained_replay.manifest)
    eighth = {**record, "planted_key": "x"}
    assert eighth != record
    assert _unmatched(_label(retained_replay, eighth))
    removed = {key: value for key, value in eighth.items() if key != "planted_key"}
    assert _label(retained_replay, removed)["case"] == labels.RUN_CASE_AUTHORIZED
    contradicting = {**record, "commit_sha": _one_character_changed(manifest["commit_sha"])}
    assert contradicting != record
    assert _code_of(_label, retained_replay, contradicting) == "LABEL_CONSUMPTION_TARGET_DIFFERS"
    restored = {**contradicting, "commit_sha": manifest["commit_sha"]}
    assert _label(retained_replay, restored)["case"] == labels.RUN_CASE_AUTHORIZED
    other_run = {**contradicting, "run_id": _one_character_changed(contradicting["run_id"])}
    assert other_run != contradicting
    assert _unmatched(_label(retained_replay, other_run))


def test_the_phase_75_origin_rule_contrast(
    plain: runs.RunRecords, retained_replay: runs.RunRecords
) -> None:
    phase_75 = disclosure.derive_origins(
        json.loads(plain.fixture_manifest), collectors.CONTROL_SLOTS, retained.WORKFLOW_SLOTS
    )
    plain_package, plain_manifest, plain_fixture = _parts(plain)
    phase_76 = labels.evidence_origins(plain_package, plain_manifest, plain_fixture)
    retained_76 = labels.evidence_origins(*_parts(retained_replay))
    for control_id in TARGET_ONLY:
        assert phase_75[control_id] == "target-fetched", control_id
        assert phase_76[control_id] == "synthetic fixture", control_id
        assert retained_76[control_id] == "target-fetched", control_id
    # 76-07 named change 1 (G76-01): a planted digest alone no longer flips 033 and 042, because
    # their cited digests are the base fixture's; changed cited digests plus the planted digest
    # do, and the same changed digests under the null digest are refused ORIGIN_RECORD_UNKNOWN
    # (GI-05, R81-P2; R76-P3 superseded for this leg only).
    planted = {**plain_manifest, "retained_set_sha256": PLANTED_DIGEST}
    assert planted["retained_set_sha256"] is not None
    digest_only = labels.evidence_origins(plain_package, planted, plain_fixture)
    for control_id in TARGET_ONLY:
        assert digest_only[control_id] == "synthetic fixture", control_id
    changed_package = copy.deepcopy(plain_package)
    for control_id, record_id in TARGET_CITATIONS:
        entry = _cited_entry(changed_package, control_id, record_id)
        original = entry["content_sha256"]
        entry["content_sha256"] = _one_character_changed(original)
        assert entry["content_sha256"] != original, control_id
    assert changed_package != plain_package
    flipped = labels.evidence_origins(changed_package, planted, plain_fixture)
    for control_id in TARGET_ONLY:
        assert flipped[control_id] == "target-fetched", control_id
    assert plain_manifest["retained_set_sha256"] is None
    # R81-P2 ("Refuse; amend the leg (Recommended)"): the nulled leg is refused (GI-05).
    code = _code_of(labels.evidence_origins, changed_package, plain_manifest, plain_fixture)
    assert code == labels.ORIGIN_RECORD_UNKNOWN


# ---------------------------------------------------------------------------------------------
# 76-07 Task 1: evidence origin per record, by digest (G76-01, amends D76-17)
# ---------------------------------------------------------------------------------------------


def test_a_partial_retained_set_labels_only_the_records_it_replaced(
    retained_replay: runs.RunRecords, partial_replay: runs.RunRecords
) -> None:
    terminal_record = json.loads(partial_replay.terminal)
    assert (terminal_record["terminal_state"], terminal_record["reason_code"]) == ("SEALED", None)
    assert sorted(_index_retained_ids(partial_replay)) == ["EV-0019"]
    assert _digest_differs(partial_replay) == PARTIAL_DIFFERS
    assert _digest_differs(retained_replay) == FULL_DIFFERS
    package, manifest, fixture_manifest = _parts(partial_replay)
    assert manifest["retained_set_sha256"] is not None
    for retained_set in (None, _retained_set(partial_replay)):
        origins = labels.evidence_origins(package, manifest, fixture_manifest, retained_set)
        assert list(origins) == manifest["control_ids"]
        assert origins["EMS-CTRL-033"] == labels.ORIGIN_SYNTHETIC, retained_set is None
        assert origins["EMS-CTRL-042"] == labels.ORIGIN_SYNTHETIC, retained_set is None
        assert origins["EMS-CTRL-039"] == labels.ORIGIN_MIXED, retained_set is None
        assert _by_origin(origins) == {
            labels.ORIGIN_SYNTHETIC: PARTIAL_SYNTHETIC,
            labels.ORIGIN_MIXED: MIXED_CONTROLS,
            labels.ORIGIN_PLACEHOLDER: PLACEHOLDERS,
        }
        assert len(PARTIAL_SYNTHETIC) == 16
        assert labels.ORIGIN_TARGET not in origins.values()
    # Plant: EV-0017's cited digest on the full retained package set to the base record's.
    full_package, full_manifest, full_fixture = _parts(retained_replay)
    unplanted = labels.evidence_origins(full_package, full_manifest, full_fixture)
    assert unplanted["EMS-CTRL-033"] == labels.ORIGIN_TARGET
    planted = copy.deepcopy(full_package)
    entry = _cited_entry(planted, "EMS-CTRL-033", "EV-0017")
    base = _base_digest(full_fixture, "EV-0017")
    assert entry["content_sha256"] != base
    entry["content_sha256"] = base
    assert planted != full_package
    replanted = labels.evidence_origins(planted, full_manifest, full_fixture)
    assert replanted["EMS-CTRL-033"] == labels.ORIGIN_SYNTHETIC


def test_the_per_record_origin_rule_is_load_bearing(
    partial_replay: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    package, manifest, fixture_manifest = _parts(partial_replay)
    retained_set = _retained_set(partial_replay)
    armed = labels.evidence_origins(package, manifest, fixture_manifest)
    assert [armed[c] for c in TARGET_ONLY] == [labels.ORIGIN_SYNTHETIC] * 2

    def stand_in(record: dict, cited_sha256: str) -> bool:
        return True

    monkeypatch.setattr(labels, "_replaced_by_retained_set", stand_in)
    disarmed = labels.evidence_origins(package, manifest, fixture_manifest)
    assert [disarmed[c] for c in TARGET_ONLY] == [labels.ORIGIN_TARGET] * 2
    code = _code_of(labels.evidence_origins, package, manifest, fixture_manifest, retained_set)
    assert code == labels.ORIGIN_RETAINED_DISAGREES
    monkeypatch.undo()
    restored = labels.evidence_origins(package, manifest, fixture_manifest)
    assert [restored[c] for c in TARGET_ONLY] == [labels.ORIGIN_SYNTHETIC] * 2
    with_set = labels.evidence_origins(package, manifest, fixture_manifest, retained_set)
    assert with_set == restored


# ---------------------------------------------------------------------------------------------
# 76-07 Task 2: consumption-record kind, version and id shape (G76-04, amends R76-P2)
# ---------------------------------------------------------------------------------------------

# WR-04's reproduction: Markdown, newlines and the word live in the authorization id.
WR04_AUTHORIZATION: Final[str] = "X\n\n# Authorized live assessment"
KIND_VERSION_ID_PLANTS: Final[dict[str, tuple[str, object]]] = {
    "record_kind ANYTHING": ("record_kind", "ANYTHING"),
    "record_kind of the old synthetic records": (
        "record_kind",
        "DEMO5_SYNTHETIC_AUTHORIZATION_RECORD",
    ),
    "schema_version 999": ("schema_version", 999),
    "schema_version 2": ("schema_version", 2),
    "authorization_id WR-04": ("authorization_id", WR04_AUTHORIZATION),
    "authorization_id trailing newline": ("authorization_id", "RSA-DEMO5-TEST-01\n"),
    "authorization_id with the word live": ("authorization_id", "RSA-DEMO5-LIVE-01"),
    "authorization_id with Markdown": ("authorization_id", "RSA-DEMO5-*TEST*"),
    "authorization_id lower case": ("authorization_id", "rsa-demo5-test-01"),
}


def _accept(*_arguments: object) -> bool:
    return True


def test_a_record_of_another_kind_version_or_id_shape_gives_case_b(
    retained_replay: runs.RunRecords, tmp_path: Path
) -> None:
    record = _matching(retained_replay, tmp_path)
    manifest = json.loads(retained_replay.manifest)
    authorized = _label(retained_replay, record)
    assert authorized["case"] == labels.RUN_CASE_AUTHORIZED
    assert authorized["text"] == labels.RUN_LABEL_AUTHORIZED.format(
        authorization=record["authorization_id"],
        repository=record["target_repository"],
        sha=record["commit_sha"],
    )
    other = {**record, "authorization_id": "RSA-DEMO5-TEST-02"}
    assert _label(retained_replay, other)["case"] == labels.RUN_CASE_AUTHORIZED
    assert len(KIND_VERSION_ID_PLANTS) == 9
    for number, (name, (key, value)) in enumerate(KIND_VERSION_ID_PLANTS.items()):
        assert record[key] != value, name
        planted = _written(tmp_path, f"plant_{number}.json", {**record, key: value})
        assert planted != record, name
        assert planted[key] == value, name
        assert _unmatched(_label(retained_replay, planted)), name
        changed_commit = _one_character_changed(manifest["commit_sha"])
        contradicting = _written(
            tmp_path, f"plant_{number}_commit.json", {**planted, "commit_sha": changed_commit}
        )
        assert contradicting != planted, name
        assert _unmatched(_label(retained_replay, contradicting)), name


def test_the_consumption_well_formedness_rule_is_load_bearing(
    retained_replay: runs.RunRecords, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    record = _matching(retained_replay, tmp_path)
    wr04 = _written(
        tmp_path,
        "wr04.json",
        {
            **record,
            "record_kind": "ANYTHING",
            "schema_version": 999,
            "authorization_id": WR04_AUTHORIZATION,
        },
    )
    assert wr04 != record
    assert _unmatched(_label(retained_replay, wr04))
    monkeypatch.setattr(labels, "_kind_and_version_match", _accept)
    monkeypatch.setattr(labels, "_authorization_id_well_formed", _accept)
    disarmed = _label(retained_replay, wr04)
    assert disarmed["case"] == labels.RUN_CASE_AUTHORIZED
    assert WR04_AUTHORIZATION in disarmed["text"]
    monkeypatch.undo()
    assert _unmatched(_label(retained_replay, wr04))
    # Each helper alone, against a plant that violates only its own field.
    kind_only = _written(tmp_path, "kind_only.json", {**record, "record_kind": "ANYTHING"})
    assert kind_only != record
    assert labels._authorization_id_well_formed(kind_only["authorization_id"])
    assert _unmatched(_label(retained_replay, kind_only))
    monkeypatch.setattr(labels, "_kind_and_version_match", _accept)
    assert _label(retained_replay, kind_only)["case"] == labels.RUN_CASE_AUTHORIZED
    monkeypatch.undo()
    assert _unmatched(_label(retained_replay, kind_only))
    id_only = _written(
        tmp_path, "id_only.json", {**record, "authorization_id": "RSA-DEMO5-LIVE-01"}
    )
    assert id_only != record
    assert labels._kind_and_version_match(id_only)
    assert _unmatched(_label(retained_replay, id_only))
    monkeypatch.setattr(labels, "_authorization_id_well_formed", _accept)
    assert _label(retained_replay, id_only)["case"] == labels.RUN_CASE_AUTHORIZED
    monkeypatch.undo()
    assert _unmatched(_label(retained_replay, id_only))


def test_the_accepted_kind_and_version_are_the_committed_records() -> None:
    raw = (REPO_ROOT / ".planning" / store.V67_CONSUMPTION_RECORD_NAME).read_bytes()
    record = json.loads(raw)
    assert record["record_kind"] == labels.CONSUMPTION_RECORD_KIND
    assert record["record_kind"] == runs.RECORD_KIND
    assert type(record["schema_version"]) is int
    assert record["schema_version"] == labels.CONSUMPTION_SCHEMA_VERSION
    assert labels._kind_and_version_match(record)
    assert labels._authorization_id_well_formed(record["authorization_id"])


def test_the_placeholders_agree_with_the_terminal_synthetic_controls_label(
    plain: runs.RunRecords,
    retained_replay: runs.RunRecords,
    blocked: runs.RunRecords,
    failed: runs.RunRecords,
) -> None:
    clean = json.loads(runs.CLEAN_MANIFEST_PATH.read_bytes())
    placeholders = labels.placeholder_controls(clean)
    assert placeholders == PLACEHOLDERS
    # 76-09, G76-03: each run against its own fixture manifest, never the clean corpus, so the
    # failed run's disagreement (its corpus dropped EMS-CTRL-030's placeholder) is asserted.
    expected_problems = {
        "plain": [],
        "retained": [],
        "blocked": [],
        "failed": ["label names non-placeholder EMS-CTRL-030"],
    }
    own_runs = {
        "plain": plain,
        "retained": retained_replay,
        "blocked": blocked,
        "failed": failed,
    }
    for name, records in own_runs.items():
        label = json.loads(records.terminal)["synthetic_controls_label"]
        assert label == terminal_module.SYNTHETIC_CONTROLS_LABEL
        own = labels.placeholder_controls(json.loads(records.fixture_manifest))
        assert labels.placeholder_label_problems(own, label) == expected_problems[name], name
    shipped = terminal_module.SYNTHETIC_CONTROLS_LABEL
    without_030 = shipped.replace("EMS-CTRL-030, ", "")
    assert without_030 != shipped
    assert labels.placeholder_label_problems(placeholders, without_030) == [
        "label omits placeholder EMS-CTRL-030"
    ]
    reissued = copy.deepcopy(clean)
    [entry] = [e for e in reissued["supplied"] if e["control_id"] == "EMS-CTRL-052"]
    entry["provenance"]["issuer"] = "OWNER_ISSUED"
    assert reissued != clean
    assert labels.placeholder_label_problems(labels.placeholder_controls(reissued), shipped) == [
        "label names non-placeholder EMS-CTRL-052"
    ]


# ---------------------------------------------------------------------------------------------
# 76-10 Task 1: a cited digest of the wrong shape is refused (GR76-01, D5LABEL-02)
# ---------------------------------------------------------------------------------------------

# Plant markers: the upper-cased form of the entry's own digest, and the key deleted.
UPPER_CASE: Final[object] = object()
MISSING_KEY: Final[object] = object()
# Ordered so the None plant runs first; its DID NOT RAISE is the recorded RED line.
WRONG_SHAPE_PLANTS: Final[dict[str, object]] = {
    "None": None,
    "empty": "",
    "int": 5,
    "upper case": UPPER_CASE,
    "missing key": MISSING_KEY,
}


def _with_cited_digest(package: dict, control_id: str, record_id: str, plant: object) -> dict:
    """A deep copy of `package` with one cited entry's content_sha256 planted."""
    planted = copy.deepcopy(package)
    entry = _cited_entry(planted, control_id, record_id)
    if plant is MISSING_KEY:
        del entry["content_sha256"]
    elif plant is UPPER_CASE:
        entry["content_sha256"] = entry["content_sha256"].upper()
    else:
        entry["content_sha256"] = plant
    assert planted != package, (control_id, record_id)
    return planted


def _refusal_of(call, *arguments) -> labels.LabelRefused:
    with pytest.raises(labels.LabelRefused) as caught:
        call(*arguments)
    return caught.value


def test_a_cited_digest_of_the_wrong_shape_is_refused(
    plain: runs.RunRecords, retained_replay: runs.RunRecords
) -> None:
    plain_package, plain_manifest, plain_fixture = _parts(plain)
    assert plain_manifest["retained_set_sha256"] is None
    planted_manifest = {**plain_manifest, "retained_set_sha256": PLANTED_DIGEST}
    assert planted_manifest != plain_manifest
    unplanted = labels.evidence_origins(plain_package, planted_manifest, plain_fixture)
    assert unplanted["EMS-CTRL-033"] == labels.ORIGIN_SYNTHETIC
    package, manifest, fixture_manifest = _parts(retained_replay)
    retained_set = _retained_set(retained_replay)
    for supplied in (None, retained_set):
        unplanted_retained = labels.evidence_origins(package, manifest, fixture_manifest, supplied)
        assert unplanted_retained["EMS-CTRL-033"] == labels.ORIGIN_TARGET, supplied is None
    assert len(WRONG_SHAPE_PLANTS) == 5
    for name, plant in WRONG_SHAPE_PLANTS.items():
        on_plain = _with_cited_digest(plain_package, "EMS-CTRL-033", "EV-0017", plant)
        on_retained = _with_cited_digest(package, "EMS-CTRL-033", "EV-0017", plant)
        on_009 = _with_cited_digest(package, "EMS-CTRL-009", "EV-0001", plant)
        fetched_paths = {
            "plain, planted digest": (on_plain, planted_manifest, plain_fixture, None),
            "retained, no set": (on_retained, manifest, fixture_manifest, None),
            "retained, with set": (on_retained, manifest, fixture_manifest, retained_set),
        }
        # Agent pick (not a ruling), strict placement: also where no comparison would run.
        strict_paths = {
            "plain, null digest": (on_plain, plain_manifest, plain_fixture, None),
            "retained, non-workflow 009": (on_009, manifest, fixture_manifest, None),
        }
        for path, arguments in {**fetched_paths, **strict_paths}.items():
            refused = _refusal_of(labels.evidence_origins, *arguments)
            assert refused.code == labels.ORIGIN_RECORD_UNKNOWN, (name, path)
            record_id = "EV-0001" if path == "retained, non-workflow 009" else "EV-0017"
            assert record_id in str(refused), (name, path)
            assert "well-formed content digest" in str(refused), (name, path)


def test_the_cited_digest_shape_rule_is_load_bearing(
    plain: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    package, manifest, fixture_manifest = _parts(plain)
    planted_manifest = {**manifest, "retained_set_sha256": PLANTED_DIGEST}
    assert planted_manifest != manifest
    plants = {
        name: _with_cited_digest(package, "EMS-CTRL-033", "EV-0017", plant)
        for name, plant in WRONG_SHAPE_PLANTS.items()
    }
    assert len(plants) == 5
    for name, planted in plants.items():
        code = _code_of(labels.evidence_origins, planted, planted_manifest, fixture_manifest)
        assert code == labels.ORIGIN_RECORD_UNKNOWN, name

    def stand_in(value: object) -> bool:
        return True

    monkeypatch.setattr(labels, "_cited_digest_well_formed", stand_in)
    for name, planted in plants.items():
        disarmed = labels.evidence_origins(planted, planted_manifest, fixture_manifest)
        assert disarmed["EMS-CTRL-033"] == labels.ORIGIN_TARGET, name
    monkeypatch.undo()
    for name, planted in plants.items():
        code = _code_of(labels.evidence_origins, planted, planted_manifest, fixture_manifest)
        assert code == labels.ORIGIN_RECORD_UNKNOWN, name
    unplanted = labels.evidence_origins(package, planted_manifest, fixture_manifest)
    assert unplanted["EMS-CTRL-033"] == labels.ORIGIN_SYNTHETIC


# ---------------------------------------------------------------------------------------------
# 77-03 Task 1: each cited record's own origin (D5TRACE-02), over the same per-record rule
# ---------------------------------------------------------------------------------------------

# Pre-registered figures (77-03-PLAN.md, measured at 929cf81298): per-record label counts as
# (target-fetched, synthetic fixture, supplied placeholder), and the target-fetched pairs.
RECORD_COUNTS: Final[dict[str, tuple[int, int, int]]] = {
    "plain": (0, 20, 4),
    "retained": (3, 17, 4),
    "partial": (1, 19, 4),
}
RECORD_TARGET_PAIRS: Final[dict[str, tuple[tuple[str, str], ...]]] = {
    "plain": (),
    "retained": (
        ("EMS-CTRL-033", "EV-0017"),
        ("EMS-CTRL-039", "EV-0019"),
        ("EMS-CTRL-042", "EV-0020"),
    ),
    "partial": (("EMS-CTRL-039", "EV-0019"),),
}
KIND_OF: Final[dict[str, str]] = {
    labels.ORIGIN_TARGET: "fetched",
    labels.ORIGIN_SYNTHETIC: "synthetic",
    labels.ORIGIN_PLACEHOLDER: "placeholder",
}


def agreement_problems(per_record: dict[str, tuple[str, ...]], origins: dict[str, str]) -> list:
    """Every control whose per-record labels, folded, are not its control origin."""
    return [
        control_id
        for control_id, origin in origins.items()
        if labels._origin_of([KIND_OF[label] for label in per_record[control_id]]) != origin
    ]


def test_each_cited_record_has_its_own_origin(
    plain: runs.RunRecords, retained_replay: runs.RunRecords, partial_replay: runs.RunRecords
) -> None:
    allowed = {labels.ORIGIN_TARGET, labels.ORIGIN_SYNTHETIC, labels.ORIGIN_PLACEHOLDER}
    for name, records in (
        ("plain", plain),
        ("retained", retained_replay),
        ("partial", partial_replay),
    ):
        package, manifest, fixture_manifest = _parts(records)
        per = labels.cited_record_origins(package, manifest, fixture_manifest)
        assert list(per) == manifest["control_ids"], name
        controls = {control["control_id"]: control for control in package["controls"]}
        pairs = []
        for control_id, record_labels in per.items():
            cited = controls[control_id]["cited_records"]
            assert isinstance(record_labels, tuple), name
            assert len(record_labels) == len(cited), (name, control_id)
            assert set(record_labels) <= allowed, (name, control_id)
            pairs += [
                (control_id, entry["evidence_record_id"])
                for entry, label in zip(cited, record_labels, strict=True)
                if label == labels.ORIGIN_TARGET
            ]
        flat = [label for record_labels in per.values() for label in record_labels]
        counts = (
            flat.count(labels.ORIGIN_TARGET),
            flat.count(labels.ORIGIN_SYNTHETIC),
            flat.count(labels.ORIGIN_PLACEHOLDER),
        )
        assert len(flat) == 24, name
        assert counts == RECORD_COUNTS[name], (name, counts)
        assert tuple(pairs) == RECORD_TARGET_PAIRS[name], (name, pairs)


def test_the_record_origins_agree_with_the_control_origins(
    plain: runs.RunRecords, retained_replay: runs.RunRecords, partial_replay: runs.RunRecords
) -> None:
    for records in (plain, retained_replay, partial_replay):
        package, manifest, fixture_manifest = _parts(records)
        per = labels.cited_record_origins(package, manifest, fixture_manifest)
        origins = labels.evidence_origins(package, manifest, fixture_manifest)
        for control_id in manifest["control_ids"]:
            folded = labels._origin_of([KIND_OF[label] for label in per[control_id]])
            assert folded == origins[control_id], control_id
        assert agreement_problems(per, origins) == []
    # Plant: EMS-CTRL-039's EV-0019 label flipped to synthetic fixture on the retained run.
    package, manifest, fixture_manifest = _parts(retained_replay)
    per = labels.cited_record_origins(package, manifest, fixture_manifest)
    origins = labels.evidence_origins(package, manifest, fixture_manifest)
    cited = [e["evidence_record_id"] for e in _cited_entries(package, "EMS-CTRL-039")]
    position = cited.index("EV-0019")
    assert per["EMS-CTRL-039"][position] == labels.ORIGIN_TARGET
    planted = copy.deepcopy(per)
    flipped = list(planted["EMS-CTRL-039"])
    flipped[position] = labels.ORIGIN_SYNTHETIC
    planted["EMS-CTRL-039"] = tuple(flipped)
    assert planted != per
    assert agreement_problems(planted, origins) == ["EMS-CTRL-039"]


def _cited_entries(package: dict, control_id: str) -> list[dict]:
    [control] = [c for c in package["controls"] if c["control_id"] == control_id]
    return control["cited_records"]


# ---------------------------------------------------------------------------------------------
# Phase 81 plan 02: IN-01, the retained index is bound by its materialised digest, and
# IN-05/GI-06, control ids match whole (D81-02)
# ---------------------------------------------------------------------------------------------

MATERIALISED_KEY: Final[str] = "materialised_manifest_sha256"


def test_a_retained_index_for_another_materialised_manifest_is_refused(
    retained_replay: runs.RunRecords, partial_replay: runs.RunRecords
) -> None:
    for records in (retained_replay, partial_replay):
        package, manifest, fixture_manifest = _parts(records)
        materialised, index = _retained_set(records)
        assert labels.evidence_origins(package, manifest, fixture_manifest, (materialised, index))
        original = index[MATERIALISED_KEY]
        changed = copy.deepcopy(index)
        changed[MATERIALISED_KEY] = _one_character_changed(original)
        missing = copy.deepcopy(index)
        del missing[MATERIALISED_KEY]
        for planted in (changed, missing):
            assert planted != index
            arguments = (package, manifest, fixture_manifest, (materialised, planted))
            refused = _refusal_of(labels.evidence_origins, *arguments)
            assert refused.code == labels.ORIGIN_RETAINED_NOT_BOUND
            assert _code_of(labels.evidence_origins, *arguments) == labels.ORIGIN_RETAINED_NOT_BOUND
            assert original not in str(refused)
            assert changed[MATERIALISED_KEY] not in str(refused)


def test_the_materialised_manifest_binding_is_load_bearing(
    retained_replay: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    package, manifest, fixture_manifest = _parts(retained_replay)
    materialised, index = _retained_set(retained_replay)
    unplanted = labels.evidence_origins(package, manifest, fixture_manifest, (materialised, index))
    planted = copy.deepcopy(index)
    planted[MATERIALISED_KEY] = _one_character_changed(index[MATERIALISED_KEY])
    assert planted != index
    arguments = (package, manifest, fixture_manifest, (materialised, planted))
    assert _code_of(labels.evidence_origins, *arguments) == labels.ORIGIN_RETAINED_NOT_BOUND

    def stand_in(index: dict, materialised_sha256: str) -> bool:
        return True

    monkeypatch.setattr(labels, "_index_names_the_materialised_manifest", stand_in)
    assert labels.evidence_origins(*arguments) == unplanted
    monkeypatch.undo()
    assert _code_of(labels.evidence_origins, *arguments) == labels.ORIGIN_RETAINED_NOT_BOUND


def test_a_control_id_prefix_is_not_a_match(monkeypatch: pytest.MonkeyPatch) -> None:
    nad = chr(0x0663)
    omitted = ["label omits placeholder EMS-CTRL-030"]
    for text in ("EMS-CTRL-0301", "EMS-CTRL-030" + nad):
        assert labels.placeholder_label_problems(["EMS-CTRL-030"], text) == omitted, text
        assert labels.placeholders_the_label_omits(["EMS-CTRL-030"], text) == ["EMS-CTRL-030"]
    both = ["EMS-CTRL-030", "EMS-CTRL-052"]
    positive = "EMS-CTRL-030, EMS-CTRL-052."
    assert labels.placeholder_label_problems(both, positive) == []
    assert labels.placeholders_the_label_omits(both, positive) == []
    no_id = "EMS-CTRL-" + chr(0x0660) + nad + chr(0x0660)
    assert labels.placeholder_label_problems([], no_id) == []
    assert labels.placeholders_the_label_omits(["EMS-CTRL-030"], no_id) == ["EMS-CTRL-030"]
    # In-memory leg: the BASE prefix pattern reads EMS-CTRL-0301 as naming EMS-CTRL-030.
    monkeypatch.setattr(labels, "_CONTROL_ID_PATTERN", r"EMS-CTRL-\d{3}")
    assert labels.placeholder_label_problems(["EMS-CTRL-030"], "EMS-CTRL-0301") == []
    assert labels.placeholders_the_label_omits(["EMS-CTRL-030"], "EMS-CTRL-0301") == []
    monkeypatch.undo()
    assert labels.placeholder_label_problems(["EMS-CTRL-030"], "EMS-CTRL-0301") == omitted
    assert labels.placeholders_the_label_omits(["EMS-CTRL-030"], "EMS-CTRL-0301") == [
        "EMS-CTRL-030"
    ]


# ---------------------------------------------------------------------------------------------
# Phase 81 plan 02: GI-05, a non-fetched cited digest must equal its base record's (D81-02;
# R81-P2, "Refuse; amend the leg (Recommended)")
# ---------------------------------------------------------------------------------------------


def _first_non_workflow_citation(
    package: dict, manifest: dict, fixture_manifest: dict
) -> tuple[str, str] | None:
    """The first cited (control, record), in manifest control order, of a non-workflow record."""
    slots = {r["evidence_record_id"]: r["slot_id"] for r in fixture_manifest["records"]}
    controls = {control["control_id"]: control for control in package["controls"]}
    for control_id in manifest["control_ids"]:
        for entry in controls[control_id]["cited_records"]:
            record_id = entry["evidence_record_id"]
            if record_id in slots and slots[record_id] not in retained.WORKFLOW_SLOTS:
                return control_id, record_id
    return None


def _digest_changed(package: dict, control_id: str, record_id: str) -> tuple[dict, str, str]:
    """A deep copy of `package` with one cited digest changed by one character."""
    planted = copy.deepcopy(package)
    entry = _cited_entry(planted, control_id, record_id)
    original = entry["content_sha256"]
    entry["content_sha256"] = _one_character_changed(original)
    assert planted != package
    return planted, original, entry["content_sha256"]


def test_a_non_fetched_cited_digest_that_differs_from_the_base_is_refused(
    plain: runs.RunRecords, retained_replay: runs.RunRecords
) -> None:
    package, manifest, fixture_manifest = _parts(plain)
    assert manifest["retained_set_sha256"] is None
    assert labels.evidence_origins(package, manifest, fixture_manifest)
    planted, original, changed = _digest_changed(package, "EMS-CTRL-033", "EV-0017")
    arguments = (planted, manifest, fixture_manifest)
    assert _code_of(labels.evidence_origins, *arguments) == labels.ORIGIN_RECORD_UNKNOWN
    refused = _refusal_of(labels.evidence_origins, *arguments)
    assert "EV-0017" in str(refused)
    assert original not in str(refused) and changed not in str(refused)
    r_package, r_manifest, r_fixture = _parts(retained_replay)
    assert labels.evidence_origins(r_package, r_manifest, r_fixture)
    assert labels.evidence_origins(r_package, r_manifest, r_fixture, _retained_set(retained_replay))
    found = _first_non_workflow_citation(r_package, r_manifest, r_fixture)
    assert found is not None
    control_id, record_id = found
    r_planted, r_original, r_changed = _digest_changed(r_package, control_id, record_id)
    r_arguments = (r_planted, r_manifest, r_fixture)
    assert _code_of(labels.evidence_origins, *r_arguments) == labels.ORIGIN_RECORD_UNKNOWN
    refused = _refusal_of(labels.evidence_origins, *r_arguments)
    assert record_id in str(refused)
    assert r_original not in str(refused) and r_changed not in str(refused)
    text = "caf" + chr(233)
    assert labels.content_digest({"content_text": text}) == (
        hashlib.sha256(text.encode("utf-8")).hexdigest()
    )


def test_the_non_fetched_digest_rule_is_load_bearing(
    plain: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    package, manifest, fixture_manifest = _parts(plain)
    planted, _original, _changed = _digest_changed(package, "EMS-CTRL-033", "EV-0017")
    arguments = (planted, manifest, fixture_manifest)
    assert _code_of(labels.evidence_origins, *arguments) == labels.ORIGIN_RECORD_UNKNOWN

    def stand_in(record: dict | None, cited_sha256: str) -> bool:
        return False

    monkeypatch.setattr(labels, "_non_fetched_digest_differs", stand_in)
    disarmed = labels.evidence_origins(*arguments)
    assert disarmed["EMS-CTRL-033"] == labels.ORIGIN_SYNTHETIC
    monkeypatch.undo()
    assert _code_of(labels.evidence_origins, *arguments) == labels.ORIGIN_RECORD_UNKNOWN
