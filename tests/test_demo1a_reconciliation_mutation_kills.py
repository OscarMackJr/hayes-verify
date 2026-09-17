"""Mutation-kill proof that no input of the DEMO-1A reconciliation's derived fields is inert
(Phase 20 plan 20-02 Task 2, D20-05, D20-17, T-20-13, T-20-20).

Sixteen named mutants, `M20-01`..`M20-16` -- a fresh namespace, not a continuation of Phase 18's
`M18-` or Phase 19's `M19-` ids: this file mutates a different module's derivations
(`hayes_verify.demo1a_reconciliation`). The harness shape is reproduced fresh -- a frozen `Mutant`
dataclass, `apply_constant_mutant` restoring in a `finally`, `LEDGER_PATH`, a parsed-and-pinned
Markdown ledger and an `observe_red` one-liner helper -- and nothing is imported from any Phase 18
or 19 test file.

**Two mutant shapes, one uniform kill contract.**

- **`kind == "input"`** (`M20-01`..`M20-05`): the five named cells of the final-state predicate. No
  module attribute is swapped -- the killer *returns* the observed `<final_state>/<precedence_arm>`
  for one cell and the test asserts it equals `message_substring`. These pin the table; the
  mutants below prove the table is actually consulted.
- **`kind in {"function", "constant"}`** (`M20-06`..`M20-16`): a real module attribute is swapped
  for a broken replacement via `apply_constant_mutant`. The named killer must PASS unmutated and
  raise `AssertionError` containing `message_substring` under the mutation.

**Why the counts killers are the sharpest instrument here.** `M20-11` turns
`normalise_line_endings` into the identity function -- exactly the defect D20-17 was ruled against.
This repository runs `core.autocrlf=true` with no `.gitattributes` on this branch, so a raw-byte
comparison moves `UNTRACKED_SAME`/`UNTRACKED_DIFF` from 38/10 to 14/34, mislabelling 24 of the 48
untracked collision rows. The pinned presence counts are what makes that defect observable.

**These killers measure the LIVE working tree.** The presence, group and authority-basis counts are
a measurement of this checkout as it stands. An unrelated Wave 2D edit to any of the 48 untracked
twins turns them red, and that red is correct: it says the dated measurement no longer describes
the tree. The response is a dated supersession record, never a silent re-pin of these literals.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_reconciliation_mutation_kills.py
"""

from __future__ import annotations

import contextlib
import copy
import json
import re
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo1a_reconciliation as m

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
LEDGER_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "20-read-only-reconciliation-of-origin-main"
    / "20-MUTATION-LEDGER.md"
)

# Deliberately never created: `load_judgements` treats a missing directory as an empty mapping, so
# this is how a rebuild asks for "every mechanical field, no judgements at all". `.pytest-temp` is
# the gitignored default basetemp (`.gitignore:9`); nothing is ever written here.
NO_JUDGEMENTS_DIR: Final[Path] = REPO_ROOT / ".pytest-temp" / "demo1a-20-02-no-judgements"

# Judgement slices live outside the repository entirely (override 14: no scratch file inside it).
_SLICE_ROOT: Final[Path] = Path(tempfile.mkdtemp(prefix="demo1a-20-02-slices-"))

FIRST_PARTY_REUSE_PATH: Final[str] = "tests/test_aa4_live_evaluator.py"
NEITHER_IMPORT_PATH: Final[str] = "src/hayes_verify/evaluator_registry.py"
RUNTIME_BINDING_CONTRACT_PATH: Final[str] = (
    "contracts/authorities/aa4/"
    "ems_aa4_runtime_binding_and_governed_result_contract_1.0.0.json"
)

# Pre-registered by the orchestrator before plan 20-01 ran, reproduced by the builder on its first
# execution, and restated here rather than imported so this file stands on its own.
PRESENCE_COUNTS: Final[dict] = {
    "ABSENT": 219,
    "TRACKED_DIFF": 19,
    "TRACKED_SAME": 3,
    "UNTRACKED_SAME": 38,
    "UNTRACKED_DIFF": 10,
}
GROUP_COUNTS: Final[dict] = {
    "onboarding-module": 11,
    "onboarding-test-or-schema": 22,
    "evaluator-registry-or-family": 30,
    "aa4-live-evaluator": 2,
    "aa4-authority-record": 36,
    "generated-output": 125,
    "script": 29,
    "other": 34,
}
AUTHORITY_BASIS_COUNTS: Final[dict] = {
    "AUTHORITY_CANDIDATE_RECORD": 14,
    "ORIGIN_MAIN_AUTHORITY_RECORD": 5,
    "BINDING_RECORD": 2,
    "ORIGIN_MAIN_CERTIFICATION": 11,
    "CANDIDATE_OR_DRAFT_REGISTRY": 10,
    "NONE_BY_RULE": 247,
}


@contextlib.contextmanager
def apply_constant_mutant(module: object, attribute: str, replacement: object):
    """Swap `module.attribute` for `replacement`, restoring the original in a `finally` -- so a
    mutant can never leak into the pytest session that collected this same module by this same
    name. Reproduced fresh from the established harness shape; never imported."""
    original = getattr(module, attribute)
    setattr(module, attribute, replacement)
    try:
        yield
    finally:
        setattr(module, attribute, original)


@dataclass(frozen=True)
class Mutant:
    mutant_id: str
    kind: str  # "input" | "function" | "constant"
    target: str
    mutation: str
    killer: str
    message_substring: str


# ---- A. A shared, mutation-aware rebuild cache ------------------------------------------------

# Every module attribute a mutant may swap. A rebuild is cached under the identity (or value, for
# the two constants) of all of them, so a mutated run can never be served an unmutated record.
_MUTABLE_ATTRIBUTES: Final[tuple[str, ...]] = (
    "derive_final_state",
    "derive_authority_basis",
    "derive_authority_blocked",
    "derive_group",
    "normalise_line_endings",
    "judgement_consistency_refusals",
    "_semantic_contradictions",
    "REGISTRY_STATUS_FIELDS",
    "CANDIDATE_MARKERS",
)

_REBUILD_CACHE: dict[tuple, dict] = {}
_POPULATION_CACHE: list = []


def _fingerprint(judgements_dir: Path) -> tuple:
    return (str(judgements_dir), *(getattr(m, name) for name in _MUTABLE_ATTRIBUTES))


def _rebuild(judgements_dir: Path) -> dict:
    """One record per (judgements directory, mutation state). A build costs about eight seconds
    and the sixteen mutants would otherwise pay for it many times over; the fingerprint is what
    keeps that saving honest."""
    key = _fingerprint(judgements_dir)
    if key not in _REBUILD_CACHE:
        _REBUILD_CACHE[key] = m.build_record(
            repository_root=REPO_ROOT, judgements_dir=judgements_dir
        )
    return _REBUILD_CACHE[key]


def _population() -> tuple:
    """The population depends on no mutated attribute, so one enumeration serves every killer."""
    if not _POPULATION_CACHE:
        _POPULATION_CACHE.append(m.enumerate_population(repository_root=REPO_ROOT))
    return _POPULATION_CACHE[0]


def _reuse_judgement(path: str, *, depends: bool = False) -> dict:
    """A schema-valid `reuse` judgement, used only to drive the derivations under test."""
    return {
        "path": path,
        "technical_state": "reuse",
        "rationale": "A rationale long enough to satisfy the schema's forty-character floor.",
        "charter_clause": "deterministic-collectors-and-evaluators",
        "charter_relation": "serves",
        "depends_on_unheld_authority": depends,
        "authority_dependency_reason": (
            "The judged use needs an authority this branch does not hold." if depends else None
        ),
        "citations": [
            {
                "role": "classified-artifact",
                "commit": m.ORIGIN_MAIN_COMMIT,
                "path": path,
                "blob": "0" * 40,
            }
        ],
    }


def _slice_dir(name: str, judgements: list[dict]) -> Path:
    directory = _SLICE_ROOT / name
    directory.mkdir(parents=True, exist_ok=True)
    payload = {"schema_version": "1.0.0", "slice": name, "judgements": judgements}
    (directory / f"{name}.json").write_text(json.dumps(payload), encoding="utf-8")
    return directory


# ---- B. Replacements (the mutations) ----------------------------------------------------------

_REAL_DERIVE_FINAL_STATE: Final = m.derive_final_state


def _final_state_ignoring_authority(technical_state, authority_blocked):
    """`M20-06`: the authority input is discarded before the real predicate runs, so a blocked row
    would never be overridden."""
    del authority_blocked
    return _REAL_DERIVE_FINAL_STATE(technical_state, False)


def _final_state_blocking_every_state(technical_state, authority_blocked):
    """`M20-07`: the override is applied to all four judgeable states, so a blocked authority
    record could no longer be kept as `reference-only` or `not-relevant`."""
    if technical_state not in m.TECHNICAL_STATES:
        raise m.ReconciliationInvalidError(f"technical_state {technical_state!r} is not judgeable")
    if authority_blocked:
        return {
            "final_state": m.BLOCKED_PENDING_AUTHORITY,
            "precedence_arm": m.PRECEDENCE_ARMS[0],
        }
    return {"final_state": technical_state, "precedence_arm": m.PRECEDENCE_ARMS[1]}


def _authority_basis_none_for_every_path(path, origin_record):
    """`M20-08`: every path resolves `NONE_BY_RULE`, so no rule-blocked row exists at all."""
    del path, origin_record
    return m.NONE_BY_RULE


def _identity_line_endings(data):
    """`M20-11`: the D20-17 rule removed. Under `core.autocrlf=true` this is the raw-byte
    comparison the developer ruled against."""
    return data


def _group_default_for_every_path(path, rules):
    """`M20-12`: every path falls through to the default group."""
    del path
    return rules["default_group"]


def _no_semantic_contradictions(record, *, population, blob_maps):
    """`M20-13`: the writer's own checks report nothing, ever."""
    del record, population, blob_maps
    return []


def _no_consistency_refusals(path, judgement, origin_bytes):
    """`M20-14`: a `reuse` judgement is never contradicted by its origin blob's imports."""
    del path, judgement, origin_bytes
    return []


def _authority_blocked_ignoring_the_judgement(authority_basis, judgement):
    """`M20-15`: the judgement's own declared dependency is never consulted."""
    del judgement
    return authority_basis != m.NONE_BY_RULE


def _authority_blocked_ignoring_the_basis(authority_basis, judgement):
    """`M20-16`: the path rule is never consulted, so origin/main's own status text would be the
    only thing left to decide an authority record."""
    del authority_basis
    return bool(judgement["depends_on_unheld_authority"])


_STATUS_FIELDS_REDUCED: Final[tuple[str, ...]] = ("status",)
_CANDIDATE_MARKERS_REDUCED: Final[tuple[str, ...]] = ("DRAFT",)

_REPLACEMENTS: Final[dict] = {
    "M20-06": _final_state_ignoring_authority,
    "M20-07": _final_state_blocking_every_state,
    "M20-08": _authority_basis_none_for_every_path,
    "M20-09": _STATUS_FIELDS_REDUCED,
    "M20-10": _CANDIDATE_MARKERS_REDUCED,
    "M20-11": _identity_line_endings,
    "M20-12": _group_default_for_every_path,
    "M20-13": _no_semantic_contradictions,
    "M20-14": _no_consistency_refusals,
    "M20-15": _authority_blocked_ignoring_the_judgement,
    "M20-16": _authority_blocked_ignoring_the_basis,
}


# ---- C. Killers -------------------------------------------------------------------------------
#
# Every killer reads its target through the module attribute at call time (`m.derive_final_state`,
# not a captured reference), so a swap is genuinely observed. None uses a pytest fixture, so the
# harness can call them in-process and `observe_red` can call them from a one-liner.


def _cell(technical_state: str, blocked: bool) -> str:
    derived = m.derive_final_state(technical_state, blocked)
    return f"{derived['final_state']}/{derived['precedence_arm']}"


def killer_cell_reuse_blocked() -> str:
    return _cell("reuse", True)


def killer_cell_adapt_blocked() -> str:
    return _cell("adapt", True)


def killer_cell_reference_only_blocked() -> str:
    return _cell("reference-only", True)


def killer_cell_not_relevant_blocked() -> str:
    return _cell("not-relevant", True)


def killer_cell_reuse_unblocked() -> str:
    return _cell("reuse", False)


def killer_override_outranks_reuse_and_adapt() -> None:
    for state in ("reuse", "adapt"):
        observed = m.derive_final_state(state, True)
        assert observed == {
            "final_state": m.BLOCKED_PENDING_AUTHORITY,
            "precedence_arm": "AUTHORITY_OVERRIDE",
        }, f"AUTHORITY_OVERRIDE expected for blocked {state}, observed {observed!r}"


def killer_reference_and_not_relevant_survive() -> None:
    for state in ("reference-only", "not-relevant"):
        observed = m.derive_final_state(state, True)
        assert observed == {
            "final_state": state,
            "precedence_arm": "TECHNICAL_STATE_STANDS",
        }, f"TECHNICAL_STATE_STANDS expected for blocked {state}, observed {observed!r}"


def killer_authority_basis_counts() -> None:
    observed = _rebuild(NO_JUDGEMENTS_DIR)["authority_basis_counts"]
    assert observed == AUTHORITY_BASIS_COUNTS, (
        f"authority_basis_counts expected {AUTHORITY_BASIS_COUNTS}, observed {observed}"
    )


def killer_presence_counts() -> None:
    observed = _rebuild(NO_JUDGEMENTS_DIR)["presence_class_counts"]
    assert observed == PRESENCE_COUNTS, (
        f"presence_class_counts expected {PRESENCE_COUNTS}, observed {observed}"
    )


def killer_group_counts() -> None:
    observed = _rebuild(NO_JUDGEMENTS_DIR)["group_counts"]
    assert observed == GROUP_COUNTS, (
        f"group_counts expected {GROUP_COUNTS}, observed {observed}"
    )


def killer_writer_refuses_predicate_disagreement() -> None:
    record = copy.deepcopy(_rebuild(m.JUDGEMENTS_DIR))
    # Selected by state, never by position: the planted value has to be a genuine change, and
    # which row sorts first is an accident of the judged set that every later wave can move.
    row = next(
        r
        for r in record["rows"]
        if r["outcome"] is not None and r["outcome"]["final_state"] != "reference-only"
    )
    assert row["outcome"]["final_state"] != "reference-only", row["path"]
    row["outcome"]["final_state"] = "reference-only"
    with tempfile.TemporaryDirectory() as directory:
        output = Path(directory) / "refused.json"
        try:
            m.write_record(
                record,
                output_path=output,
                population=_population(),
                repository_root=REPO_ROOT,
            )
        except m.ReconciliationInvalidError:
            return
        raise AssertionError(
            "the writer accepted a final state that disagrees with the predicate: DID NOT RAISE"
        )


def killer_first_party_reuse_refused() -> None:
    directory = _slice_dir("first-party-reuse", [_reuse_judgement(FIRST_PARTY_REUSE_PATH)])
    try:
        m.build_record(repository_root=REPO_ROOT, judgements_dir=directory)
    except m.ReconciliationRefusedError as exc:
        assert "REUSE_REQUIRES_IMPORT_REWRITE" in str(exc), str(exc)
        return
    raise AssertionError(
        "a reuse judgement of a first-party-importing origin blob built without "
        "REUSE_REQUIRES_IMPORT_REWRITE"
    )


def killer_judged_dependency_blocks() -> None:
    directory = _slice_dir(
        "judged-dependency", [_reuse_judgement(NEITHER_IMPORT_PATH, depends=True)]
    )
    record = _rebuild(directory)
    row = next(r for r in record["rows"] if r["path"] == NEITHER_IMPORT_PATH)
    assert row["authority_basis"] == m.NONE_BY_RULE, row["authority_basis"]
    observed = row["outcome"]["final_state"]
    assert observed == m.BLOCKED_PENDING_AUTHORITY, (
        "a judgement declaring a dependency on unheld authority must block: expected "
        f"blocked-pending-authority, observed {observed!r}"
    )


def killer_rule_blocks_whatever_status() -> None:
    directory = _slice_dir("published-contract", [_reuse_judgement(RUNTIME_BINDING_CONTRACT_PATH)])
    record = _rebuild(directory)
    row = next(r for r in record["rows"] if r["path"] == RUNTIME_BINDING_CONTRACT_PATH)
    assert row["authority_basis"] == "ORIGIN_MAIN_AUTHORITY_RECORD", row["authority_basis"]
    observed = row["outcome"]["final_state"]
    assert observed == m.BLOCKED_PENDING_AUTHORITY, (
        "every contracts/authorities/ path is blocked whatever its own status text reads: "
        f"expected blocked-pending-authority, observed {observed!r}"
    )


_KILLERS: Final[dict] = {
    "M20-01": killer_cell_reuse_blocked,
    "M20-02": killer_cell_adapt_blocked,
    "M20-03": killer_cell_reference_only_blocked,
    "M20-04": killer_cell_not_relevant_blocked,
    "M20-05": killer_cell_reuse_unblocked,
    "M20-06": killer_override_outranks_reuse_and_adapt,
    "M20-07": killer_reference_and_not_relevant_survive,
    "M20-08": killer_authority_basis_counts,
    "M20-09": killer_authority_basis_counts,
    "M20-10": killer_authority_basis_counts,
    "M20-11": killer_presence_counts,
    "M20-12": killer_group_counts,
    "M20-13": killer_writer_refuses_predicate_disagreement,
    "M20-14": killer_first_party_reuse_refused,
    "M20-15": killer_judged_dependency_blocks,
    "M20-16": killer_rule_blocks_whatever_status,
}


# ---- D. The registry --------------------------------------------------------------------------

_MUTANTS: Final[tuple[Mutant, ...]] = (
    Mutant(
        "M20-01", "input", "derive_final_state",
        "cell (reuse, blocked)",
        "killer_cell_reuse_blocked", "blocked-pending-authority/AUTHORITY_OVERRIDE",
    ),
    Mutant(
        "M20-02", "input", "derive_final_state",
        "cell (adapt, blocked)",
        "killer_cell_adapt_blocked", "blocked-pending-authority/AUTHORITY_OVERRIDE",
    ),
    Mutant(
        "M20-03", "input", "derive_final_state",
        "cell (reference-only, blocked)",
        "killer_cell_reference_only_blocked", "reference-only/TECHNICAL_STATE_STANDS",
    ),
    Mutant(
        "M20-04", "input", "derive_final_state",
        "cell (not-relevant, blocked)",
        "killer_cell_not_relevant_blocked", "not-relevant/TECHNICAL_STATE_STANDS",
    ),
    Mutant(
        "M20-05", "input", "derive_final_state",
        "cell (reuse, not blocked)",
        "killer_cell_reuse_unblocked", "reuse/TECHNICAL_STATE_STANDS",
    ),
    Mutant(
        "M20-06", "function", "derive_final_state",
        "authority_blocked discarded before the real predicate runs",
        "killer_override_outranks_reuse_and_adapt", "AUTHORITY_OVERRIDE",
    ),
    Mutant(
        "M20-07", "function", "derive_final_state",
        "the override also applied to reference-only and not-relevant",
        "killer_reference_and_not_relevant_survive", "TECHNICAL_STATE_STANDS",
    ),
    Mutant(
        "M20-08", "function", "derive_authority_basis",
        "NONE_BY_RULE returned for every path",
        "killer_authority_basis_counts", "authority_basis_counts",
    ),
    Mutant(
        "M20-09", "constant", "REGISTRY_STATUS_FIELDS",
        "reduced to ('status',), dropping registry_state and candidate_state",
        "killer_authority_basis_counts", "authority_basis_counts",
    ),
    Mutant(
        "M20-10", "constant", "CANDIDATE_MARKERS",
        "reduced to ('DRAFT',), dropping CANDIDATE",
        "killer_authority_basis_counts", "authority_basis_counts",
    ),
    Mutant(
        "M20-11", "function", "normalise_line_endings",
        "replaced by the identity function (the D20-17 raw-byte hazard)",
        "killer_presence_counts", "presence_class_counts",
    ),
    Mutant(
        "M20-12", "function", "derive_group",
        "the default group returned for every path",
        "killer_group_counts", "group_counts",
    ),
    Mutant(
        "M20-13", "function", "_semantic_contradictions",
        "forced to always return [] (no contradiction is ever reported)",
        "killer_writer_refuses_predicate_disagreement", "DID NOT RAISE",
    ),
    Mutant(
        "M20-14", "function", "judgement_consistency_refusals",
        "forced to always return [] (no reuse judgement is ever contradicted)",
        "killer_first_party_reuse_refused", "REUSE_REQUIRES_IMPORT_REWRITE",
    ),
    Mutant(
        "M20-15", "function", "derive_authority_blocked",
        "the judgement's declared dependency ignored; only the basis consulted",
        "killer_judged_dependency_blocks", "blocked-pending-authority",
    ),
    Mutant(
        "M20-16", "function", "derive_authority_blocked",
        "the derived basis ignored; only the judgement's declared dependency consulted",
        "killer_rule_blocks_whatever_status", "blocked-pending-authority",
    ),
)


# T-20-13, F-3: the register's own claim used to read "every declared mutant is killed" over all
# sixteen, when five of them (M20-01..M20-05) swap nothing and pin a table cell instead. This tuple
# is written out independently of `_MUTANTS` -- derived from nothing, not filtered from the
# registry -- so `test_the_declared_mutant_kinds_are_the_pinned_split` below is a pin compared
# against the registry, not the registry compared against itself.
DECLARED_MUTANT_KIND_SPLIT: Final[dict[str, tuple[str, ...]]] = {
    "input": ("M20-01", "M20-02", "M20-03", "M20-04", "M20-05"),
    "function_or_constant": (
        "M20-06", "M20-07", "M20-08", "M20-09", "M20-10",
        "M20-11", "M20-12", "M20-13", "M20-14", "M20-15", "M20-16",
    ),
}


@contextlib.contextmanager
def apply_mutant(mutant: Mutant):
    """Apply `mutant`'s registered replacement over its declared `target` on
    `hayes_verify.demo1a_reconciliation`, restoring the original in a `finally`. An `input` mutant
    swaps nothing: it is a pinned cell of the predicate's own table."""
    if mutant.kind == "input":
        yield
        return
    with apply_constant_mutant(m, mutant.target, _REPLACEMENTS[mutant.mutant_id]):
        yield


def observe_red(mutant_id: str) -> None:
    """One-time RED helper (deliberately not a `test_*` name): applies the named mutant and calls
    its killer WITHOUT catching, so the defect's `AssertionError` propagates straight to the
    caller. A bound-interpreter one-liner invoking this by name can be observed failing,
    non-interactively, before the killer is trusted (see `20-MUTATION-LEDGER.md`)."""
    mutant = next(mt for mt in _MUTANTS if mt.mutant_id == mutant_id)
    killer = _KILLERS[mutant.mutant_id]
    if mutant.kind == "input":
        observed = killer()
        assert observed == mutant.message_substring, (
            f"{mutant_id}: expected {mutant.message_substring!r}, observed {observed!r}"
        )
        return
    with apply_mutant(mutant):
        killer()


# ---- E. Tests ---------------------------------------------------------------------------------


@pytest.mark.parametrize("mutant", _MUTANTS, ids=[mt.mutant_id for mt in _MUTANTS])
def test_every_declared_mutant_is_killed_by_its_named_control(mutant: Mutant) -> None:
    """For `kind == "input"`: the killer's observed cell must equal the declared expectation. For
    `kind in {"function", "constant"}`: the named killer must PASS unmutated and FAIL under the
    mutation, with `message_substring` present in the failure -- which is what proves the killer
    is actually sensitive to that input rather than passing for some other reason."""
    killer = _KILLERS[mutant.mutant_id]

    if mutant.kind == "input":
        assert killer() == mutant.message_substring, mutant.mutant_id
        return

    killer()  # unmutated: passes against the real system
    with apply_mutant(mutant), pytest.raises(AssertionError) as excinfo:
        killer()
    assert mutant.message_substring in str(excinfo.value), str(excinfo.value)


def test_the_precedence_arms_are_pinned() -> None:
    assert m.PRECEDENCE_ARMS == ("AUTHORITY_OVERRIDE", "TECHNICAL_STATE_STANDS")


def test_the_declared_mutant_kinds_are_the_pinned_split() -> None:
    """T-20-13's row used to read "every declared mutant is killed" over all sixteen, five of
    which swap nothing and whose two sides of that reading both come from `_MUTANTS` itself. The
    ledger already declares the distinction in prose (`kind` `input` versus `kind` `function` or
    `constant`); nothing asserted it as a count until this test. `DECLARED_MUTANT_KIND_SPLIT` is
    written out independently of `_MUTANTS`, so a change to the registry's kinds is caught here
    rather than the split being silently re-derived from the very tuple it is meant to check."""
    input_ids = tuple(mt.mutant_id for mt in _MUTANTS if mt.kind == "input")
    other_ids = tuple(mt.mutant_id for mt in _MUTANTS if mt.kind in ("function", "constant"))
    assert input_ids == DECLARED_MUTANT_KIND_SPLIT["input"]
    assert other_ids == DECLARED_MUTANT_KIND_SPLIT["function_or_constant"]
    assert len(input_ids) == 5
    assert len(other_ids) == 11
    assert all(mt.kind in ("input", "function", "constant") for mt in _MUTANTS), (
        "a third kind value appeared"
    )


_LEDGER_ROW_RE: Final[re.Pattern[str]] = re.compile(r"^\| (M20-\d\d) \|")


def _ledger_rows() -> tuple[tuple[str, ...], ...]:
    assert LEDGER_PATH.is_file(), f"mutation ledger not found: {LEDGER_PATH}"
    text = LEDGER_PATH.read_text(encoding="utf-8")
    rows: list[tuple[str, ...]] = []
    for line in text.splitlines():
        if not _LEDGER_ROW_RE.match(line):
            continue
        cells = tuple(cell.strip() for cell in line.strip().strip("|").split("|"))
        if len(cells) != 6:
            continue
        rows.append(cells)
    return tuple(rows)


def test_the_mutation_ledger_matches_the_registry() -> None:
    """The ledger and the registry cannot drift: one is not editable without the other."""
    rows = {row[0]: row for row in _ledger_rows()}
    registry_ids = {mt.mutant_id for mt in _MUTANTS}
    assert set(rows) == registry_ids, (set(rows), registry_ids)
    assert len(rows) == len(_ledger_rows()), "duplicate mutant ID in the ledger"
    for mutant in _MUTANTS:
        _mutant_id, kind, target, _mutation, killer, substring = rows[mutant.mutant_id]
        assert kind.strip("`") == mutant.kind, (mutant.mutant_id, kind, mutant.kind)
        assert target.strip("`") == mutant.target, (mutant.mutant_id, target, mutant.target)
        assert killer.strip("`") == mutant.killer, (mutant.mutant_id, killer, mutant.killer)
        assert mutant.message_substring in substring, (mutant.mutant_id, substring)


def test_the_mutation_harness_restores_every_attribute() -> None:
    """After every mutant is applied and released, each swapped attribute is identical (`is`) to
    its pre-test value -- so a mutant can never leak into a later test."""
    originals = {mutant.target: getattr(m, mutant.target) for mutant in _MUTANTS}
    for mutant in _MUTANTS:
        with apply_mutant(mutant):
            pass
        assert getattr(m, mutant.target) is originals[mutant.target], mutant.mutant_id
