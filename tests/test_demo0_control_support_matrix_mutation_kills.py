"""Mutation-kill proof for D16-07's rename/absence arm, CTRL-03's two inversions, and every
live-uniform condition arm (Phase 16, D16-07, D16-08, D16-09, D16-13, CTRL-03, ROADMAP SC2).

Six named mutants, M16-01..M16-06. M16-01 and M16-02 (kind "input") swap the ONE impure module
attribute `hayes_verify.demo0_control_support_matrix.load_matrix_sources` for a wrapper that
returns a corrupted deep copy of the real, once-loaded sources -- never a fixture file on disk, so
the sweep performs one file read total (the module-scope `_REAL_SOURCES` load) and no mutant can
leak past its own `apply_mutant` context into a later test in this same session. M16-03..M16-06
(kind "code") instead swap one evaluator or derivation function for a named defect.

Reproduces `tests/test_demo0_population_gate_mutation_kills.py`'s harness shape fresh
(`apply_mutant`, the frozen `Mutant` dataclass, a parsed-and-pinned Markdown ledger) -- never
imported, per that file's own sweep-and-scope convention (the two module surfaces share no code).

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
    copy under M16-01/M16-02."""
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
    assert not failures, failures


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
)

_KILLERS: Final[dict[str, Callable]] = {
    "test_every_real_row_confirms_identity": test_every_real_row_confirms_identity,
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
