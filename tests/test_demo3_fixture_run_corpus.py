"""Phase 37 plan 02: the two committed fixture manifests are pinned (D37-04, R37-P4, D37-09).

Every planted control lives under `tmp_path`. Nothing is written under `tests/fixtures/`,
`tests/demo3_run_fixtures/` or `docs/`. Nothing here is a developer ruling.
"""

from __future__ import annotations

import copy
import hashlib
import json
import shutil
from pathlib import Path

import demo2_fixture_corpus as corpus
import demo3_criteria_builder as criteria_builder
import demo3_fixture_content as content
import demo3_fixture_run_corpus as fixtures
import demo3_fixture_run_hygiene as hygiene
import test_demo2_fixture_sweep as sweep

import hayes_verify.demo3_control_collectors as collectors

CLEAN_PATH = fixtures.CLEAN_DIRECTORY / fixtures.MANIFEST_NAME
MISMATCH_PATH = fixtures.MISMATCH_DIRECTORY / fixtures.MANIFEST_NAME
FIXTURE_INSTANT = "2026-10-05T00:00:00Z"
DESIGN_SLOT_IDS = frozenset(
    slot.lower() for slots in collectors.CONTROL_SLOTS.values() for slot, _shape in slots
)


def _committed(path: Path) -> dict:
    return json.loads(path.read_bytes().decode("utf-8"))


def _by_slot(manifest: dict) -> dict[str, dict]:
    return {entry["slot_id"]: entry for entry in manifest["records"]}


def _encoded(entry: dict) -> bytes:
    return entry["content_text"].encode("utf-8")


def _slots_named(source: str) -> set[str]:
    segments = source.split("fixture:", 1)[-1].lower().split("/")
    return set(segments) & DESIGN_SLOT_IDS


def _source_problems(records: list[dict]) -> list[str]:
    problems = []
    for entry in records:
        named = _slots_named(entry["source"])
        if named != {entry["slot_id"].lower()}:
            problems.append(f"{entry['evidence_record_id']}: names {sorted(named)}")
    return problems


def _copy_fixture_root(destination: Path) -> Path:
    root = destination / "demo3_run_fixtures"
    shutil.copytree(fixtures.FIXTURE_ROOT, root)
    return root


def _rulesets_text(include: str) -> str:
    document = [
        {
            "id": 1,
            "target": "branch",
            "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
        },
        {
            "id": 2,
            "target": "tag",
            "conditions": {"ref_name": {"include": [include], "exclude": []}},
        },
    ]
    return json.dumps(document, sort_keys=True)


WORKFLOW_TEXT = "name: fixture\non: push\njobs:\n  build:\n    runs-on: fixture-runner\n"


def test_the_committed_manifests_equal_a_fresh_build() -> None:
    clean_bytes = CLEAN_PATH.read_bytes()
    mismatch_bytes = MISMATCH_PATH.read_bytes()
    assert clean_bytes == fixtures.canonical_bytes(fixtures.build_clean_manifest())
    assert mismatch_bytes == fixtures.canonical_bytes(fixtures.build_mismatch_manifest())
    assert b"\r" not in clean_bytes
    assert b"\r" not in mismatch_bytes
    flipped = copy.deepcopy(fixtures.build_clean_manifest())
    flipped["records"][0]["content_text"] += " "
    assert fixtures.canonical_bytes(flipped) != clean_bytes


def test_the_clean_manifest_differs_from_the_phase_36_content_in_exactly_the_two_ruled_slots() -> (
    None
):
    differing = {
        slot
        for slot, entry in _by_slot(_committed(CLEAN_PATH)).items()
        if _encoded(entry) != content.CLEAN_CONTENT[slot]
    }
    assert differing == set(fixtures.RULED_SLOTS)


def test_the_two_ruled_slots_carry_the_ruled_values() -> None:
    ruled = criteria_builder.load_ruled_criteria()
    tag_pattern = ruled["EMS-CTRL-013"]["ruled_values"]["TAG_PATTERN"]
    scanner = ruled["EMS-CTRL-042"]["ruled_values"]["PATTERN"]
    assert (tag_pattern, scanner) == ("refs/tags/*", "checkov")
    by_slot = _by_slot(_committed(CLEAN_PATH))
    rulesets = json.loads(by_slot["S013_RULESETS"]["content_text"])
    targets = {item["target"]: item for item in rulesets}
    assert targets["tag"]["conditions"]["ref_name"]["include"] == [tag_pattern]
    assert targets["branch"]["conditions"]["ref_name"]["include"] == ["~DEFAULT_BRANCH"]
    assert by_slot["S013_RULESETS"]["content_text"] == _rulesets_text(tag_pattern)
    workflow = by_slot["S042_WORKFLOW_BLOB"]["content_text"]
    assert scanner in workflow
    assert workflow == WORKFLOW_TEXT + "    steps:\n      - run: " + scanner + "\n"


def test_the_supplied_entries_equal_the_recorded_phase_35_artifacts() -> None:
    manifest = _committed(CLEAN_PATH)
    assert manifest["fixture_marker"] == corpus.FIXTURE_MARKER
    assert len(manifest["supplied"]) == 4
    seen = set()
    for entry in manifest["supplied"]:
        cls = entry["evidence_source_class"]
        seen.add(cls)
        recorded = corpus.sidecar(cls)
        assert "fixture_marker" not in entry
        for key, value in recorded.items():
            if key in ("evidence_record_id", "fixture_marker"):
                continue
            assert entry[key] == value, (cls, key)
        assert entry["evidence_record_id"] == content.RECORD_ID_BY_SLOT[entry["slot_id"]]
        assert set(entry) == (set(recorded) - {"fixture_marker"}) | {"artifact_text"}
        assert entry["artifact_text"].encode("utf-8") == corpus.artifact_bytes(cls)
        digest = hashlib.sha256(entry["artifact_text"].encode("utf-8")).hexdigest()
        assert digest == entry["supplied_digest"]
    assert seen == set(corpus.CLASS_DIRECTORIES)


def test_the_manifest_records_equal_the_records_phase_36_acquisition_accepts() -> None:
    manifest = _committed(CLEAN_PATH)
    overrides = {slot: _encoded(_by_slot(manifest)[slot]) for slot in fixtures.RULED_SLOTS}
    case = content.build_case(
        content_overrides=overrides, criteria=criteria_builder.load_ruled_criteria()
    )
    classes = case["acquisition_output"]["classes"]
    assert {cls: item["status"] for cls, item in classes.items()} == dict.fromkeys(
        content.CLASSES, "ACQUIRED"
    )
    accepted = {
        record["evidence_record_id"]: record
        for item in classes.values()
        for record in item["records"]
    }
    assert len(accepted) == 24
    entries = manifest["records"] + manifest["supplied"]
    assert {entry["evidence_record_id"] for entry in entries} == set(accepted)
    for entry in manifest["records"]:
        record = accepted[entry["evidence_record_id"]]
        digest = hashlib.sha256(_encoded(entry)).hexdigest()
        assert record["content_sha256"] == digest
        assert record["acquisition_method"] == entry["acquisition_method"]
    for entry in entries:
        record = accepted[entry["evidence_record_id"]]
        assert record["evidence_source_class"] == entry["evidence_source_class"]
        assert record["source"] == entry["source"]
        assert record["recorded_at_utc"] == entry["recorded_at_utc"]
    for entry in manifest["supplied"]:
        record = accepted[entry["evidence_record_id"]]
        assert record["content_sha256"] == entry["supplied_digest"]


def test_the_mismatch_manifest_differs_in_exactly_the_three_pinned_slots() -> None:
    clean = _committed(CLEAN_PATH)
    mismatch = _committed(MISMATCH_PATH)
    clean_slots = _by_slot(clean)
    mismatch_slots = _by_slot(mismatch)
    assert set(clean_slots) == set(mismatch_slots)
    differing = {s for s in clean_slots if clean_slots[s] != mismatch_slots[s]}
    assert differing == set(fixtures.MISMATCH_SLOTS)
    assert mismatch["supplied"] == clean["supplied"]
    assert mismatch["target"] == clean["target"]
    assert mismatch["minimum_counts"] == clean["minimum_counts"]
    assert mismatch["fixture_marker"] == clean["fixture_marker"]
    assert (clean["fixture_id"], mismatch["fixture_id"]) == (
        "DEMO3_FIXTURE_RUN_CLEAN",
        "DEMO3_FIXTURE_RUN_MISMATCH",
    )
    assert {k for k in clean if clean[k] != mismatch[k]} == {"fixture_id", "records"}
    branch = json.dumps({"enforce_admins": {"enabled": False}}, sort_keys=True)
    assert mismatch_slots["S009_BRANCH_PROTECTION"]["content_text"] == branch
    expected_rulesets = _rulesets_text("refs/tags/release-*")
    assert mismatch_slots["S013_RULESETS"]["content_text"] == expected_rulesets
    assert mismatch_slots["S042_WORKFLOW_BLOB"]["content_text"] == WORKFLOW_TEXT
    assert "steps" not in WORKFLOW_TEXT
    for slot in differing:
        for key in ("evidence_record_id", "source", "slot_id", "recorded_at_utc"):
            assert mismatch_slots[slot][key] == clean_slots[slot][key]


def test_every_plain_source_names_exactly_one_design_slot() -> None:
    manifest = _committed(CLEAN_PATH)
    assert len(manifest["records"]) == 20
    assert _source_problems(manifest["records"]) == []
    assert _source_problems(_committed(MISMATCH_PATH)["records"]) == []
    two_slots = "fixture:synthetic/s009_branch_protection/s010_branch_protection"
    two = dict(manifest["records"][0], source=two_slots)
    zero = dict(manifest["records"][0], source="fixture:synthetic/not_a_slot/EV-0001")
    assert len(_source_problems([two])) == 1
    assert len(_source_problems([zero])) == 1


def test_the_new_fixture_root_passes_the_fixture_sweep(tmp_path: Path) -> None:
    assert sweep.fixture_sweep_problems(fixtures.FIXTURE_ROOT) == []
    assert sweep.FIXTURE_TREE not in fixtures.FIXTURE_ROOT.parents
    assert sweep.fixture_sweep_census(sweep.FIXTURE_TREE) == sweep.EXPECTED_CENSUS
    root = _copy_fixture_root(tmp_path / "no_marker")
    path = root / "clean" / fixtures.MANIFEST_NAME
    document = _committed(path)
    del document["fixture_marker"]
    path.write_bytes(fixtures.canonical_bytes(document))
    assert sweep.fixture_sweep_problems(root) == [
        "clean/manifest.json: EMS-class fixture lacks the marker"
    ]
    root = _copy_fixture_root(tmp_path / "ems_issuer")
    path = root / "mismatch" / fixtures.MANIFEST_NAME
    document = _committed(path)
    document["supplied"][0]["provenance"]["issuer"] = sweep.EMS_ISSUER
    path.write_bytes(fixtures.canonical_bytes(document))
    assert sweep.fixture_sweep_problems(root) == [
        f"mismatch/manifest.json: issuer is {sweep.EMS_ISSUER}"
    ]


def _planted_hygiene_files(directory: Path) -> dict[str, Path]:
    directory.mkdir(parents=True, exist_ok=True)
    texts = {
        "discovery": "applicability" + "_state\n",
        "bare_word": "a sup" + "ported thing\n",
        "hayes_value": "HAYES_HYPO" + "THETICAL_X\n",
        "synthetic": hygiene.SYNTHETIC_PREFIX + "TAG\n",
    }
    paths = {}
    for name, text in texts.items():
        paths[name] = directory / f"{name}.txt"
        paths[name].write_bytes(text.encode("utf-8"))
    return paths


def test_no_synthetic_or_hayes_ems_value_in_the_new_fixtures(tmp_path: Path) -> None:
    assert hygiene.hygiene_problems([CLEAN_PATH, MISMATCH_PATH]) == []
    for name, path in _planted_hygiene_files(tmp_path).items():
        problems = hygiene.hygiene_problems([path])
        assert len(problems) == 1, (name, problems)
        assert path.name in problems[0] or path.as_posix() in problems[0]


def test_the_hygiene_helper_is_load_bearing(tmp_path: Path, monkeypatch) -> None:
    planted = _planted_hygiene_files(tmp_path)["synthetic"]
    armed = hygiene.hygiene_problems([planted]) != []
    monkeypatch.setattr(hygiene, "SYNTHETIC_PREFIX", "ZZ" + "_NOT_PRESENT_")
    disarmed = hygiene.hygiene_problems([planted]) != []
    monkeypatch.undo()
    restored = hygiene.hygiene_problems([planted]) != []
    print("hygiene leg (reported, not reported, reported):", armed, disarmed, restored)
    assert (armed, disarmed, restored) == (True, False, True)


def test_the_corpus_digest_ignores_line_endings(tmp_path: Path) -> None:
    for name, path in (("clean", CLEAN_PATH), ("mismatch", MISMATCH_PATH)):
        committed = _committed(path)
        crlf = tmp_path / name
        crlf.mkdir()
        lf_bytes = path.read_bytes().replace(b"\r\n", b"\n")
        (crlf / fixtures.MANIFEST_NAME).write_bytes(lf_bytes.replace(b"\n", b"\r\n"))
        reread = fixtures.load_manifest(crlf)
        assert fixtures.corpus_sha256(reread) == fixtures.corpus_sha256(committed)
        raw = hashlib.sha256((crlf / fixtures.MANIFEST_NAME).read_bytes()).hexdigest()
        assert raw != hashlib.sha256(fixtures.canonical_bytes(committed)).hexdigest()


def test_every_fixture_instant_is_the_fixture_constant() -> None:
    def instants(node: object) -> list[str]:
        found: list[str] = []
        if isinstance(node, dict):
            for key, value in node.items():
                if key.endswith("_at_utc") and isinstance(value, str):
                    found.append(value)
                found.extend(instants(value))
        elif isinstance(node, list):
            for item in node:
                found.extend(instants(item))
        return found

    for path in (CLEAN_PATH, MISMATCH_PATH):
        found = instants(_committed(path))
        assert len(found) == 24
        assert set(found) == {FIXTURE_INSTANT}


def test_the_tree_state_helper_reports_an_added_changed_and_removed_file(
    tmp_path: Path, monkeypatch
) -> None:
    root = tmp_path / "tree"
    (root / "inner").mkdir(parents=True)
    kept = root / "inner" / "kept.bin"
    kept.write_bytes(b"abc")
    first = hygiene.tree_state(root)
    assert hygiene.tree_state(root) == first
    added = root / "added.bin"
    added.write_bytes(b"x")
    assert hygiene.tree_state(root) != first
    added.unlink()
    assert hygiene.tree_state(root) == first
    kept.write_bytes(b"abd")
    changed = hygiene.tree_state(root)
    assert changed != first
    kept.write_bytes(b"abc")
    kept.unlink()
    assert hygiene.tree_state(root) not in (first, changed)
    kept.write_bytes(b"abc")
    assert hygiene.tree_state(root) == first
    assert hygiene.real_evidence_state() == hygiene.real_evidence_state()
    monkeypatch.setattr(hygiene, "tree_state", lambda _root: ())
    disarmed_before = hygiene.tree_state(root)
    kept.write_bytes(b"abd")
    disarmed_after = hygiene.tree_state(root)
    assert disarmed_before == disarmed_after
    monkeypatch.undo()
    assert hygiene.tree_state(root) != first
    assert hygiene.tree_state(root) == changed
