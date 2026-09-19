"""T-1-28: the interpreter-binding sweep over Phase 22's own `22-*.md` documents.

CLAUDE.md § Environment invariants records the hazard as measured, not hypothetical: a sibling
worktree at `C:\\temp\\standars\\hayes-aa4-runtime-promotion\\src` shadows `hayes_verify` on the
system interpreter, so an unbound interpreter silently analyses and tests the **wrong repository**.

`tests/test_demo1a_*.py` and `src/hayes_verify/demo1a_*.py` are already reached by
`tests/test_demo1a_phase_governance.py`'s own sweep (Phase 20's `_TEST_GLOB`/`_MODULE_GLOB`, which
are not scoped to any one phase's own tests or modules). This file's own scope is therefore
narrower and complementary: only the `22-*.md` documents under this phase's own directory, which no
prior sweep reaches.

**The detectors are imported, never reimplemented.** `_line_has_offending_interpreter` and
`_line_has_offending_runner` come from `test_demo0_phase_governance` by basename -- the same
precedent `tests/test_demo1a_phase21_governance.py` follows. A second regex written here would
drift from the shared one, and the drift would always be in the direction of passing.

**This file supersedes Repository override 20** of plans 22-01..22-03 (the bound one-liner run by
hand after writing any `22-*.md`), exactly as Phase 21's own governance file superseded that
phase's override 17. Once this named test exists it is the gate, and no later plan runs the hand
one-liner.

**Unlike Phase 21's sweep, this one carries no pinned exclusion.** The planner measured zero
offenders across every Phase 22 document on 2026-09-18, so `_EXCLUDED_DOCUMENTS` is empty and
`test_the_phase_twenty_two_sweep_carries_no_exclusion` asserts that it is. The correct response to
a future offender in a Phase 22 document is to fix the document, not to exempt it: an exemption
cannot be added here without that assertion moving.

**Plan 22-12 widened the reach check (round-1 IN-06, T-22-110).** The declared sets now name all
twelve phase-22 plans and the nineteen record documents present when that plan's Task 2 ran, and
both reach-check legs observe the scanner itself over a constructed directory, through
`_unreached`, where the committed leg subtracted a name from the real scan result and so passed
under a scanner that ignored its input. Stated limits: a document created after that task (such as
22-12-SUMMARY.md) is swept by the glob but not reach-asserted; the legs observe the scanner over a
constructed directory, not the phase directory itself; and Phase 21's governance file keeps the
IN-06 pattern.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_phase22_governance.py
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

from test_demo0_phase_governance import (
    _line_has_offending_interpreter,
    _line_has_offending_runner,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_PHASE_TWENTY_TWO_DIR: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "22-ems-classification-applicability-resolution"
)

_DOCUMENT_GLOB: Final[str] = "22-*.md"

# Deliberately empty, for the reason argued in the module docstring, and asserted empty by
# `test_the_phase_twenty_two_sweep_carries_no_exclusion`.
_EXCLUDED_DOCUMENTS: Final[frozenset[str]] = frozenset()

# The twelve plans this phase ships (22-01..22-12), widened by plan 22-12 (round-1 IN-06,
# T-22-110). Declared independently of the glob, so a plan that stopped being reached by the
# scanner is visible rather than silently absent from both sides. 22-12-PLAN.md is declared
# because it is committed before the task that widened this set runs.
_EXPECTED_PLAN_FILES: Final[tuple[str, ...]] = tuple(
    f"22-{number:02d}-PLAN.md" for number in range(1, 13)
)

# The nineteen non-plan record documents present when plan 22-12's Task 2 ran (IN-06's named
# documents). Limit: a document created after that task, such as 22-12-SUMMARY.md, is swept by the
# glob but not declared here.
_EXPECTED_RECORD_DOCUMENTS: Final[tuple[str, ...]] = (
    "22-CONTEXT.md",
    "22-RESEARCH.md",
    "22-RED-OBSERVATIONS.md",
    "22-ORIGIN-MAIN-ROWS.md",
    "22-VALIDATION.md",
    "22-REVIEW.md",
    "22-REVIEW-GAPCLOSURE.md",
    "22-REVIEW-GAPCLOSURE-2.md",
    *(f"22-{number:02d}-SUMMARY.md" for number in range(1, 12)),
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


def _globbed_paths(directory: Path = _PHASE_TWENTY_TWO_DIR) -> list[Path]:
    """Every `22-*.md` document under `directory` (this phase's own directory by default), with
    nothing removed."""
    return sorted(directory.glob(_DOCUMENT_GLOB))


def _scanned_paths(directory: Path = _PHASE_TWENTY_TWO_DIR) -> list[Path]:
    """Every `22-*.md` document under `directory` (this phase's own directory by default), outside
    `_EXCLUDED_DOCUMENTS`."""
    return [path for path in _globbed_paths(directory) if path.name not in _EXCLUDED_DOCUMENTS]


def _unreached(expected: tuple[str, ...], directory: Path) -> list[str]:
    """The names in `expected` that `_scanned_paths(directory)` does not return, in declared order.

    The scanner is looked up by name at call time, so the reach check observes whatever scanner
    the module carries, over the directory it is given (round-1 IN-06, T-22-110)."""
    reached = {path.name for path in _scanned_paths(directory)}
    return [name for name in expected if name not in reached]


def _directory_holding(directory: Path, names: tuple[str, ...]) -> None:
    """Write one empty file under `directory` for each of `names`."""
    for name in names:
        (directory / name).write_bytes(b"")


# ---------------------------------------------------------------------------------------------
# The gate
# ---------------------------------------------------------------------------------------------


def test_no_phase_twenty_two_document_invokes_a_bare_python() -> None:
    """T-22-37: no Phase 22 plan, summary, context, research, RED or record document instructs a
    reader to run an unbound interpreter or the bare test-runner console script.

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


def test_the_phase_twenty_two_sweep_carries_no_exclusion() -> None:
    """T-22-39: the exclusion set is empty, and the scanned set is the globbed set with nothing
    removed. Adding an exemption moves this assertion; it cannot be done silently."""
    assert len(_EXCLUDED_DOCUMENTS) == 0, sorted(_EXCLUDED_DOCUMENTS)
    globbed = _globbed_paths()
    assert globbed, "the glob found nothing -- the equality below would hold vacuously"
    assert _scanned_paths() == globbed


def test_every_phase_twenty_two_plan_is_reached_by_the_scanner() -> None:
    """T-22-40, T-22-110: the scan surface must actually contain all twelve plans (22-01..22-12).
    A glob that silently stopped matching would make the gate above pass while checking nothing
    that matters."""
    assert len(_EXPECTED_PLAN_FILES) == 12
    missing = _unreached(_EXPECTED_PLAN_FILES, _PHASE_TWENTY_TWO_DIR)
    assert missing == [], f"plans not reached by the scanner: {missing}"


def test_every_phase_twenty_two_record_document_is_reached_by_the_scanner() -> None:
    """T-22-110: the scan surface must contain every record document round-1 IN-06 names -- the
    CONTEXT, RESEARCH, RED, ORIGIN-MAIN, VALIDATION and REVIEW records and the eleven SUMMARYs
    present at plan 22-12's Task 2 -- declared independently of the glob."""
    assert len(_EXPECTED_RECORD_DOCUMENTS) == 19
    assert set(_EXPECTED_RECORD_DOCUMENTS).isdisjoint(_EXPECTED_PLAN_FILES)
    missing = _unreached(_EXPECTED_RECORD_DOCUMENTS, _PHASE_TWENTY_TWO_DIR)
    assert missing == [], f"records not reached by the scanner: {missing}"


def test_the_scanner_reach_check_fires_on_a_withheld_plan(tmp_path: Path) -> None:
    """Non-vacuity for the plan reach test: `_unreached` over a directory holding every declared
    document reports nothing, and over the same directory missing one plan reports exactly that
    plan. It now observes the scanner over a directory, where the committed leg subtracted a name
    from the real scan result (round-1 IN-06): an input-ignoring scanner fails this leg, and the
    committed leg passed under one (plan 22-12's RED record)."""
    withheld = "22-03-PLAN.md"
    assert withheld in _EXPECTED_PLAN_FILES
    _directory_holding(tmp_path, _EXPECTED_PLAN_FILES + _EXPECTED_RECORD_DOCUMENTS)
    assert _unreached(_EXPECTED_PLAN_FILES, tmp_path) == []
    (tmp_path / withheld).unlink()
    assert _unreached(_EXPECTED_PLAN_FILES, tmp_path) == [withheld]


def test_the_scanner_reach_check_fires_on_a_record_renamed_out_of_the_glob(
    tmp_path: Path,
) -> None:
    """Non-vacuity for the record reach test, for a record "renamed out of the `22-*.md` glob"
    (round-1 IN-06): over a directory holding every declared document `_unreached` reports
    nothing, and after `22-CONTEXT.md` is renamed to `CONTEXT.md` -- the file still present -- it
    reports exactly `22-CONTEXT.md`."""
    renamed = "22-CONTEXT.md"
    assert renamed in _EXPECTED_RECORD_DOCUMENTS
    _directory_holding(tmp_path, _EXPECTED_PLAN_FILES + _EXPECTED_RECORD_DOCUMENTS)
    assert _unreached(_EXPECTED_RECORD_DOCUMENTS, tmp_path) == []
    (tmp_path / renamed).rename(tmp_path / "CONTEXT.md")
    assert (tmp_path / "CONTEXT.md").is_file()
    assert _unreached(_EXPECTED_RECORD_DOCUMENTS, tmp_path) == [renamed]


def test_the_bare_python_sweep_fires_on_an_injected_line() -> None:
    """The non-vacuity leg, mandatory. Both detector routes are exercised: an unbound interpreter
    with a module flag, and the test-runner console script opening a command as its first word,
    each injected into an in-memory copy of a real phase document. No committed document is edited.

    Every synthetic offender is joined from fragments at test time, so this file's own source
    never carries the offending shape contiguously -- and this file, being a `test_demo1a_*.py`
    module, is itself on `test_demo1a_phase_governance.py`'s own scanned surface (Phase 20's
    `_TEST_GLOB`), so its own source must stay clean under that sweep too.
    """
    interpreter_word = "py" + "thon"
    module_flag = "-" + "m"
    runner_word = "py" + "test"

    document = _PHASE_TWENTY_TWO_DIR / "22-CONTEXT.md"
    original = document.read_text(encoding="utf-8").rstrip("\n")
    assert _offenders(original) == []
    line_count = len(original.splitlines())

    injected_interpreter = f"{interpreter_word} {module_flag} {runner_word} -q tests"
    copy_one = original + "\n" + injected_interpreter + "\n"
    assert _offenders(copy_one) == [(line_count + 1, injected_interpreter)]

    injected_runner = f"{runner_word} tests/test_demo1a_applicability_resolution.py"
    copy_two = original + "\n\n" + injected_runner + "\n"
    assert _offenders(copy_two) == [(line_count + 2, injected_runner)]


def test_the_bound_interpreter_is_not_flagged() -> None:
    """The other side of the non-vacuity argument: the sweep must not be refusing everything.
    The repository-relative bound spelling every Phase 22 document uses is not an offender."""
    runner_word = "py" + "test"
    bound = f"./.venv/Scripts/python.exe -m {runner_word} -q -p tests.aa4_suite_netblock tests"
    assert _offenders(bound) == [], bound

    prose = "The resolver never reads the catalog, and the fixture is a throwaway repository."
    assert _offenders(prose) == []
