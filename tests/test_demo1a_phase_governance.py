"""T-1-28: the interpreter-binding sweep over Phase 20's own documents and test files.

CLAUDE.md § Environment invariants records the hazard as measured, not hypothetical: a sibling
worktree at `C:\\temp\\standars\\hayes-aa4-runtime-promotion\\src` shadows `hayes_verify` on the
system interpreter, so an unbound interpreter silently analyses and tests the **wrong repository**.
Every Phase 20 plan carries a `T-20-31`-class threat row naming this sweep as its enforcing check.
Until this file existed, no gate in this tree was scoped to a `20-*` path: the Phase 15, 16/17 and
18 gates are each scoped by name to their own phase, and none of their globs reaches Phase 20.

**The detectors are imported, never reimplemented.** `_line_has_offending_interpreter` and
`_line_has_offending_runner` come from `test_demo0_phase_governance` by basename -- the same
precedent `tests/test_demo0_component_reuse_matrix.py` follows for Phase 18. A second regex written
here would drift from the shared one, and the drift would always be in the direction of passing.

**Scope.** Every `20-*.md` under this phase's own directory except the documents named in
`_EXCLUDED_DOCUMENTS`, every `tests/test_demo1a_*.py` except this file, **and the four shipped
`src/hayes_verify/demo1a_*.py` modules** (IN-05), each of which carries a reproduction command in
its own docstring. That surface grows as the phase runs: plans 20-01 and 20-02 added two SUMMARY
documents, a RED-observations record, a mutation ledger and four test modules after this sweep's
scope was first written down, and all of them are scanned. The widening to the four shipped modules
lands green: they were measured clean on 2026-09-15 and again by
`test_every_shipped_demo1a_module_is_reached_by_the_scanner`, which is exactly why the meaningful
evidence for this widening is `::test_the_bare_python_sweep_fires_on_an_injected_line`, not the
green result of the sweep itself.

**Why `20-RESEARCH.md` is excluded, and why that exclusion cannot widen.** The research document's
validation table predates the plans and proposes commands the plans then superseded; the plans'
own commands, not the research table's, are what an executor follows. Rather than editing a
historical research record or weakening the rule, its offending lines are pinned by exact line
number in `_PINNED_RESEARCH_OFFENDING_LINES`, and
`test_the_excluded_research_document_offends_only_on_its_pinned_lines` asserts **equality**, not
containment. A new unbound instruction added to that document would land on a line the tuple does
not name, and would fail that test. The exclusion buys the historical table amnesty; it does not
buy the file a blind spot.

Eight of those nine lines are table rows invoking the test-runner console script bare. The ninth,
line 336, is ordinary prose that happens to place a slash-bearing token directly after the
language's name, which the shared detector reads as a command-shaped argument. It is a false
positive of the shared detector rather than an instruction to anyone, and it is pinned as-is
rather than worked around, because the detector is not this file's to tune.

**This file's own exclusion from the byte scan** follows the
`tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository` precedent: a scanner that
must construct synthetic offenders cannot also be a member of its own scanned population without
risking a guaranteed self-report. The exclusion set has exactly one member, and
`test_this_file_is_the_only_byte_scan_exclusion` additionally scans this file anyway and asserts it
carries zero offenders -- so the exclusion is provably not hiding anything today. Every synthetic
offender below is assembled from joined fragments at test time for the same reason
`test_demo0_phase_governance.py` does it.

Reproduction (never a bare interpreter, which is the whole point of this file):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_phase_governance.py
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

from test_demo0_phase_governance import (
    _line_has_offending_interpreter,
    _line_has_offending_runner,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_PHASE_TWENTY_DIR: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "20-read-only-reconciliation-of-origin-main"
)

_DOCUMENT_GLOB: Final[str] = "20-*.md"
_TEST_GLOB: Final[str] = "test_demo1a_*.py"
# IN-05: the four shipped demo1a modules, each carrying a reproduction command in its own
# docstring. Widened here rather than left outside every gate in this tree.
_MODULE_GLOB: Final[str] = "demo1a_*.py"

# Exactly one document, for the reason argued in the module docstring. Pinned by
# `test_the_excluded_research_document_offends_only_on_its_pinned_lines`, which re-scans the
# excluded document rather than trusting the exclusion.
_EXCLUDED_DOCUMENTS: Final[frozenset[str]] = frozenset({"20-RESEARCH.md"})

# Measured 2026-09-15 with the imported detectors, and identical to the planner's own
# pre-registration in `20-03-PLAN.md`. Equality, not containment: a tenth offending line anywhere
# in that document fails the test that reads this tuple.
_PINNED_RESEARCH_OFFENDING_LINES: Final[tuple[int, ...]] = (
    336,
    660,
    661,
    662,
    663,
    664,
    665,
    666,
    667,
)

# This file's own repo-relative path -- excluded from the byte-content scan only, never from the
# existence or set-equality assertions. See the module docstring's own paragraph on it.
_THIS_FILE_ENTRY: Final[str] = Path(__file__).resolve().relative_to(REPO_ROOT).as_posix()
_BYTE_SCAN_EXCLUSIONS: Final[frozenset[str]] = frozenset({_THIS_FILE_ENTRY})

# The sixteen plans this phase now covers: the ten it was planned with (20-01..20-10) plus the
# six gap-closure plans 20-11..20-16 D20-19 authorised. Declared independently of the glob, so a
# plan that stopped being reached by the scanner is visible rather than silently absent from both
# sides (T-20-147).
_EXPECTED_PLAN_FILES: Final[tuple[str, ...]] = tuple(
    f"20-{number:02d}-PLAN.md" for number in range(1, 17)
)


def _offenders(text: str) -> list[tuple[int, str]]:
    """Every line of `text` that trips either imported detector, as `(line_number, line)` pairs.

    1-indexed to match an editor's own numbering. The previous physical line is carried into the
    runner detector because its soft-wrap guard needs it: a Markdown paragraph can break a bound
    command across two physical lines, and the second line's first word is then a continuation
    rather than a fresh unbound command.
    """
    found: list[tuple[int, str]] = []
    previous_line = ""
    for number, line in enumerate(text.splitlines(), start=1):
        if _line_has_offending_interpreter(line) or _line_has_offending_runner(
            line, previous_line
        ):
            found.append((number, line))
        previous_line = line
    return found


def _scanned_paths() -> list[Path]:
    """Every Phase 20 document outside `_EXCLUDED_DOCUMENTS`, every `demo1a` test module outside
    `_BYTE_SCAN_EXCLUSIONS`, and the four shipped `src/hayes_verify/demo1a_*.py` modules (IN-05)."""
    documents = sorted(
        path
        for path in _PHASE_TWENTY_DIR.glob(_DOCUMENT_GLOB)
        if path.name not in _EXCLUDED_DOCUMENTS
    )
    tests = sorted(
        path
        for path in (REPO_ROOT / "tests").glob(_TEST_GLOB)
        if path.resolve().relative_to(REPO_ROOT).as_posix() not in _BYTE_SCAN_EXCLUSIONS
    )
    modules = sorted((REPO_ROOT / "src" / "hayes_verify").glob(_MODULE_GLOB))
    return documents + tests + modules


# ---------------------------------------------------------------------------------------------
# The gate
# ---------------------------------------------------------------------------------------------


def test_no_phase_twenty_document_or_test_invokes_a_bare_python() -> None:
    """T-1-28 / T-20-31: no Phase 20 plan, summary, context, research-adjacent record, ledger,
    validation document or `demo1a` test module instructs a reader to run an unbound interpreter
    or the bare test-runner console script.

    A clean result here is only meaningful beside
    `test_the_bare_python_sweep_fires_on_an_injected_line`, which proves the same `_offenders`
    function can report. A sweep never observed firing proves nothing about a green result.
    """
    paths = _scanned_paths()
    assert paths, "the scan surface derivation found nothing -- this gate would pass vacuously"

    offenders: list[str] = []
    for path in paths:
        for number, line in _offenders(path.read_text(encoding="utf-8")):
            offenders.append(f"{path.name}:{number}: {line}")
    assert offenders == [], "unbound interpreter invocation(s) found:\n" + "\n".join(offenders)


def test_every_phase_twenty_plan_is_reached_by_the_scanner() -> None:
    """The scan surface must actually contain all sixteen plans (20-01..20-16). A glob that
    silently stopped matching would make the gate above pass while checking nothing that matters."""
    reached = {path.name for path in _scanned_paths()}
    missing = [name for name in _EXPECTED_PLAN_FILES if name not in reached]
    assert missing == [], f"plans not reached by the scanner: {missing}"
    assert len(_EXPECTED_PLAN_FILES) == 16

    # Both SUMMARY documents and the test modules written after this scope was first pinned are
    # reached too -- the surface grows with the phase rather than staying at its planned size.
    assert any(name.endswith("-SUMMARY.md") for name in reached)
    assert any(name.startswith("test_demo1a_") for name in reached)


def test_the_scanner_reach_check_fires_on_a_withheld_plan() -> None:
    """Non-vacuity for the test above (20-16 Task 2): `missing == []` only proves the declared plan
    set is reached if the identical computation can be observed reporting a name that is NOT
    reached. This reproduces that computation with one real plan name withheld from `reached` --
    the same shape T-20-147 names: a gap-closure plan silently outside the interpreter sweep's
    declared set. Withholding, not renumbering, is what a reader must see fail."""
    withheld = "20-13-PLAN.md"
    expected = (withheld,)
    reached = {path.name for path in _scanned_paths()} - {withheld}
    missing = [name for name in expected if name not in reached]
    assert missing == [withheld], missing


def test_every_shipped_demo1a_module_is_reached_by_the_scanner() -> None:
    """IN-05, T-1-28: the shipped `src/hayes_verify/demo1a_*.py` modules carry a reproduction
    command in their own docstrings, and until this test existed no gate in this tree was scoped to
    reach them. Measured, not assumed: the count of scanned `demo1a_*.py` module entries is exactly
    19 (plan 21-01 added `demo1a_contracts.py`, plan 21-02 added
    `demo1a_profile_consumption_gate.py`, plan 21-06 added `demo1a_checkpoint_ancestry.py`, plan
    22-01 added `demo1a_applicability_resolution.py`, plan 23-01 added
    `demo1a_profile_conditions.py`, plan 23-04 added `demo1a_profile_approval_gate.py`, plan
    23-06 added `demo1a_profile_ancestry.py`, plan 24-03 added `demo1a_target_resolution.py`, plan
    24-04 added `demo1a_platform_evidence_provider.py`, plan 24-06 added
    `demo1a_repository_evidence_provider.py`, plan 24-07 added
    `demo1a_evidence_acquisition.py`, plan 25-01 added `demo1a_control_collectors.py`, plan 25-02
    added `demo1a_control_evaluators.py`, plan 26-02 added
    `demo1a_assessment_package_writer.py`, plan 26-03 added `demo1a_run_entrypoint.py`; the pin
    stays at equality), so a glob that silently widened or narrowed would be caught here rather
    than only by eye."""
    reached = {path.name for path in _scanned_paths()}
    expected_modules = {
        "demo1a_git_reader.py",
        "demo1a_reconciliation.py",
        "demo1a_readonly_proof.py",
        "demo1a_adoption_manifest.py",
        "demo1a_contracts.py",
        "demo1a_profile_consumption_gate.py",
        "demo1a_checkpoint_ancestry.py",
        "demo1a_applicability_resolution.py",
        "demo1a_profile_conditions.py",
        "demo1a_profile_approval_gate.py",
        "demo1a_profile_ancestry.py",
        "demo1a_target_resolution.py",
        "demo1a_platform_evidence_provider.py",
        "demo1a_repository_evidence_provider.py",
        "demo1a_evidence_acquisition.py",
        "demo1a_control_collectors.py",
        "demo1a_control_evaluators.py",
        "demo1a_assessment_package_writer.py",
        "demo1a_run_entrypoint.py",
    }
    missing = sorted(expected_modules - reached)
    assert missing == [], f"shipped demo1a modules not reached by the scanner: {missing}"

    module_paths = [
        path
        for path in _scanned_paths()
        if path.suffix == ".py" and path.parent.name == "hayes_verify"
    ]
    assert len(module_paths) == 19, sorted(p.name for p in module_paths)


def test_the_excluded_research_document_offends_only_on_its_pinned_lines() -> None:
    """The one excluded document, re-scanned rather than trusted. Equality against the pinned
    tuple is what stops the exclusion from widening into a blind spot: a new unbound instruction
    added anywhere in that file lands on an unpinned line and fails here."""
    assert len(_EXCLUDED_DOCUMENTS) == 1
    (excluded_name,) = tuple(_EXCLUDED_DOCUMENTS)
    document = _PHASE_TWENTY_DIR / excluded_name
    assert document.is_file(), f"the excluded document does not exist: {excluded_name}"

    numbers = tuple(number for number, _line in _offenders(document.read_text(encoding="utf-8")))
    assert numbers == _PINNED_RESEARCH_OFFENDING_LINES, (
        f"{excluded_name} offends on {numbers}, pinned {_PINNED_RESEARCH_OFFENDING_LINES}"
    )
    assert len(_PINNED_RESEARCH_OFFENDING_LINES) == 9


def test_the_bare_python_sweep_fires_on_an_injected_line() -> None:
    """The non-vacuity leg, mandatory. Both detector routes are exercised: an unbound interpreter
    with a module flag, and the test-runner console script opening a command as its first word.

    Every synthetic offender is joined from fragments at test time, so this file's own source
    never carries the offending shape contiguously.
    """
    interpreter_word = "py" + "thon"
    module_flag = "-" + "m"
    runner_word = "py" + "test"

    injected_interpreter = f"{interpreter_word} {module_flag} {runner_word} -q tests"
    assert _offenders(injected_interpreter) != [], injected_interpreter

    injected_runner = f"{runner_word} tests/test_demo1a_readonly_proof.py"
    assert _offenders(injected_runner) != [], injected_runner

    # And the sweep reports the line number, not merely a boolean, so an offender can be found.
    assert _offenders("clean line\n" + injected_interpreter)[0][0] == 2


def test_the_bound_interpreter_is_not_flagged() -> None:
    """The other side of the non-vacuity argument: the sweep must not be refusing everything.
    The repository-relative bound spelling every Phase 20 document uses is not an offender."""
    runner_word = "py" + "test"
    bound = f"./.venv/Scripts/python.exe -m {runner_word} -q -p tests.aa4_suite_netblock tests"
    assert _offenders(bound) == [], bound

    prose = "The proof module never imports subprocess, and the launcher is not invoked here."
    assert _offenders(prose) == []


def test_this_file_is_the_only_byte_scan_exclusion() -> None:
    """One named constant, exactly one member -- and the exclusion is proven not to be load-bearing
    by scanning this file anyway and finding nothing.

    The `test_no_key_material_in_repository` precedent excludes its own file because that file must
    carry the patterns it detects. This file does not have to: every synthetic offender it builds
    is joined from fragments. The exclusion is kept for the same structural reason the precedent
    keeps it, and this assertion is what stops it from ever becoming a hiding place.
    """
    assert _BYTE_SCAN_EXCLUSIONS == frozenset({_THIS_FILE_ENTRY})
    assert len(_BYTE_SCAN_EXCLUSIONS) == 1
    assert _THIS_FILE_ENTRY == "tests/test_demo1a_phase_governance.py"
    assert (REPO_ROOT / _THIS_FILE_ENTRY).is_file()

    # Excluded from the scanned set...
    assert _THIS_FILE_ENTRY not in {
        path.resolve().relative_to(REPO_ROOT).as_posix() for path in _scanned_paths()
    }
    # ...and clean anyway, so nothing is being hidden behind the exclusion today.
    own = _offenders((REPO_ROOT / _THIS_FILE_ENTRY).read_text(encoding="utf-8"))
    assert own == [], f"this file itself offends on {[number for number, _ in own]}"
