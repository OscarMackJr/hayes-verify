"""T-1-28, T-24-18: the interpreter-binding and raw-byte sweep over Phase 24's own `24-*.md`
documents.

CLAUDE.md § Environment invariants records the hazard as measured, not hypothetical: a sibling
worktree at `C:\\temp\\standars\\hayes-aa4-runtime-promotion\\src` shadows `hayes_verify` on the
system interpreter, so an unbound interpreter silently analyses and tests the **wrong repository**.

`tests/test_demo1a_*.py` and `src/hayes_verify/demo1a_*.py` are already reached by
`tests/test_demo1a_phase_governance.py`'s own sweep. This file's scope is narrower and
complementary: only the `24-*.md` documents under this phase's own directory, which no prior sweep
reaches.

**The detectors are imported, never reimplemented.** `_line_has_offending_interpreter` and
`_line_has_offending_runner` come from `test_demo0_phase_governance` by basename, the precedent
`tests/test_demo1a_phase23_governance.py` follows. A second regex written here would drift from the
shared one, and the drift would always be in the direction of passing (T-24-21; CLAUDE.md's own
T-1-19/T-1-22 failure class this repository has already suffered).

**The exclusion set is empty**, and `test_the_phase_twenty_four_sweep_carries_no_exclusion` asserts
that it is. The response to a future offender in a Phase 24 document is to fix the document, not to
exempt it.

**The reach legs observe the scanner (the Phase 22 IN-06 lesson).** The reach-check leg runs
`_unreached` over a constructed directory, so a scanner that ignored its input would fail it;
subtracting a name from the real scan result would not. **The raw-byte check** asserts no
`24-*.md` carries a carriage return, a NUL, or a raw U+2028 or U+2029 separator.

**Two stated limits, neither overstated.**

First, the raw-byte check reads the **working copy**, not the stored blob. `core.autocrlf` is
`true` in this repository and `.gitattributes` pins only five exact paths, so every `24-*.md` blob
is LF while a fresh checkout on Windows would materialise it CRLF and turn this check red. Measured
at plan-writing time: every `24-*.md` on disk carries zero carriage returns, and every staged blob
likewise. `tests/test_demo1a_phase23_governance.py` carries the identical check with the identical
exposure, and this file inherits it rather than widening `.gitattributes`, which would be the
repository-wide normalisation threat T-1-11 forbids. The check is exercised here, not proven
checkout-independent.

Second, the declared set names the eight plans this phase ships (`24-01-PLAN.md`..`24-08-PLAN.md`);
every later record of this phase (SUMMARYs, RED observations, review, verification, security, UAT)
is swept by the live glob but is not declared here, exactly as
`tests/test_demo1a_phase23_governance.py` states of its own set.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_phase24_governance.py
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

from test_demo0_phase_governance import (
    _line_has_offending_interpreter,
    _line_has_offending_runner,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_PHASE_TWENTY_FOUR_DIR: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "24-target-resolution-fixture-acquisition"
)

_DOCUMENT_GLOB: Final[str] = "24-*.md"

# Deliberately empty, for the reason argued in the module docstring, and asserted empty by
# `test_the_phase_twenty_four_sweep_carries_no_exclusion`.
_EXCLUDED_DOCUMENTS: Final[frozenset[str]] = frozenset()

# The eight plans this phase ships (24-01..24-08), declared independently of the glob, so a plan
# that stopped being reached by the scanner is visible rather than silently absent from both sides.
_EXPECTED_PLAN_FILES: Final[tuple[str, ...]] = tuple(
    f"24-{number:02d}-PLAN.md" for number in range(1, 9)
)

# The four raw byte sequences no Phase 24 document may carry, written as escapes: carriage return,
# NUL, and the UTF-8 encodings of U+2028 LINE SEPARATOR and U+2029 PARAGRAPH SEPARATOR.
_RAW_BYTE_KINDS: Final[tuple[tuple[str, bytes], ...]] = (
    ("CR", b"\x0d"),
    ("NUL", b"\x00"),
    ("U+2028", b"\xe2\x80\xa8"),
    ("U+2029", b"\xe2\x80\xa9"),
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


def _globbed_paths(directory: Path = _PHASE_TWENTY_FOUR_DIR) -> list[Path]:
    """Every `24-*.md` document under `directory` (this phase's own directory by default), with
    nothing removed."""
    return sorted(directory.glob(_DOCUMENT_GLOB))


def _scanned_paths(directory: Path = _PHASE_TWENTY_FOUR_DIR) -> list[Path]:
    """Every `24-*.md` document under `directory` (this phase's own directory by default), outside
    `_EXCLUDED_DOCUMENTS`."""
    return [path for path in _globbed_paths(directory) if path.name not in _EXCLUDED_DOCUMENTS]


def _unreached(expected: tuple[str, ...], directory: Path) -> list[str]:
    """The names in `expected` that `_scanned_paths(directory)` does not return, in declared order.

    The scanner is looked up by name at call time, so the reach check observes whatever scanner
    the module carries, over the directory it is given."""
    reached = {path.name for path in _scanned_paths(directory)}
    return [name for name in expected if name not in reached]


def _directory_holding(directory: Path, names: tuple[str, ...]) -> None:
    """Write one empty file under `directory` for each of `names`."""
    for name in names:
        (directory / name).write_bytes(b"")


def _raw_byte_offences(data: bytes) -> list[str]:
    """One entry per kind among CR, NUL, U+2028 and U+2029 present in `data`, in that order."""
    return [kind for kind, sequence in _RAW_BYTE_KINDS if sequence in data]


# ---------------------------------------------------------------------------------------------
# The gate
# ---------------------------------------------------------------------------------------------


def test_no_phase_twenty_four_document_invokes_an_unbound_interpreter() -> None:
    """T-24-18: no Phase 24 plan, context, research, RED or record document instructs a reader to
    run an unbound interpreter or the bare test-runner console script.

    A clean result here is only meaningful beside
    `test_the_bare_runner_sweep_fires_on_an_injected_line`, which proves the same `_offenders`
    function can report. The failure message names the file, the line number and the offending
    line, so a future offender is fixable without re-deriving the scan.
    """
    paths = _scanned_paths()
    assert paths, "the scan surface derivation found nothing -- this gate would pass vacuously"

    offenders: list[str] = []
    for path in paths:
        for number, line in _offenders(path.read_text(encoding="utf-8")):
            offenders.append(f"{path.name}:{number}: {line}")
    assert offenders == [], "unbound interpreter or bare-runner invocation(s) found:\n" + "\n".join(
        offenders
    )


def test_the_phase_twenty_four_sweep_carries_no_exclusion() -> None:
    """The exclusion set is empty, and the scanned set is the globbed set with nothing removed.
    Adding an exemption moves this assertion; it cannot be done silently. The response to a future
    offender is to fix the document, never to exempt it."""
    assert len(_EXCLUDED_DOCUMENTS) == 0, sorted(_EXCLUDED_DOCUMENTS)
    globbed = _globbed_paths()
    assert globbed, "the glob found nothing -- the equality below would hold vacuously"
    assert _scanned_paths() == globbed


def test_every_phase_twenty_four_plan_is_reached_by_the_scanner() -> None:
    """The scan surface must actually contain all eight plans (24-01..24-08)."""
    assert len(_EXPECTED_PLAN_FILES) == 8
    missing = _unreached(_EXPECTED_PLAN_FILES, _PHASE_TWENTY_FOUR_DIR)
    assert missing == [], f"plans not reached by the scanner: {missing}"


def test_the_scanner_reach_check_fires_on_a_withheld_plan(tmp_path: Path) -> None:
    """Non-vacuity for the plan reach test: `_unreached` over a directory holding every declared
    plan reports nothing, and over the same directory missing one plan reports exactly that plan.
    An input-ignoring scanner fails this leg."""
    withheld = "24-03-PLAN.md"
    assert withheld in _EXPECTED_PLAN_FILES
    _directory_holding(tmp_path, _EXPECTED_PLAN_FILES)
    assert _unreached(_EXPECTED_PLAN_FILES, tmp_path) == []
    (tmp_path / withheld).unlink()
    assert _unreached(_EXPECTED_PLAN_FILES, tmp_path) == [withheld]


def test_the_bare_runner_sweep_fires_on_an_injected_line() -> None:
    """The non-vacuity leg, mandatory. Both detector routes are exercised: an unbound interpreter
    with a module flag, and the test-runner console script opening a command as its first word,
    each injected into an in-memory copy of `24-CONTEXT.md`. No committed document is edited.

    Every synthetic offender is joined from fragments at test time, so this file's own source
    never carries the offending shape contiguously -- this file is itself on
    `test_demo1a_phase_governance.py`'s scanned surface.
    """
    interpreter_word = "py" + "thon"
    module_flag = "-" + "m"
    runner_word = "py" + "test"

    document = _PHASE_TWENTY_FOUR_DIR / "24-CONTEXT.md"
    original = document.read_text(encoding="utf-8").rstrip("\n")
    assert _offenders(original) == []
    line_count = len(original.splitlines())

    injected_interpreter = f"{interpreter_word} {module_flag} {runner_word} -q tests"
    copy_one = original + "\n" + injected_interpreter + "\n"
    assert _offenders(copy_one) == [(line_count + 1, injected_interpreter)]

    injected_runner = f"{runner_word} tests/test_demo1a_target_resolution.py"
    copy_two = original + "\n\n" + injected_runner + "\n"
    assert _offenders(copy_two) == [(line_count + 2, injected_runner)]


def test_the_bound_interpreter_is_not_flagged() -> None:
    """The other side of the non-vacuity argument: the sweep must not be refusing everything. The
    repository-relative bound spelling every Phase 24 document uses is not an offender."""
    runner_word = "py" + "test"
    bound = f"./.venv/Scripts/python.exe -m {runner_word} -q -p tests.aa4_suite_netblock tests"
    assert _offenders(bound) == [], bound

    prose = "The resolver reaches subprocess only through demo1a_git_reader's own allowlist."
    assert _offenders(prose) == []


def test_no_phase_twenty_four_document_carries_a_carriage_return_or_a_raw_separator() -> None:
    """No `24-*.md` carries a CR, NUL, U+2028 or U+2029 byte sequence, read from raw bytes (a
    text-mode read would translate a CR away). See the module docstring's first stated limit: this
    proves the working copy clean, not the check checkout-independent."""
    paths = _globbed_paths()
    assert paths, "the glob found nothing -- this gate would pass vacuously"
    offences = {
        path.name: found for path in paths if (found := _raw_byte_offences(path.read_bytes()))
    }
    assert offences == {}, offences


def test_the_raw_byte_check_fires_on_a_planted_carriage_return() -> None:
    """Non-vacuity for the raw-byte check: clean in-memory bytes report nothing, and each of the
    four kinds planted into an in-memory copy of `24-CONTEXT.md` is reported, alone, by name."""
    clean = (_PHASE_TWENTY_FOUR_DIR / "24-CONTEXT.md").read_bytes()
    assert _raw_byte_offences(clean) == []
    for kind, sequence in _RAW_BYTE_KINDS:
        planted = clean + b"planted" + sequence + b"line\n"
        assert _raw_byte_offences(planted) == [kind], kind
