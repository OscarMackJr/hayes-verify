"""Phase 45 plan 07 (D45-11, D45-12): the SHARD-05 six-shard measurement record, judged.

What this proves. `.planning/suite-runtime/SUITE-MEASURE-PHASE-45.json` is canonical JSON with the
Phase 40 judge's closed key sets and `phase` "45"; it holds one pass of six shards in order; every
shard's seconds is its own pytest summary line's figure; the run's `shards_at_or_over_ceiling` is
exactly what the summary lines give, and is not required to be empty (D45-12: a hit is recorded as
measured and flagged for the gate); the failed ids are exactly the thirteen of the shard tool's
`EXPECTED_FAILED_IDS`; `unsharded_collected` is the whole-tree collect-only count; the record names
`FROZEN_COMMIT`, an ancestor of HEAD whose tree holds neither the record nor this file, and whose
manifest assigns the record's shard files with no file in two shards; and the Phase 40 record is
byte-for-byte what it was at `FROZEN_COMMIT`. Each limb has an in-memory planted control with its
own message. The helpers are imported from the Phase 40 judge, never copied.

What this does not prove. The manifest keeps its Phase 40 figures and `measured: true` by plan
45-07's objective (a rewrite of its recorded counts would be a count change outside D45-09), so the
frozen manifest is not required to read `measured: false`, and nothing here compares its figures
with the record. There is no weights limb: no re-sharding was done (D45-12).

Why it is outside the measured tree. A test that reads the record cannot be inside the tree the run
measured, so this file and the record were committed after `FROZEN_COMMIT`.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_suite_shard_phase45_measurement.py
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Final

import demo3_run_request_ruling_builder as rb
import pytest
import test_suite_shard_six_measurement as six

from hayes_verify import demo1a_git_reader as reader

ROOT: Final[Path] = Path(__file__).resolve().parents[1]
RECORD_RELATIVE: Final[str] = ".planning/suite-runtime/SUITE-MEASURE-PHASE-45.json"
PHASE_40_RELATIVE: Final[str] = six.RECORD_RELATIVE
THIS_RELATIVE: Final[str] = "tests/test_suite_shard_phase45_measurement.py"
EXPECTED_FAILED_IDS: Final[tuple[str, ...]] = six.EXPECTED_FAILED_IDS

# The commit the six shards ran at, copied from the record as a literal: a change is deliberate.
FROZEN_COMMIT: Final[str] = "34b8330f96a5df1080113cbf3c800be84a617787"
RUN_COMMITS: Final[tuple[str, ...]] = (FROZEN_COMMIT,)


def record_problems(record: object) -> list[str]:
    """One message per defect in the record: its shape and its single pass (no ceiling limit)."""
    if not isinstance(record, dict):
        return ["the record is not an object"]
    if set(record) != six.RECORD_KEYS:
        return [f"record keys differ: {sorted(set(record) ^ six.RECORD_KEYS)}"]
    problems: list[str] = []
    fixed = (
        ("record_kind", "suite-shard-measurement"),
        ("schema_version", 1),
        ("phase", "45"),
        ("procedure", six.PROCEDURE),
        ("ceiling_seconds", six.CEILING_SECONDS),
    )
    for key, value in fixed:
        if record[key] != value:
            problems.append(f"{key} is {record[key]!r}, expected {value!r}")
    if not (isinstance(record["measured_on"], str) and six._DATE.match(record["measured_on"])):
        problems.append("measured_on is not a date")
    if record["known_failed_ids"] != sorted(EXPECTED_FAILED_IDS):
        problems.append("known_failed_ids are not the expected failed ids, sorted")
    if record["under_counted_files"] != sorted(six.UNDER_COUNTED_FILES):
        problems.append("under_counted_files are not the three D40-11 files")
    statements = record["statements"]
    if not isinstance(statements, dict) or set(statements) != six.STATEMENT_KEYS:
        problems.append("statements keys differ")
    elif not all(isinstance(text, str) and text.strip() for text in statements.values()):
        problems.append("a statement is empty")
    runs = record["runs"]
    if not isinstance(runs, list) or len(runs) != 1:
        problems.append("runs does not hold exactly one pass")
        return problems
    problems.extend(six.run_problems(runs[0], 1, EXPECTED_FAILED_IDS))
    if problems:
        return problems
    if record["measured_pass"] != 1:
        problems.append(f"measured_pass {record['measured_pass']!r} is not 1")
    if record["unsharded_collected"] != runs[0]["collect_only"]["collected"]:
        problems.append(
            f"unsharded_collected {record['unsharded_collected']} is not the collect-only count "
            f"{runs[0]['collect_only']['collected']}"
        )
    return problems


def partition_problems(manifest: dict) -> list[str]:
    """Why a manifest's shards overlap: one message per file named in two shards."""
    seen: dict[str, str] = {}
    problems: list[str] = []
    for shard in manifest["shards"]:
        for path in shard["files"]:
            if path in seen:
                problems.append(f"{path} is in {seen[path]} and {shard['name']}")
            seen[path] = shard["name"]
    return problems


def _raw() -> bytes:
    return (ROOT / RECORD_RELATIVE).read_bytes()


def _record() -> dict:
    return json.loads(_raw().decode("utf-8"))


def test_the_phase_45_record_is_canonical_and_holds_six_shards() -> None:
    raw = _raw()
    record = json.loads(raw.decode("utf-8"))
    assert six.canonical_problems(raw) == []
    assert set(record) == six.RECORD_KEYS
    assert record["phase"] == "45"
    assert record_problems(record) == []
    assert len(record["runs"]) == 1
    run = record["runs"][0]
    assert run["pass"] == 1
    assert record["measured_pass"] == 1
    assert set(run) == six.RUN_KEYS
    assert [shard["name"] for shard in run["shards"]] == list(six.SHARD_NAMES)
    assert all(set(shard) == six.SHARD_KEYS for shard in run["shards"])
    assert six.canonical_problems(raw.replace(b"\n", b"\r\n")) == ["the record holds a CR byte"]
    loose = json.dumps(record, indent=4, sort_keys=True).encode("utf-8") + b"\n"
    assert six.canonical_problems(loose) == [
        "the record is not canonical JSON (sorted keys, two-space indent, one newline)"
    ]
    two = copy.deepcopy(record)
    two["runs"] = two["runs"] * 2
    assert record_problems(two) == ["runs does not hold exactly one pass"]


def test_the_phase_45_ceiling_list_is_truthful() -> None:
    record = _record()
    run = record["runs"][0]
    for shard in run["shards"]:
        assert shard["seconds"] == six.summary_seconds(shard["summary_line"]), shard["name"]
        assert shard["seconds"] > 0, shard["name"]
    recomputed = [
        shard["name"]
        for shard in run["shards"]
        if six.summary_seconds(shard["summary_line"]) >= six.CEILING_SECONDS
    ]
    assert run["shards_at_or_over_ceiling"] == recomputed == six.over_ceiling(run)
    # A hit is permitted and must be listed; a listed name with no hit is refused.
    hit = copy.deepcopy(run)
    hit["shards"][3]["seconds"] = float(six.CEILING_SECONDS)
    hit["shards"][3]["summary_line"] = "2 failed, 1495 passed in 3600.0s (1:00:00)"
    assert six.over_ceiling(hit) == ["shard-4"]
    assert six.run_problems(hit, 1, EXPECTED_FAILED_IDS) == [
        "pass 1: shards_at_or_over_ceiling differs from the shards' seconds"
    ]
    hit["shards_at_or_over_ceiling"] = ["shard-4"]
    assert six.run_problems(hit, 1, EXPECTED_FAILED_IDS) == []


def test_the_phase_45_failed_ids_are_exactly_the_thirteen() -> None:
    record = _record()
    run = record["runs"][0]
    assert len(EXPECTED_FAILED_IDS) == 13
    assert len(set(EXPECTED_FAILED_IDS)) == 13
    assert record["known_failed_ids"] == sorted(EXPECTED_FAILED_IDS)
    assert run["failed_ids"] == sorted(EXPECTED_FAILED_IDS)
    assert sum(shard["failed"] for shard in run["shards"]) == 13
    assert run["collected_total"] == run["collect_only"]["collected"]
    assert record["unsharded_collected"] == run["collect_only"]["collected"]


def test_the_phase_45_record_names_the_frozen_commit_and_is_absent_from_it() -> None:
    record = _record()
    assert all(isinstance(c, str) and six._SHA40.match(c) for c in RUN_COMMITS)
    assert [run["run_commit"] for run in record["runs"]] == list(RUN_COMMITS)
    head = reader.resolve_head_commit(repository_root=ROOT)
    assert FROZEN_COMMIT != head
    assert reader.is_ancestor(FROZEN_COMMIT, head, repository_root=ROOT) is True
    paths = six.tree_at(FROZEN_COMMIT)
    assert RECORD_RELATIVE not in paths
    assert THIS_RELATIVE not in paths
    assert six.MANIFEST_RELATIVE in paths
    held = six.manifest_at(FROZEN_COMMIT)
    # The Phase 40 binding check looks for the Phase 40 record and judge, which are rightly in the
    # frozen tree, and wants `measured: false`, which the manifest does not read here (plan 45-07
    # objective). Those three messages are the whole of what is waived; anything else is a defect.
    waived = [
        f"pass 1: {six.RECORD_RELATIVE} exists in the tree at {FROZEN_COMMIT}",
        f"pass 1: {six.THIS_RELATIVE} exists in the tree at {FROZEN_COMMIT}",
        f"pass 1: the manifest at {FROZEN_COMMIT} is not unmeasured",
    ]
    found = six.binding_problems(record, RUN_COMMITS, six.tree_at, six.manifest_at)
    remaining = [p for p in found if p not in waived]
    assert remaining == []
    by_name = {shard["name"]: shard["files"] for shard in held["shards"]}
    assert [s["files"] for s in record["runs"][0]["shards"]] == [
        by_name[n] for n in six.SHARD_NAMES
    ]
    assert partition_problems(held) == []
    doubled = copy.deepcopy(held)
    doubled["shards"][1]["files"] = [*doubled["shards"][1]["files"], held["shards"][0]["files"][0]]
    assert partition_problems(doubled) == [
        f"{held['shards'][0]['files'][0]} is in shard-1 and shard-2"
    ]
    # HEAD's tree holds the record, so naming it as the run commit is reported.
    at_head = copy.deepcopy(record)
    at_head["runs"][0]["run_commit"] = head
    problems = six.binding_problems(at_head, RUN_COMMITS, six.tree_at, six.manifest_at)
    assert f"pass 1: run_commit {head} is not the measured commit {FROZEN_COMMIT}" in problems


def test_the_phase_40_record_is_byte_unchanged() -> None:
    blob = rb.blob_bytes_at(FROZEN_COMMIT, PHASE_40_RELATIVE)
    assert (ROOT / PHASE_40_RELATIVE).read_bytes() == blob
    assert blob != blob + b" "


def _plant(record: dict, form: str) -> dict:
    planted = copy.deepcopy(record)
    run = planted["runs"][0]
    if form == "phase_is_forty":
        planted["phase"] = "40"
    elif form == "seconds_changed":
        run["shards"][0]["seconds"] = 2999.0
    elif form == "failed_id_added":
        run["failed_ids"] = sorted([*run["failed_ids"], "tests/test_zz.py::test_unknown"])
    elif form == "ceiling_name_dropped":
        run["shards"][3]["seconds"] = 3600.0
        run["shards"][3]["summary_line"] = "2 failed, 1495 passed in 3600.0s (1:00:00)"
        run["shards_at_or_over_ceiling"] = []
    return planted


_PLANTS: Final[tuple[tuple[str, str], ...]] = (
    ("phase_is_forty", "phase is '40', expected '45'"),
    ("seconds_changed", "pass 1: shard-1 seconds 2999.0 differs from its summary line (1653.48)"),
    (
        "failed_id_added",
        "pass 1: failed id outside the expected ids: tests/test_zz.py::test_unknown",
    ),
    (
        "ceiling_name_dropped",
        "pass 1: shards_at_or_over_ceiling differs from the shards' seconds",
    ),
)


@pytest.mark.parametrize(("form", "message"), _PLANTS, ids=[p[0] for p in _PLANTS])
def test_planted_phase_45_record_defects_are_reported(form: str, message: str) -> None:
    record = _record()
    assert record_problems(record) == []
    planted = _plant(record, form)
    assert planted != record, form
    problems = record_problems(planted)
    assert any(message in problem for problem in problems), (form, problems)
    messages = [m for _, m in _PLANTS]
    assert len(set(messages)) == len(messages)
