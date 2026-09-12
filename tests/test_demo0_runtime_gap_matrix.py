"""Pin the criteria digest against drift, prove the pre-registration commit is status-free, prove
the unperformed-ruling cap sits above the all-satisfied arm, and pin the two section 10
reconciliations against `hayes_verify.demo0_runtime_gap_matrix` (Phase 18 plan 18-03, D18-09,
D18-10, D18-11, D18-12).

Imports `test_demo0_execution_path_reconciliation` by basename (`tests/` is on `sys.path`) and
reuses its `assert_no_network_reach` -- never a copy, per this repository's "helpers are imported,
not copied" convention. Plans 18-04 and 18-05 extend this same file; helpers stay at module level
and are named so a later plan can add beside them without renaming anything.

No test in this file names, publishes, activates, or rules on anything. No test drives a network
call or a live git fetch/clone/pull/push/ls-remote -- every run of this file loads
`-p tests.aa4_suite_netblock`, so any socket attempt fails regardless.
"""

from __future__ import annotations

import dataclasses
import hashlib
import inspect
import json
import re
from pathlib import Path
from typing import Final

import pytest
import test_aa4_launcher_purity as purity
import test_demo0_execution_path_reconciliation as recon

from hayes_verify import demo0_component_discovery
from hayes_verify import demo0_runtime_gap_matrix as m

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SPEC_PATH: Final[Path] = REPO_ROOT / m.SPEC_FILENAME
RECONCILIATION_RECORD_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "18-aa4-reuse-runtime-gap-classification"
    / "18-RECONCILIATION-DECISIONS.md"
)

_TOPLEVEL_NETWORK_FIXTURE = purity.FIXTURES / "violator_toplevel_network.py"
_TRANSITIVE_FIRST_PARTY_FIXTURE = purity.FIXTURES / "violator_transitive_first_party.py"

# The Phase 15 pin (interfaces block, measured this session): all 17 components' status vector,
# in spec_item order. Component 9 (index 8) is the genuinely absent "AA4 live evaluator".
_PHASE_15_STATUS_VECTOR: Final[tuple[str, ...]] = (
    "found",
    "found",
    "folded-into-sibling",
    "found",
    "found",
    "found",
    "found",
    "found",
    "absent",
    "found",
    "found",
    "found",
    "found",
    "found",
    "found",
    "found",
    "found",
)


# ---------------------------------------------------------------------------------------------
# Module-level helpers (D18-11).
# ---------------------------------------------------------------------------------------------


def _mutated_criteria(field: str, value: object) -> tuple[m.GapCriterion, ...]:
    """A copy of `RUNTIME_GAP_CRITERIA` with the first criterion's `field` replaced by `value`.
    Never mutates the module's own tuple -- `dataclasses.replace` returns a new instance."""
    first = dataclasses.replace(m.RUNTIME_GAP_CRITERIA[0], **{field: value})
    return (first,) + m.RUNTIME_GAP_CRITERIA[1:]


def _digest_over(criteria: tuple[m.GapCriterion, ...]) -> str:
    """The same canonical-JSON-then-SHA-256 recipe `criteria_digest` uses, applied to a caller-
    supplied `criteria` tuple instead of the module's own `RUNTIME_GAP_CRITERIA` -- the mechanism
    both the non-vacuity legs below and `observe_digest_red` need."""
    payload = {
        "section_ten_gaps": [dataclasses.asdict(gap) for gap in m.SECTION_TEN_GAPS],
        "runtime_gap_criteria": [dataclasses.asdict(criterion) for criterion in criteria],
        "criterion_outcomes": list(m.CRITERION_OUTCOMES),
        "gap_statuses": list(m.GAP_STATUSES),
        "gap_status_rule": [dict(arm) for arm in m.GAP_STATUS_RULE],
    }
    canonical = json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def observe_digest_red() -> None:
    """Not a `test_*` function -- run directly (never under pytest) to observe the digest drift
    check fire on a genuinely mutated criteria tuple, without catching the resulting exception."""
    mutated = _mutated_criteria("question", "a deliberately different question")
    recomputed = _digest_over(mutated)
    assert recomputed == m.RUNTIME_GAP_CRITERIA_DIGEST


def _parse_reconciliation_record() -> dict:
    """Extracts the gap-list section's three-four-three counts and the wording section's two
    terms from the committed record, via the record's own bolded-label lines."""
    text = RECONCILIATION_RECORD_PATH.read_text(encoding="utf-8")
    counts = {
        "handoff_md_line_24": int(
            re.search(r"\*\*handoff\.md line 24 count:\*\*\s*(\d+)", text).group(1)
        ),
        "roadmap_phase_6_criterion_3": int(
            re.search(r"\*\*ROADMAP Phase 6 criterion 3 count:\*\*\s*(\d+)", text).group(1)
        ),
        "spec_section_10": int(
            re.search(r"\*\*Spec section 10 count:\*\*\s*(\d+)", text).group(1)
        ),
    }
    spec_word = re.search(r"\*\*Spec word:\*\*\s*(\w+)", text).group(1)
    requirement_word = re.search(r"\*\*Requirement documents word:\*\*\s*(\w+)", text).group(1)
    return {"counts": counts, "spec_word": spec_word, "requirement_word": requirement_word}


# ---------------------------------------------------------------------------------------------
# D18-11: the criteria digest pins the pre-registered criteria, with a RED-observed non-vacuity
# leg.
# ---------------------------------------------------------------------------------------------


def test_the_criteria_digest_pins_the_pre_registered_criteria() -> None:
    assert m.criteria_digest() == m.RUNTIME_GAP_CRITERIA_DIGEST

    for field, value in (
        ("question", "a deliberately different question"),
        ("checkable_form", "a deliberately different checkable form"),
        ("fact_name", "a_deliberately_different_fact_name"),
    ):
        mutated = _mutated_criteria(field, value)
        recomputed = _digest_over(mutated)
        assert recomputed != m.RUNTIME_GAP_CRITERIA_DIGEST, (
            f"mutating {field!r} did not move the digest -- the pin is vacuous"
        )


# ---------------------------------------------------------------------------------------------
# D18-11 step 1: the pre-registration commit derives no status.
# ---------------------------------------------------------------------------------------------


def test_the_pre_registration_commit_derives_no_status() -> None:
    """Plan 18-04 deliberately makes this test's first two legs continue to hold for `main` only
    by *adding* `main` -- a status-deriving writer would need its own `main`, not a rewrite of the
    banned-substring list below. This test is updated by plan 18-04 to its post-derivation form,
    so a later reader is not surprised by an edit to it."""
    source = inspect.getsource(m)
    banned = (
        "def main",
        "__main__",
        "def derive_gap_status",
        "def write_",
        "def build_runtime_gap_matrix",
    )
    hits = [token for token in banned if token in source]
    assert hits == [], hits

    for name in dir(m):
        if name in ("GAP_STATUSES", "GAP_STATUS_RULE"):
            continue
        value = getattr(m, name)
        if isinstance(value, str) and value in m.GAP_STATUSES:
            raise AssertionError(f"{name} holds a bare GAP_STATUSES value: {value!r}")

    derive_or_write_callables = [
        name
        for name in dir(m)
        if name.startswith(("derive_", "write_")) and callable(getattr(m, name))
    ]
    assert derive_or_write_callables == [], derive_or_write_callables


# ---------------------------------------------------------------------------------------------
# D18-10: every gap phrase is copied character for character from section 10, in its own order.
# ---------------------------------------------------------------------------------------------


def test_every_gap_phrase_is_verbatim_from_section_ten() -> None:
    spec_text = SPEC_PATH.read_text(encoding="utf-8")
    positions = []
    for gap in m.SECTION_TEN_GAPS:
        index = spec_text.find(gap.phrase)
        assert index != -1, f"gap {gap.gap_number}'s phrase is not in the spec: {gap.phrase!r}"
        positions.append(index)
    assert positions == sorted(positions), positions


# ---------------------------------------------------------------------------------------------
# Edge REUSE-02 adjacency: criterion ids are namespaced per gap and unique.
# ---------------------------------------------------------------------------------------------


def test_criterion_ids_are_namespaced_per_gap_and_unique() -> None:
    """Ids are unique, each carries its own gap's namespace prefix, and no two gaps share an id --
    so a criterion whose evidence lands on a carrier another gap's criterion also names (none does
    in this pre-registration; the namespace guard holds regardless) can never collide on an id."""
    ids = [criterion.criterion_id for criterion in m.RUNTIME_GAP_CRITERIA]
    assert len(set(ids)) == len(ids), ids

    for criterion in m.RUNTIME_GAP_CRITERIA:
        assert criterion.criterion_id.startswith(f"G{criterion.gap_number}-"), criterion

    by_gap: dict[int, set[str]] = {}
    for criterion in m.RUNTIME_GAP_CRITERIA:
        by_gap.setdefault(criterion.gap_number, set()).add(criterion.criterion_id)
    gap_numbers = sorted(by_gap)
    for left_index, left in enumerate(gap_numbers):
        for right in gap_numbers[left_index + 1 :]:
            assert by_gap[left].isdisjoint(by_gap[right]), (left, right, by_gap)


# ---------------------------------------------------------------------------------------------
# D18-12: the unperformed-ruling cap sits above the all-satisfied arm.
# ---------------------------------------------------------------------------------------------


def test_the_unperformed_ruling_cap_sits_above_the_all_satisfied_arm() -> None:
    """This ordering is what stops an agent's silence about D4-15 from being read as a favourable
    answer: if `RULING_OPEN_CAPS_AT_PARTIAL` sat below `ALL_SATISFIED`, a gap 3 outcome vector
    carrying `OPEN_PENDING_UNPERFORMED_RULING` alongside two `SATISFIED` outcomes could reach
    `RESOLVED`, silently turning an unperformed developer ruling into a favourable status."""
    arms = list(m.GAP_STATUS_RULE_ARMS)
    assert arms.index("RULING_OPEN_CAPS_AT_PARTIAL") < arms.index("ALL_SATISFIED")
    assert tuple(arm["arm"] for arm in m.GAP_STATUS_RULE) == m.GAP_STATUS_RULE_ARMS
    assert "OPEN_PENDING_UNPERFORMED_RULING" in m.CRITERION_OUTCOMES


# ---------------------------------------------------------------------------------------------
# Edge REUSE-02 empty: the outcome vector contract is declared.
# ---------------------------------------------------------------------------------------------


def test_the_outcome_vector_contract_is_declared() -> None:
    """`CRITERION_OUTCOMES` contains no value meaning "absent" or "skipped", so an empty evidence
    set has `NOT_SATISFIED` as its only available outcome -- a criterion is never silently dropped
    from its gap's outcome vector. The rule's own declared contract text confirms the same
    length/refusal shape plan 18-04 must satisfy."""
    for outcome in m.CRITERION_OUTCOMES:
        lowered = outcome.lower()
        assert not any(word in lowered for word in ("absent", "skip", "missing", "none"))

    source = inspect.getsource(m)
    assert "an outcome vector's length always equals its gap's declared criterion count" in (
        source.lower()
    )
    assert "resolves to not_satisfied" in source.lower()
    assert "a refusal, never a status" in source.lower()


# ---------------------------------------------------------------------------------------------
# D18-09/D18-10: the reconciliation record agrees with the module's own declarations, both ways.
# ---------------------------------------------------------------------------------------------


def test_the_reconciliation_record_matches_the_declared_reconciliations() -> None:
    parsed = _parse_reconciliation_record()
    assert parsed["counts"] == m.GAP_LIST_RECONCILIATION["counts"]
    assert parsed["spec_word"] == m.WORDING_RECONCILIATION["spec_word"]
    assert parsed["requirement_word"] == m.WORDING_RECONCILIATION["requirement_documents_word"]

    # Both directions: dict equality above requires identical key sets and values, so a record
    # claiming a count the module's constants do not, or a constant the record omits, both fail.
    record_text = RECONCILIATION_RECORD_PATH.read_text(encoding="utf-8")
    assert "## R1" in record_text
    assert "## R2" in record_text
    assert "## R3" in record_text
    assert "## Pre-registration baseline" in record_text


# ---------------------------------------------------------------------------------------------
# Discovery-token non-perturbation guard (this phase's own single most likely regression).
# ---------------------------------------------------------------------------------------------


def test_the_gap_matrix_module_does_not_perturb_phase_fifteen_component_discovery() -> None:
    live = demo0_component_discovery.discover_all_components(repository_root=REPO_ROOT)
    statuses = tuple(component["status"] for component in live["components"])
    assert statuses == _PHASE_15_STATUS_VECTOR

    component_9 = live["components"][8]
    assert component_9["status"] == demo0_component_discovery.ABSENT
    assert component_9["discovered_paths"] == ()


# ---------------------------------------------------------------------------------------------
# D17-16-style no-contact proof.
# ---------------------------------------------------------------------------------------------


def test_no_network_import_in_the_runtime_gap_matrix_module(monkeypatch) -> None:
    module_path = REPO_ROOT / "src" / "hayes_verify" / "demo0_runtime_gap_matrix.py"
    module_name = "hayes_verify.demo0_runtime_gap_matrix"

    recon.assert_no_network_reach(module_path, module_name, monkeypatch)

    with pytest.raises(AssertionError):
        recon.assert_no_network_reach(
            _TOPLEVEL_NETWORK_FIXTURE, "fixtures.violator_toplevel_network", monkeypatch
        )
    with pytest.raises(AssertionError):
        recon.assert_no_network_reach(
            _TRANSITIVE_FIRST_PARTY_FIXTURE,
            "fixtures.violator_transitive_first_party",
            monkeypatch,
        )
