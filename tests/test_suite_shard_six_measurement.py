"""Phase 40 plan 08 (D40-12 to D40-15): the six-shard measurement record, judged.

What this proves. `.planning/suite-runtime/SUITE-MEASURE-PHASE-40.json` is canonical JSON with
closed key sets; each pass holds the six shards in order; every shard's seconds is its own pytest
summary line's figure, and every shard of the measured pass is under the 3600 s ceiling; the
failed ids of each pass are exactly the thirteen of the shard tool's `EXPECTED_FAILED_IDS`;
`unsharded_collected` is the whole-tree collect-only count, never the shard sum; the record names
the commits in `RUN_COMMITS`, which are ancestors of HEAD whose trees hold neither the record nor
this file; and the manifest blob at each run commit is the six-shard assignment of that pass's
committed weights. Each limb has an in-memory planted control with its own message.

What this does not prove. Nothing here compares the manifest's recorded figures with the record
(D40-02, a stated limit). This file is in no measured shard run: a test that reads the record
cannot be inside the tree the run measured; the next measurement is SHARD-05 in Phase 45.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_suite_shard_six_measurement.py
"""

from __future__ import annotations

import copy
import json
import re
import runpy
from pathlib import Path
from typing import Final

import demo3_run_request_ruling_builder as rb
import pytest
from test_demo3_debt_suite_measurement import _known_ids

from hayes_verify import demo1a_git_reader as reader

ROOT: Final[Path] = Path(__file__).resolve().parents[1]
RECORD_RELATIVE: Final[str] = ".planning/suite-runtime/SUITE-MEASURE-PHASE-40.json"
THIS_RELATIVE: Final[str] = "tests/test_suite_shard_six_measurement.py"
MANIFEST_RELATIVE: Final[str] = "tests/suite_shards.json"
WEIGHTS_BY_PASS: Final[dict[int, str]] = {
    1: ".planning/phases/40-six-shard-governed-suite/40-ASSIGNMENT-WEIGHTS.json",
}
TOOLS: Final = runpy.run_path(str(ROOT / "scripts" / "suite_shard_tools.py"))
EXPECTED_FAILED_IDS: Final[tuple[str, ...]] = tuple(TOOLS["EXPECTED_FAILED_IDS"])

# The commit each pass measured, copied from the record as literals: a change is deliberate.
RUN_COMMITS: Final[tuple[str, ...]] = ("0ea7d9c5b20864fd8ddee73b753c400d2562c287",)

CEILING_SECONDS: Final[int] = 3600
PROCEDURE: Final[str] = ".planning/suite-runtime/SUITE-SHARD-PROCEDURE.md"
SHARD_NAMES: Final[tuple[str, ...]] = tuple(f"shard-{k}" for k in range(1, 7))
DEMO0_PROVENANCE_IDS: Final[tuple[str, ...]] = (
    "tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected",
    "tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value",
)
UNDER_COUNTED_FILES: Final[tuple[str, ...]] = (
    "tests/test_demo3_debt_checkpoint.py",
    "tests/test_demo3_debt_pins.py",
    "tests/test_demo3_debt_records.py",
)
RECORD_KEYS: Final[frozenset[str]] = frozenset(
    {
        "record_kind",
        "schema_version",
        "phase",
        "measured_on",
        "procedure",
        "ceiling_seconds",
        "known_failed_ids",
        "under_counted_files",
        "runs",
        "measured_pass",
        "unsharded_collected",
        "statements",
    }
)
RUN_KEYS: Final[frozenset[str]] = frozenset(
    {
        "pass",
        "run_commit",
        "run_order",
        "collect_only",
        "shards",
        "failed_ids",
        "collected_total",
        "shards_at_or_over_ceiling",
    }
)
SHARD_KEYS: Final[frozenset[str]] = frozenset(
    {
        "name",
        "files",
        "collected",
        "passed",
        "failed",
        "skipped",
        "seconds",
        "summary_line",
        "output_sha256",
    }
)
COLLECT_KEYS: Final[frozenset[str]] = frozenset({"source", "collected", "output_sha256"})
STATEMENT_KEYS: Final[frozenset[str]] = frozenset(
    {"baseline", "reference", "run_order", "demo0_pass", "seconds", "manifest"}
)
_SHA40: Final = re.compile(r"^[0-9a-f]{40}$")
_SHA64: Final = re.compile(r"^[0-9a-f]{64}$")
_DATE: Final = re.compile(r"^\d{4}-\d\d-\d\d$")
_SUMMARY_SECONDS: Final = re.compile(r" in ([0-9]+(?:\.[0-9]+)?)s\b")


def _is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def summary_seconds(line: object) -> float | None:
    """The seconds figure pytest's own final line carries, or `None` when it has none."""
    if not isinstance(line, str):
        return None
    found = _SUMMARY_SECONDS.search(line)
    return float(found.group(1)) if found else None


def over_ceiling(run: dict) -> list[str]:
    """Names of the run's shards at or over the ceiling, in shard order."""
    return [
        shard["name"]
        for shard in run["shards"]
        if _is_number(shard["seconds"]) and shard["seconds"] >= CEILING_SECONDS
    ]


def canonical_problems(raw: bytes) -> list[str]:
    """Why the record's bytes are not canonical JSON with LF line ends and one final newline."""
    if b"\r" in raw:
        return ["the record holds a CR byte"]
    parsed = json.loads(raw.decode("utf-8"))
    if json.dumps(parsed, indent=2, sort_keys=True) + "\n" != raw.decode("utf-8"):
        return ["the record is not canonical JSON (sorted keys, two-space indent, one newline)"]
    return []


def shard_problems(shard: object, label: str) -> list[str]:
    """One message per defect in one shard row; `label` is `pass N: shard-K`."""
    if not isinstance(shard, dict):
        return [f"{label}: the shard entry is not an object"]
    if set(shard) != SHARD_KEYS:
        return [f"{label}: shard keys differ: {sorted(set(shard) ^ SHARD_KEYS)}"]
    problems: list[str] = []
    files = shard["files"]
    if not isinstance(files, list) or not files or files != sorted(set(files)):
        problems.append(f"{label}: files is not a non-empty sorted list without repeats")
    counts = [shard[key] for key in ("collected", "passed", "failed", "skipped")]
    if not all(_is_int(value) and value >= 0 for value in counts):
        problems.append(f"{label}: a count is not a non-negative integer")
    elif shard["passed"] + shard["failed"] + shard["skipped"] != shard["collected"]:
        problems.append(f"{label}: collected {shard['collected']} does not equal its parts")
    seconds = shard["seconds"]
    if not _is_number(seconds):
        problems.append(f"{label}: seconds is not a number")
    elif not seconds > 0:
        problems.append(f"{label} seconds {seconds} is not positive")
    from_line = summary_seconds(shard["summary_line"])
    if from_line is None:
        problems.append(f"{label}: the summary line carries no seconds figure")
    elif _is_number(seconds) and seconds != from_line:
        problems.append(f"{label} seconds {seconds} differs from its summary line ({from_line})")
    if not (isinstance(shard["output_sha256"], str) and _SHA64.match(shard["output_sha256"])):
        problems.append(f"{label}: output_sha256 is not 64 hex characters")
    return problems


def run_problems(run: object, number: int, expected_failed) -> list[str]:
    """One message per defect in one pass: its keys, six shards, sums and failed ids."""
    tag = f"pass {number}"
    if not isinstance(run, dict):
        return [f"{tag}: the run is not an object"]
    if set(run) != RUN_KEYS:
        return [f"{tag}: run keys differ: {sorted(set(run) ^ RUN_KEYS)}"]
    problems: list[str] = []
    if run["pass"] != number:
        problems.append(f"{tag}: the run is numbered {run['pass']!r}")
    if not (isinstance(run["run_commit"], str) and _SHA40.match(run["run_commit"])):
        problems.append(f"{tag}: run_commit is not 40 lowercase hex characters")
    order = run["run_order"]
    if not isinstance(order, list) or sorted(order) != list(SHARD_NAMES):
        problems.append(f"{tag}: run_order is not a permutation of the six shard names")
    only = run["collect_only"]
    if not isinstance(only, dict) or set(only) != COLLECT_KEYS:
        problems.append(f"{tag}: collect_only keys differ")
        return problems
    if only["source"] != "collect-only":
        problems.append(f"{tag}: collect_only.source is {only['source']!r}, not 'collect-only'")
    if not (isinstance(only["output_sha256"], str) and _SHA64.match(only["output_sha256"])):
        problems.append(f"{tag}: collect_only.output_sha256 is not 64 hex characters")
    if not (_is_int(only["collected"]) and only["collected"] > 0):
        problems.append(f"{tag}: collect_only.collected is not a positive integer")
    shards = run["shards"]
    if not isinstance(shards, list) or len(shards) != len(SHARD_NAMES):
        size = len(shards) if isinstance(shards, list) else None
        problems.append(f"{tag}: {size} shards, not {len(SHARD_NAMES)}")
        return problems
    names = [shard.get("name") if isinstance(shard, dict) else None for shard in shards]
    if names != list(SHARD_NAMES):
        problems.append(f"{tag}: shard names are not shard-1 to shard-6 in order")
        return problems
    for shard in shards:
        problems.extend(shard_problems(shard, f"{tag}: {shard['name']}"))
    if problems:
        return problems
    total = sum(shard["collected"] for shard in shards)
    if run["collected_total"] != total:
        problems.append(f"{tag}: collected_total {run['collected_total']} is not the sum {total}")
    if total != only["collected"]:
        problems.append(f"{tag}: the shards sum to {total}, collect-only to {only['collected']}")
    ids = run["failed_ids"]
    expected = sorted(expected_failed)
    if not isinstance(ids, list) or ids != sorted(set(ids)):
        problems.append(f"{tag}: failed_ids is not a sorted list without repeats")
    else:
        for node in sorted(set(expected) - set(ids)):
            problems.append(f"{tag}: expected failed id absent: {node}")
        for node in sorted(set(ids) - set(expected)):
            problems.append(f"{tag}: failed id outside the expected ids: {node}")
        if sum(shard["failed"] for shard in shards) != len(ids):
            problems.append(f"{tag}: the shards' failed counts do not sum to the failed ids")
    if run["shards_at_or_over_ceiling"] != over_ceiling(run):
        problems.append(f"{tag}: shards_at_or_over_ceiling differs from the shards' seconds")
    return problems


def record_problems(record: object, expected_failed) -> list[str]:
    """One message per defect in the record: its shape, its passes and the measured pass."""
    if not isinstance(record, dict):
        return ["the record is not an object"]
    if set(record) != RECORD_KEYS:
        return [f"record keys differ: {sorted(set(record) ^ RECORD_KEYS)}"]
    problems: list[str] = []
    fixed = (
        ("record_kind", "suite-shard-measurement"),
        ("schema_version", 1),
        ("phase", "40"),
        ("procedure", PROCEDURE),
        ("ceiling_seconds", CEILING_SECONDS),
    )
    for key, value in fixed:
        if record[key] != value:
            problems.append(f"{key} is {record[key]!r}, expected {value!r}")
    if not (isinstance(record["measured_on"], str) and _DATE.match(record["measured_on"])):
        problems.append("measured_on is not a date")
    if record["known_failed_ids"] != sorted(expected_failed):
        problems.append("known_failed_ids are not the expected failed ids, sorted")
    if record["under_counted_files"] != sorted(UNDER_COUNTED_FILES):
        problems.append("under_counted_files are not the three D40-11 files")
    statements = record["statements"]
    if not isinstance(statements, dict) or set(statements) != STATEMENT_KEYS:
        problems.append("statements keys differ")
    elif not all(isinstance(text, str) and text.strip() for text in statements.values()):
        problems.append("a statement is empty")
    runs = record["runs"]
    if not isinstance(runs, list) or len(runs) not in (1, 2):
        problems.append("runs does not hold one or two passes")
        return problems
    for number, run in enumerate(runs, start=1):
        problems.extend(run_problems(run, number, expected_failed))
    if problems:
        return problems
    last = runs[-1]
    if record["measured_pass"] != last["pass"]:
        problems.append(f"measured_pass {record['measured_pass']!r} is not the last pass")
    if record["unsharded_collected"] != last["collect_only"]["collected"]:
        problems.append(
            f"unsharded_collected {record['unsharded_collected']} is not the measured pass's "
            f"collect-only count {last['collect_only']['collected']}"
        )
    for shard in last["shards"]:
        if not shard["seconds"] < CEILING_SECONDS:
            problems.append(
                f"measured pass: {shard['name']} seconds {shard['seconds']} is not under "
                f"{CEILING_SECONDS}"
            )
    if last["shards_at_or_over_ceiling"]:
        problems.append("measured pass: shards_at_or_over_ceiling is not empty")
    return problems


def tree_at(commit: str) -> set[str]:
    """The paths of the tree at a commit."""
    return set(reader.walk_blobs(commit, repository_root=ROOT))


def manifest_at(commit: str) -> dict:
    """The parsed manifest, as its blob at a commit holds it."""
    return json.loads(rb.blob_bytes_at(commit, MANIFEST_RELATIVE).decode("utf-8"))


def binding_problems(record: dict, commits, tree, manifest) -> list[str]:
    """Why the record is not bound to the measured commits.

    `commits` are the pinned run commits, one per pass; `tree(commit)` returns that commit's
    paths and `manifest(commit)` its parsed manifest. Each pass names its pinned commit; the tree
    there holds neither the record nor this file, holds the manifest with `measured` false, and
    each shard's `files` equal that manifest's.
    """
    runs = record["runs"]
    if len(runs) != len(commits):
        return [f"{len(runs)} passes but {len(commits)} pinned run commits"]
    problems: list[str] = []
    for run, pinned in zip(runs, commits, strict=True):
        tag = f"pass {run['pass']}"
        commit = run["run_commit"]
        if commit != pinned:
            problems.append(f"{tag}: run_commit {commit} is not the measured commit {pinned}")
        paths = tree(commit)
        for relative in (RECORD_RELATIVE, THIS_RELATIVE):
            if relative in paths:
                problems.append(f"{tag}: {relative} exists in the tree at {commit}")
        if MANIFEST_RELATIVE not in paths:
            problems.append(f"{tag}: the tree at {commit} holds no manifest")
            continue
        held = manifest(commit)
        if held.get("measured") is not False:
            problems.append(f"{tag}: the manifest at {commit} is not unmeasured")
        files = {shard["name"]: shard["files"] for shard in held["shards"]}
        for shard in run["shards"]:
            if shard["files"] != files.get(shard["name"]):
                problems.append(f"{tag}: {shard['name']} files differ from the manifest's")
    return problems


def weights_problems(weights: object) -> list[str]:
    """Why a committed weights table is not junit-timed or estimated, file by file."""
    if not isinstance(weights, dict) or not weights:
        return ["the weights table is not a non-empty object"]
    problems: list[str] = []
    for path in sorted(weights):
        row = weights[path]
        if not isinstance(row, dict) or set(row) != {"seconds", "cases", "source"}:
            problems.append(f"{path}: weight keys differ")
        else:
            timed = row["source"] == "junit" and _is_int(row["cases"])
            if not ((timed and row["cases"] >= 1) or row["source"] == "estimate"):
                problems.append(f"{path}: the weight is neither junit with a case nor an estimate")
    return problems


def assignment_at(commit: str, number: int) -> list[list[str]]:
    """The six-shard assignment of the weights pass `number` committed, read at `commit`."""
    raw = rb.blob_bytes_at(commit, WEIGHTS_BY_PASS[number])
    weights = json.loads(raw.decode("utf-8"))
    assert weights_problems(weights) == []
    seconds = {path: row["seconds"] for path, row in weights.items()}
    return TOOLS["assign"](seconds, len(SHARD_NAMES))[0]


def _raw() -> bytes:
    return (ROOT / RECORD_RELATIVE).read_bytes()


def _record() -> dict:
    return json.loads(_raw().decode("utf-8"))


def test_the_record_is_canonical_and_holds_six_shards_per_pass() -> None:
    raw = _raw()
    record = json.loads(raw.decode("utf-8"))
    assert canonical_problems(raw) == []
    assert set(record) == RECORD_KEYS
    assert record_problems(record, EXPECTED_FAILED_IDS) == []
    assert 1 <= len(record["runs"]) <= 2
    assert [run["pass"] for run in record["runs"]] == list(range(1, len(record["runs"]) + 1))
    for run in record["runs"]:
        assert set(run) == RUN_KEYS
        assert [shard["name"] for shard in run["shards"]] == list(SHARD_NAMES)
        assert all(set(shard) == SHARD_KEYS for shard in run["shards"])
    assert record["measured_pass"] == record["runs"][-1]["pass"]
    assert canonical_problems(raw.replace(b"\n", b"\r\n")) == ["the record holds a CR byte"]
    loose = json.dumps(record, indent=4, sort_keys=True).encode("utf-8") + b"\n"
    assert canonical_problems(loose) == [
        "the record is not canonical JSON (sorted keys, two-space indent, one newline)"
    ]
    three = copy.deepcopy(record)
    three["runs"] = three["runs"] * 3
    assert record_problems(three, EXPECTED_FAILED_IDS) == ["runs does not hold one or two passes"]


def test_every_shard_of_the_measured_pass_is_under_the_ceiling() -> None:
    record = _record()
    assert record_problems(record, EXPECTED_FAILED_IDS) == []
    for run in record["runs"]:
        for shard in run["shards"]:
            assert shard["seconds"] == summary_seconds(shard["summary_line"]), shard["name"]
            assert shard["seconds"] > 0, shard["name"]
        assert run["shards_at_or_over_ceiling"] == over_ceiling(run)
    measured = record["runs"][-1]
    assert measured["shards_at_or_over_ceiling"] == []
    for shard in measured["shards"]:
        assert 0 < shard["seconds"] < CEILING_SECONDS, shard["name"]
    planted = copy.deepcopy(measured)
    planted["shards"][3]["seconds"] = float(CEILING_SECONDS)
    assert over_ceiling(planted) == ["shard-4"]
    planted["shards"][3]["seconds"] = CEILING_SECONDS - 0.01
    assert over_ceiling(planted) == []


def test_the_failed_ids_are_exactly_the_thirteen() -> None:
    record = _record()
    assert len(EXPECTED_FAILED_IDS) == 13
    assert len(set(EXPECTED_FAILED_IDS)) == 13
    assert len(TOOLS["KNOWN_FAILED_IDS"]) == 9
    assert len(TOOLS["S13_TIMEOUT_IDS"]) == 2
    eleven = _known_ids()
    assert len(eleven) == 11
    assert set(EXPECTED_FAILED_IDS) == set(eleven) | set(DEMO0_PROVENANCE_IDS)
    for node in DEMO0_PROVENANCE_IDS:
        assert node in EXPECTED_FAILED_IDS, node
        assert node not in eleven, node
    assert record["known_failed_ids"] == sorted(EXPECTED_FAILED_IDS)
    for run in record["runs"]:
        assert run["failed_ids"] == sorted(EXPECTED_FAILED_IDS), run["pass"]
    # The Phase 39 rule of eleven would report the two DEMO-0 ids as outside it.
    problems = run_problems(record["runs"][-1], record["runs"][-1]["pass"], eleven)
    assert sorted(p.rsplit(": ", 1)[1] for p in problems if "outside" in p) == sorted(
        DEMO0_PROVENANCE_IDS
    )


def test_the_reference_count_comes_from_collect_only() -> None:
    record = _record()
    measured = record["runs"][-1]
    for run in record["runs"]:
        only = run["collect_only"]
        assert only["source"] == "collect-only"
        assert isinstance(only["output_sha256"], str) and _SHA64.match(only["output_sha256"])
        assert run["collected_total"] == only["collected"]
        assert run["collected_total"] == sum(shard["collected"] for shard in run["shards"])
        assert record["unsharded_collected"] == run["collected_total"]
    assert record["unsharded_collected"] == measured["collect_only"]["collected"]
    planted = copy.deepcopy(record)
    planted["runs"][-1]["collect_only"]["collected"] += 1
    total = measured["collected_total"]
    expected = f"pass {measured['pass']}: the shards sum to {total}, collect-only to {total + 1}"
    assert run_problems(planted["runs"][-1], measured["pass"], EXPECTED_FAILED_IDS) == [expected]


def test_the_record_names_the_measured_commits_and_is_absent_from_them() -> None:
    record = _record()
    assert isinstance(RUN_COMMITS, tuple)
    assert all(isinstance(c, str) and _SHA40.match(c) for c in RUN_COMMITS)
    assert [run["run_commit"] for run in record["runs"]] == list(RUN_COMMITS)
    head = reader.resolve_head_commit(repository_root=ROOT)
    for commit in RUN_COMMITS:
        assert commit != head
        assert reader.is_ancestor(commit, head, repository_root=ROOT) is True
        paths = tree_at(commit)
        assert RECORD_RELATIVE not in paths
        assert THIS_RELATIVE not in paths
        assert MANIFEST_RELATIVE in paths
        assert manifest_at(commit)["measured"] is False
    assert binding_problems(record, RUN_COMMITS, tree_at, manifest_at) == []
    for run, commit in zip(record["runs"], RUN_COMMITS, strict=True):
        held = {shard["name"]: shard["files"] for shard in manifest_at(commit)["shards"]}
        assert [shard["files"] for shard in run["shards"]] == [held[n] for n in SHARD_NAMES]
    # HEAD is in history too, but its tree holds the record and its manifest is measured.
    at_head = copy.deepcopy(record)
    at_head["runs"][-1]["run_commit"] = head
    problems = binding_problems(at_head, RUN_COMMITS, tree_at, manifest_at)
    tag = f"pass {at_head['runs'][-1]['pass']}"
    assert f"{tag}: run_commit {head} is not the measured commit {RUN_COMMITS[-1]}" in problems
    assert f"{tag}: {RECORD_RELATIVE} exists in the tree at {head}" in problems
    assert f"{tag}: the manifest at {head} is not unmeasured" in problems


def test_the_measured_manifest_is_the_assignment_of_the_committed_weights() -> None:
    record = _record()
    assert set(WEIGHTS_BY_PASS) == {run["pass"] for run in record["runs"]}
    for run, commit in zip(record["runs"], RUN_COMMITS, strict=True):
        held = manifest_at(commit)
        assert assignment_at(commit, run["pass"]) == [shard["files"] for shard in held["shards"]]
    raw = rb.blob_bytes_at(RUN_COMMITS[0], WEIGHTS_BY_PASS[1])
    weights = json.loads(raw.decode("utf-8"))
    assert weights_problems(weights) == []
    first = min(weights)
    planted = copy.deepcopy(weights)
    planted[first] = {"seconds": 1.0, "cases": 0, "source": "junit"}
    assert weights_problems(planted) == [
        f"{first}: the weight is neither junit with a case nor an estimate"
    ]
    heavy = {path: row["seconds"] for path, row in weights.items()}
    heavy[first] = 100000.0
    moved = TOOLS["assign"](heavy, len(SHARD_NAMES))[0]
    assert moved != [shard["files"] for shard in manifest_at(RUN_COMMITS[0])["shards"]]


def test_the_under_counted_files_are_named() -> None:
    record = _record()
    assert record["under_counted_files"] == sorted(UNDER_COUNTED_FILES)
    assert len(UNDER_COUNTED_FILES) == 3
    planted = copy.deepcopy(record)
    planted["under_counted_files"] = planted["under_counted_files"][1:]
    assert record_problems(planted, EXPECTED_FAILED_IDS) == [
        "under_counted_files are not the three D40-11 files"
    ]


def _plant(record: dict, form: str, head: str) -> dict:
    planted = copy.deepcopy(record)
    last = planted["runs"][-1]
    if form == "shard_at_the_ceiling":
        last["shards"][3]["seconds"] = 3600.0
        last["shards"][3]["summary_line"] = "2 failed, 1495 passed in 3600.0s (1:00:00)"
        last["shards_at_or_over_ceiling"] = ["shard-4"]
    elif form == "zero_seconds":
        last["shards"][2]["seconds"] = 0
    elif form == "missing_shard":
        del last["shards"][5]
    elif form == "seventh_shard":
        last["shards"].append(dict(last["shards"][5], name="shard-7"))
    elif form == "seconds_differ_from_the_line":
        last["shards"][0]["seconds"] = 2999.0
    elif form == "dropped_failed_id":
        last["failed_ids"] = last["failed_ids"][1:]
    elif form == "extra_failed_id":
        last["failed_ids"] = sorted([*last["failed_ids"], "tests/test_zz.py::test_unknown"])
    elif form == "collect_only_source":
        last["collect_only"]["source"] = "shard-sum"
    elif form == "unsharded_collected_moved":
        planted["unsharded_collected"] += 1
    elif form == "run_commit_is_head":
        last["run_commit"] = head
    elif form == "dropped_key":
        del planted["measured_pass"]
    return planted


def _record_check(record: dict) -> list[str]:
    return record_problems(record, EXPECTED_FAILED_IDS)


def _binding_check(record: dict) -> list[str]:
    return binding_problems(record, RUN_COMMITS, tree_at, manifest_at)


_FIRST_ID: Final[str] = min(EXPECTED_FAILED_IDS)
_PLANTS: Final[tuple[tuple[str, object, str], ...]] = (
    ("shard_at_the_ceiling", _record_check, "measured pass: shard-4 seconds 3600.0 is not under"),
    ("zero_seconds", _record_check, "pass 1: shard-3 seconds 0 is not positive"),
    ("missing_shard", _record_check, "pass 1: 5 shards, not 6"),
    ("seventh_shard", _record_check, "pass 1: 7 shards, not 6"),
    (
        "seconds_differ_from_the_line",
        _record_check,
        "pass 1: shard-1 seconds 2999.0 differs from its summary line (2992.53)",
    ),
    ("dropped_failed_id", _record_check, f"pass 1: expected failed id absent: {_FIRST_ID}"),
    (
        "extra_failed_id",
        _record_check,
        "pass 1: failed id outside the expected ids: tests/test_zz.py::test_unknown",
    ),
    ("collect_only_source", _record_check, "collect_only.source is 'shard-sum'"),
    ("unsharded_collected_moved", _record_check, "unsharded_collected 7228 is not the measured"),
    ("run_commit_is_head", _binding_check, f"pass 1: {RECORD_RELATIVE} exists in the tree at "),
    ("dropped_key", _record_check, "record keys differ: ['measured_pass']"),
)


@pytest.mark.parametrize(("form", "check", "message"), _PLANTS, ids=[p[0] for p in _PLANTS])
def test_planted_record_defects_are_reported(form: str, check, message: str) -> None:
    record = _record()
    assert check(record) == []
    head = reader.resolve_head_commit(repository_root=ROOT)
    planted = _plant(record, form, head)
    assert planted != record, form
    problems = check(planted)
    assert any(message in problem for problem in problems), (form, problems)
    messages = [m for _, _, m in _PLANTS]
    assert len(set(messages)) == len(messages)
