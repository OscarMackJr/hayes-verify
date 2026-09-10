"""Positive path, precedence pin, and independence-of-count-oracle battery for the Phase 15
80-control population gate (D15-05, D15-08, D15-17, AUTH-03, CTRL-01).

`src/hayes_verify/demo0_population_gate.py` already exists when this file is written (Task 1 of
this plan); every test here proves a control the module's own docstring claims actually fires,
rather than reading as a description of intent -- this repository's own CLAUDE.md rule ("a
mitigation must name what enforces it").

`_EMS_ROOT` is resolved from `Path(__file__).resolve().parents[1] / ".." / "ems"`, never a bare
relative path -- the Bash-cwd-persistence anti-pattern CLAUDE.md names is exactly this failure
mode applied to a test file's own module-level constants.

This file does not write fixture files containing deliberately-malformed catalogs. D15-08 is
explicit that the refusal arms are proved by mutation kill over the real catalog, plan `15-05`'s
work -- duplicating that here as fixtures would reintroduce exactly the count-of-forms proof plan
`14-14` retired.

Threat-model coverage: T-15-33 (positive path), T-15-34 (independent count oracle), T-15-35 (eight
distinct reason codes), T-15-36 (deterministic precedence), T-15-37 (blob is authority),
T-15-38 (parse failure is a named load_error, not an empty catalog).
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

from hayes_verify import demo0_population_gate as g
from hayes_verify.demo0_git_reader import RECORDED_EMS_PIN

_REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
_EMS_ROOT: Final[Path] = (_REPOSITORY_ROOT / "../ems").resolve()


def test_the_real_catalog_passes_the_population_gate():
    """The positive path AUTH-03 and CTRL-01 name. Nine separate assertions, not one dict
    equality -- a dict equality produces one uninformative failure message where nine produce a
    diagnosis."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])

    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY, result
    assert result["BLOCKING_REASON"] is None, result
    assert result["EXPECTED_CONTROL_COUNT"] == 80, result
    assert result["DISCOVERED_CONTROL_COUNT"] == 80, result
    assert result["UNIQUE_CONTROL_IDS"] == 80, result
    assert result["EMS_CTRL_001_PRESENT"] is True, result
    assert result["EMS_CTRL_080_PRESENT"] is True, result
    assert result["MISSING_CONTROL_IDS"] == [], result
    assert result["DUPLICATE_CONTROL_IDS"] == [], result


def test_the_derived_count_agrees_with_an_independent_corroborator_declaration():
    """The non-vacuity guard against the WR-01 shape (plan `13-13`). The left side is derived
    from `control_catalog.yaml`'s parsed rows; the right side is read from `wave2d/scope.json`'s
    own `scope_count` field -- two different files, two different derivations. The second leg
    mutates a copy of the corroborator dict's `scope_count` to `79` and asserts the gate refuses,
    proving the comparison can fail -- a comparison that re-read the same file on both sides could
    not fail this leg."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])

    assert result["UNIQUE_CONTROL_IDS"] == 80
    assert result["CORROBORATOR_DECLARED_COUNT"] == 80
    assert result["UNIQUE_CONTROL_IDS"] == result["CORROBORATOR_DECLARED_COUNT"]

    mutated_corroborator = dict(sources["corroborator"])
    mutated_corroborator["scope_count"] = 79
    mutated_result = g.evaluate_population(sources["catalog"], mutated_corroborator)

    assert mutated_result["CORROBORATOR_DECLARED_COUNT"] == 79
    assert mutated_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, mutated_result
    assert mutated_result["BLOCKING_REASON"] is not None
    assert mutated_result["BLOCKING_REASON"].startswith(
        g.POPULATION_CORROBORATOR_DISAGREEMENT
    ), mutated_result["BLOCKING_REASON"]


def test_the_two_population_sources_agree_on_the_exact_id_set():
    """D15-05's own requirement. The catalog-derived ID set equals the corroborator-derived ID
    set, and both equal `EXPECTED_CONTROL_IDS` -- reported by symmetric difference on failure, not
    a bare `assert a == b`."""
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT)
    catalog_ids = g.extract_control_ids(sources["catalog"])[0]
    corroborator_ids = g._corroborator_control_ids(sources["corroborator"])

    catalog_id_set = frozenset(catalog_ids)
    corroborator_id_set = frozenset(corroborator_ids)
    expected_id_set = frozenset(g.EXPECTED_CONTROL_IDS)

    symmetric_difference = sorted(catalog_id_set ^ corroborator_id_set)
    assert catalog_id_set == corroborator_id_set, (
        f"catalog and corroborator ID sets differ, symmetric difference: {symmetric_difference}"
    )
    assert catalog_id_set == expected_id_set, (
        f"catalog ID set differs from EXPECTED_CONTROL_IDS: "
        f"{sorted(catalog_id_set ^ expected_id_set)}"
    )
    assert corroborator_id_set == expected_id_set, (
        f"corroborator ID set differs from EXPECTED_CONTROL_IDS: "
        f"{sorted(corroborator_id_set ^ expected_id_set)}"
    )


def test_the_eight_blocking_reasons_are_eight_distinct_codes():
    """`len(POPULATION_BLOCKING_REASONS) == 8` and all eight are distinct, and each member is
    also importable as its own module-level constant of the same name. Two arms sharing a code
    would satisfy AUTH-03's "each produces BLOCKED" while violating "its own exact
    BLOCKING_REASON"."""
    assert len(g.POPULATION_BLOCKING_REASONS) == 8
    assert len(set(g.POPULATION_BLOCKING_REASONS)) == 8

    for reason_code in g.POPULATION_BLOCKING_REASONS:
        module_constant = getattr(g, reason_code, None)
        assert module_constant == reason_code, (
            f"{reason_code!r} is not importable as its own module-level constant "
            f"(got {module_constant!r})"
        )


def _synthetic_catalog(control_ids: list[str]) -> dict:
    return {
        "version": "test-synthetic",
        "controls": [{"control_id": control_id} for control_id in control_ids],
    }


def test_the_refusal_precedence_order_is_fixed_and_reported_deterministically():
    """Two synthetic inputs, each tripping two arms at once, each run twice over freshly-built
    inputs -- so a precedence driven by set or dict iteration order fails here."""
    all_but_001 = [f"EMS-CTRL-{n:03d}" for n in range(2, 81)]  # drops EMS-CTRL-001, 79 unique
    assert len(all_but_001) == 79

    for _run in range(2):
        catalog = _synthetic_catalog(all_but_001)
        result = g.evaluate_population(catalog, {"controls": [], "scope_count": None})
        assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED
        assert result["BLOCKING_REASON"].startswith(g.POPULATION_ENDPOINT_MISSING), result[
            "BLOCKING_REASON"
        ]

    duplicate_and_missing_080 = [f"EMS-CTRL-{n:03d}" for n in range(1, 80)] + ["EMS-CTRL-001"]
    assert "EMS-CTRL-080" not in duplicate_and_missing_080
    assert duplicate_and_missing_080.count("EMS-CTRL-001") == 2

    for _run in range(2):
        catalog = _synthetic_catalog(duplicate_and_missing_080)
        result = g.evaluate_population(catalog, {"controls": [], "scope_count": None})
        assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED
        assert result["BLOCKING_REASON"].startswith(g.POPULATION_DUPLICATE_IDS), result[
            "BLOCKING_REASON"
        ]


def test_a_blob_read_and_a_working_tree_read_are_both_available_and_the_blob_is_the_authority():
    """D15-01's dual read. Both the pinned blob and the working tree are parsable, `read_mode`
    distinguishes them, and the blob-read result carries the authoritative `read_mode`.
    `control_catalog.yaml` is tracked and clean at plan time so the two contents should agree;
    if they ever differ, this fails with a message naming the divergence (D15-02's per-row
    divergence signal)."""
    blob_sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=RECORDED_EMS_PIN)
    tree_sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=None)

    assert blob_sources["load_error"] is None, blob_sources
    assert tree_sources["load_error"] is None, tree_sources
    assert blob_sources["catalog"] is not None
    assert tree_sources["catalog"] is not None

    assert blob_sources["read_mode"] == "BLOB"
    assert tree_sources["read_mode"] == "CANDIDATE"
    assert blob_sources["read_mode"] != tree_sources["read_mode"]

    blob_ids = frozenset(g.extract_control_ids(blob_sources["catalog"])[0])
    tree_ids = frozenset(g.extract_control_ids(tree_sources["catalog"])[0])
    symmetric_difference = sorted(blob_ids ^ tree_ids)
    assert blob_ids == tree_ids, (
        f"{blob_sources['catalog_path']}: blob-read and working-tree-read ID sets diverge, "
        f"symmetric difference: {symmetric_difference}"
    )


def test_a_parse_failure_is_a_named_load_error_not_an_empty_catalog(tmp_path):
    """Points `load_population_sources` at a `tmp_path` directory containing no registry, and
    asserts `load_error` is a non-empty named string while `catalog` is `None`. An unparseable
    source must never arrive at the gate as an empty dict, which would fire the wrong arm."""
    result = g.load_population_sources(ems_repository_root=tmp_path, commit=None)

    assert result["load_error"] is not None
    assert isinstance(result["load_error"], str)
    assert result["load_error"] != ""
    assert result["catalog"] is None
