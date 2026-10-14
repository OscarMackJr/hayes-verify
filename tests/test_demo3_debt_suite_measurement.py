"""D39-12 to D39-16 (TD-03): the Phase 39 close run's figures, judged from a sibling record.

The manifest tests/suite_shards.json keeps its Phase 33 measurement (4995 unsharded, three
collected counts, three seconds). It is a snapshot and is not updated. The close run's figures live
in .planning/suite-runtime/SUITE-MEASURE-PHASE-39.json, bound to `run_commit`, and this file judges
that record: every measured shard is under 7200 seconds, the shards over 3600 seconds are reported
and never failed, the run failures are only the known ids, and the run commit is in history.

The existing ceiling test in tests/test_suite_shard_partition.py judges the Phase 33 recorded
figures only and is not edited. The unsharded baseline stays a Phase 33 snapshot: later closes
compare shard runs with the known-failure ids only, and no unsharded run was made (D39-16).

The measured tree is `run_commit`. It differs from the tree holding this file by the commit that
added this file and its record, because a test that reads the record cannot be inside the tree the
run measured. The untracked-set node is judged only after that commit: the 13 Wave 2D files the
manifest names are never tracked by this phase, and this file pins that set.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_debt_suite_measurement.py
"""

from __future__ import annotations

import copy
import hashlib
import json
import re
import runpy
from pathlib import Path
from typing import Final

import demo3_run_request_ruling_builder as rb
import pytest
import test_demo3_debt_records as debt_records

from hayes_verify import demo1a_git_reader as reader

ROOT: Final[Path] = Path(__file__).resolve().parents[1]
RECORD_PATH: Final[Path] = ROOT / ".planning" / "suite-runtime" / "SUITE-MEASURE-PHASE-39.json"
MANIFEST_PATH: Final[Path] = ROOT / "tests" / "suite_shards.json"
TOOLS_PATH: Final[Path] = ROOT / "scripts" / "suite_shard_tools.py"
TOOLS: Final = runpy.run_path(str(TOOLS_PATH))

LIMIT_SECONDS: Final[int] = 7200
RESHARDING_THRESHOLD_SECONDS: Final[int] = 3600
PROCEDURE: Final[str] = ".planning/suite-runtime/SUITE-SHARD-PROCEDURE.md"
SHARD_NAMES: Final[tuple[str, ...]] = ("shard-1", "shard-2", "shard-3")
RECORD_KEYS: Final[frozenset[str]] = frozenset(
    {
        "record_kind",
        "schema_version",
        "phase",
        "measured_on",
        "run_commit",
        "procedure",
        "limit_seconds",
        "resharding_threshold_seconds",
        "shards",
        "collected_total",
        "failed_ids",
        "known_failed_ids",
        "shards_over_resharding_threshold",
        "manifest_snapshot",
        "statements",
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
SNAPSHOT_KEYS: Final[frozenset[str]] = frozenset(
    {"unsharded_collected", "shard_collected", "shard_seconds"}
)
STATEMENT_KEYS: Final[frozenset[str]] = frozenset({"manifest", "ceiling_test", "suite03"})
S13_TIMEOUT_IDS: Final[tuple[str, ...]] = (
    (
        "tests/test_demo0_terminal_determinism.py::"
        "test_a_non_volatile_or_sibling_difference_between_builds_is_detected"
    ),
    (
        "tests/test_demo0_terminal_determinism.py::"
        "test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist"
    ),
)
_SHA40: Final = re.compile(r"^[0-9a-f]{40}$")
_SHA64: Final = re.compile(r"^[0-9a-f]{64}$")
_DATE: Final = re.compile(r"^\d{4}-\d\d-\d\d$")
_SUMMARY_SECONDS: Final = re.compile(r" in ([0-9]+(?:\.[0-9]+)?)s\b")

# The manifest files git does not track: the Wave 2D files assigned to a shard by Phase 33. They
# are not Phase 39's to commit. Update this pin deliberately, in a ruled change; never commit a
# Wave 2D file to make it pass.
PINNED_UNTRACKED_MANIFEST_FILES: Final[frozenset[str]] = frozenset(
    {
        "tests/test_dependency_supply_chain_family.py",
        "tests/test_documentation_governance_family.py",
        "tests/test_evaluator_registry.py",
        "tests/test_github_branch_policy_family.py",
        "tests/test_github_security_monitoring_family.py",
        "tests/test_github_workflow_ci_ctrl030_ctrl039.py",
        "tests/test_github_workflow_ci_family.py",
        "tests/test_release_integrity_family.py",
        "tests/test_repository_filesystem_ctrl011_ctrl017.py",
        "tests/test_repository_filesystem_family.py",
        "tests/test_repository_filesystem_registry_promotion.py",
        "tests/test_test_quality_ctrl026_ctrl032_ctrl060.py",
        "tests/test_test_quality_family.py",
    }
)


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


def _shard_problems(shard: object, expected_name: str) -> list[str]:
    if not isinstance(shard, dict):
        return [f"{expected_name}: the shard entry is not an object"]
    if set(shard) != SHARD_KEYS:
        return [f"{expected_name}: shard keys differ: {sorted(set(shard) ^ SHARD_KEYS)}"]
    problems: list[str] = []
    name = shard["name"]
    if name != expected_name:
        problems.append(f"{expected_name}: the shard is named {name!r}")
    files = shard["files"]
    if not isinstance(files, list) or not files or files != sorted(set(files)):
        problems.append(f"{name}: files is not a non-empty sorted list without repeats")
    counts = [shard[key] for key in ("collected", "passed", "failed", "skipped")]
    if not all(_is_int(value) and value >= 0 for value in counts):
        problems.append(f"{name}: a count is not a non-negative integer")
    elif shard["passed"] + shard["failed"] + shard["skipped"] != shard["collected"]:
        parts = shard["passed"] + shard["failed"] + shard["skipped"]
        problems.append(f"{name}: collected {shard['collected']} does not equal its parts {parts}")
    seconds = shard["seconds"]
    if not _is_number(seconds):
        problems.append(f"{name}: seconds is not a number")
    elif not 0 < seconds < LIMIT_SECONDS:
        problems.append(f"{name} seconds {seconds} not in (0, {LIMIT_SECONDS})")
    from_line = summary_seconds(shard["summary_line"])
    if from_line is None:
        problems.append(f"{name}: the summary line carries no seconds figure")
    elif _is_number(seconds) and seconds != from_line:
        problems.append(f"{name} seconds {seconds} differs from its summary line ({from_line})")
    if not (isinstance(shard["output_sha256"], str) and _SHA64.match(shard["output_sha256"])):
        problems.append(f"{name}: output_sha256 is not 64 hex characters")
    return problems


def measurement_problems(record: object) -> list[str]:
    """One message per defect in the measurement record's own shape, sums and limits."""
    if not isinstance(record, dict):
        return ["the record is not an object"]
    if set(record) != RECORD_KEYS:
        return [f"record keys differ: {sorted(set(record) ^ RECORD_KEYS)}"]
    problems: list[str] = []
    fixed = (
        ("record_kind", "suite_measurement"),
        ("schema_version", 1),
        ("phase", "39"),
        ("procedure", PROCEDURE),
        ("limit_seconds", LIMIT_SECONDS),
        ("resharding_threshold_seconds", RESHARDING_THRESHOLD_SECONDS),
    )
    for key, value in fixed:
        if record[key] != value:
            problems.append(f"{key} is {record[key]!r}, expected {value!r}")
    if not (isinstance(record["run_commit"], str) and _SHA40.match(record["run_commit"])):
        problems.append("run_commit is not 40 lowercase hex characters")
    if not (isinstance(record["measured_on"], str) and _DATE.match(record["measured_on"])):
        problems.append("measured_on is not a date")
    shards = record["shards"]
    if not isinstance(shards, list) or [
        s.get("name") if isinstance(s, dict) else None for s in shards
    ] != list(SHARD_NAMES):
        problems.append("shards are not exactly shard-1, shard-2, shard-3")
        return problems
    for shard, name in zip(shards, SHARD_NAMES, strict=True):
        problems.extend(_shard_problems(shard, name))
    if problems:
        return problems
    total = sum(shard["collected"] for shard in shards)
    if record["collected_total"] != total:
        problems.append(f"collected_total {record['collected_total']} is not the sum {total}")
    failed_total = sum(shard["failed"] for shard in shards)
    ids = record["failed_ids"]
    if not isinstance(ids, list) or ids != sorted(set(ids)):
        problems.append("failed_ids is not a sorted list without repeats")
    elif len(ids) != failed_total:
        problems.append(f"failed_ids holds {len(ids)} ids but the shards failed {failed_total}")
    known = record["known_failed_ids"]
    if not isinstance(known, list) or known != sorted(set(known)) or len(known) != 11:
        problems.append("known_failed_ids is not a sorted list of eleven distinct ids")
    if record["shards_over_resharding_threshold"] != over_threshold(record):
        problems.append("shards_over_resharding_threshold differs from the shards' seconds")
    statements = record["statements"]
    if not isinstance(statements, dict) or set(statements) != STATEMENT_KEYS:
        problems.append("statements are not exactly manifest, ceiling_test and suite03")
    else:
        for key in sorted(STATEMENT_KEYS):
            if not (isinstance(statements[key], str) and statements[key].strip()):
                problems.append(f"statement {key} is empty")
    return problems


def over_threshold(record: dict) -> list[str]:
    """Names of the shards whose seconds exceed the re-sharding threshold, in shard order."""
    return [
        shard["name"]
        for shard in record["shards"]
        if _is_number(shard["seconds"]) and shard["seconds"] > RESHARDING_THRESHOLD_SECONDS
    ]


def failure_problems(record: dict, known_ids: set[str] | frozenset[str]) -> list[str]:
    """Why the run's failed ids are not only the known ids."""
    problems = [
        f"failed id outside the known ids: {node}"
        for node in record["failed_ids"]
        if node not in known_ids
    ]
    if sorted(known_ids) != record["known_failed_ids"]:
        problems.append("known_failed_ids differ from the shard tool's nine plus the two S13 ids")
    return problems


def snapshot_problems(record: dict, manifest: dict) -> list[str]:
    """Why the record's manifest snapshot differs from the manifest's recorded figures."""
    expected = {
        "unsharded_collected": manifest["unsharded_collected"],
        "shard_collected": [shard["collected"] for shard in manifest["shards"]],
        "shard_seconds": [shard["seconds"] for shard in manifest["shards"]],
    }
    snapshot = record["manifest_snapshot"]
    if not isinstance(snapshot, dict) or set(snapshot) != SNAPSHOT_KEYS:
        return ["manifest_snapshot keys differ"]
    if snapshot != expected:
        return [f"manifest_snapshot {snapshot} differs from the manifest {expected}"]
    return []


def canonical_problems(raw: bytes) -> list[str]:
    """Why the record's bytes are not canonical JSON with LF line ends and one final newline."""
    if b"\r" in raw:
        return ["the record holds a CR byte"]
    parsed = json.loads(raw.decode("utf-8"))
    if json.dumps(parsed, indent=2, sort_keys=True) + "\n" != raw.decode("utf-8"):
        return ["the record is not canonical JSON (sorted keys, two-space indent, one newline)"]
    return []


def commit_form_problems(commit: object) -> list[str]:
    """Why a value is not a full lowercase commit id."""
    if isinstance(commit, str) and _SHA40.match(commit):
        return []
    return [f"run_commit {commit!r} is not 40 lowercase hex characters"]


def untracked_manifest_files(manifest: dict, tracked: set[str]) -> frozenset[str]:
    """The manifest's files that `tracked` does not hold."""
    listed = {path for shard in manifest["shards"] for path in shard["files"]}
    return frozenset(listed - set(tracked))


def untracked_problems(untracked: frozenset[str], pinned: frozenset[str]) -> list[str]:
    """Why the untracked manifest files differ from the pinned set."""
    problems: list[str] = []
    for path in sorted(untracked - pinned):
        problems.append(f"untracked manifest file gained: {path}")
    for path in sorted(pinned - untracked):
        problems.append(f"pinned file is tracked or no longer listed: {path}")
    return problems


def _record() -> dict:
    return json.loads(RECORD_PATH.read_bytes().decode("utf-8"))


def _manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_bytes().decode("utf-8"))


def _known_ids() -> frozenset[str]:
    return frozenset(TOOLS["KNOWN_FAILED_IDS"]) | frozenset(S13_TIMEOUT_IDS)


def test_the_measurement_record_holds_the_close_run_figures() -> None:
    raw = RECORD_PATH.read_bytes()
    record = json.loads(raw.decode("utf-8"))
    assert canonical_problems(raw) == []
    assert set(record) == RECORD_KEYS
    assert measurement_problems(record) == []
    assert snapshot_problems(record, manifest_at(RUN_COMMIT)) == []
    assert all(isinstance(record["statements"][key], str) for key in STATEMENT_KEYS)
    assert [s["seconds"] for s in record["shards"]] == [
        summary_seconds(s["summary_line"]) for s in record["shards"]
    ]
    # Planted defects: each one is reported, with its own message.
    dropped = copy.deepcopy(record)
    dropped["failed_ids"] = dropped["failed_ids"][1:]
    assert measurement_problems(dropped) == ["failed_ids holds 10 ids but the shards failed 11"]
    differs = copy.deepcopy(record)
    shown = differs["shards"][0]["seconds"]
    differs["shards"][0]["seconds"] = shown + 1.0
    assert (
        f"shard-1 seconds {shown + 1.0} differs from its summary line ({shown})"
        in measurement_problems(differs)
    )
    moved = copy.deepcopy(record)
    moved["manifest_snapshot"]["unsharded_collected"] += 1
    assert snapshot_problems(moved, manifest_at(RUN_COMMIT))[0].startswith("manifest_snapshot {")
    assert canonical_problems(raw.replace(b"\n", b"\r\n")) == ["the record holds a CR byte"]
    loose = json.dumps(record, indent=4, sort_keys=True).encode("utf-8") + b"\n"
    assert canonical_problems(loose) == [
        "the record is not canonical JSON (sorted keys, two-space indent, one newline)"
    ]


def test_every_measured_shard_is_inside_the_two_hour_limit() -> None:
    record = _record()
    assert measurement_problems(record) == []
    assert len(record["shards"]) == 3
    for shard in record["shards"]:
        assert 0 < shard["seconds"] < LIMIT_SECONDS, shard["name"]


def test_shards_over_the_resharding_threshold_are_reported_not_failed() -> None:
    record = _record()
    over = over_threshold(record)
    print(f"shards over {RESHARDING_THRESHOLD_SECONDS} s: {over}")
    assert record["shards_over_resharding_threshold"] == over
    assert set(over) <= set(SHARD_NAMES)
    planted = copy.deepcopy(record)
    for shard in planted["shards"]:
        shard["seconds"] = 100.0
    assert over_threshold(planted) == []
    planted["shards"][1]["seconds"] = float(RESHARDING_THRESHOLD_SECONDS) + 0.5
    assert over_threshold(planted) == ["shard-2"]


def _plant(record: dict, form: str) -> dict:
    planted = copy.deepcopy(record)
    if form == "over_limit":
        planted["shards"][1]["seconds"] = 7300.0
    elif form == "zero_seconds":
        planted["shards"][2]["seconds"] = 0
    elif form == "missing_shard":
        del planted["shards"][2]
    elif form == "collected_mismatch":
        planted["shards"][0]["collected"] += 1
    elif form == "dropped_key":
        del planted["collected_total"]
    return planted


_PLANTS: Final[tuple[tuple[str, str], ...]] = (
    ("over_limit", "shard-2 seconds 7300.0 not in (0, 7200)"),
    ("zero_seconds", "shard-3 seconds 0 not in (0, 7200)"),
    ("missing_shard", "shards are not exactly shard-1, shard-2, shard-3"),
    ("collected_mismatch", "shard-1: collected"),
    ("dropped_key", "record keys differ: ['collected_total']"),
)


@pytest.mark.parametrize(("form", "message"), _PLANTS, ids=[form for form, _ in _PLANTS])
def test_a_planted_over_limit_shard_is_refused(form: str, message: str) -> None:
    record = _record()
    assert measurement_problems(record) == []
    problems = measurement_problems(_plant(record, form))
    assert any(message in problem for problem in problems), (form, problems)


def test_the_measured_run_commit_is_in_history() -> None:
    commit = _record()["run_commit"]
    assert commit_form_problems(commit) == []
    assert commit_form_problems(commit[:39]) == [
        f"run_commit {commit[:39]!r} is not 40 lowercase hex characters"
    ]
    assert commit_form_problems(commit.upper()) != []
    head = reader.resolve_head_commit(repository_root=ROOT)
    assert reader.is_ancestor(commit, head, repository_root=ROOT) is True


def test_the_run_failures_are_only_the_known_ids() -> None:
    record = _record()
    known = _known_ids()
    assert len(known) == 11
    assert len(TOOLS["KNOWN_FAILED_IDS"]) == 9
    assert failure_problems(record, known) == []
    assert record["known_failed_ids"] == sorted(known)
    planted = copy.deepcopy(record)
    planted["failed_ids"] = [*planted["failed_ids"], "tests/test_new.py::test_unknown"]
    assert failure_problems(planted, known) == [
        "failed id outside the known ids: tests/test_new.py::test_unknown"
    ]
    shifted = copy.deepcopy(record)
    shifted["known_failed_ids"] = shifted["known_failed_ids"][1:]
    assert failure_problems(shifted, known) == [
        "known_failed_ids differ from the shard tool's nine plus the two S13 ids"
    ]


def test_the_manifest_untracked_files_are_pinned() -> None:
    assert len(PINNED_UNTRACKED_MANIFEST_FILES) == 13
    head = reader.resolve_head_commit(repository_root=ROOT)
    tracked = set(reader.walk_blobs(head, repository_root=ROOT))
    untracked = untracked_manifest_files(_manifest(), tracked)
    problems = untracked_problems(untracked, PINNED_UNTRACKED_MANIFEST_FILES)
    assert problems == [], (
        f"{problems}: update PINNED_UNTRACKED_MANIFEST_FILES deliberately, in a ruled change; "
        "never commit a Wave 2D file to make this pass"
    )


_ONE: Final[str] = "tests/test_dependency_supply_chain_family.py"
_FORMS: Final[tuple[tuple[str, str], ...]] = (
    ("a_pinned_file_gains_tracking", f"pinned file is tracked or no longer listed: {_ONE}"),
    ("the_manifest_gains_an_untracked_file", "untracked manifest file gained: tests/test_zz.py"),
)


@pytest.mark.parametrize(("form", "message"), _FORMS, ids=[form for form, _ in _FORMS])
def test_a_planted_tracked_or_extra_file_moves_the_untracked_set(form: str, message: str) -> None:
    manifest = {"shards": [{"files": sorted(PINNED_UNTRACKED_MANIFEST_FILES)}]}
    tracked: set[str] = set()
    assert (
        untracked_problems(
            untracked_manifest_files(manifest, tracked), PINNED_UNTRACKED_MANIFEST_FILES
        )
        == []
    )
    if form == "a_pinned_file_gains_tracking":
        tracked = {_ONE}
    else:
        more = sorted({*PINNED_UNTRACKED_MANIFEST_FILES, "tests/test_zz.py"})
        manifest = {"shards": [{"files": more}]}
    planted = untracked_manifest_files(manifest, tracked)
    assert planted != PINNED_UNTRACKED_MANIFEST_FILES
    assert untracked_problems(planted, PINNED_UNTRACKED_MANIFEST_FILES) == [message]


# ---------------------------------------------------------------------------------------------
# Round-5 review fixes (39-REVIEW-R5.md, ids CR39R5-*). Every plant is an in-memory copy.
# ---------------------------------------------------------------------------------------------

# CR39R5-C1: the commit the close run measured, as a literal. "In history" alone is true of any
# ancestor and of HEAD. Limit: a literal makes a change deliberate; it cannot prove which commit
# was measured once the run's output files are gone. 39-SUITE-RUN.md is the second written source.
RUN_COMMIT: Final[str] = "d0667e2278268d5721d66490372c3da5a63e0a42"
BASE_COMMIT: Final[str] = "87b5711700d9c5446c81c4686210d3860d4d17b8"
RECORD_RELATIVE: Final[str] = ".planning/suite-runtime/SUITE-MEASURE-PHASE-39.json"
THIS_RELATIVE: Final[str] = "tests/test_demo3_debt_suite_measurement.py"
MANIFEST_RELATIVE: Final[str] = "tests/suite_shards.json"


def tree_at(commit: str) -> set[str]:
    """The paths of the tree at a commit."""
    return set(reader.walk_blobs(commit, repository_root=ROOT))


def manifest_files_at(commit: str) -> dict[str, list[str]]:
    """Each shard's file list, as the manifest's blob at a commit holds it."""
    manifest = json.loads(rb.blob_bytes_at(commit, MANIFEST_RELATIVE).decode("utf-8"))
    return {shard["name"]: shard["files"] for shard in manifest["shards"]}


def manifest_at(commit: str) -> dict:
    """The parsed manifest, as its blob at a commit holds it."""
    return json.loads(rb.blob_bytes_at(commit, MANIFEST_RELATIVE).decode("utf-8"))


def files_problems(record: dict, manifest_files: dict[str, list[str]], commit: str) -> list[str]:
    """Why a shard's `files` are not the manifest's list for that shard, in the manifest's order."""
    return [
        f"{shard['name']}: files differ from the manifest's at {commit}"
        for shard in record["shards"]
        if shard["files"] != manifest_files.get(shard["name"])
    ]


def run_commit_problems(record: dict, measured: str, tree, manifest_files) -> list[str]:
    """Why the record is not bound to the measured commit.

    `measured` is the pinned commit; `tree(commit)` returns that commit's paths and
    `manifest_files(commit)` its manifest's file lists. The record must name `measured`; the
    tree it names must hold neither the record nor this test file, because a test that reads
    the record cannot be inside the tree the run measured; and each shard's `files` must be the
    manifest's at that commit.
    """
    commit = record["run_commit"]
    problems: list[str] = []
    if commit != measured:
        problems.append(f"run_commit {commit} is not the measured commit {measured}")
    paths = tree(commit)
    for relative in (RECORD_RELATIVE, THIS_RELATIVE):
        if relative in paths:
            problems.append(f"{relative} exists in the tree at {commit}, so it was not measured")
    return problems + files_problems(record, manifest_files(commit), commit)


def test_the_record_names_the_measured_commit_and_is_absent_from_it() -> None:
    record = _record()
    assert record["run_commit"] == RUN_COMMIT
    assert run_commit_problems(record, RUN_COMMIT, tree_at, manifest_files_at) == []
    at_run = tree_at(RUN_COMMIT)
    assert RECORD_RELATIVE not in at_run
    assert THIS_RELATIVE not in at_run
    assert MANIFEST_RELATIVE in at_run
    files = manifest_files_at(RUN_COMMIT)
    assert [shard["files"] for shard in record["shards"]] == [files[name] for name in SHARD_NAMES]
    # Another ancestor, the Phase 39 base: in history, and not the commit measured.
    base = dict(record, run_commit=BASE_COMMIT)
    assert commit_form_problems(BASE_COMMIT) == []
    problems = run_commit_problems(base, RUN_COMMIT, tree_at, manifest_files_at)
    assert problems[0] == f"run_commit {BASE_COMMIT} is not the measured commit {RUN_COMMIT}"
    # Even if the pin were moved to the base, its manifest does not hold the files the run ran.
    moved = run_commit_problems(base, BASE_COMMIT, tree_at, manifest_files_at)
    assert moved and all("files differ from the manifest's at " + BASE_COMMIT in p for p in moved)
    assert problems[1:] == moved
    # HEAD itself: in history too, but its tree holds the record and this file.
    head = reader.resolve_head_commit(repository_root=ROOT)
    assert head != RUN_COMMIT
    at_head = dict(record, run_commit=head)
    problems = run_commit_problems(at_head, RUN_COMMIT, tree_at, manifest_files_at)
    assert problems[:3] == [
        f"run_commit {head} is not the measured commit {RUN_COMMIT}",
        f"{RECORD_RELATIVE} exists in the tree at {head}, so it was not measured",
        f"{THIS_RELATIVE} exists in the tree at {head}, so it was not measured",
    ]
    assert run_commit_problems(at_head, head, tree_at, manifest_files_at) == problems[1:]


# CR39R5-W1: pytest's own final line, read whole:
# `[N failed, ]N passed[, N skipped] in S (H:MM:SS)`.
_SUMMARY_LINE: Final = re.compile(
    r"^(?:(\d+) failed, )?(\d+) passed(?:, (\d+) skipped)? "
    r"in ([0-9]+\.[0-9]+)s \((\d+):(\d\d):(\d\d)\)$"
)


def summary_problems(record: dict) -> list[str]:
    """Why a shard's counts are not the ones its own summary line and the failed ids state.

    The whole line is parsed: its failed, passed and skipped figures equal the shard's counts
    (an absent word is 0), its seconds equal the shard's seconds, and its clock is those seconds
    in whole hours, minutes and seconds. The number of the record's failed ids whose file is in
    the shard's `files` equals the shard's `failed`, and `files` is not empty.
    """
    problems: list[str] = []
    for shard in record["shards"]:
        name = shard["name"]
        counts = (shard["failed"], shard["passed"], shard["skipped"])
        found = _SUMMARY_LINE.match(shard["summary_line"])
        if not found:
            problems.append(f"{name}: the summary line does not parse")
        else:
            stated = tuple(int(found.group(number) or 0) for number in (1, 2, 3))
            if stated != counts:
                why = f"the summary line states {stated}, the counts are {counts}"
                problems.append(f"{name}: {why}")
            if float(found.group(4)) != shard["seconds"]:
                problems.append(f"{name}: the summary line's seconds differ from the shard's")
            clock = int(found.group(5)) * 3600 + int(found.group(6)) * 60 + int(found.group(7))
            if clock != int(float(found.group(4))):
                problems.append(f"{name}: the summary line's clock is not its seconds")
        if not shard["files"]:
            problems.append(f"{name}: files is empty")
        inside = sum(1 for node in record["failed_ids"] if node.split("::")[0] in shard["files"])
        if inside != shard["failed"]:
            why = f"failed is {shard['failed']} but {inside} failed ids are in its files"
            problems.append(f"{name}: {why}")
    return problems


def test_each_shards_counts_equal_its_summary_line_and_its_files_the_manifests() -> None:
    record = _record()
    assert summary_problems(record) == []
    files = manifest_files_at(RUN_COMMIT)
    assert files_problems(record, files, RUN_COMMIT) == []
    for shard in record["shards"]:
        assert shard["files"] and shard["files"] == files[shard["name"]]
    # 1. Counts moved between two shards with every total kept; both lines left as they were.
    moved = copy.deepcopy(record)
    moved["shards"][0]["failed"] -= 1
    moved["shards"][0]["passed"] += 1
    moved["shards"][1]["failed"] += 1
    moved["shards"][1]["passed"] -= 1
    assert measurement_problems(moved) == []
    assert summary_problems(moved) == [
        "shard-1: the summary line states (5, 2133, 0), the counts are (4, 2134, 0)",
        "shard-1: failed is 4 but 5 failed ids are in its files",
        "shard-2: the summary line states (2, 2211, 1), the counts are (3, 2210, 1)",
        "shard-2: failed is 3 but 2 failed ids are in its files",
    ]
    # 2. A summary line that disagrees with the counts, or is not pytest's line at all.
    wrong = copy.deepcopy(record)
    wrong["shards"][0]["summary_line"] = "500 failed, 1638 passed in 5959.28s (1:39:19)"
    assert measurement_problems(wrong) == []
    assert summary_problems(wrong) == [
        "shard-1: the summary line states (500, 1638, 0), the counts are (5, 2133, 0)"
    ]
    wrong["shards"][0]["summary_line"] = "anything at all in 5959.28s"
    assert measurement_problems(wrong) == []
    assert summary_problems(wrong) == ["shard-1: the summary line does not parse"]
    wrong["shards"][0]["summary_line"] = "5 failed, 2133 passed in 5959.28s (0:10:00)"
    assert summary_problems(wrong) == ["shard-1: the summary line's clock is not its seconds"]
    # 3. `files` replaced, emptied, or reordered.
    replaced = copy.deepcopy(record)
    replaced["shards"][0]["files"] = ["x"]
    assert measurement_problems(replaced) == []
    assert files_problems(replaced, files, RUN_COMMIT) == [
        f"shard-1: files differ from the manifest's at {RUN_COMMIT}"
    ]
    assert summary_problems(replaced) == ["shard-1: failed is 5 but 0 failed ids are in its files"]
    replaced["shards"][0]["files"] = []
    assert summary_problems(replaced)[0] == "shard-1: files is empty"
    replaced["shards"][0]["files"] = list(reversed(files["shard-1"]))
    assert files_problems(replaced, files, RUN_COMMIT) == [
        f"shard-1: files differ from the manifest's at {RUN_COMMIT}"
    ]


# CR39R5-W2: the Evidence cells of the four rows the close run closed, pinned by the sha256 of
# the cell as the disposition record holds it (measured by script after the wording edits of
# CR39R5-W5 and W6). Three of the four name the run commit; TD33-04a names no commit, because
# its set was not measured by the run.
CLOSED_EVIDENCE_SHA256: Final[dict[str, str]] = {
    "TD33-01": "ae23f9947f53e338859ca5ce914ca56bb85b4bd16f71da860e1f0ac413bfc2f0",
    "TD33-02": "1e73db70faaf22c2da4b16b3257454e802f3f50339b2ecefbd18ee319f2aa0e9",
    "TD33-04a": "50b9e5d6cd060f281f82b9dc1513bc980763491c20fda7c42d576e5fa73114f8",
    "TDMS-01c": "c2e88c78acbcddfbb195f2664fe0cdb9a7006e13f2e8a37d2dc3c9f2e2791601",
}
ROWS_NAMING_THE_RUN_COMMIT: Final[frozenset[str]] = frozenset({"TD33-01", "TD33-02", "TDMS-01c"})
_ANY_SHA40: Final = re.compile(r"(?<![0-9a-f])[0-9a-f]{40}(?![0-9a-f])")


def totals_sentence(record: dict) -> str:
    """The run's totals as row TDMS-01c states them, built from the record."""
    shards = record["shards"]
    keys = ("failed", "passed", "skipped")
    failed, passed, skipped = (sum(shard[key] for shard in shards) for key in keys)
    total = record["collected_total"]
    return f"The run collected {total}: {failed} failed, {passed} passed, {skipped} skipped"


def closed_evidence_problems(rows, record: dict, measured: str) -> list[str]:
    """Why the Evidence of a row the close run closed is not what the record and the pins hold.

    `rows` are parsed disposition rows. Each of the four cells equals its pinned text and names
    the measurement record's path; the three that state run figures hold `measured` and no
    other commit id, and TD33-04a holds none; TDMS-01c states the record's own totals.
    """
    problems: list[str] = []
    by_id = {row[0]: row for row in rows}
    for row_id, pinned in sorted(CLOSED_EVIDENCE_SHA256.items()):
        if row_id not in by_id:
            problems.append(f"{row_id}: the row is absent")
            continue
        evidence = by_id[row_id][4]
        if hashlib.sha256(evidence.encode("utf-8")).hexdigest() != pinned:
            problems.append(f"{row_id}: the Evidence cell is not the pinned text")
        if f"`{RECORD_RELATIVE}`" not in evidence:
            problems.append(f"{row_id}: the Evidence does not name the measurement record")
        commits = list(dict.fromkeys(_ANY_SHA40.findall(evidence)))
        expected = [measured] if row_id in ROWS_NAMING_THE_RUN_COMMIT else []
        if commits != expected:
            why = f"the Evidence holds the commit ids {commits}, not {expected}"
            problems.append(f"{row_id}: {why}")
        if row_id == "TDMS-01c" and totals_sentence(record) not in evidence:
            problems.append(f"{row_id}: the Evidence does not state the record's totals")
    return problems


def test_the_evidence_of_the_four_rows_the_close_run_closed_is_pinned() -> None:
    # CR39R5-W2: the reviewer's inputs. Each passed every earlier check.
    record = _record()
    rows = debt_records.parse_record(debt_records.disposition_text())["disp"]
    assert closed_evidence_problems(rows, record, RUN_COMMIT) == []
    assert set(CLOSED_EVIDENCE_SHA256) == set(debt_records.CLOSE_RUN_ROWS)
    assert totals_sentence(record) == "The run collected 7141: 11 failed, 7129 passed, 1 skipped"
    real = {row[0]: row for row in rows}
    for row_id in CLOSED_EVIDENCE_SHA256:
        assert real[row_id][2:4] == ("closed", "check"), row_id
        assert "|" not in real[row_id][4]

    def found(row_id: str, old: str, new: str) -> list[str]:
        evidence = real[row_id][4]
        assert evidence.count(old) >= 1
        planted = [
            row[:4] + (evidence.replace(old, new),) if row[0] == row_id else row for row in rows
        ]
        return closed_evidence_problems(planted, record, RUN_COMMIT)

    # 1. The totals of TDMS-01c replaced by other figures.
    assert found("TDMS-01c", "11 failed, 7129 passed", "0 failed, 7140 passed") == [
        "TDMS-01c: the Evidence cell is not the pinned text",
        "TDMS-01c: the Evidence does not state the record's totals",
    ]
    # 2. The run commit of TD33-01 replaced by another ancestor.
    assert found("TD33-01", RUN_COMMIT, BASE_COMMIT) == [
        "TD33-01: the Evidence cell is not the pinned text",
        f"TD33-01: the Evidence holds the commit ids {[BASE_COMMIT]}, not {[RUN_COMMIT]}",
    ]
    # 3. The record's path replaced by a file that does not exist.
    assert found("TD33-01", "SUITE-MEASURE-PHASE-39.json", "SUITE-MEASURE-PHASE-40.json") == [
        "TD33-01: the Evidence cell is not the pinned text",
        "TD33-01: the Evidence does not name the measurement record",
    ]
    # 4. A sentence appended to TD33-02 that the record does not hold.
    assert found("TD33-02", "(row TD33-03).", "(row TD33-03). Planted sentence.") == [
        "TD33-02: the Evidence cell is not the pinned text"
    ]
    # A commit id added to the row that names none, and a row that is gone.
    assert found("TD33-04a", "(D39-15).", f"(D39-15). At {RUN_COMMIT}.") == [
        "TD33-04a: the Evidence cell is not the pinned text",
        f"TD33-04a: the Evidence holds the commit ids {[RUN_COMMIT]}, not []",
    ]
    fewer = [row for row in rows if row[0] != "TD33-02"]
    assert closed_evidence_problems(fewer, record, RUN_COMMIT) == ["TD33-02: the row is absent"]
    # The record's own totals moved: the row no longer states them.
    other = copy.deepcopy(record)
    other["collected_total"] += 1
    assert closed_evidence_problems(rows, other, RUN_COMMIT) == [
        "TDMS-01c: the Evidence does not state the record's totals"
    ]


# CR39R5-W7: one planted dict edit and one exact message for each limb of
# `measurement_problems` that had no control. Each row is (form, path into the record, the
# value planted there or a function of the old value, the message).
_S1: Final[tuple] = ("shards", 0)
MORE_PLANTS: Final[tuple[tuple[str, tuple, object, str], ...]] = (
    ("record_kind", ("record_kind",), "x", "record_kind is 'x', expected 'suite_measurement'"),
    ("schema_version", ("schema_version",), 2, "schema_version is 2, expected 1"),
    ("phase", ("phase",), "40", "phase is '40', expected '39'"),
    ("procedure", ("procedure",), "x", f"procedure is 'x', expected {PROCEDURE!r}"),
    ("limit_seconds", ("limit_seconds",), 7201, "limit_seconds is 7201, expected 7200"),
    (
        "resharding_threshold",
        ("resharding_threshold_seconds",),
        3601,
        "resharding_threshold_seconds is 3601, expected 3600",
    ),
    (
        "run_commit_form",
        ("run_commit",),
        str.upper,
        "run_commit is not 40 lowercase hex characters",
    ),
    ("measured_on", ("measured_on",), "13 October 2026", "measured_on is not a date"),
    ("shard_extra_key", (*_S1, "extra"), 1, "shard-1: shard keys differ: ['extra']"),
    (
        "files_shape",
        (*_S1, "files"),
        [],
        "shard-1: files is not a non-empty sorted list without repeats",
    ),
    ("files_unsorted", (*_S1, "files"), lambda old: old[::-1], "shard-1: files is not a non-empty"),
    ("count_negative", (*_S1, "passed"), -1, "shard-1: a count is not a non-negative integer"),
    ("count_float", (*_S1, "failed"), 5.5, "shard-1: a count is not a non-negative integer"),
    ("seconds_text", (*_S1, "seconds"), "5959.28", "shard-1: seconds is not a number"),
    ("seconds_boolean", (*_S1, "seconds"), True, "shard-1: seconds is not a number"),
    (
        "line_without_seconds",
        (*_S1, "summary_line"),
        "5 failed, 2133 passed",
        "shard-1: the summary line carries no seconds figure",
    ),
    ("output_sha256", (*_S1, "output_sha256"), "x", "shard-1: output_sha256 is not 64 hex"),
    (
        "collected_total",
        ("collected_total",),
        lambda old: old + 1,
        "collected_total 7142 is not the sum 7141",
    ),
    (
        "failed_ids_unsorted",
        ("failed_ids",),
        lambda old: old[::-1],
        "failed_ids is not a sorted list without repeats",
    ),
    (
        "failed_ids_repeated",
        ("failed_ids",),
        lambda old: [old[0], *old[:-1]],
        "failed_ids is not a sorted list without repeats",
    ),
    (
        "known_not_eleven",
        ("known_failed_ids",),
        lambda old: old[1:],
        "known_failed_ids is not a sorted list of eleven distinct ids",
    ),
    (
        "over_threshold_list",
        ("shards_over_resharding_threshold",),
        [],
        "shards_over_resharding_threshold differs from the shards' seconds",
    ),
    (
        "statement_missing",
        ("statements",),
        lambda old: {key: value for key, value in old.items() if key != "suite03"},
        "statements are not exactly manifest, ceiling_test and suite03",
    ),
    ("statement_blank", ("statements", "manifest"), "  ", "statement manifest is empty"),
    ("at_the_limit", (*_S1, "seconds"), 7200.0, "shard-1 seconds 7200.0 not in (0, 7200)"),
)


def _planted_at(record: dict, path: tuple, value: object) -> dict:
    planted = copy.deepcopy(record)
    holder = planted
    for key in path[:-1]:
        holder = holder[key]
    old = holder.get(path[-1]) if isinstance(holder, dict) else holder[path[-1]]
    holder[path[-1]] = value(old) if callable(value) else value
    return planted


@pytest.mark.parametrize(
    ("form", "path", "value", "message"), MORE_PLANTS, ids=[plant[0] for plant in MORE_PLANTS]
)
def test_each_limb_of_the_measurement_check_has_a_planted_control(
    form: str, path: tuple, value: object, message: str
) -> None:
    record = _record()
    assert measurement_problems(record) == []
    planted = _planted_at(record, path, value)
    assert planted != record, form
    problems = measurement_problems(planted)
    assert any(message in problem for problem in problems), (form, problems)


def test_the_two_hour_limit_is_exclusive_and_the_shard_limbs_fire_alone() -> None:
    # CR39R5-W7: the boundary itself, and two limbs `measurement_problems` cannot reach because
    # it checks the shard names first.
    record = _record()
    shard = copy.deepcopy(record["shards"][0])
    assert _shard_problems(shard, "shard-1") == []
    for seconds, clock in ((7199.99, "1:59:59"), (0.01, "0:00:00")):
        inside = dict(shard, seconds=seconds, summary_line=f"5 failed, 2133 passed in {seconds}s")
        assert _shard_problems(inside, "shard-1") == [], (seconds, clock)
    for seconds in (7200.0, 7200, 7200.01, 0, 0.0, -1.0):
        outside = dict(shard, seconds=seconds, summary_line=f"5 failed, 2133 passed in {seconds}s")
        problems = _shard_problems(outside, "shard-1")
        assert f"shard-1 seconds {seconds} not in (0, 7200)" in problems, (seconds, problems)
    assert _shard_problems("x", "shard-1") == ["shard-1: the shard entry is not an object"]
    assert _shard_problems(shard, "shard-2") == ["shard-2: the shard is named 'shard-1'"]
    for value in (float("nan"), float("inf")):
        odd = dict(shard, seconds=value)
        assert any("seconds" in problem for problem in _shard_problems(odd, "shard-1")), value
