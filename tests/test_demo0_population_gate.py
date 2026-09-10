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
from hayes_verify.demo0_git_reader import RECORDED_EMS_PIN, resolve_head_commit

_REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
_EMS_ROOT: Final[Path] = (_REPOSITORY_ROOT / "../ems").resolve()


def test_the_real_catalog_passes_the_population_gate():
    """The positive path AUTH-03 and CTRL-01 name, proven on the committed blob at the resolved
    EMS HEAD commit (IN-07), never on a working-tree (CANDIDATE) read -- D15-01's blob-is-
    authority rule. Nine separate assertions plus the two read-mode/load-error guards, not one
    dict equality -- a dict equality produces one uninformative failure message where eleven
    produce a diagnosis."""
    identity = resolve_head_commit(repository_root=_EMS_ROOT)
    assert identity["provider_error"] is None, identity

    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=identity["commit"])
    assert sources["read_mode"] == g.READ_MODE_BLOB, sources
    assert sources["load_error"] is None, sources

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


def test_the_blocking_reasons_are_distinct_codes_one_per_arm():
    """`len(POPULATION_BLOCKING_REASONS) == 9` and all nine are distinct, and each member is also
    importable as its own module-level constant of the same name. Two arms sharing a code would
    satisfy AUTH-03's "each produces BLOCKED" while violating "its own exact BLOCKING_REASON".
    Renamed from its prior eight-codes name (CR-02 grew the arm count to nine);
    `POPULATION_ID_SET_MISMATCH` must sit immediately after `POPULATION_LONG` and
    immediately before `POPULATION_CORROBORATOR_DISAGREEMENT` -- PM-01 must stay SHORT, and
    membership is AUTH-03's own requirement rather than a corroboration check."""
    assert len(g.POPULATION_BLOCKING_REASONS) == 9
    assert len(set(g.POPULATION_BLOCKING_REASONS)) == 9

    for reason_code in g.POPULATION_BLOCKING_REASONS:
        module_constant = getattr(g, reason_code, None)
        assert module_constant == reason_code, (
            f"{reason_code!r} is not importable as its own module-level constant "
            f"(got {module_constant!r})"
        )

    reasons = g.POPULATION_BLOCKING_REASONS
    mismatch_index = reasons.index(g.POPULATION_ID_SET_MISMATCH)
    assert reasons[mismatch_index - 1] == g.POPULATION_LONG, reasons
    assert reasons[mismatch_index + 1] == g.POPULATION_CORROBORATOR_DISAGREEMENT, reasons


def _synthetic_catalog(control_ids: list[str]) -> dict:
    return {
        "version": "test-synthetic",
        "controls": [{"control_id": control_id} for control_id in control_ids],
    }


def _synthetic_corroborator(control_ids: list[str]) -> dict:
    return {
        "controls": [{"control_id": control_id} for control_id in control_ids],
        "scope_count": len(control_ids),
    }


def test_a_substituted_id_is_refused_even_at_eighty_unique():
    """CR-02: a substituted or non-canonical ID that keeps the unique count at 80 must still be
    refused. SHORT/LONG alone cannot catch it (the count never moves), and a corroborator built
    from the same substituted ID set agrees with the catalog exactly, so the corroborator-
    disagreement arm alone cannot catch it either -- only a direct membership check against
    `EXPECTED_CONTROL_IDS` can."""
    base_ids = list(g.EXPECTED_CONTROL_IDS)
    missing_index = base_ids.index("EMS-CTRL-050")

    for substitute in ("EMS-CTRL-081", "ems-ctrl-050 ", "EMS-CTRL-50"):
        substituted_ids = list(base_ids)
        substituted_ids[missing_index] = substitute
        assert len(substituted_ids) == 80
        assert len(set(substituted_ids)) == 80

        catalog = _synthetic_catalog(substituted_ids)
        corroborator = _synthetic_corroborator(substituted_ids)
        result = g.evaluate_population(catalog, corroborator)

        assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (
            substitute,
            result["DEMO_0_STATUS"],
            result["BLOCKING_REASON"],
            result["MISSING_CONTROL_IDS"],
        )
        assert result["BLOCKING_REASON"] is not None
        assert result["BLOCKING_REASON"].startswith(g.POPULATION_ID_SET_MISMATCH), (
            substitute,
            result["BLOCKING_REASON"],
        )
        assert "EMS-CTRL-050" in result["BLOCKING_REASON"], (substitute, result["BLOCKING_REASON"])
        assert substitute in result["BLOCKING_REASON"], (substitute, result["BLOCKING_REASON"])
        assert result["VALIDATED_CONTROL_IDS"] == (), (substitute, result)


def test_an_entry_without_a_usable_control_id_is_refused_as_malformed():
    """CR-03: an entry without a usable string `control_id` must not be silently dropped --
    `extract_control_ids` already collected such entries into `invalid_entry_indices`, but the
    only caller discarded that result. Each malformed shape is appended as an 81st entry (index
    80) and, separately, one shape replaces entry 49 in place, so both an appended and an
    in-place unusable entry are proved refused."""
    base_ids = list(g.EXPECTED_CONTROL_IDS)

    malformed_entries = (
        {"name": "no id"},  # key absent
        {"control_id": None},
        {"control_id": 81},
        {"control_id": ""},  # empty
        {"control_id": "   "},  # whitespace-only
        None,  # bare None entry
    )

    for malformed_entry in malformed_entries:
        catalog = _synthetic_catalog(base_ids)
        catalog["controls"].append(malformed_entry)
        assert len(catalog["controls"]) == 81
        corroborator = _synthetic_corroborator(base_ids)

        result = g.evaluate_population(catalog, corroborator)
        assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (malformed_entry, result)
        assert result["BLOCKING_REASON"] is not None
        assert result["BLOCKING_REASON"].startswith(g.POPULATION_CATALOG_MALFORMED), (
            malformed_entry,
            result["BLOCKING_REASON"],
        )
        assert "80" in result["BLOCKING_REASON"], (malformed_entry, result["BLOCKING_REASON"])

    replaced_catalog = _synthetic_catalog(base_ids)
    replaced_catalog["controls"][49] = {"name": "no id"}
    corroborator = _synthetic_corroborator(base_ids)
    replaced_result = g.evaluate_population(replaced_catalog, corroborator)
    assert replaced_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, replaced_result
    assert replaced_result["BLOCKING_REASON"] is not None
    assert replaced_result["BLOCKING_REASON"].startswith(g.POPULATION_CATALOG_MALFORMED), (
        replaced_result["BLOCKING_REASON"]
    )
    assert "49" in replaced_result["BLOCKING_REASON"], replaced_result["BLOCKING_REASON"]


_UNREADABLE_SCOPE_COUNT_ABSENT: Final[object] = object()


def test_an_unreadable_scope_count_is_a_corroborator_disagreement():
    """WR-03: an absent, `None`, empty-string, numeric-string, `float`, or `bool` `scope_count`
    must disagree, never silently disable the declared-count leg of arm 9. The plain `int` `80`
    must still agree, proving the leg is not simply hard-wired to always refuse."""
    ids = list(g.EXPECTED_CONTROL_IDS)
    catalog = _synthetic_catalog(ids)

    unreadable_scope_counts = (
        _UNREADABLE_SCOPE_COUNT_ABSENT,  # key deleted entirely
        None,
        "",  # empty
        "80",
        "79",
        80.0,
        True,
    )

    for scope_count in unreadable_scope_counts:
        corroborator: dict = {"controls": [{"control_id": control_id} for control_id in ids]}
        if scope_count is not _UNREADABLE_SCOPE_COUNT_ABSENT:
            corroborator["scope_count"] = scope_count

        result = g.evaluate_population(catalog, corroborator)
        assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (
            scope_count,
            result["DEMO_0_STATUS"],
            result["CORROBORATOR_DECLARED_COUNT"],
        )
        assert result["BLOCKING_REASON"] is not None
        assert result["BLOCKING_REASON"].startswith(g.POPULATION_CORROBORATOR_DISAGREEMENT), (
            scope_count,
            result["BLOCKING_REASON"],
        )
        assert "no readable scope_count" in result["BLOCKING_REASON"], (
            scope_count,
            result["BLOCKING_REASON"],
        )

    readable_corroborator = _synthetic_corroborator(ids)
    readable_result = g.evaluate_population(catalog, readable_corroborator)
    assert readable_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY, readable_result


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

    assert blob_sources["read_mode"] == g.READ_MODE_BLOB
    assert tree_sources["read_mode"] == g.READ_MODE_WORKING_TREE
    assert blob_sources["read_mode"] != tree_sources["read_mode"]

    blob_ids = frozenset(g.extract_control_ids(blob_sources["catalog"])[0])
    tree_ids = frozenset(g.extract_control_ids(tree_sources["catalog"])[0])
    symmetric_difference = sorted(blob_ids ^ tree_ids)
    assert blob_ids == tree_ids, (
        f"{blob_sources['catalog_path']}: blob-read and working-tree-read ID sets diverge, "
        f"symmetric difference: {symmetric_difference}"
    )


def test_a_non_blob_population_read_is_never_authority():
    """CR-05, gate level (pure -- no file read of its own): `evaluate_authoritative_population`
    with a resolved `commit` but sources whose own `read_mode` is not the blob mode must be
    BLOCKED with `POPULATION_AUTHORITY_UNRESOLVED`, even though the sources carry real, gate-
    passing content -- proving the refusal is about *where the bytes came from*, not about the
    content itself. The same content relabelled to the blob mode passes."""
    working_tree_sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=None)
    assert working_tree_sources["load_error"] is None, working_tree_sources
    assert working_tree_sources["catalog"] is not None

    working_tree_result = g.evaluate_authoritative_population(
        working_tree_sources, commit="0" * 40
    )
    assert working_tree_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, working_tree_result
    assert working_tree_result["BLOCKING_REASON"] is not None
    assert working_tree_result["BLOCKING_REASON"].startswith(
        g.POPULATION_AUTHORITY_UNRESOLVED
    ), working_tree_result["BLOCKING_REASON"]
    assert working_tree_result["VALIDATED_CONTROL_IDS"] == (), working_tree_result

    blob_sources = dict(working_tree_sources)
    blob_sources["read_mode"] = g.READ_MODE_BLOB
    blob_result = g.evaluate_authoritative_population(blob_sources, commit="0" * 40)
    assert blob_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY, blob_result

    unresolved_commit_result = g.evaluate_authoritative_population(blob_sources, commit=None)
    assert unresolved_commit_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (
        unresolved_commit_result
    )
    assert unresolved_commit_result["BLOCKING_REASON"].startswith(
        g.POPULATION_AUTHORITY_UNRESOLVED
    ), unresolved_commit_result["BLOCKING_REASON"]


def test_a_parse_failure_is_a_named_load_error_not_an_empty_catalog(tmp_path):
    """Points `load_population_sources` at a `tmp_path` directory containing no registry, and
    asserts `load_error` is a non-empty named string while `catalog` is `None`. An unparseable
    source must never arrive at the gate as an empty dict, which would fire the wrong arm."""
    result = g.load_population_sources(ems_repository_root=tmp_path, commit=None)

    assert result["load_error"] is not None
    assert isinstance(result["load_error"], str)
    assert result["load_error"] != ""
    assert result["catalog"] is None
