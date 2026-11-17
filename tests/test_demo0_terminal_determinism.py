"""Determinism guarantees for the `demo0_summary`/`demo0_report` outputs (Phase 19 plan 19-07,
D19-22..D19-25, TEST-01): the outputs depend only on their inputs, never on hash seeds or dict/set
iteration order, modulo a pinned, non-vacuous eight-pointer volatile-field allowlist.

Each seeded-subprocess test runs the real `demo0_summary`/`demo0_report` CLIs in a fresh
subprocess with `PYTHONHASHSEED` set, at the repository root, via `sys.executable` -- never a bare
`python` (T-1-28). A real seeded build re-runs the full PUSHES/MERGES commit walk (plan 19-04), so
each costs on the order of a minute; this file is run alone, per this plan's own wave note.

Reproduction:
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo0_terminal_determinism.py --basetemp=.pytest-temp-19
"""

from __future__ import annotations

import copy
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from hayes_verify import demo0_report as report_module
from hayes_verify import demo0_summary as m
from hayes_verify import stream_git_object_provider
from hayes_verify.demo0_git_reader import resolve_head_commit

REPO_ROOT = Path(__file__).resolve().parents[1]

_SUMMARY_BUILD_TIMEOUT = 780
_REPORT_BUILD_TIMEOUT = 60

# The report CLI resolves every citation and every artifact-inventory row against its own
# `--repository-root`'s `generated/demo/` directory (`resolve_citation`, `_load_json_artifact`,
# `_build_artifact_inventory_rows`) -- never against wherever `--summary` happens to point. So
# each seed's report must be built against a private `generated/demo/` replica carrying the six
# other real, unchanged input artifacts alongside that seed's own freshly-built summary at the
# exact expected relative path, or every citation to `hayes_verify_commit` (and any other field
# that legitimately moves between builds) is checked against the STALE, real committed summary
# instead of the one just built.
_OTHER_INPUT_FILENAMES = (
    "demo_0_authority_record.json",
    "demo_0_control_support_matrix.json",
    "demo_0_execution_path_reconciliation.json",
    "demo_0_external_target_criteria.json",
    "demo_0_evaluator_code_manifest.json",
    "demo_0_component_reuse_matrix.json",
    "demo_0_runtime_gap_matrix.json",
)


def _build_pair(tmp_path: Path, seeds, *, mutant_script: str | None = None):
    """Builds one `(summary, report)` pair per seed in `seeds`, each via a fresh subprocess with
    `PYTHONHASHSEED` set to that seed and the working directory at the repository root. When
    `mutant_script` is given, the summary is built by running
    `[sys.executable, "-c", mutant_script, <output path>]` instead of the CLI module invocation,
    and no report is built for that pair (its slot is `None`). Asserts every subprocess's return
    code is 0."""
    pairs = []
    for index, seed in enumerate(seeds):
        demo_dir = tmp_path / f"repo_{index}" / "generated" / "demo"
        demo_dir.mkdir(parents=True)
        for filename in _OTHER_INPUT_FILENAMES:
            shutil.copy2(REPO_ROOT / "generated" / "demo" / filename, demo_dir / filename)
        summary_path = demo_dir / "demo_0_summary.json"

        env = dict(os.environ)
        env["PYTHONHASHSEED"] = str(seed)

        if mutant_script is not None:
            summary_cmd = [sys.executable, "-c", mutant_script, str(summary_path)]
        else:
            summary_cmd = [
                sys.executable,
                "-m",
                "hayes_verify.demo0_summary",
                "--output",
                str(summary_path),
            ]
        summary_result = subprocess.run(
            summary_cmd,
            cwd=str(REPO_ROOT),
            env=env,
            capture_output=True,
            text=True,
            timeout=_SUMMARY_BUILD_TIMEOUT,
            check=False,
        )
        assert summary_result.returncode == 0, summary_result.stderr
        summary = json.loads(summary_path.read_text(encoding="utf-8"))

        if mutant_script is not None:
            pairs.append((summary, None))
            continue

        report_path = tmp_path / f"report_{index}.md"
        report_cmd = [
            sys.executable,
            "-m",
            "hayes_verify.demo0_report",
            "--repository-root",
            str(demo_dir.parents[1]),
            "--summary",
            str(summary_path),
            "--output",
            str(report_path),
        ]
        report_result = subprocess.run(
            report_cmd,
            cwd=str(REPO_ROOT),
            env=env,
            capture_output=True,
            text=True,
            timeout=_REPORT_BUILD_TIMEOUT,
            check=False,
        )
        assert report_result.returncode == 0, report_result.stderr
        report = report_path.read_text(encoding="utf-8")
        pairs.append((summary, report))

    return tuple(pairs)


def _allowlist_pin_failure(candidate) -> str | None:
    """Returns a message if `frozenset(candidate)` does not equal exactly
    `demo0_summary.VOLATILE_FIELD_POINTERS`, else `None` -- the non-vacuity control proving the
    pin actually fires on a widened or prefixed allowlist, not merely asserted equal once."""
    expected = m.VOLATILE_FIELD_POINTERS
    candidate_set = frozenset(candidate)
    if candidate_set != expected:
        return f"allowlist {sorted(candidate_set)} != declared {sorted(expected)}"
    return None


# ---------------------------------------------------------------------------------------------
# D19-22/D19-23: seeded equivalence modulo the pinned allowlist, and its non-vacuity legs.
# ---------------------------------------------------------------------------------------------


def test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist(
    tmp_path: Path,
) -> None:
    (summary_a, report_a), (summary_b, report_b) = _build_pair(tmp_path, (0, 4242))
    assert m.strip_volatile_fields(summary_a) == m.strip_volatile_fields(summary_b)
    masked_a = report_module.mask_volatile_claims(report_a)
    masked_b = report_module.mask_volatile_claims(report_b)
    assert masked_a == masked_b


def test_the_volatile_allowlist_is_exactly_the_declared_set() -> None:
    assert m.VOLATILE_FIELD_POINTERS == frozenset(
        {
            "/reconciliation_evidence/built_at_utc",
            "/ems_dirty_path_count",
            "/reconciliation_evidence/ems_identity/build_time/dirty_path_count_raw",
            "/reconciliation_evidence/ems_identity/build_time/dirty_path_count_filtered",
            "/reconciliation_evidence/ems_identity/comparison/dirty_path_count_raw/build_time",
            "/reconciliation_evidence/ems_identity/comparison/dirty_path_count_raw/diverged",
            (
                "/reconciliation_evidence/ems_identity/comparison/dirty_path_count_filtered/"
                "build_time"
            ),
            (
                "/reconciliation_evidence/ems_identity/comparison/dirty_path_count_filtered/"
                "diverged"
            ),
        }
    )
    assert _allowlist_pin_failure(m.VOLATILE_FIELD_POINTERS) is None


def test_the_allowlist_pin_fires_on_a_widened_or_prefixed_allowlist() -> None:
    widened = set(m.VOLATILE_FIELD_POINTERS) | {"/hayes_verify_commit"}
    assert _allowlist_pin_failure(widened) is not None

    prefixed = (set(m.VOLATILE_FIELD_POINTERS) - {"/ems_dirty_path_count"}) | {
        "/reconciliation_evidence"
    }
    assert _allowlist_pin_failure(prefixed) is not None


def test_a_non_volatile_or_sibling_difference_between_builds_is_detected(tmp_path: Path) -> None:
    ((build_a, _report_a),) = _build_pair(tmp_path, (0,))

    mutated_digest = copy.deepcopy(build_a)
    mutated_digest["reconciliation_evidence"]["input_digests"][0]["sha256"] = "0" * 64
    assert m.strip_volatile_fields(build_a) != m.strip_volatile_fields(mutated_digest)

    mutated_sibling = copy.deepcopy(build_a)
    mutated_sibling["reconciliation_evidence"]["ems_identity"]["build_time"]["branch"] = (
        "mutated-branch-name"
    )
    assert m.strip_volatile_fields(build_a) != m.strip_volatile_fields(mutated_sibling)


# ---------------------------------------------------------------------------------------------
# D19-23's second non-vacuity leg: the equivalence assertion applied to a deliberately unsorted
# build, kept permanently -- the seed variation must be SEEN to catch set/dict iteration order,
# not merely trusted to.
# ---------------------------------------------------------------------------------------------

_UNSORTED_MUTANT_SCRIPT = """
import json
import sys

import hayes_verify.demo0_summary as s


def _bad_sorted_unique(items, *, key=None):
    items = list(items)
    if key is None:
        return list(dict.fromkeys(set(items)))
    keyed = {key(item): item for item in items}
    return [keyed[one_key] for one_key in set(keyed)]


def _stub_measure_counters(*, repository_root):
    del repository_root
    path = s._REPOSITORY_ROOT / "generated" / "demo" / "demo_0_summary.json"
    committed = json.loads(path.read_text(encoding="utf-8"))
    evidence = committed["reconciliation_evidence"]["counter_evidence"]
    return {entry["counter"]: entry for entry in evidence}


s._sorted_unique = _bad_sorted_unique
s.measure_counters = _stub_measure_counters
s.ordering_violations = lambda record: []

sys.exit(s.main(["--output", sys.argv[1]]))
"""


def test_an_unsorted_build_differs_under_two_hash_seeds(tmp_path: Path) -> None:
    """The permanent, collected form of the RED observation recorded in `19-RED-OBSERVATIONS.md`
    under 'Plan 19-07 Task 1' -- `_sorted_unique` swapped for a set-order function,
    `measure_counters` stubbed to skip the live commit walk, and `ordering_violations` neutralised
    so Task 2's own writer guard (added later in this same plan) does not refuse the
    deliberately-corrupted build before it can be observed. Proves the equivalence assertion above
    is not vacuous: it has been seen to fail against a genuinely unsorted build."""
    (mutant_a, _none_a), (mutant_b, _none_b) = _build_pair(
        tmp_path, (0, 4242), mutant_script=_UNSORTED_MUTANT_SCRIPT
    )
    assert m.strip_volatile_fields(mutant_a) != m.strip_volatile_fields(mutant_b)


# ---------------------------------------------------------------------------------------------
# D19-25: one pinned ordering rule, enforced by a walker at write time.
# ---------------------------------------------------------------------------------------------


def test_the_ordering_key_priority_is_exactly_the_declared_tuple() -> None:
    assert m.ORDERING_KEY_PRIORITY == (
        "control_id",
        "key",
        "counter",
        "field",
        "path",
        "item_id",
        "ordinal",
        "spec_item",
        "gap_number",
        "command",
    )


def test_every_array_in_the_committed_summary_is_sorted_under_the_one_rule() -> None:
    committed = json.loads(m.DEFAULT_OUTPUT_PATH.read_text(encoding="utf-8"))
    assert m.ordering_violations(committed) == []


def test_the_walker_reports_an_unsorted_array() -> None:
    """The permanent, collected form of the RED observation recorded in
    `19-RED-OBSERVATIONS.md` under 'Plan 19-07 Task 2' -- each of the six ways the walker's own
    `<behavior>` requires it to fire, in a single synthetic fixture no real build ever needs to
    reproduce, plus the two shapes it must NOT report on."""
    fixture = {
        "reversed_scalar": ["EMS-CTRL-002", "EMS-CTRL-001"],
        "reversed_object": [{"key": "b"}, {"key": "a"}],
        "no_declared_key": [{"x": 1}, {"x": 2}],
        "nested": {"a": {"b": {"c": ["b", "a"]}}},
        "duplicate_scalar": [1, 1],
        "duplicate_object_key": [
            {"control_id": "EMS-CTRL-002"},
            {"control_id": "EMS-CTRL-002"},
        ],
        "trivially_ordered_empty": [],
        "trivially_ordered_nested_empty": [[]],
    }
    violations = m.ordering_violations(fixture)
    joined = "\n".join(violations)
    assert "$/reversed_scalar: scalar array is not strictly ascending" in violations
    assert "$/reversed_object: object array is not strictly ascending by 'key'" in violations
    assert f"$/no_declared_key: {m.NO_DECLARED_ORDERING_KEY}" in violations
    assert "$/nested/a/b/c: scalar array is not strictly ascending" in violations
    assert "$/duplicate_scalar: scalar array is not strictly ascending" in violations
    assert (
        "$/duplicate_object_key: object array is not strictly ascending by 'control_id'"
        in violations
    )
    assert "trivially_ordered" not in joined
    assert len(violations) == 6


def test_the_walker_visits_empty_and_nested_arrays() -> None:
    fixture = {
        "empty": [],
        "singleton_empty": [[]],
        "well_ordered_nested": {"a": {"b": ["one", "two"]}},
        "deeply_nested_empty": [[[]]],
    }
    assert m.ordering_violations(fixture) == []


def test_an_object_array_with_no_declared_ordering_key_is_a_violation() -> None:
    fixture = {"rows": [{"x": 1, "y": 2}, {"x": 3, "y": 4}]}
    violations = m.ordering_violations(fixture)
    assert violations == [f"$/rows: {m.NO_DECLARED_ORDERING_KEY}"]


def test_equal_ordering_keys_within_one_array_are_a_violation() -> None:
    fixture = {"rows": [{"control_id": "EMS-CTRL-001"}, {"control_id": "EMS-CTRL-001"}]}
    violations = m.ordering_violations(fixture)
    assert violations == ["$/rows: object array is not strictly ascending by 'control_id'"]


def test_the_writer_refuses_an_unsorted_summary(tmp_path: Path) -> None:
    committed = json.loads(m.DEFAULT_OUTPUT_PATH.read_text(encoding="utf-8"))
    mutated = copy.deepcopy(committed)
    mutated["unsupported_for_demo"] = list(reversed(mutated["unsupported_for_demo"]))

    output_path = tmp_path / "refused.json"
    try:
        m.write_summary(mutated, output_path=output_path)
        raise AssertionError("write_summary accepted an unsorted record")
    except m.Demo0SummaryInvalidError as exc:
        assert "ordering violation" in str(exc)
    assert not output_path.exists()


# ---------------------------------------------------------------------------------------------
# D19-24: the seven prior `generated/demo/*.json` artifacts, measured (never rebuilt) against the
# three invariants 19-07-PLAN.md's `<behavior>` names, read from their COMMITTED bytes via
# `stream_git_object_provider.read_blob_bytes_at` -- one of this phase's two sanctioned
# subprocess readers -- and never from the working-tree copy. This repository's
# `core.autocrlf=true` converts LF to CRLF on checkout, so a working-tree read of
# `demo_0_external_target_criteria.json` (last touched by Phase 17) observes 137 CRLF bytes that
# do not exist in the committed blob; see 19-RED-OBSERVATIONS.md's dated correction. No prior
# artifact is opened, rebuilt or modified by this file.
# ---------------------------------------------------------------------------------------------

PRIOR_ARTIFACT_FILENAMES: tuple[str, ...] = (
    "demo_0_authority_record.json",
    "demo_0_control_support_matrix.json",
    "demo_0_execution_path_reconciliation.json",
    "demo_0_external_target_criteria.json",
    "demo_0_component_reuse_matrix.json",
    "demo_0_runtime_gap_matrix.json",
    "demo_0_evaluator_code_manifest.json",
)

_PRIOR_ARTIFACT_CONTROL_ID_PATTERN = re.compile(r"^EMS-CTRL-[0-9]{3}$")


def _walk_prior_artifact_arrays(node: object):
    if isinstance(node, dict):
        for value in node.values():
            yield from _walk_prior_artifact_arrays(value)
    elif isinstance(node, list):
        yield node
        for item in node:
            yield from _walk_prior_artifact_arrays(item)


def _prior_artifact_violations(raw: bytes) -> list[str]:
    """Applies 19-07-PLAN.md's three `<behavior>` invariants to the raw committed bytes of one
    prior artifact: the bytes, less one trailing LF if present, equal
    `json.dumps(json.loads(bytes), indent=2, ensure_ascii=False)`; every array whose elements all
    match `^EMS-CTRL-[0-9]{3}$` is strictly ascending; every array whose elements all carry
    `control_id` is strictly ascending by it. Returns one violation string per failure, empty when
    clean."""
    violations: list[str] = []
    parsed = json.loads(raw)
    canonical = json.dumps(parsed, indent=2, ensure_ascii=False).encode("utf-8")
    trimmed = raw[:-1] if raw.endswith(b"\n") else raw
    if trimmed != canonical:
        violations.append("BYTE_FORM_MISMATCH")
    for array in _walk_prior_artifact_arrays(parsed):
        if not array:
            continue
        is_control_id_array = all(
            isinstance(item, str) and _PRIOR_ARTIFACT_CONTROL_ID_PATTERN.match(item)
            for item in array
        )
        if is_control_id_array and array != sorted(array):
            violations.append(f"UNSORTED_CONTROL_ID_ARRAY: {array}")
        if all(isinstance(item, dict) and "control_id" in item for item in array):
            ids = [item["control_id"] for item in array]
            if ids != sorted(ids):
                violations.append(f"UNSORTED_BY_CONTROL_ID: {ids}")
    return violations


def _read_committed_prior_artifact(filename: str) -> bytes:
    """Reads `generated/demo/<filename>`'s COMMITTED bytes at live HEAD through
    `stream_git_object_provider.read_blob_bytes_at`, never the working-tree copy."""
    head = resolve_head_commit(repository_root=REPO_ROOT)
    assert head["provider_error"] is None, head["provider_error"]
    raw = stream_git_object_provider.read_blob_bytes_at(
        head["commit"], f"generated/demo/{filename}", repository_root=REPO_ROOT
    )
    assert raw is not None, f"{filename}: not found at committed HEAD {head['commit']}"
    return raw


def test_every_prior_demo_artifact_keeps_its_ordering_invariants() -> None:
    for filename in PRIOR_ARTIFACT_FILENAMES:
        raw = _read_committed_prior_artifact(filename)
        assert _prior_artifact_violations(raw) == [], filename


def test_the_prior_artifact_sweep_flags_a_reversed_control_id_array(tmp_path: Path) -> None:
    """Non-vacuity leg (D19-24), observed RED before being trusted (19-RED-OBSERVATIONS.md
    'Plan 19-07 correction'): a copy of the committed control support matrix with its `rows`
    reversed trips the control_id-ordering invariant. Also proves the byte-form leg is not
    vacuous: converting the same committed bytes' LF to CRLF (this repository's own checkout
    behavior) is independently flagged."""
    raw = _read_committed_prior_artifact("demo_0_control_support_matrix.json")
    assert _prior_artifact_violations(raw) == []

    mutated = json.loads(raw)
    mutated["rows"] = list(reversed(mutated["rows"]))
    reversed_bytes = json.dumps(mutated, indent=2, ensure_ascii=False).encode("utf-8") + b"\n"
    violations = _prior_artifact_violations(reversed_bytes)
    assert any("UNSORTED_BY_CONTROL_ID" in violation for violation in violations), violations

    crlf_bytes = raw.replace(b"\n", b"\r\n")
    assert "BYTE_FORM_MISMATCH" in _prior_artifact_violations(crlf_bytes)
