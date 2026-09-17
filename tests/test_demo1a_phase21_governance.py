"""T-1-28: the interpreter-binding sweep over Phase 21's own `21-*.md` documents.

CLAUDE.md § Environment invariants records the hazard as measured, not hypothetical: a sibling
worktree at `C:\\temp\\standars\\hayes-aa4-runtime-promotion\\src` shadows `hayes_verify` on the
system interpreter, so an unbound interpreter silently analyses and tests the **wrong repository**.
Every Phase 21 plan's Repository override 17 required a bound-interpreter one-liner run by hand
after writing any `21-*.md`, until this file existed -- that override is superseded by this named
test module once it lands (21-05-PLAN.md's own `<objective>`).

`tests/test_demo1a_*.py` and `src/hayes_verify/demo1a_*.py` are already reached by
`tests/test_demo1a_phase_governance.py`'s own sweep (Phase 20's `_TEST_GLOB`/`_MODULE_GLOB`, which
are not scoped to any one phase's own tests or modules). This file's own scope is therefore
narrower and complementary: only the `21-*.md` documents under this phase's own directory, which no
prior sweep reaches.

**The detectors are imported, never reimplemented.** `_line_has_offending_interpreter` and
`_line_has_offending_runner` come from `test_demo0_phase_governance` by basename -- the same
precedent every later phase's own governance sweep follows (`test_demo1a_phase_governance.py`
itself, Phase 18's `test_demo0_component_reuse_matrix.py`). A second regex written here would
drift from the shared one, and the drift would always be in the direction of passing.

**Why `21-RESEARCH.md` is excluded, and why that exclusion cannot widen.** Its one offending line
is ordinary prose describing this phase's own deliverables -- a sentence that happens to place a
slash-bearing token (naming two kinds of small pure modules together) directly after the
language's name, which the shared detector reads as a command-shaped argument (this paragraph
itself paraphrases the offending shape rather than quoting it contiguously, for the same reason
`test_demo0_phase_governance.py`'s own docstring does). It is a measured false positive of the
shared detector (pre-registered in `21-01-PLAN.md`'s own `<objective>`, 2026-09-17), not an
instruction to anyone, and it is pinned as-is rather than worked around, because the detector is
not this file's to tune. Rather than editing the research document or weakening the rule, the one
offending line is pinned by exact line number in `_PINNED_RESEARCH_OFFENDING_LINES`, and
`test_the_excluded_research_document_offends_only_on_its_pinned_lines` asserts **equality**, not
containment: a new unbound instruction added anywhere else in that document lands on a line the
tuple does not name, and fails that test. The exclusion buys the one measured false positive
amnesty; it does not buy the file a blind spot.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_phase21_governance.py
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

from test_demo0_phase_governance import (
    _line_has_offending_interpreter,
    _line_has_offending_runner,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_PHASE_TWENTY_ONE_DIR: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "21-contracts-the-contracts-review-gate"
)

_DOCUMENT_GLOB: Final[str] = "21-*.md"

# Exactly one document, for the reason argued in the module docstring. Pinned by
# `test_the_excluded_research_document_offends_only_on_its_pinned_lines`, which re-scans the
# excluded document rather than trusting the exclusion.
_EXCLUDED_DOCUMENTS: Final[frozenset[str]] = frozenset({"21-RESEARCH.md"})

# Measured 2026-09-17 with the imported detectors, and identical to 21-01-PLAN.md's own
# pre-registration. Equality, not containment: a second offending line anywhere in that document
# fails the test that reads this tuple.
_PINNED_RESEARCH_OFFENDING_LINES: Final[tuple[int, ...]] = (220,)

# The nine plans this phase ships (21-01..21-09). Declared independently of the glob, so a plan
# that stopped being reached by the scanner is visible rather than silently absent from both sides.
_EXPECTED_PLAN_FILES: Final[tuple[str, ...]] = tuple(
    f"21-{number:02d}-PLAN.md" for number in range(1, 10)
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
    """Every `21-*.md` document under this phase's own directory, outside `_EXCLUDED_DOCUMENTS`."""
    return sorted(
        path
        for path in _PHASE_TWENTY_ONE_DIR.glob(_DOCUMENT_GLOB)
        if path.name not in _EXCLUDED_DOCUMENTS
    )


# ---------------------------------------------------------------------------------------------
# The gate
# ---------------------------------------------------------------------------------------------


def test_no_phase_twenty_one_document_invokes_a_bare_python() -> None:
    """T-1-28: no Phase 21 plan, summary, context, research, decision, checkpoint or validation
    document instructs a reader to run an unbound interpreter or the bare test-runner console
    script.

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


def test_every_phase_twenty_one_plan_is_reached_by_the_scanner() -> None:
    """The scan surface must actually contain all nine plans (21-01..21-09). A glob that silently
    stopped matching would make the gate above pass while checking nothing that matters."""
    reached = {path.name for path in _scanned_paths()}
    missing = [name for name in _EXPECTED_PLAN_FILES if name not in reached]
    assert missing == [], f"plans not reached by the scanner: {missing}"
    assert len(_EXPECTED_PLAN_FILES) == 9


def test_the_scanner_reach_check_fires_on_a_withheld_plan() -> None:
    """Non-vacuity for the test above: `missing == []` only proves the declared plan set is
    reached if the identical computation can be observed reporting a name that is NOT reached.
    This reproduces that computation with one real plan name withheld from `reached`. Withholding,
    not renumbering, is what a reader must see fail."""
    withheld = "21-08-PLAN.md"
    expected = (withheld,)
    reached = {path.name for path in _scanned_paths()} - {withheld}
    missing = [name for name in expected if name not in reached]
    assert missing == [withheld], missing


def test_the_excluded_research_document_offends_only_on_its_pinned_lines() -> None:
    """The one excluded document, re-scanned rather than trusted. Equality against the pinned
    tuple is what stops the exclusion from widening into a blind spot: a new unbound instruction
    added anywhere in that file lands on an unpinned line and fails here."""
    assert len(_EXCLUDED_DOCUMENTS) == 1
    (excluded_name,) = tuple(_EXCLUDED_DOCUMENTS)
    document = _PHASE_TWENTY_ONE_DIR / excluded_name
    assert document.is_file(), f"the excluded document does not exist: {excluded_name}"

    numbers = tuple(number for number, _line in _offenders(document.read_text(encoding="utf-8")))
    assert numbers == _PINNED_RESEARCH_OFFENDING_LINES, (
        f"{excluded_name} offends on {numbers}, pinned {_PINNED_RESEARCH_OFFENDING_LINES}"
    )
    assert len(_PINNED_RESEARCH_OFFENDING_LINES) == 1


def test_the_bare_python_sweep_fires_on_an_injected_line() -> None:
    """The non-vacuity leg, mandatory. Both detector routes are exercised: an unbound interpreter
    with a module flag, and the test-runner console script opening a command as its first word.

    Every synthetic offender is joined from fragments at test time, so this file's own source
    never carries the offending shape contiguously -- and this file, being a `test_demo1a_*.py`
    module, is itself on `test_demo1a_phase_governance.py`'s own scanned surface (Phase 20's
    `_TEST_GLOB`), so its own source must stay clean under that sweep too.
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
    The repository-relative bound spelling every Phase 21 document uses is not an offender."""
    runner_word = "py" + "test"
    bound = f"./.venv/Scripts/python.exe -m {runner_word} -q -p tests.aa4_suite_netblock tests"
    assert _offenders(bound) == [], bound

    prose = "The proof module never imports subprocess, and the launcher is not invoked here."
    assert _offenders(prose) == []
