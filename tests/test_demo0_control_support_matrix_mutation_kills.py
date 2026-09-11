"""Mutation-kill proof for D16-07's rename/absence arm, CTRL-03's two inversions, every
live-uniform condition arm, and D16-04's candidate-isolation invariant (Phase 16, D16-07, D16-08,
D16-09, D16-13, D16-04, CTRL-03, ROADMAP SC2).

Eight named mutants, M16-01..M16-08. M16-01 and M16-02 (kind "input") swap the ONE impure module
attribute `hayes_verify.demo0_control_support_matrix.load_matrix_sources` for a wrapper that
returns a corrupted deep copy of the real, once-loaded sources -- never a fixture file on disk, so
the sweep performs one file read total (the module-scope `_REAL_SOURCES` load) and no mutant can
leak past its own `apply_mutant` context into a later test in this same session. M16-03..M16-08
(kind "code") instead swap one evaluator or derivation function for a named defect. M16-07 and
M16-08 (plan 16-04) are the two leak mutants D16-04's isolation test polices: M16-07 swaps
`_attach_candidate_classification` for a defect that overwrites a published field with a candidate
value; M16-08 swaps `compute_derived_counts` for a defect that lets a row's own
`candidate_classification.candidate_demo_eligible` leak into a published count.

Reproduces `tests/test_demo0_population_gate_mutation_kills.py`'s harness shape fresh
(`apply_mutant`, the frozen `Mutant` dataclass, a parsed-and-pinned Markdown ledger) -- never
imported, per that file's own sweep-and-scope convention (the two module surfaces share no code).
M16-07 and M16-08's killer, `test_candidate_isolation_holds`, is imported by basename from
`tests/test_demo0_control_support_matrix.py` (never re-defined here), because the kill harness
calls it in-process the same way it calls every other killer.

Every killer obtains its sources by calling `m.load_matrix_sources(...)` at call time -- never
bound at import time -- so a mutant swapping that attribute is picked up by the killer without the
killer needing to be re-defined or re-imported.

D16-07's arm has 0 live mismatches -- every real control's catalog and scope-registry names agree
-- so its only demonstration is by mutation, over a deep copy of the real sources, never a
fixture written to disk.
"""

from __future__ import annotations

import contextlib
import copy
import re
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Final

import pytest
import test_demo0_control_support_matrix as unit_tests  # imported by basename, tests/ on sys.path

from hayes_verify import demo0_control_support_matrix as m

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
EMS_ROOT: Final[Path] = (REPO_ROOT.parent / "ems").resolve()
AUTHORITY_RECORD_PATH: Final[Path] = (
    REPO_ROOT / "generated" / "demo" / "demo_0_authority_record.json"
)
LEDGER_PATH: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "16-control-support-matrix" / "16-MUTATION-LEDGER.md"
)


# ---- Harness machinery, reproduced fresh from tests/test_demo0_population_gate_mutation_kills.py


@contextlib.contextmanager
def apply_mutant(module: object, attribute: str, replacement: Callable):
    """Swap `module.attribute` for `replacement`, restoring the original in a `finally` -- so a
    mutant can never leak into the pytest session that collected these same modules by these same
    names. A caller resolving `m.load_matrix_sources(...)` (or any other swapped attribute) at
    call time -- never bound at import time -- picks up the swapped value without needing to be
    re-defined or re-imported.
    """
    original = getattr(module, attribute)
    setattr(module, attribute, replacement)
    try:
        yield
    finally:
        setattr(module, attribute, original)


@dataclass(frozen=True)
class Mutant:
    mutant_id: str
    attribute: str
    replacement: Callable
    killer: str
    message_substring: str
    kind: str  # "input" (swaps load_matrix_sources) or "code" (swaps one evaluator/derivation fn)


# ---- The real sources, loaded ONCE at module scope, before any mutant is ever applied ----------

_REAL_SOURCES: Final[dict] = m.load_matrix_sources(
    hayes_repository_root=REPO_ROOT,
    ems_repository_root=EMS_ROOT,
    authority_record_path=AUTHORITY_RECORD_PATH,
    mode=m.PUBLISHED_AUTHORITY_MODE,
)


def _fresh_sources() -> dict:
    """A `copy.deepcopy` of the real, once-loaded sources -- every input mutant below starts
    here, so the sweep performs one file read total and no mutant can leak into another."""
    return copy.deepcopy(_REAL_SOURCES)


# ---- D16-07 input mutants: EMS-CTRL-042's catalog control_name, corrupted ----------------------

_RENAMED_CONTROL_ID: Final[str] = "EMS-CTRL-042"


def _rename_catalog_control_name(**_kwargs: object) -> dict:
    """M16-01: EMS-CTRL-042's catalog `control_name` gains an ' (renamed)' suffix, so it no
    longer matches the (unmutated) scope-registry name -- D16-07's IDENTITY_NAME_MISMATCH arm."""
    sources = _fresh_sources()
    catalog_path = m.PUBLISHED_EMS_SOURCE_PATHS[0]
    entry = m._entry_for(sources["ems_sources"][catalog_path]["parsed"], _RENAMED_CONTROL_ID)
    entry["control_name"] = f"{entry['control_name']} (renamed)"
    return sources


def _drop_catalog_control_name(**_kwargs: object) -> dict:
    """M16-02: EMS-CTRL-042's catalog `control_name` is deleted entirely -- D16-07's
    IDENTITY_NAME_ABSENT arm."""
    sources = _fresh_sources()
    catalog_path = m.PUBLISHED_EMS_SOURCE_PATHS[0]
    entry = m._entry_for(sources["ems_sources"][catalog_path]["parsed"], _RENAMED_CONTROL_ID)
    del entry["control_name"]
    return sources


# ---- Killers -------------------------------------------------------------------------------


def test_every_real_row_confirms_identity() -> None:
    """D16-07's killer: every row's condition 1 is DEMONSTRATED over the sources
    `m.load_matrix_sources` returns at call time -- the real sources when unmutated, a corrupted
    copy under M16-01/M16-02.

    The assert message below is built as a single plain string, never a raw dict/list, because
    pytest's assertion-rewrite machinery runs a non-string assert message through `saferepr` --
    which sorts dict keys and truncates both dicts and long strings -- before constructing the
    `AssertionError`. A raw `row` or `failures` object as the message would make substring checks
    against it (this file's own `test_the_mutation_ledger_matches_the_registry`-style contract,
    and every other killer's `message_substring` checks) depend on truncation boundaries rather
    than on what the code actually computed.
    """
    sources = m.load_matrix_sources(
        hayes_repository_root=REPO_ROOT,
        ems_repository_root=EMS_ROOT,
        authority_record_path=AUTHORITY_RECORD_PATH,
        mode=m.PUBLISHED_AUTHORITY_MODE,
    )
    rows = m.classify_control_rows(sources)
    failures = [
        (row["control_id"], row["eligibility_conditions"]["1"])
        for row in rows
        if row["eligibility_conditions"]["1"]["status"] != m.DEMONSTRATED
    ]
    detail = "; ".join(
        f"{control_id}: status={condition['status']} reason_codes={condition['reason_codes']} "
        f"evidence={condition['evidence']}"
        for control_id, condition in failures
    )
    assert not failures, f"condition 1 not DEMONSTRATED for: {detail}"


# ---- CTRL-03: the two inversions, each observed RED against a named defect first ----------------


def _first_control_id_with_family() -> str:
    """The first control, in `EXPECTED_CONTROL_IDS` order, whose real v1_5 registry row carries a
    string `family` -- computed, never hard-coded."""
    controls = _REAL_SOURCES["registry"]["parsed"]["controls"]
    for control_id in _REAL_SOURCES["control_ids"]:
        row = controls.get(control_id)
        if isinstance(row, dict) and isinstance(row.get("family"), str) and row["family"]:
            return control_id
    raise AssertionError("no real registry row carries a string family")


def _all_green_sources(control_id: str) -> dict:
    """A `_fresh_sources()` deep copy edited so every condition except 6 is DEMONSTRATED for
    `control_id` (D16-09 makes condition 6 constant; the eligibility inversion below replaces it
    separately, via `apply_mutant`, only where it is needed)."""
    sources = _fresh_sources()
    catalog_path = m.PUBLISHED_EMS_SOURCE_PATHS[0]
    scope_registry_path = m.PUBLISHED_EMS_SOURCE_PATHS[2]
    archive_path = m.PUBLISHED_EMS_SOURCE_PATHS[3]

    catalog_entry = m._entry_for(sources["ems_sources"][catalog_path]["parsed"], control_id)
    catalog_entry["classification_status"] = "APPROVED"

    archive_entry = m._entry_for(sources["ems_sources"][archive_path]["parsed"], control_id)
    archive_entry["assessment_semantics"] = "CURRENT_POLICY"
    archive_entry["classification_unknown_treatment"] = "APPLICABILITY_RESOLVED_BY_POLICY"

    scope_registry_entry = m._entry_for(
        sources["ems_sources"][scope_registry_path]["parsed"], control_id
    )
    scope_registry_entry["scope"] = catalog_entry.get("scope")
    scope_registry_entry["evidence_authority"] = catalog_entry.get("evidence_authority")

    registry_parsed = sources["registry"]["parsed"]
    registry_row = registry_parsed["controls"][control_id]
    registry_row["supported"] = True
    registry_row["implementation_state"] = "IMPLEMENTED"
    family = registry_row["family"]

    row_counts: dict[str, int] = {}
    for row in registry_parsed["controls"].values():
        state = row.get("implementation_state") if isinstance(row, dict) else None
        if isinstance(state, str):
            row_counts[state] = row_counts.get(state, 0) + 1
    registry_parsed["implementation_state_counts"] = row_counts
    sources["registry_header_findings"] = m.registry_header_findings(
        registry_parsed, source_path=sources["registry"]["path"]
    )

    def _admit(entry: dict) -> None:
        entry["admitted"] = True
        entry["classification"] = m.PUBLISHED
        entry["refusal_reason"] = None
        entry["exists"] = True

    evaluator_code = sources["evaluator_code"]
    _admit(evaluator_code["registry_module"])
    _admit(evaluator_code["package_init"])
    for entry in evaluator_code["family_modules"].values():
        _admit(entry)

    sources["rules_files"]["by_family"][family] = {
        "path": f"registry/{family}_rules.json",
        "classification": m.PUBLISHED,
        "classification_reason": "synthetic",
        "admitted": True,
        "refusal_reason": None,
        "parsed": {
            "rules": {
                control_id: {"supported": True, "evidence_type": "X", "checks": [{"type": "t"}]}
            }
        },
    }

    sources["test_evidence"]["by_family"][family] = [
        {
            "path": "tests/test_synthetic_evaluator.py",
            "classification": m.PUBLISHED,
            "classification_reason": "synthetic",
            "admitted": True,
            "test_names": [
                "test_fails_closed_on_missing_input",
                "test_provenance_is_recorded",
                "test_never_pass_when_unsupported",
                "test_explanation_is_rendered",
            ],
        }
    ]

    return sources


def _demonstrated_target(control_id: str, sources: dict) -> dict:
    """Condition-6 replacement, applied only inside the eligibility inversion below via
    `apply_mutant` -- D16-09 makes the real `_evaluate_target_technology_condition` constantly
    NOT_DEMONSTRATED, so `demo_eligible` would otherwise be unreachable by any input."""
    return {
        "status": m.DEMONSTRATED,
        "reason_codes": ["TARGET_CLASS_UNDEFINED"],
        "evidence": ["test-only replacement"],
    }


def test_machine_ready_inversion_unsupported_evaluator() -> None:
    """CTRL-03 inversion 1 (D16-13): an unsupported evaluator can never reach MACHINE_READY.

    Every assert message below is a plain, explicitly-built string -- never a raw row dict -- for
    the same `saferepr`-truncation reason `test_every_real_row_confirms_identity` documents: a raw
    dict message would sort its keys and truncate, making the mutant's own `message_substring`
    ('MACHINE_READY') unreliable to find in `str(exc)`.
    """
    control_id = _first_control_id_with_family()

    green = _all_green_sources(control_id)
    row = m.build_control_row(control_id, green)
    assert row["machine_support_state"] == m.MACHINE_READY, (
        f"{control_id}: baseline all-green row did not reach MACHINE_READY -- "
        f"machine_support_state={row['machine_support_state']}"
    )

    unsupported = copy.deepcopy(green)
    unsupported["registry"]["parsed"]["controls"][control_id]["supported"] = False
    unsupported_row = m.build_control_row(control_id, unsupported)
    assert unsupported_row["machine_support_state"] == m.UNSUPPORTED, (
        f"{control_id}: an unsupported evaluator reached machine_support_state="
        f"{unsupported_row['machine_support_state']}, expected UNSUPPORTED "
        f"(never MACHINE_READY)"
    )
    assert unsupported_row["machine_support_state"] != m.MACHINE_READY, (
        f"{control_id}: an unsupported evaluator reached machine_support_state=MACHINE_READY"
    )
    condition_five_status = unsupported_row["eligibility_conditions"]["5"]["status"]
    assert condition_five_status == m.FAILED, (
        f"{control_id}: condition 5 status for an unsupported evaluator was "
        f"{condition_five_status}, expected FAILED"
    )

    planned = copy.deepcopy(green)
    planned["registry"]["parsed"]["controls"][control_id]["supported"] = True
    planned["registry"]["parsed"]["controls"][control_id]["implementation_state"] = (
        "PLANNED_AUTOMATED"
    )
    planned_row = m.build_control_row(control_id, planned)
    assert planned_row["machine_support_state"] != m.MACHINE_READY, (
        f"{control_id}: a PLANNED_AUTOMATED (not IMPLEMENTED) evaluator reached "
        f"machine_support_state=MACHINE_READY"
    )


def _assert_ineligible_condition_three(control_id: str, mutated: dict) -> None:
    """Plain-string assert messages throughout -- see `test_machine_ready_inversion_
    unsupported_evaluator`'s docstring for why a raw row dict is never used as an assert
    message here."""
    row = m.build_control_row(control_id, mutated)
    condition_three_status = row["eligibility_conditions"]["3"]["status"]
    assert row["demo_eligible"] is False, (
        f"{control_id}: demo_eligible was {row['demo_eligible']} (expected False) with "
        f"condition 3 status {condition_three_status}"
    )
    assert condition_three_status != m.DEMONSTRATED, (
        f"{control_id}: condition 3 status was unexpectedly DEMONSTRATED"
    )
    blocking_reason = row["blocking_reason"]
    assert blocking_reason is not None and "#3" in blocking_reason, (
        f"{control_id}: blocking_reason did not name #3 -- blocking_reason={blocking_reason}"
    )


def test_eligibility_inversion_no_evidence_authority() -> None:
    """CTRL-03 inversion 2: a control with no evidence authority can never reach
    `demo_eligible`."""
    control_id = _first_control_id_with_family()
    catalog_path = m.PUBLISHED_EMS_SOURCE_PATHS[0]
    scope_registry_path = m.PUBLISHED_EMS_SOURCE_PATHS[2]

    with apply_mutant(m, "_evaluate_target_technology_condition", _demonstrated_target):
        green = _all_green_sources(control_id)
        row = m.build_control_row(control_id, green)
        assert row["demo_eligible"] is True, (
            f"{control_id}: baseline all-green row did not reach demo_eligible=True -- "
            f"blocking_reason={row['blocking_reason']}"
        )

        no_authority = copy.deepcopy(green)
        catalog_entry = m._entry_for(
            no_authority["ems_sources"][catalog_path]["parsed"], control_id
        )
        del catalog_entry["evidence_authority"]
        _assert_ineligible_condition_three(control_id, no_authority)

        not_admitted = copy.deepcopy(green)
        not_admitted["ems_sources"][scope_registry_path]["admitted"] = False
        _assert_ineligible_condition_three(control_id, not_admitted)

        disagreeing = copy.deepcopy(green)
        scope_entry = m._entry_for(
            disagreeing["ems_sources"][scope_registry_path]["parsed"], control_id
        )
        scope_entry["evidence_authority"] = f"{scope_entry['evidence_authority']}-different"
        _assert_ineligible_condition_three(control_id, disagreeing)


def _defect_evaluator_always_demonstrated(control_id: str, sources: dict) -> dict:
    """M16-03: `_evaluate_evaluator_condition` replaced by a defect that returns DEMONSTRATED
    EVALUATOR_CONFIRMED regardless of `supported` -- CTRL-03 inversion 1's first adversary."""
    return {
        "status": m.DEMONSTRATED,
        "reason_codes": [m.EVALUATOR_CONFIRMED],
        "evidence": ["M16-03 defect: unconditionally confirmed"],
    }


def _defect_state_ignores_condition_five(
    conditions: dict, *, requires_human_review: str, requires_runtime_evidence: str
) -> str:
    """M16-04: `select_machine_support_state` replaced by a defect that returns MACHINE_READY
    whenever conditions 3, 4, 7, 8 and 9 are DEMONSTRATED, ignoring condition 5 entirely --
    CTRL-03 inversion 1's second adversary."""
    ignoring_five = ("3", "4", "7", "8", "9")
    if all(conditions.get(key, {}).get("status") == m.DEMONSTRATED for key in ignoring_five):
        return m.MACHINE_READY
    return m.UNSUPPORTED


def _defect_evidence_always_demonstrated(control_id: str, sources: dict) -> dict:
    """M16-05: `_evaluate_evidence_condition` replaced by a defect that returns DEMONSTRATED
    EVIDENCE_AUTHORITY_AGREED unconditionally -- CTRL-03 inversion 2's first adversary."""
    return {
        "status": m.DEMONSTRATED,
        "reason_codes": [m.EVIDENCE_AUTHORITY_AGREED],
        "evidence": ["M16-05 defect: unconditionally agreed"],
    }


def _defect_eligible_ignores_condition_three(conditions: dict) -> bool:
    """M16-06: `derive_demo_eligible` replaced by a defect that ignores key '3' entirely --
    CTRL-03 inversion 2's second adversary."""
    for key in m.CONDITION_KEYS:
        if key == "3":
            continue
        entry = conditions.get(key)
        if not isinstance(entry, dict) or entry.get("status") != m.DEMONSTRATED:
            return False
    return True


# ---- D16-04's two leak mutants, killed by test_candidate_isolation_holds -----------------------
#
# Both defects call through to the ORIGINAL (pre-swap) function, captured here at module import
# time -- before either mutant is ever applied -- so a defect calling `m.<attribute>` from inside
# its own body can never recurse into itself once `apply_mutant` has swapped that same attribute.

_ORIGINAL_ATTACH_CANDIDATE_CLASSIFICATION: Final = m._attach_candidate_classification
_ORIGINAL_COMPUTE_DERIVED_COUNTS: Final = m.compute_derived_counts


def _defect_attach_overwrites_published_fields(
    published_row: dict, candidate_row: dict, *, candidate_registry_path: str
) -> dict:
    """M16-07: `_attach_candidate_classification` replaced by a defect that calls through to the
    real function and then ALSO overwrites the published `machine_support_state` and
    `demo_eligible` with the candidate row's own values -- exactly the leak
    `test_candidate_isolation_holds` (T-16-20) exists to catch."""
    merged = _ORIGINAL_ATTACH_CANDIDATE_CLASSIFICATION(
        published_row, candidate_row, candidate_registry_path=candidate_registry_path
    )
    merged["machine_support_state"] = candidate_row["machine_support_state"]
    merged["demo_eligible"] = candidate_row["demo_eligible"]
    return merged


def _defect_derived_counts_leaks_candidate_eligibility(rows: list) -> dict:
    """M16-08: `compute_derived_counts` replaced by a defect that substitutes a row's own
    `candidate_classification.candidate_demo_eligible` (when present) for its `demo_eligible`
    before counting -- letting a candidate value leak into a published count."""
    leaking_rows = []
    for row in rows:
        candidate_block = row.get("candidate_classification") if isinstance(row, dict) else None
        if isinstance(candidate_block, dict) and "candidate_demo_eligible" in candidate_block:
            leaking_row = dict(row)
            leaking_row["demo_eligible"] = candidate_block["candidate_demo_eligible"]
            leaking_rows.append(leaking_row)
        else:
            leaking_rows.append(row)
    return _ORIGINAL_COMPUTE_DERIVED_COUNTS(leaking_rows)


# ---- The registry ------------------------------------------------------------------------------

_MUTANTS: Final[tuple[Mutant, ...]] = (
    Mutant(
        mutant_id="M16-01",
        attribute="load_matrix_sources",
        replacement=_rename_catalog_control_name,
        killer="test_every_real_row_confirms_identity",
        message_substring=m.IDENTITY_NAME_MISMATCH,
        kind="input",
    ),
    Mutant(
        mutant_id="M16-02",
        attribute="load_matrix_sources",
        replacement=_drop_catalog_control_name,
        killer="test_every_real_row_confirms_identity",
        message_substring=m.IDENTITY_NAME_ABSENT,
        kind="input",
    ),
    Mutant(
        mutant_id="M16-03",
        attribute="_evaluate_evaluator_condition",
        replacement=_defect_evaluator_always_demonstrated,
        killer="test_machine_ready_inversion_unsupported_evaluator",
        message_substring="MACHINE_READY",
        kind="code",
    ),
    Mutant(
        mutant_id="M16-04",
        attribute="select_machine_support_state",
        replacement=_defect_state_ignores_condition_five,
        killer="test_machine_ready_inversion_unsupported_evaluator",
        message_substring="MACHINE_READY",
        kind="code",
    ),
    Mutant(
        mutant_id="M16-05",
        attribute="_evaluate_evidence_condition",
        replacement=_defect_evidence_always_demonstrated,
        killer="test_eligibility_inversion_no_evidence_authority",
        message_substring="demo_eligible",
        kind="code",
    ),
    Mutant(
        mutant_id="M16-06",
        attribute="derive_demo_eligible",
        replacement=_defect_eligible_ignores_condition_three,
        killer="test_eligibility_inversion_no_evidence_authority",
        message_substring="demo_eligible",
        kind="code",
    ),
    Mutant(
        mutant_id="M16-07",
        attribute="_attach_candidate_classification",
        replacement=_defect_attach_overwrites_published_fields,
        killer="test_candidate_isolation_holds",
        message_substring="published field",
        kind="code",
    ),
    Mutant(
        mutant_id="M16-08",
        attribute="compute_derived_counts",
        replacement=_defect_derived_counts_leaks_candidate_eligibility,
        killer="test_candidate_isolation_holds",
        message_substring="published field",
        kind="code",
    ),
)

_KILLERS: Final[dict[str, Callable]] = {
    "test_every_real_row_confirms_identity": test_every_real_row_confirms_identity,
    "test_machine_ready_inversion_unsupported_evaluator": (
        test_machine_ready_inversion_unsupported_evaluator
    ),
    "test_eligibility_inversion_no_evidence_authority": (
        test_eligibility_inversion_no_evidence_authority
    ),
    "test_candidate_isolation_holds": unit_tests.test_candidate_isolation_holds,
}


def test_every_declared_mutant_is_killed_by_its_named_control() -> None:
    """Applies every declared mutant in turn, calls its named killer, and requires an
    `AssertionError` whose text contains the mutant's `message_substring`. Catches
    `BaseException` (pytest's own outcomes derive from it, not `Exception`) so a surviving mutant
    -- or a killer that raises for the wrong reason -- is reported rather than aborting the sweep
    silently, leaving every later mutant unevaluated. Every surviving mutant is reported together.
    """
    survivors: list[str] = []
    for mutant in _MUTANTS:
        killer = _KILLERS[mutant.killer]
        with apply_mutant(m, mutant.attribute, mutant.replacement):
            try:
                killer()
            except AssertionError as exc:
                if mutant.message_substring not in str(exc):
                    survivors.append(
                        f"{mutant.mutant_id}: killer {mutant.killer!r} raised without "
                        f"{mutant.message_substring!r} in its message -- {exc}"
                    )
            except BaseException as exc:  # noqa: BLE001 -- see module docstring: pytest's own
                # outcomes (pytest.fail, pytest.raises non-firing) derive from BaseException, not
                # Exception, so a bare `except Exception` here would let one propagate straight
                # out of this function, aborting the whole sweep with every later mutant never
                # evaluated.
                survivors.append(
                    f"{mutant.mutant_id}: killer {mutant.killer!r} raised "
                    f"{type(exc).__name__}: {exc} (not an AssertionError)"
                )
            else:
                survivors.append(f"{mutant.mutant_id}: killer {mutant.killer!r} did not fail")
    assert not survivors, survivors


def test_the_harness_restores_every_swapped_attribute() -> None:
    """After a full sweep over every declared mutant, each attribute named in `_MUTANTS` is the
    identical object (`is`) it was before -- so a mutant can never leak past its own `apply_mutant`
    context into a later test in this same session."""
    originals = {mutant.attribute: getattr(m, mutant.attribute) for mutant in _MUTANTS}
    for mutant in _MUTANTS:
        with apply_mutant(m, mutant.attribute, mutant.replacement):
            pass
        restored = getattr(m, mutant.attribute)
        assert restored is originals[mutant.attribute], (
            f"{mutant.mutant_id}: {mutant.attribute} was not restored to its original object "
            f"after apply_mutant's context exited"
        )


def test_name_mismatch_mutant_kills_condition_one() -> None:
    """The VALIDATION map's `-k name_mismatch` target for D16-07: under M16-01, calls
    `test_every_real_row_confirms_identity` inside `pytest.raises(AssertionError)`, and asserts
    the message contains IDENTITY_NAME_MISMATCH, the renamed value, and the original name as read
    from the unmutated real sources."""
    mutant = next(mt for mt in _MUTANTS if mt.mutant_id == "M16-01")
    catalog_path = m.PUBLISHED_EMS_SOURCE_PATHS[0]
    original_name = m._entry_for(
        _REAL_SOURCES["ems_sources"][catalog_path]["parsed"], _RENAMED_CONTROL_ID
    )["control_name"]

    with (
        apply_mutant(m, mutant.attribute, mutant.replacement),
        pytest.raises(AssertionError) as exc_info,
    ):
        test_every_real_row_confirms_identity()

    message = str(exc_info.value)
    assert mutant.message_substring in message, message
    assert f"{original_name} (renamed)" in message, message
    assert original_name in message, message


def observe_red(mutant_id: str) -> None:
    """One-time RED helper (not a `test_*` name): applies the named mutant and calls its killer
    WITHOUT catching, so the defect's `AssertionError` (or any other exception) propagates
    straight to the caller -- a bound-interpreter one-liner invoking this by name can be observed
    failing, non-interactively, before the killer is trusted."""
    mutant = next(mt for mt in _MUTANTS if mt.mutant_id == mutant_id)
    killer = _KILLERS[mutant.killer]
    with apply_mutant(m, mutant.attribute, mutant.replacement):
        killer()


# Tests that must never be treated as a killer candidate: they drive the sweep itself, assert the
# ledger, or drive a killer directly under a single named mutant -- none of them is itself proof
# that some OTHER declared mutant is caught. Unlike test_demo0_population_gate_mutation_kills.py,
# this harness never auto-discovers killers by scanning `dir(module)` (killers are registered
# explicitly in `_KILLERS`), so this set documents the same exclusion without needing to be
# consulted by a discovery loop.
_DRIVING_TEST_NAMES: Final[frozenset[str]] = frozenset(
    {
        "test_every_declared_mutant_is_killed_by_its_named_control",
        "test_the_harness_restores_every_swapped_attribute",
        "test_the_mutation_ledger_matches_the_registry",
        "test_name_mismatch_mutant_kills_condition_one",
    }
)


# ---- Ledger parsing and pinning -----------------------------------------------------------------

_LEDGER_ROW_RE: Final[re.Pattern[str]] = re.compile(r"^\| (M16-\d\d) \|")


def _ledger_rows() -> tuple[tuple[str, ...], ...]:
    """Parse `16-MUTATION-LEDGER.md`'s table into `(id, kind, attribute, killer, substring)`
    5-tuples, one per row. Raises a named `AssertionError` naming the path if the ledger is
    missing."""
    assert LEDGER_PATH.is_file(), f"mutation ledger not found: {LEDGER_PATH}"
    text = LEDGER_PATH.read_text(encoding="utf-8")
    rows: list[tuple[str, ...]] = []
    for line in text.splitlines():
        if not _LEDGER_ROW_RE.match(line):
            continue
        cells = tuple(cell.strip() for cell in line.strip().strip("|").split("|"))
        if len(cells) != 5:
            continue
        rows.append(cells)
    return tuple(rows)


def test_the_mutation_ledger_matches_the_registry() -> None:
    """Parses `16-MUTATION-LEDGER.md`'s five-column table and asserts it cannot drift from
    `_MUTANTS`: the ID set equals the registry's ID set, and per mutant the (kind, swapped
    attribute, killer, message substring) tuple matches exactly."""
    rows = {row[0]: row for row in _ledger_rows()}
    registry_ids = {mutant.mutant_id for mutant in _MUTANTS}
    assert set(rows) == registry_ids, (
        f"ledger ID set {set(rows)} does not match _MUTANTS' ID set {registry_ids}"
    )
    assert len(rows) == len(_ledger_rows()), (
        "duplicate mutant ID in the ledger -- collapsed by the dict keying above"
    )
    for mutant in _MUTANTS:
        _mutant_id, kind, attribute, killer, substring = rows[mutant.mutant_id]
        assert kind.strip("`") == mutant.kind, (mutant.mutant_id, kind, mutant.kind)
        assert attribute.strip("`") == mutant.attribute, (mutant.mutant_id, attribute)
        assert killer.strip("`") == mutant.killer, (mutant.mutant_id, killer)
        assert mutant.message_substring in substring, (mutant.mutant_id, substring)


# ---------------------------------------------------------------------------------------------
# Every live-uniform condition arm, proved able to produce its opposite status (RESEARCH Pitfall
# 6). Measured over the committed `generated/demo/demo_0_control_support_matrix.json`: conditions
# 2, 4, 6, 7, 8, 9 and 10 are uniform NOT_DEMONSTRATED across all 80 real rows; condition 1 is
# uniform DEMONSTRATED (D16-07's mutation-kill above already proves its opposite arm); conditions 3
# and 5 already vary in live data (3: DEMONSTRATED/FAILED; 5: FAILED/NOT_DEMONSTRATED -- 5 never
# reaches DEMONSTRATED live, per 16-02-SUMMARY, so its DEMONSTRATED arm is proved here too).
#
# None of the six tests below is a killer -- they are not added to `_KILLERS` or `_MUTANTS`, and
# with one-killer-per-mutant sweeping (`test_every_declared_mutant_is_killed_by_its_named_control`
# calls exactly the killer named by each `Mutant`), the sweep never calls any of them. They are
# therefore left OUT of `_DRIVING_TEST_NAMES` too -- that set exists solely to stop the (unused,
# in this file) dir()-based-discovery failure mode Phase 15's harness guards against, and none of
# these six tests would ever be mistaken for a killer under this file's own explicit `_KILLERS`
# registration scheme.
# ---------------------------------------------------------------------------------------------


def test_condition_two_reaches_demonstrated_only_when_cleared() -> None:
    """D16-05, D16-10: condition 2's three live reason codes (`APPLICABILITY_CLASSIFICATION_
    PROVISIONAL`, `APPLICABILITY_AUTHORITY_ARCHIVE_SCOPED`, `APPLICABILITY_REQUIRES_TARGET_
    CLASSIFICATION`) are uniform on all 80 real rows -- measured by `Counter` over every row's
    condition-2 `reason_codes`, all three at count 80. Proved reachable to DEMONSTRATED only when
    all three are cleared, and to NOT_DEMONSTRATED with EXACTLY the remaining reason when any two
    are cleared -- three cases."""
    control_id = _first_control_id_with_family()
    catalog_path = m.PUBLISHED_EMS_SOURCE_PATHS[0]
    archive_path = m.PUBLISHED_EMS_SOURCE_PATHS[3]

    cleared = _all_green_sources(control_id)
    cleared_result = m._evaluate_applicability_condition(control_id, cleared)
    assert cleared_result["status"] == m.DEMONSTRATED, cleared_result
    assert cleared_result["reason_codes"] == [m.APPLICABILITY_RESOLVABLE], cleared_result

    def _reintroduce_provisional(sources: dict) -> None:
        entry = m._entry_for(sources["ems_sources"][catalog_path]["parsed"], control_id)
        entry["classification_status"] = "PROVISIONAL"

    def _reintroduce_archive_scoped(sources: dict) -> None:
        entry = m._entry_for(sources["ems_sources"][archive_path]["parsed"], control_id)
        entry["assessment_semantics"] = m._ARCHIVE_ASSESSMENT_SEMANTICS

    def _reintroduce_requires_target(sources: dict) -> None:
        entry = m._entry_for(sources["ems_sources"][archive_path]["parsed"], control_id)
        entry["classification_unknown_treatment"] = m._UNKNOWN_TREATMENT_UNRESOLVED

    cases = (
        (_reintroduce_provisional, m.APPLICABILITY_CLASSIFICATION_PROVISIONAL),
        (_reintroduce_archive_scoped, m.APPLICABILITY_AUTHORITY_ARCHIVE_SCOPED),
        (_reintroduce_requires_target, m.APPLICABILITY_REQUIRES_TARGET_CLASSIFICATION),
    )
    for reintroduce, expected_code in cases:
        sources = copy.deepcopy(cleared)
        reintroduce(sources)
        result = m._evaluate_applicability_condition(control_id, sources)
        assert result["status"] == m.NOT_DEMONSTRATED, (expected_code, result)
        assert result["reason_codes"] == [expected_code], (expected_code, result)


def test_condition_four_reaches_each_status() -> None:
    """D16-03: condition 4's four reachable statuses over `_all_green_sources` (whose real live
    value is uniform NOT_DEMONSTRATED/`ROUTE_NO_ADMITTED_RULES_FILE` across all 80 rows -- 0 of 11
    on-disk `registry/*_rules*.json` files are tracked, per 16-02-SUMMARY): DEMONSTRATED (an
    admitted entry), FAILED/`ROUTE_RULES_ENTRY_UNSUPPORTED` (`supported` False), NOT_DEMONSTRATED/
    `ROUTE_RULES_ENTRY_INCOMPLETE` (empty `checks`), and NOT_DEMONSTRATED/`ROUTE_NO_RULES_ENTRY`
    (no entry for this control in the family's parsed rules)."""
    control_id = _first_control_id_with_family()
    family = _REAL_SOURCES["registry"]["parsed"]["controls"][control_id]["family"]

    green = _all_green_sources(control_id)
    present = m._evaluate_route_condition(control_id, green)
    assert present["status"] == m.DEMONSTRATED, present
    assert present["reason_codes"] == [m.ROUTE_RULES_ENTRY_PRESENT], present

    unsupported = copy.deepcopy(green)
    unsupported["rules_files"]["by_family"][family]["parsed"]["rules"][control_id]["supported"] = (
        False
    )
    unsupported_result = m._evaluate_route_condition(control_id, unsupported)
    assert unsupported_result["status"] == m.FAILED, unsupported_result
    assert unsupported_result["reason_codes"] == [m.ROUTE_RULES_ENTRY_UNSUPPORTED], (
        unsupported_result
    )

    incomplete = copy.deepcopy(green)
    incomplete["rules_files"]["by_family"][family]["parsed"]["rules"][control_id]["checks"] = []
    incomplete_result = m._evaluate_route_condition(control_id, incomplete)
    assert incomplete_result["status"] == m.NOT_DEMONSTRATED, incomplete_result
    assert incomplete_result["reason_codes"] == [m.ROUTE_RULES_ENTRY_INCOMPLETE], incomplete_result

    no_entry = copy.deepcopy(green)
    del no_entry["rules_files"]["by_family"][family]["parsed"]["rules"][control_id]
    no_entry_result = m._evaluate_route_condition(control_id, no_entry)
    assert no_entry_result["status"] == m.NOT_DEMONSTRATED, no_entry_result
    assert no_entry_result["reason_codes"] == [m.ROUTE_NO_RULES_ENTRY], no_entry_result


def test_condition_five_reaches_each_status() -> None:
    """D16-01, D16-02: condition 5's six reachable arms over `_all_green_sources` -- live data
    never reaches DEMONSTRATED (16-02-SUMMARY), so that arm (and every FAILED/NOT_DEMONSTRATED arm
    beyond the one real header-contradiction/code-not-admitted combination 16-02 already pins) is
    proved here in isolation, one reason code at a time."""
    control_id = _first_control_id_with_family()
    family = _REAL_SOURCES["registry"]["parsed"]["controls"][control_id]["family"]

    green = _all_green_sources(control_id)
    consistent = m._evaluate_evaluator_condition(control_id, green)
    assert consistent["status"] == m.DEMONSTRATED, consistent
    assert consistent["reason_codes"] == [m.EVALUATOR_CONFIRMED], consistent

    header_broken = copy.deepcopy(green)
    header_broken["registry_header_findings"] = [
        {
            "source_path": header_broken["registry"]["path"],
            "field": "implementation_state_counts.IMPLEMENTED",
            "header_value": 999,
            "row_count": 1,
        }
    ]
    header_result = m._evaluate_evaluator_condition(control_id, header_broken)
    assert header_result["status"] == m.NOT_DEMONSTRATED, header_result
    assert header_result["reason_codes"] == [m.REGISTRY_HEADER_CONTRADICTS_ROWS], header_result

    code_not_admitted = copy.deepcopy(green)
    code_not_admitted["evaluator_code"]["registry_module"]["admitted"] = False
    code_not_admitted["evaluator_code"]["registry_module"]["refusal_reason"] = (
        "AUTHORITY_REFUSED_synthetic"
    )
    code_result = m._evaluate_evaluator_condition(control_id, code_not_admitted)
    assert code_result["status"] == m.NOT_DEMONSTRATED, code_result
    assert code_result["reason_codes"] == [m.EVALUATOR_CODE_NOT_ADMITTED], code_result

    family_absent = copy.deepcopy(green)
    family_absent["evaluator_code"]["family_modules"][family]["exists"] = False
    family_result = m._evaluate_evaluator_condition(control_id, family_absent)
    assert family_result["status"] == m.NOT_DEMONSTRATED, family_result
    assert family_result["reason_codes"] == [m.EVALUATOR_FAMILY_MODULE_ABSENT], family_result

    unsupported = copy.deepcopy(green)
    unsupported["registry"]["parsed"]["controls"][control_id]["supported"] = False
    unsupported_result = m._evaluate_evaluator_condition(control_id, unsupported)
    assert unsupported_result["status"] == m.FAILED, unsupported_result
    assert unsupported_result["reason_codes"] == [m.REGISTRY_DECLARES_UNSUPPORTED], (
        unsupported_result
    )

    malformed = copy.deepcopy(green)
    malformed["registry"]["parsed"]["controls"] = []
    malformed_result = m._evaluate_evaluator_condition(control_id, malformed)
    assert malformed_result["status"] == m.NOT_DEMONSTRATED, malformed_result
    assert malformed_result["reason_codes"] == [m.REGISTRY_SOURCE_MALFORMED], malformed_result


def test_conditions_seven_to_ten_reach_demonstrated() -> None:
    """D16-11: conditions 7-10 each reach DEMONSTRATED via a matching admitted named test over
    `_all_green_sources`, stay NOT_DEMONSTRATED when the admitted module's test names don't match
    the condition's own pattern, and stay NOT_DEMONSTRATED when a matching name sits in a
    non-admitted module."""
    control_id = _first_control_id_with_family()
    family = _REAL_SOURCES["registry"]["parsed"]["controls"][control_id]["family"]

    green = _all_green_sources(control_id)
    for key in ("7", "8", "9", "10"):
        result = m._evaluate_test_evidence_condition(key, control_id, green)
        assert result["status"] == m.DEMONSTRATED, (key, result)
        assert result["reason_codes"] == [m.NAMED_TEST_ADMITTED], (key, result)
        assert result["evidence"], (key, result)

    non_matching = copy.deepcopy(green)
    non_matching["test_evidence"]["by_family"][family][0]["test_names"] = [
        "test_totally_unrelated_behavior"
    ]
    for key in ("7", "8", "9", "10"):
        result = m._evaluate_test_evidence_condition(key, control_id, non_matching)
        assert result["status"] == m.NOT_DEMONSTRATED, (key, result)
        assert result["reason_codes"] == [m.NO_ADMITTED_NAMED_TEST], (key, result)

    not_admitted = copy.deepcopy(green)
    not_admitted["test_evidence"]["by_family"][family][0]["admitted"] = False
    for key in ("7", "8", "9", "10"):
        result = m._evaluate_test_evidence_condition(key, control_id, not_admitted)
        assert result["status"] == m.NOT_DEMONSTRATED, (key, result)
        assert result["reason_codes"] == [m.NO_ADMITTED_NAMED_TEST], (key, result)


def test_condition_six_is_never_demonstrated() -> None:
    """D16-09: the unmutated `_evaluate_target_technology_condition` over `_all_green_sources` is
    still NOT_DEMONSTRATED -- disclosed as constant by decision, with no opposite arm to reach."""
    control_id = _first_control_id_with_family()
    green = _all_green_sources(control_id)
    result = m._evaluate_target_technology_condition(control_id, green)
    assert result["status"] == m.NOT_DEMONSTRATED, result
    assert result["reason_codes"] == [m.TARGET_CLASS_UNDEFINED], result


def test_the_all_green_row_is_partial_without_named_tests() -> None:
    """Removing the test-evidence entries from `_all_green_sources` gives PARTIAL -- shows PARTIAL
    is reachable through the real row builder (`m.build_control_row`), not only through the
    synthetic condition-map reducers Plan 16-02's `test_every_machine_support_state_is_reachable`
    constructs."""
    control_id = _first_control_id_with_family()
    family = _REAL_SOURCES["registry"]["parsed"]["controls"][control_id]["family"]

    green = _all_green_sources(control_id)
    green_row = m.build_control_row(control_id, green)
    assert green_row["machine_support_state"] == m.MACHINE_READY, green_row

    without_tests = copy.deepcopy(green)
    without_tests["test_evidence"]["by_family"][family] = []
    partial_row = m.build_control_row(control_id, without_tests)
    assert partial_row["machine_support_state"] == m.PARTIAL, partial_row
