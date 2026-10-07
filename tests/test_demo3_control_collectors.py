"""Phase 36 plan 03: the collectors bind every observed byte to its Phase 35 digest (R36-P1).

The collectors verify each injected byte string against the Phase 35 record and observation
digests before any byte is read, select content by slot id, read only Phase 35 schema fields,
never parse or decode the four opaque supplied artifacts (D35-05, D36-16), and never raise.
Nothing here is a developer ruling, and no value here is a proposal for the D36-01 checkpoint.
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import ClassVar

import demo2_fixture_corpus as corpus
import demo3_fixture_content as fx
import demo3_synthetic_criteria as sc
import pytest

import hayes_verify.demo3_control_collectors as collectors

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA = json.loads((REPO_ROOT / "docs" / "demo3" / "ACQUISITION_OUTPUT.schema.json").read_bytes())
SUPPLIED_CONTROLS = ("EMS-CTRL-030", "EMS-CTRL-052", "EMS-CTRL-062", "EMS-CTRL-075")
WORKFLOW_042 = (
    "name: fixture\non: push\njobs:\n  build:\n    runs-on: fixture-runner\n"
    "    steps:\n      - run: " + sc.SYNTHETIC_ONLY_SCANNER_TOKEN + "\n"
)
# The pre-registered fact each collector reads from the clean case (36-02 module contract).
EXPECTED_FACTS = {
    "EMS-CTRL-009": True,
    "EMS-CTRL-010": 2,
    "EMS-CTRL-011": True,
    "EMS-CTRL-012": True,
    "EMS-CTRL-013": [sc.SYNTHETIC_ONLY_TAG_PATTERN],
    "EMS-CTRL-014": [1] * 25,
    "EMS-CTRL-015": True,
    "EMS-CTRL-017": True,
    "EMS-CTRL-018": "enabled",
    "EMS-CTRL-019": 204,
    "EMS-CTRL-020": "MIT",
    "EMS-CTRL-021": [{"name": "fixture-package"}],
    "EMS-CTRL-022": "enabled",
    "EMS-CTRL-030": None,
    "EMS-CTRL-033": None,
    "EMS-CTRL-039": [2, 2],
    "EMS-CTRL-042": WORKFLOW_042,
    "EMS-CTRL-052": None,
    "EMS-CTRL-062": None,
    "EMS-CTRL-075": None,
    "EMS-CTRL-079": [{"name": "README"}, {"name": "SECURITY"}],
}
FIELD_READ_CONTROLS = (
    "EMS-CTRL-009",
    "EMS-CTRL-010",
    "EMS-CTRL-012",
    "EMS-CTRL-013",
    "EMS-CTRL-014",
    "EMS-CTRL-015",
    "EMS-CTRL-018",
    "EMS-CTRL-019",
    "EMS-CTRL-022",
    "EMS-CTRL-039",
)


def _bundle(case: dict, control_id: str) -> dict:
    return collectors.collect_control_evidence(
        control_id, case["acquisition_output"], case["observed_content"]
    )


def _bundles(case: dict) -> dict:
    return {control_id: _bundle(case, control_id) for control_id in fx.CONTROL_IDS}


def _control_of(slot_id: str) -> str:
    return next(c for c in fx.CONTROL_IDS if slot_id in fx.SLOTS_BY_CONTROL[c])


def _flip_last_byte(data: bytes) -> bytes:
    return data[:-1] + bytes([data[-1] ^ 1])


def _slot_problems(bundle: dict) -> dict:
    return {slot["slot_id"]: slot["problems"] for slot in bundle["slots"]}


# ---------------------------------------------------------------------------------------------
# Recording mapping: every key read, with the schema level it was read at
# ---------------------------------------------------------------------------------------------

_CLASS_PROPS = SCHEMA["properties"]["classes"]["properties"]
DECLARED = {
    "output": set(SCHEMA["properties"]),
    "classes": set(_CLASS_PROPS),
    "class": {key for entry in _CLASS_PROPS.values() for key in entry["properties"]},
    "record": set(SCHEMA["$defs"]["evidence_record"]["properties"]),
    "observation": set(
        _CLASS_PROPS["EMS_REPOSITORY_EVIDENCE"]["properties"]["observations"]["items"][
            "properties"
        ]
    ),
}


def _child_level(level: str, key: object) -> str:
    if level == "output":
        return "classes" if key == "classes" else "other"
    if level == "classes":
        return "class"
    if level == "class":
        return {"records": "record", "observations": "observation"}.get(key, "other")
    return "other"


def _wrap(value: object, level: str, reads: list) -> object:
    if isinstance(value, dict):
        return RecordingMapping(value, level, reads)
    if isinstance(value, (list, tuple)):
        return type(value)(_wrap(item, level, reads) for item in value)
    return value


class RecordingMapping(dict):
    """A dict that records every key read through it as `(level, key)`."""

    def __init__(self, source: dict, level: str, reads: list) -> None:
        super().__init__(
            {key: _wrap(item, _child_level(level, key), reads) for key, item in source.items()}
        )
        self.level = level
        self.reads = reads

    def _names(self) -> list:
        return list(dict.keys(self))

    def __getitem__(self, key):
        self.reads.append((self.level, key))
        return super().__getitem__(key)

    def get(self, key, default=None):
        self.reads.append((self.level, key))
        return super().get(key, default)

    def __contains__(self, key):
        self.reads.append((self.level, key))
        return super().__contains__(key)

    def __iter__(self):
        self.reads.extend((self.level, key) for key in self._names())
        return super().__iter__()

    def keys(self):
        self.reads.extend((self.level, key) for key in self._names())
        return super().keys()

    def values(self):
        self.reads.extend((self.level, key) for key in self._names())
        return super().values()

    def items(self):
        self.reads.extend((self.level, key) for key in self._names())
        return super().items()


def undeclared_reads(reads: list) -> list:
    """Every `(level, key)` read that is not a declared Phase 35 schema property at its level."""
    found = {(level, key) for level, key in reads if key not in DECLARED.get(level, set())}
    return sorted(found, key=repr)


class Watched(bytes):
    """A byte string that records every `decode` call."""

    calls: ClassVar[list] = []

    def decode(self, *args, **kwargs):
        Watched.calls.append(args)
        return super().decode(*args, **kwargs)


class JsonRecorder:
    """Stands in for the `json` module of the collectors and records every `loads`."""

    def __init__(self) -> None:
        self.loads_calls = 0

    def loads(self, data, *args, **kwargs):
        self.loads_calls += 1
        return json.loads(data, *args, **kwargs)


# ---------------------------------------------------------------------------------------------
# Verification against the Phase 35 digests
# ---------------------------------------------------------------------------------------------


def test_the_injected_content_is_verified_against_the_phase_35_digest() -> None:
    bundles = _bundles(fx.clean_case())
    slot_ids = {slot["slot_id"] for bundle in bundles.values() for slot in bundle["slots"]}
    assert slot_ids == set(fx.SLOT_ORDER) and len(slot_ids) == 24
    assert all(bundle["problems"] == [] for bundle in bundles.values())
    assert all(bundle["class_status"] == "ACQUIRED" for bundle in bundles.values())

    for evidence_class in fx.CLASSES:
        slot_id = next(s for s in fx.SLOT_ORDER if fx.CLASS_BY_SLOT[s] == evidence_class)
        case = fx.clean_case()
        entry = case["observed_content"][fx.RECORD_ID_BY_SLOT[slot_id]]
        entry["content"] = _flip_last_byte(entry["content"])
        changed = _bundles(case)
        reported = {
            (control_id, slot["slot_id"])
            for control_id, bundle in changed.items()
            for slot in bundle["slots"]
            if "CONTENT_DIGEST_MISMATCH" in slot["problems"]
        }
        assert reported == {(_control_of(slot_id), slot_id)}, evidence_class
        assert changed[_control_of(slot_id)]["observed"] is None


def test_unbound_content_is_reported() -> None:
    clean_bundles = _bundles(fx.clean_case())

    case = fx.clean_case()
    case["observed_content"]["EV-0999"] = {"slot_id": "S009_BRANCH_PROTECTION", "content": b"x"}
    bundles = _bundles(case)
    assert "CONTENT_RECORD_UNKNOWN" in bundles["EMS-CTRL-009"]["problems"]
    assert bundles["EMS-CTRL-009"]["observed"] is None
    for control_id in fx.CONTROL_IDS:
        if control_id != "EMS-CTRL-009":
            assert bundles[control_id] == clean_bundles[control_id], control_id

    case = fx.clean_case()
    entry = case["acquisition_output"]["classes"]["EMS_REPOSITORY_EVIDENCE"]
    record_id = fx.RECORD_ID_BY_SLOT["S010_BRANCH_PROTECTION"]
    for record in entry["records"]:
        if record["evidence_record_id"] == record_id:
            record["content_sha256"] = hashlib.sha256(b"a different digest").hexdigest()
    bundles = _bundles(case)
    assert _slot_problems(bundles["EMS-CTRL-010"]) == {
        "S010_BRANCH_PROTECTION": ["RECORD_OBSERVATION_DIGEST_MISMATCH"]
    }
    assert bundles["EMS-CTRL-010"]["observed"] is None
    for control_id in fx.CONTROL_IDS:
        if control_id != "EMS-CTRL-010":
            assert bundles[control_id] == clean_bundles[control_id], control_id


def test_content_is_selected_by_slot_id() -> None:
    clean_bundles = _bundles(fx.clean_case())
    for control_id in ("EMS-CTRL-009", "EMS-CTRL-010", "EMS-CTRL-012"):
        slot_id = fx.SLOTS_BY_CONTROL[control_id][0]
        bundle = clean_bundles[control_id]
        assert [slot["slot_id"] for slot in bundle["slots"]] == [slot_id]
        assert bundle["slots"][0]["record_ids"] == [fx.RECORD_ID_BY_SLOT[slot_id]]
        assert bundle["evidence_record_ids"] == [fx.RECORD_ID_BY_SLOT[slot_id]]

    case = fx.clean_case()
    case["observed_content"]["EV-0101"] = {"slot_id": "S999_NOT_A_DESIGN_SLOT", "content": b"x"}
    assert _bundles(case) == clean_bundles

    case = fx.clean_case()
    moved = fx.RECORD_ID_BY_SLOT["S010_BRANCH_PROTECTION"]
    case["observed_content"][moved]["slot_id"] = "S012_BRANCH_PROTECTION"
    bundles = _bundles(case)
    assert bundles["EMS-CTRL-010"]["slots"][0]["record_ids"] == []
    assert moved not in bundles["EMS-CTRL-010"]["evidence_record_ids"]
    assert "SLOT_CONTENT_ABSENT" in bundles["EMS-CTRL-010"]["problems"]
    for control_id in fx.CONTROL_IDS:
        if control_id not in ("EMS-CTRL-010", "EMS-CTRL-012"):
            assert bundles[control_id] == clean_bundles[control_id], control_id


def test_supplied_artifact_bytes_are_hashed_but_never_parsed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    opaque = {cls: b"\xff\xfe{not json, not text " + cls.encode("ascii") for cls in fx.SUPPLIED}
    real_sidecar = corpus.sidecar

    def artifact_bytes(cls: str) -> bytes:
        return opaque[cls]

    def sidecar(cls: str) -> dict:
        document = dict(real_sidecar(cls))
        document["supplied_digest"] = hashlib.sha256(opaque[cls]).hexdigest()
        return document

    monkeypatch.setattr(corpus, "artifact_bytes", artifact_bytes)
    monkeypatch.setattr(corpus, "sidecar", sidecar)
    case = fx.clean_case()
    monkeypatch.undo()
    supplied_slots = [s for s in fx.SLOT_ORDER if fx.CLASS_BY_SLOT[s] in fx.SUPPLIED]
    assert len(supplied_slots) == 4
    for slot_id in supplied_slots:
        entry = case["observed_content"][fx.RECORD_ID_BY_SLOT[slot_id]]
        assert entry["content"] in opaque.values()
        with pytest.raises(UnicodeDecodeError):
            entry["content"].decode("utf-8")
        entry["content"] = Watched(entry["content"])

    recorder = JsonRecorder()
    monkeypatch.setattr(collectors, "json", recorder)
    Watched.calls = []
    bundles = {control_id: _bundle(case, control_id) for control_id in SUPPLIED_CONTROLS}
    assert recorder.loads_calls == 0 and Watched.calls == []
    for control_id, bundle in bundles.items():
        assert bundle["observed"] is None, control_id
        assert bundle["problems"] == [], control_id
        assert bundle["class_status"] == "ACQUIRED"
        assert bundle["slots"][0]["has_content"] is True

    # Positive control: the recorder does see a parse of verified published-shape bytes.
    _bundle(case, "EMS-CTRL-009")
    assert recorder.loads_calls == 1

    # The supplied bytes are hashed: one changed byte is a digest mismatch.
    changed = copy.deepcopy(case)
    record_id = fx.RECORD_ID_BY_SLOT[fx.SLOTS_BY_CONTROL["EMS-CTRL-030"][0]]
    changed["observed_content"][record_id]["content"] = _flip_last_byte(
        bytes(case["observed_content"][record_id]["content"])
    )
    assert "CONTENT_DIGEST_MISMATCH" in _bundle(changed, "EMS-CTRL-030")["problems"]


# ---------------------------------------------------------------------------------------------
# What each collector reads
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("control_id", fx.CONTROL_IDS)
def test_each_collector_extracts_its_read_fact(control_id: str) -> None:
    assert len(EXPECTED_FACTS) == 21 and set(EXPECTED_FACTS) == set(fx.CONTROL_IDS)
    case = fx.clean_case()
    bundle = _bundle(case, control_id)
    expected = EXPECTED_FACTS[control_id]
    assert bundle["observed"] == expected
    assert type(bundle["observed"]) is type(expected)
    every = collectors.collect_every_control(case["acquisition_output"], case["observed_content"])
    assert every[control_id] == bundle


def test_a_published_shape_slot_that_is_not_json_is_reported() -> None:
    controls = [c for c in fx.CONTROL_IDS if fx.CONSTRUCTIONS[(c, "malformed")] == "content"]
    assert len(controls) == 14
    for control_id in controls:
        shapes = fx.SHAPE_BY_SLOT
        published = [
            s for s in fx.SLOTS_BY_CONTROL[control_id] if shapes[s] == "PUBLISHED_API_SHAPE"
        ]
        first = published[0]
        bundle = _bundle(fx.degraded_case(control_id, "malformed"), control_id)
        problems = _slot_problems(bundle)
        assert problems.pop(first) == ["CONTENT_NOT_JSON"], control_id
        assert all(value == [] for value in problems.values()), control_id
        assert bundle["observed"] is None, control_id
    text = _bundle(fx.degraded_case("EMS-CTRL-042", "malformed"), "EMS-CTRL-042")
    assert _slot_problems(text) == {"S042_WORKFLOW_BLOB": ["CONTENT_NOT_TEXT"]}
    assert text["observed"] is None


def test_an_absent_read_path_is_reported_for_field_reads_and_none_for_presence_reads() -> None:
    for control_id in FIELD_READ_CONTROLS:
        slot_id = fx.SLOTS_BY_CONTROL[control_id][0]
        case = fx.build_case(content_overrides={slot_id: b"{}"})
        bundle = _bundle(case, control_id)
        assert _slot_problems(bundle)[slot_id] == ["READ_PATH_ABSENT"], control_id
        assert bundle["observed"] is None, control_id
    for control_id in ("EMS-CTRL-020", "EMS-CTRL-021"):
        slot_id = fx.SLOTS_BY_CONTROL[control_id][0]
        bundle = _bundle(fx.build_case(content_overrides={slot_id: b"{}"}), control_id)
        assert bundle["observed"] is None, control_id
        assert bundle["problems"] == [], control_id


def test_the_class_status_passes_through_unchanged() -> None:
    assert {b["class_status"] for b in _bundles(fx.clean_case()).values()} == {"ACQUIRED"}
    seen: set[str] = set()
    for (control_id, kind), status in fx.EXPECTED_STATUS.items():
        if status is None:
            continue
        bundle = _bundle(fx.degraded_case(control_id, kind), control_id)
        assert bundle["class_status"] == status, (control_id, kind)
        seen.add(status)
    assert seen == {
        "SOURCE_UNAVAILABLE",
        "EVIDENCE_RECORD_MALFORMED",
        "EVIDENCE_SUPPLIED_METADATA_MALFORMED",
        "ACQUISITION_INCOMPLETE",
    }


def test_collectors_read_only_phase_35_schema_fields() -> None:
    reads: list = []
    cases = [fx.clean_case()] + [
        fx.degraded_case(control_id, kind)
        for control_id in fx.CONTROL_IDS
        for kind in fx.DEGRADED_KINDS
    ]
    for case in cases:
        wrapped = _wrap(case["acquisition_output"], "output", reads)
        every = collectors.collect_every_control(wrapped, case["observed_content"])
        assert every == collectors.collect_every_control(
            case["acquisition_output"], case["observed_content"]
        )
    assert {
        ("output", "classes"),
        ("class", "status"),
        ("class", "records"),
        ("class", "observations"),
        ("record", "evidence_record_id"),
        ("record", "content_sha256"),
        ("observation", "evidence_record_id"),
        ("observation", "content_sha256"),
    } <= set(reads)
    assert undeclared_reads(reads) == []

    planted: list = []
    wrapped = _wrap(fx.clean_case()["acquisition_output"], "output", planted)
    entry = wrapped["classes"]["EMS_REPOSITORY_EVIDENCE"]
    entry.get("not_a_phase_35_field")
    entry["records"][0].get("not_a_record_field")
    wrapped.get("not_a_top_level_field")
    assert undeclared_reads(planted) == sorted(
        [
            ("class", "not_a_phase_35_field"),
            ("record", "not_a_record_field"),
            ("output", "not_a_top_level_field"),
        ],
        key=repr,
    )


def test_one_class_absence_never_bleeds_into_another_controls_bundle() -> None:
    clean_bundles = _bundles(fx.clean_case())
    for evidence_class in fx.CLASSES:
        affected = [c for c in fx.CONTROL_IDS if fx.CLASS_BY_CONTROL[c] == evidence_class]
        unavailable = _bundles(
            fx.build_case(status_overrides={evidence_class: "SOURCE_UNAVAILABLE"})
        )
        removed = fx.clean_case()
        del removed["acquisition_output"]["classes"][evidence_class]
        absent = _bundles(removed)
        for control_id in fx.CONTROL_IDS:
            if control_id in affected:
                assert unavailable[control_id]["class_status"] == "SOURCE_UNAVAILABLE"
                assert unavailable[control_id]["observed"] is None
                assert absent[control_id]["problems"] == ["CLASS_ENTRY_ABSENT"]
            else:
                assert unavailable[control_id] == clean_bundles[control_id], control_id
                assert absent[control_id] == clean_bundles[control_id], control_id
    for control_id in ("EMS-CTRL-009", "EMS-CTRL-030", "EMS-CTRL-042"):
        missing = _bundles(fx.degraded_case(control_id, "missing"))
        for other in fx.CONTROL_IDS:
            if other != control_id:
                assert missing[other] == clean_bundles[other], (control_id, other)


def test_collectors_never_raise_on_hostile_input() -> None:
    clean = fx.clean_case()
    outputs = (
        None,
        [],
        "text",
        7,
        {},
        {"classes": None},
        {"classes": []},
        {"classes": {"EMS_REPOSITORY_EVIDENCE": 3}},
        {"classes": {"EMS_REPOSITORY_EVIDENCE": {"status": 7, "records": "x", "observations": 5}}},
        {
            "classes": {
                "EMS_REPOSITORY_EVIDENCE": {
                    "status": "ACQUIRED",
                    "records": [
                        None,
                        3,
                        {"evidence_record_id": 5},
                        {"evidence_record_id": "EV-0001"},
                    ],
                    "observations": [{"evidence_record_id": "EV-0001", "content_sha256": 5}],
                }
            }
        },
    )
    contents = (
        clean["observed_content"],
        {},
        {"EV-0001": 3},
        {"EV-0001": {"slot_id": 3, "content": b""}},
        {"EV-0001": {"slot_id": "S009_BRANCH_PROTECTION", "content": "not bytes"}},
        {5: {"slot_id": "S009_BRANCH_PROTECTION", "content": b"x"}},
    )
    malformed_contents = (None, [], "text", 7, {"EV-0001": 3})
    for output in outputs:
        for content in (*contents, *malformed_contents):
            for control_id in (*fx.CONTROL_IDS, None, 5, [], "EMS-CTRL-000"):
                bundle = collectors.collect_control_evidence(control_id, output, content)
                assert isinstance(bundle, dict) and isinstance(bundle["problems"], list)
                if not isinstance(output, dict) or not output.get("classes"):
                    assert bundle["observed"] is None
                assert set(bundle["problems"]) <= set(collectors.COLLECTOR_PROBLEMS)
            every = collectors.collect_every_control(output, content)
            assert list(every) == list(fx.CONTROL_IDS)
    for content in malformed_contents:
        case = {"acquisition_output": clean["acquisition_output"], "observed_content": content}
        bundle = _bundle(case, "EMS-CTRL-009")
        assert "OBSERVED_CONTENT_MALFORMED" in bundle["problems"], content
        assert bundle["observed"] is None


def test_every_collector_is_resolved_through_module_globals(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    case = fx.clean_case()
    arguments = (case["acquisition_output"], case["observed_content"])
    real = collectors.collect_every_control(*arguments)["EMS-CTRL-009"]
    assert real["observed"] is True

    marker = {"marker": "STUBBED_COLLECTOR"}
    monkeypatch.setattr(collectors, "collector_ems_ctrl_009", lambda output, content: marker)
    stubbed = collectors.collect_every_control(*arguments)
    assert stubbed["EMS-CTRL-009"] == marker
    assert stubbed["EMS-CTRL-010"] == _bundle(case, "EMS-CTRL-010")
    monkeypatch.undo()

    restored = collectors.collect_every_control(*arguments)
    assert restored["EMS-CTRL-009"] == real
