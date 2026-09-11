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

Threat-model coverage: T-15-33 (positive path), T-15-34 (independent count oracle), T-15-35 (nine
distinct reason codes, one per refusal arm -- `test_the_blocking_reasons_are_distinct_codes_
one_per_arm`, GC-IN-04), T-15-36 (deterministic precedence), T-15-37 (blob is authority),
T-15-38 (parse failure is a named load_error, not an empty catalog).
"""

from __future__ import annotations

import inspect
import itertools
from pathlib import Path
from typing import Final

import pytest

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
    not fail this leg. GC-IN-03: reads the blob at the resolved EMS HEAD commit, never the working
    tree -- a CANDIDATE read must never be what proves this AUTH-03 requirement."""
    identity = resolve_head_commit(repository_root=_EMS_ROOT)
    assert identity["provider_error"] is None, identity
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=identity["commit"])
    assert sources["read_mode"] == g.READ_MODE_BLOB, sources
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
    a bare `assert a == b`. GC-IN-03: reads the blob at the resolved EMS HEAD commit, never the
    working tree."""
    identity = resolve_head_commit(repository_root=_EMS_ROOT)
    assert identity["provider_error"] is None, identity
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=identity["commit"])
    assert sources["read_mode"] == g.READ_MODE_BLOB, sources
    catalog_ids = g.extract_control_ids(sources["catalog"])[0]
    corroborator_ids = g._corroborator_control_ids(sources["corroborator"])[0]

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


def _assert_named_disagreement_reason(blocking_reason: str) -> None:
    """The reason-code prefix assertion GC2-WR-02 requires on every isolation leg below: proves
    the input actually reached arm 9's own disagreement detail rather than some earlier arm
    silently deciding it under a different reason code. Factored into one helper (rather than
    repeated per leg) so the corroborator-entry tests themselves carry the exact-string proof,
    not a duplicated `startswith` call per leg."""
    assert blocking_reason.startswith(f"{g.POPULATION_CORROBORATOR_DISAGREEMENT}:"), (
        blocking_reason
    )


def test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused():
    """GC-WR-05 (CR-03's sibling on the corroborator side): `_corroborator_control_ids` must not
    silently skip a corroborator entry that is not a dict or carries no usable string
    `control_id`, and duplicate corroborator IDs must not collapse through `frozenset` into
    apparent agreement. Four legs are added to the real 80-ID corroborator one at a time, each
    with `scope_count` pinned at 80 so the declared-count leg cannot be what fires: two unusable
    shapes and a bare `None` entry (named by index), and a second `EMS-CTRL-050` entry (named by
    ID). A fifth leg reproduces the reviewer's own measured 84-entry shape (all four additions at
    once, `scope_count: 80`) and must also refuse. GC2-WR-02: every leg asserts the exact
    `BLOCKING_REASON`, never a reason-code prefix plus the substring "80" -- appending one
    unusable entry also trips shape (f) ("81 entries but declares scope_count 80"), whose own
    detail contains "80", so a prefix+substring leg was satisfied by the wrong shape even with
    unusable-entry detection (d) removed. On current (pre-fix) code every leg reads
    READY_FOR_SPECIFICATION, because the unusable entries are silently dropped and the duplicate
    collapses via `frozenset` -- so this test fails with `AssertionError` showing READY."""
    base_ids = list(g.EXPECTED_CONTROL_IDS)
    catalog = _synthetic_catalog(base_ids)
    duplicate_index = base_ids.index("EMS-CTRL-050")
    duplicate_entry = {"control_id": base_ids[duplicate_index]}
    reason = g.POPULATION_CORROBORATOR_DISAGREEMENT

    unusable_legs = (
        {"name": "no id"},
        {"control_id": 81},
        None,
    )
    expected_unusable = (
        f"{reason}: catalog/corroborator disagreement -- corroborator entries without a "
        "usable string control_id at indices [80]; corroborator carries 81 entries but "
        "declares scope_count 80"
    )
    for unusable_entry in unusable_legs:
        corroborator = _synthetic_corroborator(base_ids)
        corroborator["controls"].append(unusable_entry)
        corroborator["scope_count"] = 80
        result = g.evaluate_population(catalog, corroborator)
        assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (unusable_entry, result)
        assert result["BLOCKING_REASON"] == expected_unusable, (
            unusable_entry,
            result["BLOCKING_REASON"],
        )

    duplicate_corroborator = _synthetic_corroborator(base_ids)
    duplicate_corroborator["controls"].append(dict(duplicate_entry))
    duplicate_corroborator["scope_count"] = 80
    duplicate_result = g.evaluate_population(catalog, duplicate_corroborator)
    expected_duplicate = (
        f"{reason}: catalog/corroborator disagreement -- duplicate corroborator control "
        "IDs: ['EMS-CTRL-050']; corroborator carries 81 entries but declares scope_count 80"
    )
    assert duplicate_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, duplicate_result
    assert duplicate_result["BLOCKING_REASON"] == expected_duplicate, (
        duplicate_result["BLOCKING_REASON"]
    )

    combined_corroborator = _synthetic_corroborator(base_ids)
    combined_corroborator["controls"].append({"name": "no id"})
    combined_corroborator["controls"].append({"control_id": 81})
    combined_corroborator["controls"].append(None)
    combined_corroborator["controls"].append(dict(duplicate_entry))
    combined_corroborator["scope_count"] = 80
    assert len(combined_corroborator["controls"]) == 84
    combined_result = g.evaluate_population(catalog, combined_corroborator)
    expected_combined = (
        f"{reason}: catalog/corroborator disagreement -- corroborator entries without a "
        "usable string control_id at indices [80, 81, 82]; duplicate corroborator control "
        "IDs: ['EMS-CTRL-050']; corroborator carries 84 entries but declares scope_count 80"
    )
    assert combined_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, combined_result
    assert combined_result["BLOCKING_REASON"] == expected_combined, (
        combined_result["BLOCKING_REASON"]
    )


def test_each_corroborator_entry_shape_is_named_where_the_entry_count_agrees():
    """GC2-WR-02's isolation leg: every input below is built so shape (f) (the entry-count
    detail, "N entries but declares scope_count M") is silent, so a `BLOCKING_REASON` that
    happened to be satisfied by (f) alone could never pass here. Each leg asserts the exact
    string, and (GC2-IN-01) `_assert_named_disagreement_reason` on every leg, so an earlier arm
    silently deciding the input could not hide that the named shape was never actually
    observed."""
    base_ids = list(g.EXPECTED_CONTROL_IDS)
    catalog = _synthetic_catalog(base_ids)
    reason = g.POPULATION_CORROBORATOR_DISAGREEMENT

    # (b) declared count disagrees + (d) one unusable entry, appended -- entry count (81)
    # agrees with the pinned scope_count (81), so (f) is silent.
    corroborator = _synthetic_corroborator(base_ids)
    corroborator["controls"].append({"name": "no id"})
    corroborator["scope_count"] = 81
    result = g.evaluate_population(catalog, corroborator)
    expected = (
        f"{reason}: catalog/corroborator disagreement -- declared scope_count 81 disagrees "
        "with derived unique count 80; corroborator entries without a usable string "
        "control_id at indices [80]"
    )
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, result
    assert result["BLOCKING_REASON"] == expected, result["BLOCKING_REASON"]
    _assert_named_disagreement_reason(result["BLOCKING_REASON"])

    # (a) the dropped ID is named + (d) its index, replaced in place -- entry count stays 80.
    corroborator = _synthetic_corroborator(base_ids)
    corroborator["controls"][49] = {"name": "no id"}
    result = g.evaluate_population(catalog, corroborator)
    expected = (
        f"{reason}: catalog/corroborator disagreement -- ID sets differ, symmetric "
        "difference: ['EMS-CTRL-050']; corroborator entries without a usable string "
        "control_id at indices [49]"
    )
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, result
    assert result["BLOCKING_REASON"] == expected, result["BLOCKING_REASON"]
    _assert_named_disagreement_reason(result["BLOCKING_REASON"])

    # (a) the dropped ID is named + (e) the duplicate, replaced in place by a copy of another
    # real ID -- entry count stays 80.
    corroborator = _synthetic_corroborator(base_ids)
    corroborator["controls"][49] = {"control_id": base_ids[0]}
    result = g.evaluate_population(catalog, corroborator)
    expected = (
        f"{reason}: catalog/corroborator disagreement -- ID sets differ, symmetric "
        "difference: ['EMS-CTRL-050']; duplicate corroborator control IDs: ['EMS-CTRL-001']"
    )
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, result
    assert result["BLOCKING_REASON"] == expected, result["BLOCKING_REASON"]
    _assert_named_disagreement_reason(result["BLOCKING_REASON"])

    # The unusable-entry shape family, each replacing entry 49 in place: an empty-string ID, a
    # whitespace-only ID, a list entry, a string entry, and an integer control_id -- every shape
    # produces the same (a)+(d) reason as the leg above, entry count still agreeing at 80.
    expected_family = (
        f"{reason}: catalog/corroborator disagreement -- ID sets differ, symmetric "
        "difference: ['EMS-CTRL-050']; corroborator entries without a usable string "
        "control_id at indices [49]"
    )
    unusable_family = (
        {"control_id": ""},
        {"control_id": "   "},
        ["EMS-CTRL-050"],
        "EMS-CTRL-050",
        {"control_id": 999},
    )
    for entry in unusable_family:
        corroborator = _synthetic_corroborator(base_ids)
        corroborator["controls"][49] = entry
        result = g.evaluate_population(catalog, corroborator)
        assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (entry, result)
        assert result["BLOCKING_REASON"] == expected_family, (entry, result["BLOCKING_REASON"])
        _assert_named_disagreement_reason(result["BLOCKING_REASON"])


def test_the_entry_count_shape_never_fires_alone():
    """GC2-IN-01: shape (f) (the entry-count detail) is logically subsumed by the other five --
    the corroborator's entry count is |U| + D + I (unique usable IDs, duplicate extras, unusable
    entries), so it can only disagree with a declared `scope_count` alongside another shape. A
    deterministic grid over four axes -- 0/1 dropped real entries, 0/1/2 appended duplicate
    entries, 0/1/2 appended unusable entries, and `scope_count` fixed at 79/80/81 or set to the
    corroborator's own entry count -- checks every case: whenever the entry-count fragment
    appears in `BLOCKING_REASON`, at least one other shape's fragment appears too. The catalog
    never changes, so the earlier eight refusal arms never fire and every non-`None`
    `BLOCKING_REASON` in the grid is arm 9's own. Non-vacuity: the grid must contain at least one
    case where the entry-count fragment fires (alongside another shape), or the assertion above
    would hold vacuously. This is a property of shipped code, so its RED is a neutralised
    control (override 7): with shape (e) forced off, a duplicate-only corroborator whose
    `scope_count` is pinned at 80 (not "own") fires the entry-count fragment alone."""
    base_ids = list(g.EXPECTED_CONTROL_IDS)
    catalog = _synthetic_catalog(base_ids)

    entry_count_fired = False
    axes = itertools.product((0, 1), (0, 1, 2), (0, 1, 2), ("79", "80", "81", "own"))
    for drop, dup_count, unusable_count, scope_choice in axes:
        remaining_ids = base_ids[1:] if drop else list(base_ids)
        controls = [{"control_id": cid} for cid in remaining_ids]
        for _ in range(dup_count):
            controls.append({"control_id": remaining_ids[0]})
        for _ in range(unusable_count):
            controls.append({"control_id": None})
        own_entry_count = len(controls)
        scope_count = own_entry_count if scope_choice == "own" else int(scope_choice)
        corroborator = {"controls": controls, "scope_count": scope_count}

        result = g.evaluate_population(catalog, corroborator)
        reason = result["BLOCKING_REASON"]
        case = (drop, dup_count, unusable_count, scope_choice)
        if reason is None:
            continue
        assert reason.startswith(f"{g.POPULATION_CORROBORATOR_DISAGREEMENT}:"), (case, reason)

        has_a = "ID sets differ" in reason
        has_b = "disagrees with derived unique count" in reason
        has_c = "no readable scope_count" in reason
        has_d = "without a usable string control_id at indices" in reason
        has_e = "duplicate corroborator control IDs" in reason
        has_f = "but declares scope_count" in reason

        if has_f:
            entry_count_fired = True
            assert has_a or has_b or has_c or has_d or has_e, (
                "shape (f) fired alone",
                case,
                reason,
            )

    assert entry_count_fired, "the grid never fired shape (f) -- the non-vacuity guard is empty"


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


def test_a_non_blob_population_read_is_never_authority(monkeypatch):
    """GC-WR-01, gate level (the gate is impure now -- see its own docstring): before this plan,
    `evaluate_authoritative_population` accepted a caller-supplied `sources` dict and trusted its
    own `read_mode` label, so working-tree content relabelled to the blob mode was refused only
    for a resolved commit and READY for any other -- the enshrined bypass this test's prior
    version asserted as its own passing leg. The gate now performs its own blob read and accepts
    no population content from its caller at all, so relabelled content can never reach it; this
    test proves that by construction, not by exhausting every relabelling shape.

    Five legs:
    (a) any caller-supplied population content -- positional or `sources=` -- raises `TypeError`,
        because the gate accepts none;
    (b) the gate's own read at a well-formed but nonexistent commit against the real `../ems` is
        BLOCKED with a named `LOAD_CATALOG_UNREADABLE` load error;
    (c) at the resolved EMS HEAD commit the result is READY, from a genuine blob read;
    (d) `commit=None` is BLOCKED with `POPULATION_AUTHORITY_UNRESOLVED`;
    (e) with the loader monkeypatched to return the real working-tree read, the result is BLOCKED
        with `POPULATION_AUTHORITY_UNRESOLVED` naming the observed `'working_tree'` mode -- so
        even the loader's own seam cannot promote a working-tree read to authority without the
        read_mode backstop firing.
    """
    working_tree_sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=None)
    assert working_tree_sources["load_error"] is None, working_tree_sources
    assert working_tree_sources["catalog"] is not None

    # (a) no caller-supplied population content is accepted, positional or as a keyword.
    with pytest.raises(TypeError):
        g.evaluate_authoritative_population(working_tree_sources, commit="0" * 40)
    with pytest.raises(TypeError):
        g.evaluate_authoritative_population(
            sources=working_tree_sources, ems_repository_root=_EMS_ROOT, commit="0" * 40
        )

    # (b) a well-formed but nonexistent commit: the gate's own read fails with a named load error.
    nonexistent_commit_result = g.evaluate_authoritative_population(
        ems_repository_root=_EMS_ROOT, commit="0" * 40
    )
    assert nonexistent_commit_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (
        nonexistent_commit_result
    )
    assert nonexistent_commit_result["BLOCKING_REASON"] is not None
    assert nonexistent_commit_result["BLOCKING_REASON"].startswith(
        g.LOAD_CATALOG_UNREADABLE
    ), nonexistent_commit_result["BLOCKING_REASON"]
    assert nonexistent_commit_result["VALIDATED_CONTROL_IDS"] == (), nonexistent_commit_result

    # (c) at the resolved EMS HEAD commit, a genuine blob read is READY.
    head_identity = resolve_head_commit(repository_root=_EMS_ROOT)
    assert head_identity["provider_error"] is None, head_identity
    head_result = g.evaluate_authoritative_population(
        ems_repository_root=_EMS_ROOT, commit=head_identity["commit"]
    )
    assert head_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY, head_result
    assert head_result["read_mode"] == g.READ_MODE_BLOB, head_result

    # (d) commit=None is BLOCKED, no read ever attempted.
    unresolved_commit_result = g.evaluate_authoritative_population(
        ems_repository_root=_EMS_ROOT, commit=None
    )
    assert unresolved_commit_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (
        unresolved_commit_result
    )
    assert unresolved_commit_result["BLOCKING_REASON"].startswith(
        g.POPULATION_AUTHORITY_UNRESOLVED
    ), unresolved_commit_result["BLOCKING_REASON"]

    # (e) even through the loader's own seam, a working-tree read cannot become authority.
    def _fake_load_population_sources(*, ems_repository_root, commit):
        return dict(working_tree_sources)

    monkeypatch.setattr(g, "load_population_sources", _fake_load_population_sources)
    relabelled_via_loader_result = g.evaluate_authoritative_population(
        ems_repository_root=_EMS_ROOT, commit="0" * 40
    )
    assert relabelled_via_loader_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (
        relabelled_via_loader_result
    )
    assert relabelled_via_loader_result["BLOCKING_REASON"].startswith(
        g.POPULATION_AUTHORITY_UNRESOLVED
    ), relabelled_via_loader_result["BLOCKING_REASON"]
    assert "'working_tree'" in relabelled_via_loader_result["BLOCKING_REASON"], (
        relabelled_via_loader_result["BLOCKING_REASON"]
    )


def test_a_malformed_or_absent_commit_is_refused_before_any_read(monkeypatch):
    """GC-WR-01: a commit that is not a full 40-hex object name must be BLOCKED with
    `POPULATION_AUTHORITY_UNRESOLVED` before `load_population_sources` is ever called -- proven
    by a spy wrapping the loader whose call count must stay 0 for every malformed shape, including
    a well-formed-length-but-uppercase string (the schema's own `resolved_commit` pattern is
    lowercase-only) and a non-`str` value."""
    call_count = 0
    real_load_population_sources = g.load_population_sources

    def _spy(*, ems_repository_root, commit):
        nonlocal call_count
        call_count += 1
        return real_load_population_sources(ems_repository_root=ems_repository_root, commit=commit)

    monkeypatch.setattr(g, "load_population_sources", _spy)

    malformed_commits = (None, "", "deadbeef", "not-a-commit", "0" * 39, "A" * 40, 12345)
    for commit in malformed_commits:
        result = g.evaluate_authoritative_population(ems_repository_root=_EMS_ROOT, commit=commit)
        assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (commit, result)
        assert result["BLOCKING_REASON"] is not None
        assert result["BLOCKING_REASON"].startswith(
            f"{g.POPULATION_AUTHORITY_UNRESOLVED}:"
        ), (commit, result["BLOCKING_REASON"])
        assert result["read_mode"] is None, (commit, result)
        assert result["load_error"] is None, (commit, result)

    assert call_count == 0, f"the loader was called {call_count} time(s); it must never be called"


def test_a_loader_result_that_is_not_a_complete_blob_read_is_refused_not_raised(monkeypatch):
    """GC-WR-01: a loader result that is not a complete blob read must be BLOCKED, naming the
    defect, never raise -- the pre-fix defect was an unchecked `sources["catalog"]` /
    `sources["load_error"]` subscript crashing with `KeyError` on an absent key."""
    valid_commit = "0" * 40

    def _returns(value):
        def _fake(*, ems_repository_root, commit):
            return value

        return _fake

    # A non-dict loader result.
    monkeypatch.setattr(g, "load_population_sources", _returns(["not", "a", "dict"]))
    non_dict_result = g.evaluate_authoritative_population(
        ems_repository_root=_EMS_ROOT, commit=valid_commit
    )
    assert non_dict_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, non_dict_result
    assert non_dict_result["BLOCKING_REASON"].startswith(
        g.POPULATION_AUTHORITY_UNRESOLVED
    ), non_dict_result["BLOCKING_REASON"]

    complete_blob_result = {
        "catalog": {"controls": []},
        "corroborator": {"controls": [], "scope_count": 0},
        "load_error": None,
        "read_mode": g.READ_MODE_BLOB,
    }

    # A dict missing each required key in turn.
    for missing_key in ("catalog", "corroborator", "load_error", "read_mode"):
        incomplete = dict(complete_blob_result)
        del incomplete[missing_key]
        monkeypatch.setattr(g, "load_population_sources", _returns(incomplete))
        incomplete_result = g.evaluate_authoritative_population(
            ems_repository_root=_EMS_ROOT, commit=valid_commit
        )
        assert incomplete_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (
            missing_key,
            incomplete_result,
        )
        assert incomplete_result["BLOCKING_REASON"] is not None
        assert incomplete_result["BLOCKING_REASON"].startswith(
            g.POPULATION_AUTHORITY_UNRESOLVED
        ), (missing_key, incomplete_result["BLOCKING_REASON"])
        assert missing_key in incomplete_result["BLOCKING_REASON"], (
            missing_key,
            incomplete_result["BLOCKING_REASON"],
        )

    # A complete dict whose own read_mode is working_tree, not blob.
    working_tree_shaped = dict(complete_blob_result)
    working_tree_shaped["read_mode"] = g.READ_MODE_WORKING_TREE
    monkeypatch.setattr(g, "load_population_sources", _returns(working_tree_shaped))
    working_tree_shaped_result = g.evaluate_authoritative_population(
        ems_repository_root=_EMS_ROOT, commit=valid_commit
    )
    assert working_tree_shaped_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (
        working_tree_shaped_result
    )
    assert working_tree_shaped_result["BLOCKING_REASON"].startswith(
        g.POPULATION_AUTHORITY_UNRESOLVED
    ), working_tree_shaped_result["BLOCKING_REASON"]
    assert "'working_tree'" in working_tree_shaped_result["BLOCKING_REASON"], (
        working_tree_shaped_result["BLOCKING_REASON"]
    )


def test_the_authority_gate_accepts_no_population_content_from_its_caller():
    """GC-WR-01's own structural guard, added by gap-closure plan `15-18`: any future
    re-addition of a caller-supplied `sources` parameter to `evaluate_authoritative_population`
    would reopen the bypass this plan closes, because a caller could then hand the gate a dict
    carrying an arbitrary `read_mode` label unbound from any read the gate itself performed. Pins
    the signature to exactly `{ems_repository_root, commit}`, both keyword-only.

    This is a structural guard, not a regression test for a pre-fix defect -- its non-vacuity is
    shown by a neutralised-control RED, not a pre-fix behavioural RED: `15-GAP-RED-OBSERVATIONS.md`
    § Plan 15-18 › Task 2, leg 4, records this test failing when `evaluate_authoritative_
    population` is temporarily swapped for a wrapper carrying an extra `sources=None` keyword."""
    signature = inspect.signature(g.evaluate_authoritative_population)
    parameter_names = set(signature.parameters)
    assert parameter_names == {"ems_repository_root", "commit"}, parameter_names
    for name in ("ems_repository_root", "commit"):
        assert signature.parameters[name].kind == inspect.Parameter.KEYWORD_ONLY, (
            name,
            signature.parameters[name].kind,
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
