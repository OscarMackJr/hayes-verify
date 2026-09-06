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

import itertools
import json

from aa4_suite_coverage_analyser import MODULE_REASON_PREFIXES, module_owned_reason_codes
from aa4_suite_structural_map import (
    GOLDEN_PATH,
    _classify_credential_sweep_exclusion,
    build_structural_map,
    contains_volatile_measurement,
    serialize_structural_map,
)

_MISSING_LINE = object()


def _first_differing_line_index(produced_lines: list[str], golden_lines: list[str]) -> int | None:
    """WR-G11: the first-differing-line computation, extracted to a named helper so its own
    sentinel case can be driven directly by a control rather than living only behind a caller that
    has already excluded it. Returns the index of the first position at which the two line lists
    differ, using `itertools.zip_longest` (never bare `zip`, which silently stops at the shorter
    list) so a genuine length difference is found rather than missed. Returns `None` -- via an
    explicit default on `next(...)`, never a bare `next(...)` whose missing default raises
    `StopIteration` on an empty iterator -- when the two lists are identical."""
    return next(
        (
            i
            for i, (a, b) in enumerate(
                itertools.zip_longest(produced_lines, golden_lines, fillvalue=_MISSING_LINE)
            )
            if a != b
        ),
        None,
    )


def _diverging_map_message(produced: str, golden: str) -> str:
    """WR-11's comparison helper -- exercised by both the real assertion below and its own control,
    never a parallel copy of the same logic. `produced` and `golden` must already be known unequal.

    If the two strings' `splitlines()` results agree, the divergence is in trailing bytes only (a
    trailing newline or a CRLF setting, the most likely divergence on this Windows tree) and the
    prior `zip`-based line scan reported `<missing>` against `<missing>` for exactly this case --
    diagnosed here instead, by name, with the actual trailing bytes shown. Otherwise the line scan
    delegates to `_first_differing_line_index`."""
    produced_lines = produced.splitlines()
    golden_lines = golden.splitlines()

    if produced_lines == golden_lines:
        return (
            "golden structural map differs only in trailing bytes (no line differs) -- most likely "
            f"a trailing-newline or CRLF difference: produced ends {produced[-8:]!r}, golden ends "
            f"{golden[-8:]!r}"
        )

    first_diff = _first_differing_line_index(produced_lines, golden_lines)
    # WR-G11: this branch has already established produced_lines != golden_lines above, so
    # _first_differing_line_index cannot return None here -- some position must differ. An
    # assertion naming that precondition is a claim a reader can check; a bare next(...) call
    # whose missing default silently raised StopIteration on this same unreachable case was
    # exactly WR-G11's own defect.
    assert first_diff is not None, (
        "unreachable: the line lists were already known to differ (produced_lines != golden_lines)"
    )
    produced_display = (
        produced_lines[first_diff] if first_diff < len(produced_lines) else "<missing>"
    )
    golden_display = golden_lines[first_diff] if first_diff < len(golden_lines) else "<missing>"
    return (
        f"golden structural map diverged at line {first_diff + 1}:\n"
        f"  produced: {produced_display}\n"
        f"  golden:   {golden_display}"
    )


def test_structural_map_matches_the_golden_byte_for_byte() -> None:
    """D5-15/D4-03's shape. Build fresh (twice, to also confirm `serialize_structural_map` is
    deterministic within this one session), compare one of the two fresh builds against the
    committed golden file, and report a diagnosable message on mismatch rather than a bare
    `assert produced == golden` -- a golden failure must be diagnosable (WR-11)."""
    first_build = serialize_structural_map(build_structural_map())
    second_build = serialize_structural_map(build_structural_map())
    assert first_build == second_build, (
        "serialize_structural_map is not deterministic within a single session: two freshly built "
        "maps produced different bytes -- find which field stopped being purely derived from the "
        "tree, never relax this to a structural comparison"
    )

    produced = first_build
    # N1 (WR-02's shape, one phase over). `read_text` opens in text mode with `newline=None`, so
    # Python applies universal-newline translation before the comparison -- and this test's name
    # promises a byte comparison. Measured pre-fix in a fresh worktree: this artifact was CRLF on
    # disk (172 CRLF, 0 bare LF) while `serialize_structural_map` emits LF only, so the comparison
    # passed only because translation hid the difference. The committed blob itself is, and always
    # was, LF; the `-text` entry added for this path in `.gitattributes` pins the checkout to match,
    # so the bytes on disk are the bytes in the object store on every platform. The artifact's
    # stored bytes are unchanged by this fix.
    golden = GOLDEN_PATH.read_bytes().decode("utf-8")

    if produced != golden:
        raise AssertionError(_diverging_map_message(produced, golden))


def test_a_crlf_golden_is_caught_rather_than_hidden_by_the_reader(tmp_path) -> None:
    """N1's mandatory negative control, and the reason the reader above changed.

    `serialize_structural_map` emits LF only. Before this fix the golden was read with `read_text`,
    which opens in text mode with `newline=None`; universal-newline translation converted a CRLF
    file to LF *before* the comparison, so a CRLF golden compared equal to an LF build and the test
    named `..._byte_for_byte` was not a byte comparison. Measured pre-fix in a fresh worktree: the
    committed artifact was CRLF on disk (172 CRLF, 0 bare LF) against an LF blob.

    This drives the real reader and the real message helper, never a re-implementation."""
    produced = serialize_structural_map(build_structural_map())

    crlf_golden = tmp_path / "crlf_governance_map.json"
    crlf_golden.write_bytes(produced.replace("\n", "\r\n").encode("utf-8"))

    # The pre-fix reader: translation hides the difference, which is exactly how the gate passed.
    assert crlf_golden.read_text(encoding="utf-8") == produced

    # The post-fix reader: the difference survives to the comparison.
    golden = crlf_golden.read_bytes().decode("utf-8")
    assert golden != produced, "read_bytes().decode() failed to preserve the CRLF difference"

    message = _diverging_map_message(produced, golden)
    assert "trailing" in message or "CRLF" in message, (
        f"a CRLF-only divergence was not diagnosed as such: {message}"
    )

    # Negative arm: an LF golden built the same way must still compare equal, or the assertion
    # above would report every golden as divergent and prove nothing.
    lf_golden = tmp_path / "lf_governance_map.json"
    lf_golden.write_bytes(produced.encode("utf-8"))
    assert lf_golden.read_bytes().decode("utf-8") == produced


def test_a_trailing_byte_only_divergence_is_diagnosed_by_name() -> None:
    """WR-11's non-vacuity control. Constructs two strings whose `splitlines()` results are
    identical but whose bytes are not -- a trailing-newline difference, exactly the case the prior
    `zip`-based scan reported as `<missing>` against `<missing>`. Runs the same comparison helper
    the real assertion above uses, never a parallel copy, and asserts the message names the
    trailing-byte case rather than falling through to a line-number report."""
    produced = '{\n  "a": 1\n}\n'
    golden = '{\n  "a": 1\n}'  # identical content, missing only the trailing newline
    assert produced != golden
    assert produced.splitlines() == golden.splitlines()

    message = _diverging_map_message(produced, golden)
    assert "trailing" in message, f"trailing-byte divergence was not diagnosed by name: {message}"
    assert "<missing>" not in message, (
        "trailing-byte divergence still fell through to the uninformative <missing> report: "
        f"{message}"
    )


def test_first_differing_line_index_returns_none_for_identical_lists() -> None:
    """WR-G11's reverse-control. Against the committed inline `next(...)` with no default, this
    exact call raises `StopIteration`; the extracted helper must return `None` instead."""
    assert _first_differing_line_index(["a", "b"], ["a", "b"]) is None


def test_first_differing_line_index_pins_ordinary_and_ragged_length_behaviour() -> None:
    """The helper's ordinary case (a difference at a known index) and its ragged-length case (the
    `zip_longest` fill path, exercised via `_MISSING_LINE`) are each pinned so the helper's
    everyday behaviour, not only its `None` sentinel, is covered."""
    assert _first_differing_line_index(["a", "b", "c"], ["a", "x", "c"]) == 1
    assert _first_differing_line_index(["a"], ["a", "b"]) == 1


def test_a_diverging_line_divergence_names_the_line_and_shows_both_sides() -> None:
    """The second branch of `_diverging_map_message`: two inputs differing at a known line. Asserts
    the message names that line number and shows both sides, exercising the branch WR-11 exists to
    make diagnosable -- never exercised by a dedicated control until now."""
    produced = "line one\nline two\nline three"
    golden = "line one\nDIFFERENT\nline three"

    message = _diverging_map_message(produced, golden)
    assert "line 2" in message, f"differing-line divergence did not name the line number: {message}"
    assert "line two" in message, (
        f"differing-line divergence did not show the produced side: {message}"
    )
    assert "DIFFERENT" in message, (
        f"differing-line divergence did not show the golden side: {message}"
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
        "committed map's reason-code keys disagree with the four modules' own frozen "
        "vocabularies -- "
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

    # WR-12(2): reconcile module_code_counts against reason_codes rather than checking only that
    # two lists are non-empty. A map whose lint_surface had collapsed to one entry, or whose counts
    # summed to something other than the code total, must fail this test.
    module_code_counts = record["module_code_counts"]
    assert set(module_code_counts) == set(MODULE_REASON_PREFIXES), (
        "module_code_counts keys disagree with MODULE_REASON_PREFIXES -- "
        f"missing: {sorted(set(MODULE_REASON_PREFIXES) - set(module_code_counts))}; "
        f"extra: {sorted(set(module_code_counts) - set(MODULE_REASON_PREFIXES))}"
    )
    assert all(count > 0 for count in module_code_counts.values()), (
        f"module_code_counts carries a non-positive count: {module_code_counts}"
    )
    assert sum(module_code_counts.values()) == len(reason_codes), (
        "module_code_counts does not reconcile with reason_codes's own total -- "
        f"sum(module_code_counts)={sum(module_code_counts.values())}, "
        f"len(reason_codes)={len(reason_codes)}"
    )

    file_surfaces = record["file_surfaces"]
    assert file_surfaces["lint_surface"], "lint_surface is empty -- vacuous derived surface"
    assert file_surfaces["coverage_test_surface"], (
        "coverage_test_surface is empty -- vacuous derived surface"
    )
    # Non-emptiness alone is not self-standing: name the Phase 5 files each surface must carry.
    assert "tests/aa4_suite_coverage_analyser.py" in file_surfaces["lint_surface"], (
        "lint_surface no longer names tests/aa4_suite_coverage_analyser.py"
    )
    assert "tests/aa4_suite_netblock.py" in file_surfaces["lint_surface"], (
        "lint_surface no longer names tests/aa4_suite_netblock.py"
    )
    assert "tests/test_aa4_suite_coverage.py" in file_surfaces["coverage_test_surface"], (
        "coverage_test_surface no longer names tests/test_aa4_suite_coverage.py"
    )


def test_exclusion_reasons_are_derived_from_phase_and_refuse_unclassifiable_entries() -> None:
    """WR-09. Drives `_classify_credential_sweep_exclusion` directly with synthetic paths --
    never by mutating `_PINNED_EXCLUDED_FILES` -- proving the classifier discriminates on the
    entry's own real phase rather than assuming one, and refuses rather than inventing a reason for
    a shape it does not recognise."""
    prior_phase_reason = _classify_credential_sweep_exclusion(
        ".planning/phases/04-run-orchestration/04-PATTERNS.md"
    )
    assert "04-run-orchestration" in prior_phase_reason, (
        f"prior-phase entry did not name which phase it belongs to: {prior_phase_reason!r}"
    )
    assert "this phase's own" not in prior_phase_reason, (
        "a Phase 4 planning document was labelled as this phase's own -- exactly WR-09's defect: "
        f"{prior_phase_reason!r}"
    )

    this_phase_reason = _classify_credential_sweep_exclusion(
        ".planning/phases/05-fixture-test-suite-static-verification/05-SOMETHING.md"
    )
    assert "this phase's own" in this_phase_reason, (
        "a genuine Phase 5 planning document was not labelled as this phase's own: "
        f"{this_phase_reason!r}"
    )

    gate_test_reason = _classify_credential_sweep_exclusion("tests/test_aa4_suite_something.py")
    assert "gate test file" in gate_test_reason, (
        f"a tests/ entry was not classified as a gate test file: {gate_test_reason!r}"
    )

    try:
        _classify_credential_sweep_exclusion("src/hayes_verify/aa4_real_evidence.py")
    except AssertionError:
        pass
    else:
        raise AssertionError(
            "classifier accepted an unclassifiable entry instead of raising -- a silent default is "
            "exactly how a wrong reason enters a governance record"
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

    # WR-10, one control per newly widened key-name marker, each proving that marker alone fires.
    assert contains_volatile_measurement({"test_count": 75}), "widened 'count' marker did not fire"
    assert contains_volatile_measurement({"grand_total": 75}), "widened 'total' marker did not fire"
    assert contains_volatile_measurement({"head_sha": "abc"}), "widened 'sha' marker did not fire"
    assert contains_volatile_measurement({"last_commit": "abc"}), (
        "widened 'commit' marker did not fire"
    )
    assert contains_volatile_measurement({"schema_version": "1"}), (
        "widened 'version' marker did not fire"
    )
    assert contains_volatile_measurement({"elapsed": 12.3}), "widened 'elapsed' marker did not fire"
    assert contains_volatile_measurement({"generated": "x"}), (
        "widened 'generated' marker did not fire"
    )

    # WR-10, one control per new *value*-shape check, under a key name that carries no marker at
    # all -- these are what a key-name-only predicate cannot see.
    assert contains_volatile_measurement(
        {"head": "a4617a4cb4dd00000000000000000000000000aa"}
    ), "a full-length hex value under an innocuous key was not caught"
    assert contains_volatile_measurement({"tag": "6d39501e73"}), (
        "a short hex-SHA value under an innocuous key was not caught"
    )
    assert contains_volatile_measurement({"note": "2026-08-30T14:51:06Z"}), (
        "an ISO-8601 timestamp value under an innocuous key was not caught"
    )

    # WR-G10, one control per widened dimension -- each fails if that dimension is narrowed back.
    assert contains_volatile_measurement({"note": "2026-08-29T00:00:00+00:00"}), (
        "the numeric-offset timestamp form (with colon) was not caught -- this is the form this "
        "repository's own fixtures and provenance actually write"
    )
    assert contains_volatile_measurement({"note": "2026-08-29T00:00:00+0000"}), (
        "the numeric-offset timestamp form (without colon) was not caught"
    )
    assert contains_volatile_measurement({"note": "2026-08-30 14:51:06Z"}), (
        "the space-separated timestamp form was not caught"
    )
    assert contains_volatile_measurement({"tag": "a4617a4cb4dd0000"}), (
        "a 16-character hex id -- previously invisible in the hole between the two hex ranges -- "
        "was not caught"
    )

    # And the narrowing itself: the legitimate module_code_counts key must still pass clean even
    # though its last token ('counts') contains the widened 'count' marker as a raw substring.
    assert not contains_volatile_measurement(
        {"module_code_counts": {"aa4_run_orchestration": 29}}
    ), (
        "the token-exact narrowing of the 'count' marker regressed -- module_code_counts must not "
        "be flagged"
    )

    # WR-G10's negative half, kept honest: the four classes of value the map legitimately contains
    # must never trip the widened predicate. A widened pattern that flags one of these is a false
    # positive that must be visible as a failing control here, not as a mysterious red golden gate.
    assert not contains_volatile_measurement(
        {
            "entry": (
                "tests/test_aa4_suite_governed_stops.py::"
                "test_result_state_guard_refuses_a_non_result_state_value"
            )
        }
    ), "a test node id was flagged as volatile"
    assert not contains_volatile_measurement({"code": "ORCH_AUTHORIZATION_NOT_ACTIVE"}), (
        "a governed-stop reason-code name was flagged as volatile"
    )
    assert not contains_volatile_measurement({"path": "src/hayes_verify/aa4_real_evidence.py"}), (
        "a repo-relative POSIX path was flagged as volatile"
    )
    assert not contains_volatile_measurement(
        {
            "reason": (
                "gate test file: carries the known synthetic PEM control as its own "
                "non-vacuity proof"
            )
        }
    ), "a credential-sweep exclusion reason sentence was flagged as volatile"
