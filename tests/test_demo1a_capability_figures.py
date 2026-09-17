"""origin/main's 46/34 recorded beside DEMO-0's 0 of 80, never as a correction of it (D20-10).

**What this file pins, and what it refuses to let drift.** `origin/main`'s onboarding inventory
counts supported and unsupported controls against evaluator registry v1.10. That registry's own
status text reads `DRAFT` / `CANDIDATE_FROZEN` there, and the inventory defines "supported" in its
own terms. DEMO-0 measured this branch's tree under ten eligibility conditions and found none of
its eighty controls demo-eligible. Both figures are true statements about different questions, and
the v4.0 start rulings (Q7-Q8) require them recorded side by side, the origin figures labelled
non-authoritative, and never worded as a correction of the accepted DEMO-0 record.

**Every figure is read from a blob, never typed.** The test named
`test_no_capability_figure_is_typed_into_the_builder` walks `demo1a_reconciliation.py` with `ast`
and asserts the module carries no integer constant for either count and no string constant naming
the registry version. The literals live here, in the tests, where they are pins measured from
committed objects -- and a builder that agreed with them by carrying them would be proving nothing.

**The wording guard, and why it is structural.** A statement may not use a correction-worded stem
at all, even in negation: "this does not correct DEMO-0" still puts the two records in that
relation for a reader skimming it. The negation lives in structure instead, as the `relationship`
const. `test_the_correction_guard_fires_on_an_injected_correction` is the non-vacuity leg -- a
guard never observed firing proves nothing about a clean statement.

Reproduction (never a bare interpreter, T-1-28: a sibling worktree shadows `hayes_verify`):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_capability_figures.py
"""

from __future__ import annotations

import ast
import copy
import json
import subprocess
from pathlib import Path
from typing import Final

import pytest
from jsonschema import Draft202012Validator

from hayes_verify import demo1a_adoption_manifest as adoption
from hayes_verify import demo1a_reconciliation as m

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

ORIGIN_MAIN_COMMIT: Final[str] = "ee9aa255451591e1e64c611b2ffbcb6e60e43ede"
BRANCH_MEASUREMENT_COMMIT: Final[str] = "c83f6bbb964e15b1ed2c4342ee23c13bef8158ed"

# Pre-registered by the planner on 2026-09-15 and re-measured independently by the orchestrator
# from committed objects before this plan ran. A builder that disagrees with one of these is
# reporting a defect in itself, never a reason to move the pin.
ONBOARDING_INVENTORY_BLOB: Final[str] = "e9bf58f04bdfc64e849fb57a5d00fc207264970c"
SUPPORTED_CONTROL_COUNT: Final[int] = 46
UNSUPPORTED_CONTROL_COUNT: Final[int] = 34
BASELINE_REGISTRY_VERSION: Final[str] = "1.10"

ORIGIN_REGISTRY_PATH: Final[str] = "registry/wave2d_evaluator_registry_v1_10.json"
ORIGIN_REGISTRY_STATUS: Final[dict] = {"status": "DRAFT", "registry_state": "CANDIDATE_FROZEN"}

DEMO0_SUMMARY_BLOB: Final[str] = "6c4c2632006453179efa759059e4c3ffc5946275"
DEMO0_CONTROL_POPULATION: Final[int] = 80
DEMO0_ELIGIBLE_COUNT: Final[int] = 0

ADOPTION_TEST_FILE: Final[str] = "tests/test_demo1a_adoption_manifest.py"


@pytest.fixture(scope="module")
def fresh_record() -> dict:
    return m.build_record(repository_root=REPO_ROOT)


@pytest.fixture(scope="module")
def population() -> tuple:
    return m.enumerate_population(repository_root=REPO_ROOT)


@pytest.fixture(scope="module")
def committed_record() -> dict | None:
    if not m.RECORD_PATH.is_file():
        return None
    return json.loads(m.RECORD_PATH.read_text(encoding="utf-8"))


def _figures(record: dict) -> dict:
    return record["capability_figures"]


def _git_text(args: list[str]) -> str:
    return subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), *args],
        capture_output=True,
        check=True,
    ).stdout.decode("utf-8").strip()


# ---------------------------------------------------------------------------------------------
# T-20-44: every figure is read from its own pinned blob
# ---------------------------------------------------------------------------------------------


def test_the_onboarding_figures_are_read_from_the_pinned_origin_blob(fresh_record) -> None:
    """The two counts and the registry version come from origin/main's own inventory blob, cited
    by commit, path and blob so a reader can resolve them without trusting this record."""
    onboarding = _figures(fresh_record)["onboarding_figures"]
    assert onboarding["supported_control_count"] == SUPPORTED_CONTROL_COUNT
    assert onboarding["unsupported_control_count"] == UNSUPPORTED_CONTROL_COUNT
    assert onboarding["baseline_registry_version"] == BASELINE_REGISTRY_VERSION

    citation = onboarding["inventory_citation"]
    assert citation["commit"] == ORIGIN_MAIN_COMMIT
    assert citation["path"] == m.ONBOARDING_INVENTORY_PATH
    assert citation["blob"] == ONBOARDING_INVENTORY_BLOB

    # The citation resolves: git agrees the named blob is what sits at that commit and path.
    assert citation["blob"] == _git_text(
        ["rev-parse", f"{ORIGIN_MAIN_COMMIT}:{m.ONBOARDING_INVENTORY_PATH}"]
    )


def test_the_onboarding_registry_is_candidate_state_and_the_figures_are_non_authoritative(
    fresh_record,
) -> None:
    """T-20-43. The registry the figures were measured against is itself candidate-state and
    draft on origin/main, and the record says so verbatim, beside an explicit non-authority
    label. The registry path is derived from the version the inventory names, not typed."""
    onboarding = _figures(fresh_record)["onboarding_figures"]
    assert onboarding["authority"] == "NON_AUTHORITATIVE"
    assert onboarding["registry_path"] == ORIGIN_REGISTRY_PATH
    assert onboarding["registry_status_fields"] == ORIGIN_REGISTRY_STATUS
    assert onboarding["registry_citation"]["path"] == ORIGIN_REGISTRY_PATH
    assert onboarding["registry_citation"]["commit"] == ORIGIN_MAIN_COMMIT
    assert onboarding["registry_citation"]["blob"] == _git_text(
        ["rev-parse", f"{ORIGIN_MAIN_COMMIT}:{ORIGIN_REGISTRY_PATH}"]
    )

    # The premise the figures rest on still holds: some status value carries a candidate marker.
    assert m.capability_premise_problems(onboarding["registry_status_fields"]) == []


def test_the_demo0_figures_are_read_from_the_committed_summary(fresh_record) -> None:
    """DEMO-0's own figures, read from its committed summary at the branch measurement commit --
    not re-derived, not re-run, and not re-opened (start ruling Q8)."""
    demo0 = _figures(fresh_record)["demo0_figures"]
    assert demo0["control_population"] == DEMO0_CONTROL_POPULATION
    assert demo0["demo_eligible_count"] == DEMO0_ELIGIBLE_COUNT

    citation = demo0["citation"]
    assert citation["role"] == "branch-counterpart"
    assert citation["commit"] == BRANCH_MEASUREMENT_COMMIT
    assert citation["path"] == m.DEMO0_SUMMARY_PATH
    assert citation["blob"] == DEMO0_SUMMARY_BLOB
    assert citation["blob"] == _git_text(
        ["rev-parse", f"{BRANCH_MEASUREMENT_COMMIT}:{m.DEMO0_SUMMARY_PATH}"]
    )


def test_the_two_definitions_of_support_are_recorded_as_different(fresh_record) -> None:
    """The whole point of recording the figures side by side: they answer different questions.
    The record states each definition explicitly rather than leaving a reader to infer that two
    numbers about "supported controls" are comparable."""
    figures = _figures(fresh_record)
    onboarding = figures["onboarding_figures"]["support_definition"]
    demo0 = figures["demo0_figures"]["support_definition"]
    assert onboarding == "ONBOARDING_INVENTORY_OWN_DEFINITION"
    assert demo0 == "DEMO_0_TEN_CONDITION_ELIGIBILITY"
    assert onboarding != demo0
    assert figures["relationship"] == "RECORDED_SIDE_BY_SIDE_NEVER_A_CORRECTION"


# ---------------------------------------------------------------------------------------------
# T-20-42: the statement is never worded as a correction
# ---------------------------------------------------------------------------------------------


def test_the_capability_figures_statement_never_reads_as_a_correction(
    fresh_record, committed_record
) -> None:
    """The named check CLAUDE.md's threat rule requires. Applied to the built statement and to
    the committed one, because a record on disk that drifted from the builder would be the copy
    a reader actually reads."""
    assert m.capability_statement_problems(_figures(fresh_record)["statement"]) == []
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    assert m.capability_statement_problems(_figures(committed_record)["statement"]) == []
    assert _figures(committed_record)["statement"] == _figures(fresh_record)["statement"]


@pytest.mark.parametrize("term", m.CORRECTION_TERMS)
def test_the_correction_guard_fires_on_an_injected_correction(fresh_record, term: str) -> None:
    """The non-vacuity leg, one case per declared stem. A guard that has never been seen firing
    says nothing about a clean statement, and a stem nobody tested could have been misspelled in
    the tuple and would then never match anything."""
    statement = _figures(fresh_record)["statement"]
    injected = f"{statement} This note {term} the accepted record."
    problems = m.capability_statement_problems(injected)
    assert problems, term
    assert any(term in problem for problem in problems), (term, problems)


def test_the_statement_names_both_definitions_of_support_and_its_non_authority(
    fresh_record,
) -> None:
    """The guard is two-sided: forbidding correction wording is not enough on its own, because a
    statement could avoid every stem by saying nothing. These phrases are what it must say."""
    statement = _figures(fresh_record)["statement"]
    for phrase in m.REQUIRED_CAPABILITY_PHRASES:
        assert phrase.lower() in statement.lower(), phrase

    # And the required-phrase half of the guard fires when a phrase goes missing.
    assert m.capability_statement_problems("A statement that says nothing of substance at all.")


def test_the_writer_refuses_a_correction_worded_statement(
    fresh_record, population, tmp_path
) -> None:
    """The guard is load-bearing at the point it matters: a correction-worded statement cannot be
    written to disk at all, so the record on disk cannot carry one."""
    record = copy.deepcopy(fresh_record)
    record["capability_figures"]["statement"] += (
        " These figures correct the earlier accepted count."
    )
    output = tmp_path / "refused.json"
    with pytest.raises(m.ReconciliationInvalidError):
        m.write_record(
            record, output_path=output, population=population, repository_root=REPO_ROOT
        )
    assert not output.exists()
    assert not output.with_name(output.name + ".tmp").exists()


def test_a_changed_premise_is_refused() -> None:
    """The figures are recorded non-authoritatively *because* the registry behind them is
    candidate-state. If that premise ever stops holding, the label stops being the right one, so
    the builder refuses rather than carrying a stale justification forward.

    IN-06: the first assertion used to compare this list with a filtered copy of itself, which is
    true of any list regardless of content and reads as a control while proving almost nothing. The
    explicit value below was measured from the function's own output, not guessed:
    `m.capability_premise_problems({"status": "PUBLISHED"})` prints
    `["CAPABILITY_FIGURES_PREMISE_CHANGED: [('status', 'PUBLISHED')]"]`.
    """
    assert m.capability_premise_problems({"status": "PUBLISHED"}) == [
        "CAPABILITY_FIGURES_PREMISE_CHANGED: [('status', 'PUBLISHED')]"
    ]
    assert m.capability_premise_problems({"status": "PUBLISHED"}), "a published registry must fail"

    # Non-vacuity, both markers: the same predicate returns clean for a candidate or draft state.
    assert m.capability_premise_problems({"status": "DRAFT"}) == []
    assert m.capability_premise_problems({"registry_state": "CANDIDATE_FROZEN"}) == []
    assert m.capability_premise_problems(ORIGIN_REGISTRY_STATUS) == []


# ---------------------------------------------------------------------------------------------
# T-20-44: no figure is typed into the builder
# ---------------------------------------------------------------------------------------------


def test_no_capability_figure_is_typed_into_the_builder() -> None:
    """An `ast` walk, not a substring search: a figure that reached the record by being written
    into the module would make every pin above agree with the module rather than with the blobs.
    """
    source = REPO_ROOT / "src" / "hayes_verify" / "demo1a_reconciliation.py"
    tree = ast.parse(source.read_text(encoding="utf-8"))
    integers = {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, int)
        and not isinstance(node.value, bool)
    }
    strings = {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    }
    assert SUPPORTED_CONTROL_COUNT not in integers
    assert UNSUPPORTED_CONTROL_COUNT not in integers
    assert BASELINE_REGISTRY_VERSION not in strings

    # Non-vacuity: the same extractors do see constants the module genuinely carries.
    assert m.NARRATIVE_MINIMUM_LENGTH in integers
    assert m.ORIGIN_MAIN_COMMIT in strings


# ---------------------------------------------------------------------------------------------
# T-20-43: the schema cannot express an authoritative or correcting figures block
# ---------------------------------------------------------------------------------------------


def _schema_errors(record: dict) -> list[str]:
    schema = json.loads(m.SCHEMA_PATH.read_text(encoding="utf-8"))
    return [
        f"{error.json_path}: {error.message}"
        for error in Draft202012Validator(schema).iter_errors(record)
    ]


def test_the_schema_rejects_an_authoritative_or_correcting_figures_block(
    committed_record,
) -> None:
    """Structural, with the negative control CLAUDE.md requires beside a structural constraint.
    Each mutation is a single targeted change to the committed record, so a rejection is the
    schema rejecting *that*, never a hand-built object that was already invalid."""
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    assert _schema_errors(committed_record) == []

    authoritative = copy.deepcopy(committed_record)
    authoritative["capability_figures"]["onboarding_figures"]["authority"] = "AUTHORITATIVE"
    assert "NON_AUTHORITATIVE" in " | ".join(_schema_errors(authoritative))

    correcting = copy.deepcopy(committed_record)
    correcting["capability_figures"]["relationship"] = "CORRECTS_DEMO_0"
    assert _schema_errors(correcting)

    equal_definitions = copy.deepcopy(committed_record)
    equal_definitions["capability_figures"]["onboarding_figures"]["support_definition"] = (
        "DEMO_0_TEN_CONDITION_ELIGIBILITY"
    )
    assert _schema_errors(equal_definitions), "two equal support definitions must be rejected"

    missing_statement = copy.deepcopy(committed_record)
    del missing_statement["capability_figures"]["statement"]
    assert _schema_errors(missing_statement)

    unknown_key = copy.deepcopy(committed_record)
    unknown_key["capability_figures"]["surprise"] = 1
    assert "surprise" in " | ".join(_schema_errors(unknown_key))


# ---------------------------------------------------------------------------------------------
# RECON-03: the record states that the adoption set is empty and enforced
# ---------------------------------------------------------------------------------------------


def test_the_adoption_gate_block_records_an_enforced_empty_set(fresh_record) -> None:
    """The record carries the gate's verdict beside the checks that enforce it, and every named
    check is resolved with `ast` so a renamed or deleted test cannot leave a dangling citation
    behind in the tracked record."""
    gate = fresh_record["adoption_gate"]
    assert gate["entry_count"] == 0
    assert gate["problems"] == []
    assert gate["adoption_set_state"] == "EMPTY_ENFORCED"
    assert gate["manifest_path"] == adoption.MANIFEST_RELATIVE_PATH

    assert gate["enforcing_tests"], "an enforced claim with no enforcing test is prose"
    source = REPO_ROOT / ADOPTION_TEST_FILE
    defined = {
        node.name
        for node in ast.parse(source.read_text(encoding="utf-8")).body
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    }
    for citation in gate["enforcing_tests"]:
        file_part, separator, name = citation.partition("::")
        assert separator, citation
        assert file_part == ADOPTION_TEST_FILE, citation
        assert name in defined, citation
