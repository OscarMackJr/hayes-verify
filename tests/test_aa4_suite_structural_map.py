"""D5-15: the golden byte-comparison gate for `tests/aa4_suite_structural_map.py`'s committed
structural map.

**Analog, followed exactly (D5-15's explicit instruction).**
`tests/test_aa4_run_orchestration.py:474-505`'s
`test_sealed_record_matches_the_golden_fixture_byte_for_byte` and
`test_golden_record_carries_the_expected_governed_properties`: produce fresh, compare byte-for-byte,
report the first diverging line rather than a bare equality assert; and a second test asserting
structural properties against the committed file directly, independently of any fresh build, so a
reviewer who runs nothing else still has a self-standing artifact to read.

**Three tests, not two.** Phase 5 adds a third: `test_the_map_contains_no_volatile_measurement`,
enforcing D5-15's own drift constraint (the suite pass count, the ruff version, the blocked-run
result, and the sweep's total scanned-path count must never enter this file) with a mandatory
non-vacuity control proving the predicate can actually fire.
"""

from __future__ import annotations

import json

from aa4_suite_coverage_analyser import MODULE_REASON_PREFIXES, module_owned_reason_codes
from aa4_suite_structural_map import (
    GOLDEN_PATH,
    build_structural_map,
    contains_volatile_measurement,
    serialize_structural_map,
)


def test_structural_map_matches_the_golden_byte_for_byte() -> None:
    """D5-15/D4-03's shape. Build fresh (twice, to also confirm `serialize_structural_map` is
    deterministic within this one session), compare one of the two fresh builds against the
    committed golden file, and report the first diverging line on mismatch rather than a bare
    `assert produced == golden` -- a golden failure must be diagnosable."""
    first_build = serialize_structural_map(build_structural_map())
    second_build = serialize_structural_map(build_structural_map())
    assert first_build == second_build, (
        "serialize_structural_map is not deterministic within a single session: two freshly built "
        "maps produced different bytes -- find which field stopped being purely derived from the "
        "tree, never relax this to a structural comparison"
    )

    produced = first_build
    golden = GOLDEN_PATH.read_text(encoding="utf-8")

    if produced != golden:
        produced_lines = produced.splitlines()
        golden_lines = golden.splitlines()
        first_diff = next(
            (
                i
                for i, (a, b) in enumerate(zip(produced_lines, golden_lines))
                if a != b
            ),
            min(len(produced_lines), len(golden_lines)),
        )
        raise AssertionError(
            f"golden structural map diverged at line {first_diff + 1}:\n"
            f"  produced: {produced_lines[first_diff] if first_diff < len(produced_lines) else '<missing>'}\n"
            f"  golden:   {golden_lines[first_diff] if first_diff < len(golden_lines) else '<missing>'}"
        )


def test_the_committed_map_carries_the_expected_structural_properties() -> None:
    """Asserted against the **committed file directly**, independently of any fresh build, so a
    reviewer who runs nothing else still has a self-standing artifact -- the second half of D4-03's
    shape. This is what makes the map useful to Phase 6 rather than merely present."""
    record = json.loads(GOLDEN_PATH.read_bytes().decode("utf-8-sig"))

    expected_codes: set[str] = set()
    for module_name in MODULE_REASON_PREFIXES:
        expected_codes |= module_owned_reason_codes(module_name)

    reason_codes = record["reason_codes"]
    assert set(reason_codes) == expected_codes, (
        "committed map's reason-code keys disagree with the four modules' own frozen vocabularies -- "
        f"missing: {sorted(expected_codes - set(reason_codes))}; "
        f"extra: {sorted(set(reason_codes) - expected_codes)}"
    )
    uncovered = [code for code, covering in reason_codes.items() if covering == "UNCOVERED"]
    assert not uncovered, f"committed map records code(s) as UNCOVERED: {sorted(uncovered)}"

    exclusions = record["credential_sweep_exclusions"]
    assert exclusions, "credential_sweep_exclusions is empty -- vacuous exclusion list"
    for entry, reason in exclusions.items():
        assert isinstance(reason, str) and reason.strip(), (
            f"exclusion entry {entry!r} carries an empty or non-string reason: {reason!r}"
        )

    file_surfaces = record["file_surfaces"]
    assert file_surfaces["lint_surface"], "lint_surface is empty -- vacuous derived surface"
    assert file_surfaces["coverage_test_surface"], (
        "coverage_test_surface is empty -- vacuous derived surface"
    )


def test_the_map_contains_no_volatile_measurement() -> None:
    """D5-15's drift constraint, made executable rather than merely intended. The committed map
    must carry no key whose name mentions a count of passing tests, a tool version, a timestamp, or
    a duration -- any of those would let an unrelated Wave 2D commit break the byte comparison in
    `test_structural_map_matches_the_golden_byte_for_byte` for a reason that has nothing to do with
    Phase 5."""
    record = json.loads(GOLDEN_PATH.read_bytes().decode("utf-8-sig"))
    assert not contains_volatile_measurement(record), (
        "committed structural map carries a volatile-measurement key -- move it to the plan SUMMARY"
    )

    # Non-vacuity, mandatory: the predicate must actually be able to report an offender.
    assert contains_volatile_measurement({"suite_pass_count": 619})
    assert contains_volatile_measurement({"nested": {"ruff_version": "0.16.3"}})
    assert contains_volatile_measurement([{"generated_at_timestamp": "2026-08-30T00:00:00Z"}])
