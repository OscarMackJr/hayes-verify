"""Mutation-kill proof for D17-06's citation refusal, D17-10's candidate isolation, and D17-12's
"no answer is inert" guarantee, plus D15-08's per-predicate arm reachability (Phase 17 plan
17-03, D17-06, D17-10, D17-12, D15-08, T-17-20, T-17-21).

Nine named mutants, M17-01..M17-09. Reproduces `tests/test_demo0_control_support_matrix_
mutation_kills.py`'s harness shape fresh (`apply_mutant`, the frozen `Mutant` dataclass, a
parsed-and-pinned Markdown ledger, `observe_red`) -- never imported, per that file's own
sweep-and-scope convention (the two module surfaces share no code). M17-01, M17-02 and M17-03's
killers (`test_an_answer_without_a_citation_is_refused`,
`test_candidate_isolation_holds_for_the_conclusion_and_gap`) are imported by basename from
`tests/test_demo0_execution_path_reconciliation.py` (never re-defined here); both take zero
arguments so the harness can call them in-process the same way it calls every other killer.
M17-04..M17-09's killer, `test_flipping_any_single_answer_changes_the_conclusion_or_gap`, is
defined in this file, since it is purpose-built for this harness's own mutants.

Every killer obtains `m.derive_gap_items`/`m.derive_generic_cli_demo_ready`/`m._admits_evaluator_
code`/`m._semantic_contradictions`/`m.build_execution_path_reconciliation` by calling the module
attribute at call time -- never bound at import time -- so a mutant swapping one of those
attributes is picked up by its killer without the killer needing to be re-defined or re-imported.
"""

from __future__ import annotations

import contextlib
import re
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Final

import test_demo0_execution_path_reconciliation as unit_tests  # imported by basename

from hayes_verify import demo0_execution_path_reconciliation as m

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
LEDGER_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "17-execution-path-external-target-reconciliation"
    / "17-MUTATION-LEDGER.md"
)


# ---- Harness machinery, reproduced fresh from tests/test_demo0_control_support_matrix_mutation_
# kills.py (never imported -- the two module surfaces share no code) --------------------------


@contextlib.contextmanager
def apply_mutant(module: object, attribute: str, replacement: Callable):
    """Swap `module.attribute` for `replacement`, restoring the original in a `finally` -- so a
    mutant can never leak into the pytest session that collected these same modules by these same
    names. A caller resolving the swapped attribute at call time -- never bound at import time --
    picks up the swapped value without needing to be re-defined or re-imported."""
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
    kind: str  # all nine mutants in this file are "code" -- no input-loader mutant exists here


# ---- M17-01: _semantic_contradictions without its citation check (D17-06) --------------------

_ORIGINAL_SEMANTIC_CONTRADICTIONS = m._semantic_contradictions


def _defect_semantic_contradictions_drops_citation_check(record: dict) -> list[str]:
    """M17-01: drops every problem naming a missing or malformed citation -- simulates
    `_semantic_contradictions` without its checks 2-3 (the citation-completeness/pattern check)."""
    problems = _ORIGINAL_SEMANTIC_CONTRADICTIONS(record)
    return [
        p
        for p in problems
        if "carries no citation" not in p and "citation ref" not in p and "unknown kind" not in p
    ]


# ---- M17-02: _admits_evaluator_code admitting CANDIDATE in published mode (D17-10) ------------


def _defect_admits_evaluator_code_ignores_mode(
    classification: str, *, source_path: str, mode: str
) -> bool:
    """M17-02: ignores `mode` entirely -- admits CANDIDATE (alongside PUBLISHED/ACTIVATED) under
    `PUBLISHED_GAP_MODE` too, the exact leak D17-10's isolation guard exists to catch."""
    return classification in ("PUBLISHED", "ACTIVATED", "CANDIDATE")


# ---- M17-03: build_execution_path_reconciliation wrapped so published_gap takes the candidate
# remaining gap (D17-10) -------------------------------------------------------------------------

_ORIGINAL_BUILD_EXECUTION_PATH_RECONCILIATION = m.build_execution_path_reconciliation


def _defect_build_leaks_candidate_gap_into_published(*, repository_root: Path) -> dict:
    """M17-03: overwrites the returned record's `published_gap` with its own `candidate_delta.
    remaining_gap` -- the exact leak D17-10's isolation guard exists to catch."""
    record = _ORIGINAL_BUILD_EXECUTION_PATH_RECONCILIATION(repository_root=repository_root)
    record = dict(record)
    record["published_gap"] = record["candidate_delta"]["remaining_gap"]
    return record


# ---- M17-04..M17-09: derive_gap_items replaced by a defect that never emits GAP-Qk (D17-12) ---

_ORIGINAL_DERIVE_GAP_ITEMS = m.derive_gap_items

_GAP_MUTANT_QUESTION_IDS: Final[tuple[str, ...]] = ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6")


def _make_defect_never_emits_gap(question_id: str) -> Callable:
    def _defect(answers: list[dict], *, evaluator_code_admitted: bool) -> list[dict]:
        items = _ORIGINAL_DERIVE_GAP_ITEMS(answers, evaluator_code_admitted=evaluator_code_admitted)
        return [item for item in items if item["gap_id"] != f"GAP-{question_id}"]

    return _defect


_DEFECTS_NEVER_EMIT_GAP: Final[dict[str, Callable]] = {
    question_id: _make_defect_never_emits_gap(question_id)
    for question_id in _GAP_MUTANT_QUESTION_IDS
}


# ---- D17-12's killer: no answer is inert -------------------------------------------------------

_ALL_NON_READY_VALUES: Final[dict[str, str]] = {
    "Q1": "NO",
    "Q2": "YES",
    "Q3": "PARTIAL",
    "Q4": "YES",
    "Q5": "YES",
    "Q6": "NO",
}


def _answer_dict(question_id: str, answer_value: str, demo_ready: bool) -> dict:
    return {
        "question_id": question_id,
        "spec_text": dict(m.SPEC_SECTION_8_QUESTIONS)[question_id],
        "answer": answer_value,
        "demo_ready_value": m.DEMO_READY_ANSWERS[question_id],
        "demo_ready": demo_ready,
        "citations": [{"kind": "source_line", "ref": "src/hayes_verify/cli.py:1"}],
        "shortfall": None if demo_ready else "synthetic shortfall for the mutation-kill harness",
    }


def _synthetic_answers(ready_question_ids: frozenset[str]) -> list[dict]:
    """A full six-answer list built from `_ALL_NON_READY_VALUES`, with every question id in
    `ready_question_ids` set instead to its `DEMO_READY_ANSWERS` value (`demo_ready=True`)."""
    answers: list[dict] = []
    for question_id, _ in m.SPEC_SECTION_8_QUESTIONS:
        if question_id in ready_question_ids:
            answers.append(
                _answer_dict(question_id, m.DEMO_READY_ANSWERS[question_id], True)
            )
        else:
            answers.append(_answer_dict(question_id, _ALL_NON_READY_VALUES[question_id], False))
    return answers


def _conclusion_and_gap_ids(answers: list[dict], *, evaluator_code_admitted: bool):
    """Reaches `derive_gap_items`/`derive_generic_cli_demo_ready` through the module attribute at
    call time (`m.derive_gap_items(...)`, never a direct-imported alias), so a mutant swapping
    either attribute is observable here."""
    ready = m.derive_generic_cli_demo_ready(answers)
    gap_ids = [
        item["gap_id"]
        for item in m.derive_gap_items(answers, evaluator_code_admitted=evaluator_code_admitted)
    ]
    return ready, gap_ids


def test_flipping_any_single_answer_changes_the_conclusion_or_gap() -> None:
    """D17-12: no answer is inert. Every leg below reaches `m.derive_gap_items`/`m.derive_
    generic_cli_demo_ready` through the module attribute at call time, so M17-04..M17-09 (each
    dropping one GAP-Qk unconditionally) are observable by this same test."""
    # Leg 1: the committed (live) answers -- for each non-demo-ready answer, flipping it to its
    # demo-ready value changes the (conclusion, gap-id list) pair.
    record = unit_tests._reconciliation_dict()
    live_answers = record["answers"]
    live_admitted = record["facts"]["evaluator_code_admitted"]["value"]["admitted"]
    live_baseline = _conclusion_and_gap_ids(live_answers, evaluator_code_admitted=live_admitted)
    for answer in live_answers:
        if answer["demo_ready"]:
            continue
        flipped = [dict(entry) for entry in live_answers]
        for entry in flipped:
            if entry["question_id"] == answer["question_id"]:
                entry["answer"] = m.DEMO_READY_ANSWERS[entry["question_id"]]
                entry["demo_ready"] = True
        flipped_result = _conclusion_and_gap_ids(flipped, evaluator_code_admitted=live_admitted)
        assert flipped_result != live_baseline, answer["question_id"]

    # Leg 2: a synthetic all-non-ready baseline (Q1 NO, Q2 YES, Q3 PARTIAL, Q4 YES, Q5 YES, Q6
    # NO, admitted True) -- flipping any single one of the six changes the pair.
    baseline_answers = _synthetic_answers(frozenset())
    baseline_result = _conclusion_and_gap_ids(baseline_answers, evaluator_code_admitted=True)
    assert baseline_result[0] is False
    assert set(baseline_result[1]) == {f"GAP-{qid}" for qid in _GAP_MUTANT_QUESTION_IDS}

    all_question_ids = [question_id for question_id, _ in m.SPEC_SECTION_8_QUESTIONS]
    for question_id in all_question_ids:
        flipped = _synthetic_answers(frozenset({question_id}))
        flipped_result = _conclusion_and_gap_ids(flipped, evaluator_code_admitted=True)
        assert flipped_result != baseline_result, question_id

    # Leg 3: flipping the final non-ready answer of an otherwise all-ready set turns the
    # conclusion True -- the exact five-of-six/six-of-six boundary, for each choice of the odd
    # one out.
    for odd_one_out in all_question_ids:
        five_ready_ids = frozenset(all_question_ids) - {odd_one_out}
        five_ready_conclusion, _ = _conclusion_and_gap_ids(
            _synthetic_answers(five_ready_ids), evaluator_code_admitted=True
        )
        assert five_ready_conclusion is False, odd_one_out

        six_ready_conclusion, _ = _conclusion_and_gap_ids(
            _synthetic_answers(frozenset(all_question_ids)), evaluator_code_admitted=True
        )
        assert six_ready_conclusion is True, odd_one_out


# ---- D15-08: every predicate arm is exercised by construction ---------------------------------


def _fact(value: object) -> dict:
    return {"value": value, "citations": []}


def test_each_answer_predicate_reaches_every_value() -> None:
    """D15-08: live data never exercises more than one arm per question, so every arm is proven
    reachable here on synthetic facts instead. Q1, Q2, Q3, Q4 and Q6 each reach YES, NO and
    PARTIAL; Q5 is a two-arm predicate by design (17-02 Task 1 section D) and reaches only YES
    and NO."""
    assert (
        m._answer_q1(
            {
                "closure_forbidden_reach": _fact([]),
                "evaluator_code_admitted": _fact({"admitted": False}),
            }
        )[0]
        == "NO"
    )
    assert (
        m._answer_q1(
            {
                "closure_forbidden_reach": _fact(["hayes_verify.evaluator_registry"]),
                "evaluator_code_admitted": _fact({"admitted": True}),
            }
        )[0]
        == "YES"
    )
    assert (
        m._answer_q1(
            {
                "closure_forbidden_reach": _fact(["hayes_verify.evaluator_registry"]),
                "evaluator_code_admitted": _fact({"admitted": False}),
            }
        )[0]
        == "PARTIAL"
    )

    _bootstrap_fixed = {
        "evaluation_state": "BLOCKED",
        "rationale_starts_with_bootstrap": True,
        "branches_on_request_field": False,
    }
    _non_bootstrap_fixed = {
        "evaluation_state": "PASS",
        "rationale_starts_with_bootstrap": False,
        "branches_on_request_field": False,
    }
    assert (
        m._answer_q2(
            {
                "evaluator_fixed_result": _fact(_bootstrap_fixed),
                "closure_forbidden_reach": _fact([]),
            }
        )[0]
        == "YES"
    )
    assert (
        m._answer_q2(
            {
                "evaluator_fixed_result": _fact(_non_bootstrap_fixed),
                "closure_forbidden_reach": _fact([]),
            }
        )[0]
        == "NO"
    )
    assert (
        m._answer_q2(
            {
                "evaluator_fixed_result": _fact(_bootstrap_fixed),
                "closure_forbidden_reach": _fact(["hayes_verify.evaluator_registry"]),
            }
        )[0]
        == "PARTIAL"
    )

    assert (
        m._answer_q3(
            {
                "collector_reads_file_bytes": _fact(False),
                "collector_revision_bound": _fact(False),
                "collector_location_from_target_identity": _fact(False),
            }
        )[0]
        == "NO"
    )
    assert (
        m._answer_q3(
            {
                "collector_reads_file_bytes": _fact(True),
                "collector_revision_bound": _fact(True),
                "collector_location_from_target_identity": _fact(True),
            }
        )[0]
        == "YES"
    )
    assert (
        m._answer_q3(
            {
                "collector_reads_file_bytes": _fact(True),
                "collector_revision_bound": _fact(False),
                "collector_location_from_target_identity": _fact(True),
            }
        )[0]
        == "PARTIAL"
    )

    assert (
        m._answer_q4(
            {
                "fixture_references": _fact([]),
                "collector_location_from_target_identity": _fact(False),
            }
        )[0]
        == "NO"
    )
    assert (
        m._answer_q4(
            {
                "fixture_references": _fact(["synthetic"]),
                "collector_location_from_target_identity": _fact(False),
            }
        )[0]
        == "PARTIAL"
    )
    assert (
        m._answer_q4(
            {
                "fixture_references": _fact(["synthetic"]),
                "collector_location_from_target_identity": _fact(True),
            }
        )[0]
        == "YES"
    )

    assert m._answer_q5({"collector_enumerates_directories": _fact(True)})[0] == "NO"
    assert m._answer_q5({"collector_enumerates_directories": _fact(False)})[0] == "YES"

    assert (
        m._answer_q6(
            {
                "closure_reads_ems_authority": _fact(True),
                "digest_fields_read_by_closure": _fact(["a_sha256"]),
                "request_digest_fields": _fact(["a_sha256"]),
            }
        )[0]
        == "YES"
    )
    assert (
        m._answer_q6(
            {
                "closure_reads_ems_authority": _fact(False),
                "digest_fields_read_by_closure": _fact([]),
                "request_digest_fields": _fact(["a_sha256"]),
            }
        )[0]
        == "NO"
    )
    assert (
        m._answer_q6(
            {
                "closure_reads_ems_authority": _fact(True),
                "digest_fields_read_by_closure": _fact([]),
                "request_digest_fields": _fact(["a_sha256"]),
            }
        )[0]
        == "PARTIAL"
    )


# ---- The registry -------------------------------------------------------------------------

_MUTANTS: Final[tuple[Mutant, ...]] = (
    Mutant(
        mutant_id="M17-01",
        attribute="_semantic_contradictions",
        replacement=_defect_semantic_contradictions_drops_citation_check,
        killer="test_an_answer_without_a_citation_is_refused",
        message_substring="citation-missing contradiction not raised",
        kind="code",
    ),
    Mutant(
        mutant_id="M17-02",
        attribute="_admits_evaluator_code",
        replacement=_defect_admits_evaluator_code_ignores_mode,
        killer="test_candidate_isolation_holds_for_the_conclusion_and_gap",
        message_substring="CANDIDATE must never be admitted under PUBLISHED_GAP_MODE",
        kind="code",
    ),
    Mutant(
        mutant_id="M17-03",
        attribute="build_execution_path_reconciliation",
        replacement=_defect_build_leaks_candidate_gap_into_published,
        killer="test_candidate_isolation_holds_for_the_conclusion_and_gap",
        message_substring="published_gap",
        kind="code",
    ),
    Mutant(
        mutant_id="M17-04",
        attribute="derive_gap_items",
        replacement=_DEFECTS_NEVER_EMIT_GAP["Q1"],
        killer="test_flipping_any_single_answer_changes_the_conclusion_or_gap",
        message_substring="Q1",
        kind="code",
    ),
    Mutant(
        mutant_id="M17-05",
        attribute="derive_gap_items",
        replacement=_DEFECTS_NEVER_EMIT_GAP["Q2"],
        killer="test_flipping_any_single_answer_changes_the_conclusion_or_gap",
        message_substring="Q2",
        kind="code",
    ),
    Mutant(
        mutant_id="M17-06",
        attribute="derive_gap_items",
        replacement=_DEFECTS_NEVER_EMIT_GAP["Q3"],
        killer="test_flipping_any_single_answer_changes_the_conclusion_or_gap",
        message_substring="Q3",
        kind="code",
    ),
    Mutant(
        mutant_id="M17-07",
        attribute="derive_gap_items",
        replacement=_DEFECTS_NEVER_EMIT_GAP["Q4"],
        killer="test_flipping_any_single_answer_changes_the_conclusion_or_gap",
        message_substring="Q4",
        kind="code",
    ),
    Mutant(
        mutant_id="M17-08",
        attribute="derive_gap_items",
        replacement=_DEFECTS_NEVER_EMIT_GAP["Q5"],
        killer="test_flipping_any_single_answer_changes_the_conclusion_or_gap",
        message_substring="Q5",
        kind="code",
    ),
    Mutant(
        mutant_id="M17-09",
        attribute="derive_gap_items",
        replacement=_DEFECTS_NEVER_EMIT_GAP["Q6"],
        killer="test_flipping_any_single_answer_changes_the_conclusion_or_gap",
        message_substring="Q6",
        kind="code",
    ),
)

_KILLERS: Final[dict[str, Callable]] = {
    "test_an_answer_without_a_citation_is_refused": (
        unit_tests.test_an_answer_without_a_citation_is_refused
    ),
    "test_candidate_isolation_holds_for_the_conclusion_and_gap": (
        unit_tests.test_candidate_isolation_holds_for_the_conclusion_and_gap
    ),
    "test_flipping_any_single_answer_changes_the_conclusion_or_gap": (
        test_flipping_any_single_answer_changes_the_conclusion_or_gap
    ),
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
# ledger, or are the reachability proof rather than a mutation kill. Unlike test_demo0_population_
# gate_mutation_kills.py, this harness never auto-discovers killers by scanning `dir(module)`
# (killers are registered explicitly in `_KILLERS`), so this set documents the same exclusion
# without needing to be consulted by a discovery loop.
_DRIVING_TEST_NAMES: Final[frozenset[str]] = frozenset(
    {
        "test_every_declared_mutant_is_killed_by_its_named_control",
        "test_the_harness_restores_every_swapped_attribute",
        "test_the_mutation_ledger_matches_the_registry",
        "test_each_answer_predicate_reaches_every_value",
    }
)


# ---- Ledger parsing and pinning -----------------------------------------------------------------

_LEDGER_ROW_RE: Final[re.Pattern[str]] = re.compile(r"^\| (M17-\d\d) \|")


def _ledger_rows() -> tuple[tuple[str, ...], ...]:
    """Parse `17-MUTATION-LEDGER.md`'s table into `(id, kind, attribute, killer, substring)`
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
    """Parses `17-MUTATION-LEDGER.md`'s five-column table and asserts it cannot drift from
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
