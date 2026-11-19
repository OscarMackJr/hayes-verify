"""Assign test files to shards and compare run outputs. Launches no test run.

This script assigns files to shards (longest-first to the least-loaded shard,
ties by path then lowest shard index, no hashing) and compares the captured
text of an unsharded pytest run with the union of the shard runs, by node id.
It never starts pytest and never touches the network. It is not the contract:
the committed manifest tests/suite_shards.json is the contract.
"""

import argparse
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

_KNOWN_FAILED_PAIRS = (
    (
        "tests/test_demo1a_certification_gate_record.py",
        "test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest",
    ),
    (
        "tests/test_demo1a_certification_replay.py",
        "test_each_golden_replays_through_the_entry_point_and_reproduces",
    ),
    (
        "tests/test_demo1a_certification_replay.py",
        "test_main_exits_non_zero_under_a_shadowed_hayes_verify",
    ),
    (
        "tests/test_demo1a_readonly_proof.py",
        "test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch",
    ),
    (
        "tests/test_demo1a_readonly_proof.py",
        "test_the_layers_hold_together_and_cover_what_they_claim",
    ),
    (
        "tests/test_demo1a_readonly_proof.py",
        "test_no_reflog_identity_enters_the_record",
    ),
    (
        "tests/test_demo1a_reconciliation.py",
        "test_the_committed_record_equals_a_fresh_build",
    ),
    (
        "tests/test_governance_coverage_phase_fourteen_checkpoint.py",
        "test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries",
    ),
    (
        "tests/test_governance_gate_mutation_kills.py",
        "test_the_mutation_harness_is_not_vacuous_and_restores_every_module",
    ),
)

KNOWN_FAILED_IDS = tuple(f"{path}::{name}" for path, name in _KNOWN_FAILED_PAIRS)
V61_EXPECTED_FAILED_IDS = (
    # DEMO-1A certification: 50-XF-DIAGNOSIS.md:80, :96, :109; 50-CHECKPOINT-XF.md:26
    (
        "tests/test_demo1a_certification_gate_record.py::"
        "test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest"
    ),
    (
        "tests/test_demo1a_certification_replay.py::"
        "test_each_golden_replays_through_the_entry_point_and_reproduces"
    ),
    (
        "tests/test_demo1a_certification_replay.py::"
        "test_main_exits_non_zero_under_a_shadowed_hayes_verify"
    ),
    # reflog: 50-XF-DIAGNOSIS.md:122, :137, :149, :161; 50-CHECKPOINT-XF.md:42
    (
        "tests/test_demo1a_readonly_proof.py::"
        "test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch"
    ),
    (
        "tests/test_demo1a_readonly_proof.py::"
        "test_the_layers_hold_together_and_cover_what_they_claim"
    ),
    (
        "tests/test_demo1a_readonly_proof.py::"
        "test_no_reflog_identity_enters_the_record"
    ),
    (
        "tests/test_demo1a_reconciliation.py::"
        "test_the_committed_record_equals_a_fresh_build"
    ),
    # fence-mask: 50-XF-DIAGNOSIS.md:177, :194; 50-CHECKPOINT-XF.md:58
    (
        "tests/test_governance_coverage_phase_fourteen_checkpoint.py::"
        "test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries"
    ),
    (
        "tests/test_governance_gate_mutation_kills.py::"
        "test_the_mutation_harness_is_not_vacuous_and_restores_every_module"
    ),
    # S13 timeouts: 50-XF-DIAGNOSIS.md:207, :221; 50-CHECKPOINT-XF.md:74
    (
        "tests/test_demo0_terminal_determinism.py::"
        "test_a_non_volatile_or_sibling_difference_between_builds_is_detected"
    ),
    (
        "tests/test_demo0_terminal_determinism.py::"
        "test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist"
    ),
    # provenance: 50-XF-DIAGNOSIS.md:233, :253; 50-CHECKPOINT-XF.md:90
    (
        "tests/test_demo0_summary.py::"
        "test_a_stale_provenance_value_is_detected"
    ),
    (
        "tests/test_demo0_summary.py::"
        "test_every_provenance_entry_resolves_to_the_emitted_value"
    ),
)
# v6.2 (53-CONTEXT.md D53-01..D53-05): the V61 ids less #8-#11, fixed under D53-03 and D53-04.
V62_EXPECTED_FAILED_IDS = V61_EXPECTED_FAILED_IDS[:7] + V61_EXPECTED_FAILED_IDS[11:]

_SUMMARY_HEADER = "short test summary info"
_STATUS_RE = re.compile(r"^(PASSED|FAILED|SKIPPED|ERROR|XFAIL|XPASS) (.*)$")
_ID_RE = re.compile(r"^tests/[A-Za-z0-9_]+\.py::\S.*$")
_FINAL_RE = re.compile(
    r"^(?:=+ )?(\d+ [a-z]+(?:, \d+ [a-z]+)*) in ([0-9.]+) ?s(?: \([0-9:]+\))?(?: =+)?$"
)
_COUNT_WORDS = {
    "failed": "failed",
    "passed": "passed",
    "skipped": "skipped",
    "error": "error",
    "errors": "error",
    "warning": None,
    "warnings": None,
    "xfailed": None,
    "xpassed": None,
    "deselected": None,
}


class RunOutputError(ValueError):
    """A run output or a junit file that cannot be read as a result."""


def assign(seconds_by_file, shard_count=3):
    """Longest-first to the least-loaded shard; ties by path, then lowest index."""
    loads = [0.0] * shard_count
    shards = [[] for _ in range(shard_count)]
    ordered = sorted(seconds_by_file.items(), key=lambda kv: (-kv[1], kv[0]))
    for path, secs in ordered:
        index = min(range(shard_count), key=lambda k: (loads[k], k))
        shards[index].append(path)
        loads[index] += secs
    return [sorted(shard) for shard in shards], loads


def _stems_of(known_files):
    """Map each known file's junit stem to its path; refuse two files with one stem."""
    stems = {}
    for path in known_files:
        stem = Path(path).stem
        if stem in stems:
            raise RunOutputError(f"two known files share the junit stem {stem!r}")
        stems[stem] = path
    return stems


def file_seconds_from_xml(xml_text, known_files):
    """Sum junit testcase seconds per file; every known file is seeded at 0.0."""
    stems = _stems_of(known_files)
    totals = {path: 0.0 for path in known_files}
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        raise RunOutputError(f"junit XML does not parse: {exc}") from exc
    for case in root.iter("testcase"):
        classname = case.get("classname") or ""
        stem = next((part for part in classname.split(".") if part in stems), None)
        if stem is None:
            raise RunOutputError(f"testcase maps to no known file: {classname!r}")
        totals[stems[stem]] += float(case.get("time") or 0.0)
    return totals


def _split_id(rest):
    """Return the node id of a FAILED, SKIPPED or ERROR line body."""
    head = rest.split(" - ", 1)[0]
    if "[" in head and not head.endswith("]"):
        end = rest.rfind("]")
        tail = rest.find(" - ", end + 1)
        head = rest if tail < 0 else rest[:tail]
    return head.strip()


def parse_run_output(text):
    """Read the -rA block and the final line of a run; refuse a cut-off run."""
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if _SUMMARY_HEADER in line), None)
    if start is None:
        raise RunOutputError("no short test summary block: the run is cut off")
    sets = {name: set() for name in ("passed", "failed", "skipped", "error", "xfail", "xpass")}
    final = None
    for line in lines[start + 1:]:
        line = line.rstrip()
        found = _FINAL_RE.match(line)
        if found:
            final = found
            continue
        status = _STATUS_RE.match(line)
        if not status:
            continue
        kind, rest = status.group(1), status.group(2)
        node = rest.strip() if kind in ("PASSED", "XFAIL", "XPASS") else _split_id(rest)
        if not _ID_RE.match(node):
            raise RunOutputError(f"status line with an unparseable id: {line[:120]!r}")
        sets[kind.lower()].add(node)
    if final is None:
        raise RunOutputError("no final summary line: the run is cut off")
    counts = {"failed": 0, "passed": 0, "skipped": 0, "error": 0}
    for number, word in re.findall(r"(\d+) ([a-z]+)", final.group(1)):
        if word not in _COUNT_WORDS:
            raise RunOutputError(f"unknown word in the final summary line: {word!r}")
        key = _COUNT_WORDS[word]
        if key:
            counts[key] += int(number)
    for key, value in counts.items():
        if value != len(sets[key]):
            raise RunOutputError(
                f"final line counts {value} {key} but {len(sets[key])} ids were read"
            )
    result = dict(sets)
    result["counts"] = counts
    result["seconds"] = float(final.group(2))
    return result


def _status_map(parsed):
    mapping = {}
    for kind in ("passed", "failed", "skipped", "error"):
        for node in parsed[kind]:
            mapping[node] = kind
    return mapping


def compare(baseline_text, shard_texts, expected_failed=V61_EXPECTED_FAILED_IDS):
    """Return problem strings; the list is empty when the runs are node-id equal."""
    problems = []
    try:
        base = parse_run_output(baseline_text)
    except RunOutputError as exc:
        return [f"baseline refused: {exc}"]
    shards = []
    for number, text in enumerate(shard_texts, start=1):
        try:
            shards.append(parse_run_output(text))
        except RunOutputError as exc:
            problems.append(f"shard {number} refused: {exc}")
    if problems:
        return problems
    union = {name: set() for name in ("passed", "failed", "skipped", "error")}
    seen = {}
    for number, run in enumerate(shards, start=1):
        for kind, bucket in union.items():
            for node in run[kind]:
                if node in seen:
                    problems.append(f"id in two shard runs ({seen[node]}, {number}): {node}")
                seen[node] = number
                bucket.add(node)
    for node in sorted(base["passed"] - union["passed"]):
        problems.append(f"missing from the shards (passed in baseline): {node}")
    for node in sorted(union["passed"] - base["passed"]):
        problems.append(f"extra in the shards (not passed in baseline): {node}")
    base_map, union_map = _status_map(base), _status_map(union)
    for node in sorted(set(base_map) & set(union_map)):
        if base_map[node] != union_map[node]:
            problems.append(f"moved {base_map[node]} to {union_map[node]}: {node}")
    expected = set(expected_failed)
    for label, failed in (("baseline", base["failed"]), ("shards", union["failed"])):
        if failed != expected:
            problems.append(
                f"{label} failed set differs from the expected set: "
                f"unexpected {sorted(failed - expected)} absent {sorted(expected - failed)}"
            )
    if base["skipped"] != union["skipped"]:
        problems.append(
            f"skipped sets differ: baseline {sorted(base['skipped'])} "
            f"shards {sorted(union['skipped'])}"
        )
    for label, run in (("baseline", base), ("shards", union)):
        for node in sorted(run["error"]):
            problems.append(f"{label} error id: {node}")
    return problems


def collection_partition_problems(whole_ids, shard_id_lists):
    """Problems for an overlap, a gap or a stray id between whole and shard lists."""
    problems = []
    whole = set(whole_ids)
    seen = {}
    for number, ids in enumerate(shard_id_lists, start=1):
        for node in ids:
            if node in seen and seen[node] != number:
                problems.append(f"id in two shards ({seen[node]}, {number}): {node}")
            seen.setdefault(node, number)
            if node not in whole:
                problems.append(f"id in shard {number} absent from the whole tree: {node}")
    for node in sorted(whole - set(seen)):
        problems.append(f"id in no shard: {node}")
    return problems


S13_TIMEOUT_IDS = (
    (
        "tests/test_demo0_terminal_determinism.py::"
        "test_a_non_volatile_or_sibling_difference_between_builds_is_detected"
    ),
    (
        "tests/test_demo0_terminal_determinism.py::"
        "test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist"
    ),
)
EXPECTED_FAILED_IDS = KNOWN_FAILED_IDS + S13_TIMEOUT_IDS + (
    (
        "tests/test_demo0_summary.py::"
        "test_a_stale_provenance_value_is_detected"
    ),
    (
        "tests/test_demo0_summary.py::"
        "test_every_provenance_entry_resolves_to_the_emitted_value"
    ),
)
ESTIMATE_RULE = "the seconds of the file's own single-file run, with its summary line"
ESTIMATE_KEYS = {"estimates_version", "rule", "entries"}
ESTIMATE_ENTRY_KEYS = {"path", "seconds", "summary_line"}


class EstimateError(ValueError):
    """An estimates file or an untimed file that cannot be weighed."""


def file_case_counts_from_xml(xml_text, known_files):
    """Count junit testcases per file; every known file is seeded at 0."""
    stems = _stems_of(known_files)
    counts = {path: 0 for path in known_files}
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        raise RunOutputError(f"junit XML does not parse: {exc}") from exc
    for case in root.iter("testcase"):
        classname = case.get("classname") or ""
        stem = next((part for part in classname.split(".") if part in stems), None)
        if stem is None:
            raise RunOutputError(f"testcase maps to no known file: {classname!r}")
        counts[stems[stem]] += 1
    return counts


def merged_junit(xml_texts, known_files):
    """Per-file seconds and testcase counts summed over every junit text."""
    seconds = {path: 0.0 for path in known_files}
    cases = {path: 0 for path in known_files}
    for text in xml_texts:
        for path, value in file_seconds_from_xml(text, known_files).items():
            seconds[path] += value
        for path, value in file_case_counts_from_xml(text, known_files).items():
            cases[path] += value
    return seconds, cases


def load_estimates(text, known_files):
    """Read the estimates file; refuse any shape or figure that does not hold."""
    import math

    try:
        data = json.loads(text)
    except (ValueError, TypeError, RecursionError) as exc:
        raise EstimateError(f"estimates do not parse: {exc}") from exc
    if not isinstance(data, dict) or set(data) != ESTIMATE_KEYS:
        raise EstimateError("estimates keys differ")
    if type(data["estimates_version"]) is not int or data["estimates_version"] != 1:
        raise EstimateError("estimates_version is not 1")
    if data["rule"] != ESTIMATE_RULE:
        raise EstimateError("rule is not the stated rule")
    entries = data["entries"]
    if not isinstance(entries, list):
        raise EstimateError("entries is not a list")
    known = set(known_files)
    result = {}
    paths = []
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict) or set(entry) != ESTIMATE_ENTRY_KEYS:
            label = entry.get("path", index) if isinstance(entry, dict) else index
            raise EstimateError(f"entry keys differ: {label}")
        path = entry["path"]
        if type(path) is not str or path not in known:
            raise EstimateError(f"entry for an unknown file: {path}")
        if path in result:
            raise EstimateError(f"duplicate entry: {path}")
        figure = entry["seconds"]
        try:
            positive = type(figure) in (int, float) and math.isfinite(figure) and figure > 0
        except OverflowError:
            positive = False
        if not positive:
            raise EstimateError(f"seconds is not a positive number: {path}")
        line = entry["summary_line"]
        found = _FINAL_RE.match(line) if isinstance(line, str) else None
        if found is None:
            raise EstimateError(f"summary line has no seconds figure: {path}")
        pairs = re.findall(r"(\d+) ([a-z]+)", found.group(1))
        allowed = {"passed", "skipped", "xfailed", "xpassed", "deselected", "warning", "warnings"}
        passed = sum(int(number) for number, word in pairs if word == "passed")
        if passed < 1 or {word for _, word in pairs} - allowed:
            raise EstimateError(f"summary line is not a passing run: {path}")
        try:
            shown = float(found.group(2))
        except ValueError as exc:
            raise EstimateError(f"summary line has no seconds figure: {path}") from exc
        if not math.isfinite(shown):
            raise EstimateError(f"summary line has no seconds figure: {path}")
        if shown != float(figure):
            raise EstimateError(f"seconds differ from the summary line: {path}")
        paths.append(path)
        result[path] = float(entry["seconds"])
    if paths != sorted(paths):
        raise EstimateError("entries are not sorted by path")
    return result


def weigh(seconds, cases, estimates):
    """Weight per file: junit seconds when it has a testcase, else its estimate."""
    import math

    def sound(value, floor_open):
        try:
            ok = type(value) in (int, float) and math.isfinite(value) and value >= 0
            return ok and (not floor_open or round(value, 3) > 0)
        except OverflowError:
            return False

    weights = {}
    for path in sorted(seconds):
        if not sound(seconds[path], False):
            raise EstimateError(f"junit seconds is not a finite non-negative number: {path}")
    for path in sorted(estimates):
        if not sound(estimates[path], True):
            raise EstimateError(f"estimate is not a finite positive number: {path}")
    for path in sorted(seconds):
        if cases.get(path, 0) >= 1:
            if path in estimates:
                raise EstimateError(f"estimate for a timed file: {path}")
            weights[path] = round(seconds[path], 3)
        else:
            if path not in estimates:
                raise EstimateError(f"untimed file with no estimate: {path}")
            weights[path] = round(estimates[path], 3)
    return weights


def union_problems(whole_ids, run_texts, expected_failed=V61_EXPECTED_FAILED_IDS):
    """Problems with the union of several runs against the whole-tree id set."""
    parsed = []
    refused = []
    for number, text in enumerate(run_texts, start=1):
        try:
            parsed.append(parse_run_output(text))
        except RunOutputError as exc:
            refused.append(f"run {number} refused: {exc}")
    if refused:
        return refused
    kinds = ("passed", "failed", "skipped", "error", "xfail", "xpass")
    id_lists = [sorted(set().union(*(run[kind] for kind in kinds))) for run in parsed]
    problems = collection_partition_problems(whole_ids, id_lists)
    failed = set().union(*(run["failed"] for run in parsed)) if parsed else set()
    expected = set(expected_failed)
    if failed != expected:
        problems.append(
            f"failed set differs: unexpected {sorted(failed - expected)} "
            f"absent {sorted(expected - failed)}"
        )
    for run in parsed:
        for node in sorted(run["error"]):
            problems.append(f"error id: {node}")
    # The skipped ids of the Phase 39 close run; any other skip is a stop, not a pass.
    known_skips = {
        (
            "tests/test_demo1a_run_entrypoint.py::"
            "test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed"
        ),
    }
    for run in parsed:
        for node in sorted(run["skipped"] - known_skips):
            problems.append(f"skipped id outside the known set: {node}")
    for kind in ("xfail", "xpass"):
        for run in parsed:
            for node in sorted(run[kind]):
                problems.append(f"{kind} id outside the expected set: {node}")
    return problems


def lightest_shard(manifest):
    """Name of the shard with the lowest recorded seconds; lowest index on a tie."""
    import math

    if not isinstance(manifest, dict) or manifest.get("measured") is not True:
        raise EstimateError("the manifest is not measured")
    shards = manifest.get("shards")
    if not isinstance(shards, list) or not shards:
        raise EstimateError("the manifest has no shards")
    for number, shard in enumerate(shards, start=1):
        value = shard.get("seconds") if isinstance(shard, dict) else None
        try:
            ok = type(value) in (int, float) and math.isfinite(value) and value >= 0
        except OverflowError:
            ok = False
        if not ok or type(shard.get("name")) is not str:
            raise EstimateError(f"shard {number} has no finite non-negative seconds and a name")
    index = min(range(len(shards)), key=lambda k: (shards[k]["seconds"], k))
    return shards[index]["name"]


def weight_table(seconds, cases, estimates):
    """Each file's weight, its junit testcase count and the source that set the weight."""
    weights = weigh(seconds, cases, estimates)
    return {
        path: {
            "seconds": weights[path],
            "cases": int(cases.get(path, 0)),
            "source": "junit" if cases.get(path, 0) >= 1 else "estimate",
        }
        for path in sorted(weights)
    }


def measured_manifest(manifest, collected, seconds, unsharded):
    """A copy of the manifest with `measured` true and the given figures set."""
    shards = manifest.get("shards") if isinstance(manifest, dict) else None
    if not isinstance(shards, list) or not shards:
        raise RunOutputError("the manifest has no shards")
    if len(collected) != len(shards) or len(seconds) != len(shards):
        raise RunOutputError(
            f"{len(shards)} shards but {len(collected)} counts and {len(seconds)} seconds"
        )
    result = json.loads(json.dumps(manifest))
    result["measured"] = True
    result["unsharded_collected"] = unsharded
    for shard, count, secs in zip(result["shards"], collected, seconds):
        shard["collected"] = count
        shard["seconds"] = secs
    return result


def measurement_record(
    runs, manifest_files, measured_on, procedure, under_counted, phase="40", expected_failed=None
):
    """The measurement record over the passes in order; the last pass is the measured one."""
    if expected_failed is None:
        known = sorted(V61_EXPECTED_FAILED_IDS)
    else:
        known = sorted(expected_failed)
    if not runs:
        raise RunOutputError("no run to record")
    listed = set(manifest_files)
    stray = sorted(set(under_counted) - listed)
    if stray:
        raise RunOutputError(f"under-counted file not listed: {stray}")
    built = []
    for number, run in enumerate(runs, start=1):
        if run.get("pass") != number:
            raise RunOutputError(f"pass {run.get('pass')!r} is not pass {number}")
        files = {path for shard in run["shards"] for path in shard["files"]}
        if files != listed:
            raise RunOutputError(f"pass {number} shards do not cover the manifest's files")
        row = json.loads(json.dumps(run))
        row["collected_total"] = sum(shard["collected"] for shard in row["shards"])
        row["shards_at_or_over_ceiling"] = [
            shard["name"] for shard in row["shards"] if shard["seconds"] >= 3600
        ]
        built.append(row)
    statements = {
        "baseline": (
            "No unsharded baseline run was made (RS3); the shards were assigned from recorded "
            "junit files and the estimates file."
        ),
        "reference": (
            "The reference id set and unsharded_collected come from one whole-tree "
            "--collect-only at the run commit, never from the shard sum."
        ),
        "run_order": "The run order was the orchestrator's choice, registered before the runs.",
        "demo0_pass": "The standalone DEMO-0 pass was not repeated, by orchestrator decision.",
        "seconds": "Each shard's seconds is its own summary line's figure; nothing is adjusted.",
        "manifest": (
            "This record holds no snapshot of the manifest's figures, and nothing compares "
            "the two (D40-02)."
        ),
    }
    return {
        "record_kind": "suite-shard-measurement",
        "schema_version": 1,
        "phase": phase,
        "measured_on": measured_on,
        "procedure": procedure,
        "ceiling_seconds": 3600,
        "known_failed_ids": known,
        "under_counted_files": sorted(under_counted),
        "runs": built,
        "measured_pass": built[-1]["pass"],
        "unsharded_collected": built[-1]["collect_only"]["collected"],
        "statements": statements,
    }


def _read(path):
    return Path(path).read_text(encoding="utf-8")


def _manifest_dict(shards):
    return {
        "manifest_version": 1,
        "measured": False,
        "unsharded_collected": None,
        "shards": [
            {"name": f"shard-{i}", "files": files, "collected": None, "seconds": None}
            for i, files in enumerate(shards, start=1)
        ],
    }


def _write_text(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def _cmd_assign(args):
    manifest = json.loads(_read(args.manifest))
    known = sorted({f for shard in manifest["shards"] for f in shard["files"]})
    if args.shards < 1:
        print(f"REFUSED the shard count is not at least 1: {args.shards}")
        return 1
    table = None
    try:
        seconds, cases = merged_junit([_read(path) for path in args.junit], known)
        estimates = None
        if args.estimates is not None:
            estimates = load_estimates(_read(args.estimates), known)
        if args.weights_out:
            table = weight_table(seconds, cases, estimates or {})
        if estimates is not None:
            seconds = weigh(seconds, cases, estimates)
    except (EstimateError, RunOutputError) as exc:
        print(f"REFUSED {exc}")
        return 1
    shards, loads = assign(seconds, args.shards)
    for i, load in enumerate(loads, start=1):
        print(f"shard-{i} predicted seconds {load:.2f} files {len(shards[i - 1])}")
    print(f"largest file seconds {max(seconds.values()):.2f}")
    if args.table_out:
        owner = {f: i for i, files in enumerate(shards, start=1) for f in files}
        rows = sorted(seconds.items(), key=lambda kv: (-kv[1], kv[0]))
        body = "".join(f"{secs:10.2f}  shard-{owner[f]}  {f}\n" for f, secs in rows)
        _write_text(args.table_out, body)
    if args.write_manifest:
        text = json.dumps(_manifest_dict(shards), indent=2, ensure_ascii=True) + "\n"
        _write_text(args.write_manifest, text)
    if table is not None:
        _write_text(args.weights_out, json.dumps(table, indent=2, sort_keys=True) + "\n")
    return 0


def _cmd_summarize(args):
    try:
        parsed = parse_run_output(_read(args.run))
    except RunOutputError as exc:
        print(f"REFUSED {exc}")
        return 1
    print(json.dumps({"counts": parsed["counts"], "seconds": parsed["seconds"]}))
    return 0


def _cmd_compare(args):
    problems = compare(_read(args.baseline), [_read(p) for p in args.shard])
    for problem in problems:
        print(problem)
    print(f"PROBLEMS {len(problems)}")
    return 1 if problems else 0


def _ids(path):
    return [line.strip() for line in _read(path).splitlines() if "::" in line]


def _cmd_collect_check(args):
    whole = _ids(args.whole)
    shard_lists = [_ids(p) for p in args.shard]
    problems = collection_partition_problems(whole, shard_lists)
    if not whole:
        problems.append("the whole list is empty")
    for problem in problems:
        print(problem)
    print(f"whole {len(whole)} shards {[len(s) for s in shard_lists]}")
    print(f"PROBLEMS {len(problems)}")
    return 1 if problems else 0


def _cmd_union_check(args):
    whole_text = Path(args.whole).read_bytes().decode("utf-8", errors="replace")
    whole = [line.strip() for line in whole_text.splitlines() if "::" in line]
    texts = [Path(p).read_bytes().decode("utf-8", errors="replace") for p in args.run]
    if args.expected == "v62":
        problems = union_problems(whole, texts, V62_EXPECTED_FAILED_IDS)
    else:
        problems = union_problems(whole, texts)
    repeated = len(whole) - len(set(whole))
    if repeated:
        problems.append(f"duplicates {repeated}")
    kinds = ("passed", "failed", "skipped", "error", "xfail", "xpass")
    counts = []
    failed = set()
    for text in texts:
        try:
            parsed = parse_run_output(text)
        except RunOutputError:
            counts.append(None)
            continue
        counts.append(len(set().union(*(parsed[kind] for kind in kinds))))
        failed |= parsed["failed"]
    for problem in problems:
        print(problem)
    print(f"whole {len(whole)} runs {counts} failed {len(failed)}")
    print(f"PROBLEMS {len(problems)}")
    return 1 if problems else 0


def _cmd_measure_record(args):
    procedure = ".planning/suite-runtime/SUITE-SHARD-PROCEDURE.md"
    under_counted = (
        "tests/test_demo3_debt_checkpoint.py",
        "tests/test_demo3_debt_pins.py",
        "tests/test_demo3_debt_records.py",
    )
    kinds = ("passed", "failed", "skipped", "error", "xfail", "xpass")
    import datetime
    import os
    import subprocess

    six = [f"shard-{k}" for k in range(1, 7)]
    root = Path(__file__).resolve().parent.parent

    def commit_ok(commit):
        """A 40 lowercase hex id that the repository resolves as a commit."""
        if type(commit) is not str or not re.fullmatch(r"[0-9a-f]{40}", commit):
            return False
        env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        found = subprocess.run(
            ["git", "cat-file", "-t", commit],
            cwd=root,
            capture_output=True,
            check=False,
            env=env,
        )
        return found.returncode == 0 and found.stdout.strip() == b"commit"

    def order_ok(order):
        """A permutation of the six shard names."""
        if not isinstance(order, list) or not all(type(name) is str for name in order):
            return False
        return len(order) == len(six) and sorted(order) == six

    try:
        if type(args.pass_number) is not int or args.pass_number not in (1, 2):
            raise RunOutputError(f"pass number {args.pass_number!r} is not 1 or 2")
        manifest = json.loads(_read(args.manifest))
        shards = manifest["shards"]
        names = [shard["name"] for shard in shards]
        order = [name.strip() for name in args.run_order.split(",")]
        if sorted(order) != sorted(names) or len(set(order)) != len(names):
            raise RunOutputError(f"run order {order} is not the manifest's shard names")
        if not order_ok(order):
            raise RunOutputError(f"run order {order} is not a permutation of the six shard names")
        if len(args.run) != len(shards):
            raise RunOutputError(f"{len(args.run)} runs for {len(shards)} shards")
        if not re.fullmatch(r"[0-9a-f]{40}", args.run_commit):
            raise RunOutputError("run commit is not 40 lowercase hex characters")
        if not commit_ok(args.run_commit):
            raise RunOutputError(f"run commit is not a commit in the repository: {args.run_commit}")
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", args.measured_on):
            raise RunOutputError("measured-on is not a date")
        try:
            datetime.date.fromisoformat(args.measured_on)
        except ValueError as exc:
            raise RunOutputError(f"measured-on is not a valid date: {args.measured_on}") from exc
        whole_raw = Path(args.whole).read_bytes()
        whole_text = whole_raw.decode("utf-8", errors="replace")
        whole = [line.strip() for line in whole_text.splitlines() if "::" in line]
        raws = [Path(path).read_bytes() for path in args.run]
        texts = [raw.decode("utf-8", errors="replace") for raw in raws]
        v62 = args.expected == "v62"
        if v62:
            problems = union_problems(whole, texts, V62_EXPECTED_FAILED_IDS)
        else:
            problems = union_problems(whole, texts)
        # Read at call time, so an in-memory reduction of the module global still applies.
        wanted = V62_EXPECTED_FAILED_IDS if v62 else V61_EXPECTED_FAILED_IDS
        if problems:
            raise RunOutputError(f"union check: {len(problems)} problems, first: {problems[0]}")
        rows = []
        failed = set()
        for shard, raw, text in zip(shards, raws, texts):
            parsed = parse_run_output(text)
            ids = set().union(*(parsed[kind] for kind in kinds))
            outside = sorted(n for n in ids if n.split("::", 1)[0] not in set(shard["files"]))
            if outside:
                raise RunOutputError(f"{shard['name']} ran an id outside its files: {outside[0]}")
            lines = [line.rstrip() for line in text.splitlines()]
            start = next(i for i, line in enumerate(lines) if _SUMMARY_HEADER in line)
            final = [line for line in lines[start + 1:] if _FINAL_RE.match(line)][-1]
            counts = parsed["counts"]
            rows.append(
                {
                    "name": shard["name"],
                    "files": list(shard["files"]),
                    "collected": counts["passed"] + counts["failed"] + counts["skipped"],
                    "passed": counts["passed"],
                    "failed": counts["failed"],
                    "skipped": counts["skipped"],
                    "seconds": parsed["seconds"],
                    "summary_line": final,
                    "output_sha256": hashlib.sha256(raw).hexdigest(),
                }
            )
            failed |= parsed["failed"]
        total = sum(row["collected"] for row in rows)
        if total != len(whole):
            raise RunOutputError(f"shard counts sum to {total}, collect-only to {len(whole)}")
        run = {
            "pass": args.pass_number,
            "run_commit": args.run_commit,
            "run_order": order,
            "collect_only": {
                "source": "collect-only",
                "collected": len(whole),
                "output_sha256": hashlib.sha256(whole_raw).hexdigest(),
            },
            "shards": rows,
            "failed_ids": sorted(failed),
        }
        prior = []
        if args.prior_record:
            old = json.loads(_read(args.prior_record))
            if not isinstance(old, dict) or old.get("record_kind") != "suite-shard-measurement":
                raise RunOutputError("the prior record is not a suite-shard-measurement record")
            record_keys = {
                "record_kind", "schema_version", "phase", "measured_on", "procedure",
                "ceiling_seconds", "known_failed_ids", "under_counted_files", "runs",
                "measured_pass", "unsharded_collected", "statements",
            }
            if set(old) != record_keys or old["schema_version"] != 1:
                raise RunOutputError("the prior record's shape does not match a record")
            if type(old["measured_pass"]) is not int or old["measured_pass"] != 1:
                raise RunOutputError(
                    f"the prior record's measured pass is not 1: {old['measured_pass']!r}"
                )
            prior = old["runs"]
            if not isinstance(prior, list):
                raise RunOutputError("the prior record's runs is not a list")
            if len(prior) != 1 or not isinstance(prior[0], dict) or prior[0].get("pass") != 1:
                raise RunOutputError("the prior record does not hold exactly pass 1")
            one = prior[0]
            run_keys = {
                "pass", "run_commit", "run_order", "collect_only", "shards", "failed_ids",
                "collected_total", "shards_at_or_over_ceiling",
            }
            shard_keys = {
                "name", "files", "collected", "passed", "failed", "skipped", "seconds",
                "summary_line", "output_sha256",
            }
            only = one.get("collect_only")
            old_rows = one.get("shards")
            shaped = (
                set(one) == run_keys
                and isinstance(only, dict)
                and set(only) == {"source", "collected", "output_sha256"}
                and isinstance(old_rows, list)
                and all(isinstance(row, dict) and set(row) == shard_keys for row in old_rows)
            )
            if not shaped:
                raise RunOutputError("the prior run's shape does not match a run")
            sha = re.compile(r"[0-9a-f]{64}")
            lines = [_FINAL_RE.match(row["summary_line"]) for row in old_rows]
            checks = {
                "the six shards": [row["name"] for row in old_rows] == six,
                "the collect-only source": only["source"] == "collect-only",
                "the sha256 values": all(
                    type(value) is str and sha.fullmatch(value)
                    for value in [only["output_sha256"]] + [r["output_sha256"] for r in old_rows]
                ),
                "the seconds": all(
                    line is not None and row["seconds"] == float(line.group(2))
                    for row, line in zip(old_rows, lines)
                ),
                "the shard counts": all(
                    row["collected"] == row["passed"] + row["failed"] + row["skipped"]
                    for row in old_rows
                ),
                "the collected total": (
                    one["collected_total"]
                    == sum(row["collected"] for row in old_rows)
                    == only["collected"]
                    == old["unsharded_collected"]
                ),
                "the failed ids": (
                    one["failed_ids"] == sorted(wanted)
                    == old["known_failed_ids"]
                    and sum(row["failed"] for row in old_rows) == len(wanted)
                ),
                "the ceiling list": one["shards_at_or_over_ceiling"]
                == [row["name"] for row in old_rows if row["seconds"] >= 3600],
                "the run order": order_ok(one["run_order"]),
                "the run commit": commit_ok(one["run_commit"]),
            }
            failing = [label for label, ok in checks.items() if not ok]
            if failing:
                raise RunOutputError(f"the prior run does not re-check: {', '.join(failing)}")
        listed = sorted({path for shard in shards for path in shard["files"]})
        record = measurement_record(
            prior + [run],
            listed,
            args.measured_on,
            procedure,
            under_counted,
            phase=args.phase,
            expected_failed=V62_EXPECTED_FAILED_IDS if v62 else None,
        )
        over = record["runs"][-1]["shards_at_or_over_ceiling"]
        updated = None
        if args.write_manifest and not over:
            seconds = [row["seconds"] for row in rows]
            collected = [row["collected"] for row in rows]
            updated = measured_manifest(manifest, collected, seconds, len(whole))
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
        print(f"REFUSED {exc}")
        return 1
    _write_text(args.write_record, json.dumps(record, indent=2, sort_keys=True) + "\n")
    print(f"RECORD pass {record['measured_pass']} collected {record['unsharded_collected']}")
    if over:
        print(f"CEILING {' '.join(over)}")
        return 1
    if updated is not None:
        _write_text(args.write_manifest, json.dumps(updated, indent=2, ensure_ascii=True) + "\n")
        print("MANIFEST measured")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p_assign = sub.add_parser("assign")
    p_assign.add_argument("--junit", action="append", required=True)
    p_assign.add_argument("--manifest", required=True)
    p_assign.add_argument("--write-manifest")
    p_assign.add_argument("--table-out")
    p_assign.add_argument("--shards", type=int, default=3)
    p_assign.add_argument("--estimates")
    p_assign.add_argument("--weights-out")
    p_assign.set_defaults(func=_cmd_assign)
    p_sum = sub.add_parser("summarize")
    p_sum.add_argument("--run", required=True)
    p_sum.set_defaults(func=_cmd_summarize)
    p_cmp = sub.add_parser("compare")
    p_cmp.add_argument("--baseline", required=True)
    p_cmp.add_argument("--shard", action="append", required=True)
    p_cmp.set_defaults(func=_cmd_compare)
    p_col = sub.add_parser("collect-check")
    p_col.add_argument("--whole", required=True)
    p_col.add_argument("--shard", action="append", required=True)
    p_col.set_defaults(func=_cmd_collect_check)
    p_uni = sub.add_parser("union-check")
    p_uni.add_argument("--whole", required=True)
    p_uni.add_argument("--run", action="append", required=True)
    p_uni.add_argument("--expected", choices=("v61", "v62"), default="v61")
    p_uni.set_defaults(func=_cmd_union_check)
    p_rec = sub.add_parser("measure-record")
    p_rec.add_argument("--manifest", required=True)
    p_rec.add_argument("--whole", required=True)
    p_rec.add_argument("--run", action="append", required=True)
    p_rec.add_argument("--run-commit", required=True)
    p_rec.add_argument("--run-order", required=True)
    p_rec.add_argument("--measured-on", required=True)
    p_rec.add_argument("--pass-number", type=int, required=True)
    p_rec.add_argument("--phase", default="40")
    p_rec.add_argument("--prior-record")
    p_rec.add_argument("--write-record", required=True)
    p_rec.add_argument("--write-manifest")
    p_rec.add_argument("--expected", choices=("v61", "v62"), default="v61")
    p_rec.set_defaults(func=_cmd_measure_record)
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
