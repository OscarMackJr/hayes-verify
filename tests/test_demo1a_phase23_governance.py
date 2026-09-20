"""T-1-28, D23-23: the interpreter-binding and raw-byte sweep over Phase 23's own `23-*.md`
documents.

CLAUDE.md § Environment invariants records the hazard as measured, not hypothetical: a sibling
worktree at `C:\\temp\\standars\\hayes-aa4-runtime-promotion\\src` shadows `hayes_verify` on the
system interpreter, so an unbound interpreter silently analyses and tests the **wrong repository**.

`tests/test_demo1a_*.py` and `src/hayes_verify/demo1a_*.py` are already reached by
`tests/test_demo1a_phase_governance.py`'s own sweep. This file's scope is narrower and
complementary: only the `23-*.md` documents under this phase's own directory, which no prior sweep
reaches.

**The detectors are imported, never reimplemented.** `_line_has_offending_interpreter` and
`_line_has_offending_runner` come from `test_demo0_phase_governance` by basename, the precedent
`tests/test_demo1a_phase22_governance.py` follows. A second regex written here would drift from
the shared one, and the drift would always be in the direction of passing.

**This file supersedes 23-01-PLAN.md override 33** (the bound one-liner run by hand after writing
any `23-*.md`) as the standing gate. The one-liner stays a named command, and plans 23-07 and 23-08
still run it in their acceptance criteria after writing any `23-*.md`.

**The exclusion set is empty**, and `test_the_phase_twenty_three_sweep_carries_no_exclusion`
asserts that it is. The response to a future offender in a Phase 23 document is to fix the
document, not to exempt it.

**The reach legs observe the scanner (the Phase 22 IN-06 lesson).** Both reach-check legs run
`_unreached` over a constructed directory, so a scanner that ignored its input would fail them;
subtracting a name from the real scan result would not. **The raw-byte check** asserts no
`23-*.md` carries a carriage return, a NUL, or a raw U+2028 or U+2029 separator (the editing tools
inserted raw separators into Phase 22 documents; 22-12 deviation 2).

**Stated limits.** The declared sets name the eight Phase 23 plans and the fourteen records
present when plan 23-08's Task 3 ran, the widening that task performed: the four records of plan
23-01's Task 3, plus the review packet, the checkpoint record, the ruling outcome and
`23-01-SUMMARY.md`..`23-07-SUMMARY.md`. The limit moves rather than closing -- `23-08-SUMMARY.md`
is written after this task by the plan that widened the set, and any later verification, security,
validation, patterns or UAT record of this phase is likewise swept by the glob but not declared
here. The legs observe the scanner over a constructed directory, not the phase directory itself.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_phase23_governance.py
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

from test_demo0_phase_governance import (
    _line_has_offending_interpreter,
    _line_has_offending_runner,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_PHASE_TWENTY_THREE_DIR: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "23-supported-control-profile-its-approval-gate"
)

_DOCUMENT_GLOB: Final[str] = "23-*.md"

# Deliberately empty, for the reason argued in the module docstring, and asserted empty by
# `test_the_phase_twenty_three_sweep_carries_no_exclusion`.
_EXCLUDED_DOCUMENTS: Final[frozenset[str]] = frozenset()

# The eight plans this phase ships (23-01..23-08), declared independently of the glob, so a plan
# that stopped being reached by the scanner is visible rather than silently absent from both sides.
_EXPECTED_PLAN_FILES: Final[tuple[str, ...]] = tuple(
    f"23-{number:02d}-PLAN.md" for number in range(1, 9)
)

# The fourteen non-plan record documents present when plan 23-08's Task 3 ran: the four of plan
# 23-01's Task 3, the review packet, the committed checkpoint record, the ruling outcome, and the
# seven plan SUMMARYs 23-01..23-07. Limit: a document created after this task -- `23-08-SUMMARY.md`
# and any later verification, security, validation, patterns or UAT record -- is swept by the glob
# but not declared here.
_EXPECTED_RECORD_DOCUMENTS: Final[tuple[str, ...]] = (
    "23-CONTEXT.md",
    "23-DISCUSSION-LOG.md",
    "23-RESEARCH.md",
    "23-RED-OBSERVATIONS.md",
    "23-REVIEW-PACKET.md",
    "23-CHECKPOINT-PROFILE-REVIEW.md",
    "23-RULING-OUTCOME.md",
    *(f"23-{number:02d}-SUMMARY.md" for number in range(1, 8)),
)

# The four raw byte sequences no Phase 23 document may carry, written as escapes: carriage return,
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


def _globbed_paths(directory: Path = _PHASE_TWENTY_THREE_DIR) -> list[Path]:
    """Every `23-*.md` document under `directory` (this phase's own directory by default), with
    nothing removed."""
    return sorted(directory.glob(_DOCUMENT_GLOB))


def _scanned_paths(directory: Path = _PHASE_TWENTY_THREE_DIR) -> list[Path]:
    """Every `23-*.md` document under `directory` (this phase's own directory by default), outside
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


def test_no_phase_twenty_three_document_invokes_a_bare_python() -> None:
    """T-23-06: no Phase 23 plan, context, research, RED or record document instructs a reader to
    run an unbound interpreter or the bare test-runner console script.

    A clean result here is only meaningful beside
    `test_the_bare_python_sweep_fires_on_an_injected_line`, which proves the same `_offenders`
    function can report.
    """
    paths = _scanned_paths()
    assert paths, "the scan surface derivation found nothing -- this gate would pass vacuously"

    offenders: list[str] = []
    for path in paths:
        for number, line in _offenders(path.read_text(encoding="utf-8")):
            offenders.append(f"{path.name}:{number}: {line}")
    assert offenders == [], "unbound interpreter invocation(s) found:\n" + "\n".join(offenders)


def test_the_phase_twenty_three_sweep_carries_no_exclusion() -> None:
    """D23-23: the exclusion set is empty, and the scanned set is the globbed set with nothing
    removed. Adding an exemption moves this assertion; it cannot be done silently."""
    assert len(_EXCLUDED_DOCUMENTS) == 0, sorted(_EXCLUDED_DOCUMENTS)
    globbed = _globbed_paths()
    assert globbed, "the glob found nothing -- the equality below would hold vacuously"
    assert _scanned_paths() == globbed


def test_every_phase_twenty_three_plan_is_reached_by_the_scanner() -> None:
    """T-23-07: the scan surface must actually contain all eight plans (23-01..23-08)."""
    assert len(_EXPECTED_PLAN_FILES) == 8
    missing = _unreached(_EXPECTED_PLAN_FILES, _PHASE_TWENTY_THREE_DIR)
    assert missing == [], f"plans not reached by the scanner: {missing}"


def test_every_phase_twenty_three_record_document_is_reached_by_the_scanner() -> None:
    """T-23-07: the scan surface must contain the fourteen record documents present at plan
    23-08's Task 3, declared independently of the glob and disjoint from the plans."""
    assert len(_EXPECTED_RECORD_DOCUMENTS) == 14
    assert set(_EXPECTED_RECORD_DOCUMENTS).isdisjoint(_EXPECTED_PLAN_FILES)
    missing = _unreached(_EXPECTED_RECORD_DOCUMENTS, _PHASE_TWENTY_THREE_DIR)
    assert missing == [], f"records not reached by the scanner: {missing}"


def test_the_scanner_reach_check_fires_on_a_withheld_plan(tmp_path: Path) -> None:
    """Non-vacuity for the plan reach test: `_unreached` over a directory holding every declared
    document reports nothing, and over the same directory missing one plan reports exactly that
    plan. An input-ignoring scanner fails this leg."""
    withheld = "23-03-PLAN.md"
    assert withheld in _EXPECTED_PLAN_FILES
    _directory_holding(tmp_path, _EXPECTED_PLAN_FILES + _EXPECTED_RECORD_DOCUMENTS)
    assert _unreached(_EXPECTED_PLAN_FILES, tmp_path) == []
    (tmp_path / withheld).unlink()
    assert _unreached(_EXPECTED_PLAN_FILES, tmp_path) == [withheld]


def test_the_scanner_reach_check_fires_on_a_record_renamed_out_of_the_glob(
    tmp_path: Path,
) -> None:
    """Non-vacuity for the record reach test, for a record renamed out of the `23-*.md` glob:
    over a directory holding every declared document `_unreached` reports nothing, and after
    `23-CONTEXT.md` is renamed to `CONTEXT.md` -- the file still present -- it reports exactly
    `23-CONTEXT.md`."""
    renamed = "23-CONTEXT.md"
    assert renamed in _EXPECTED_RECORD_DOCUMENTS
    _directory_holding(tmp_path, _EXPECTED_PLAN_FILES + _EXPECTED_RECORD_DOCUMENTS)
    assert _unreached(_EXPECTED_RECORD_DOCUMENTS, tmp_path) == []
    (tmp_path / renamed).rename(tmp_path / "CONTEXT.md")
    assert (tmp_path / "CONTEXT.md").is_file()
    assert _unreached(_EXPECTED_RECORD_DOCUMENTS, tmp_path) == [renamed]


def test_the_bare_python_sweep_fires_on_an_injected_line() -> None:
    """The non-vacuity leg, mandatory. Both detector routes are exercised: an unbound interpreter
    with a module flag, and the test-runner console script opening a command as its first word,
    each injected into an in-memory copy of `23-CONTEXT.md`. No committed document is edited.

    Every synthetic offender is joined from fragments at test time, so this file's own source
    never carries the offending shape contiguously -- this file is itself on
    `test_demo1a_phase_governance.py`'s scanned surface.
    """
    interpreter_word = "py" + "thon"
    module_flag = "-" + "m"
    runner_word = "py" + "test"

    document = _PHASE_TWENTY_THREE_DIR / "23-CONTEXT.md"
    original = document.read_text(encoding="utf-8").rstrip("\n")
    assert _offenders(original) == []
    line_count = len(original.splitlines())

    injected_interpreter = f"{interpreter_word} {module_flag} {runner_word} -q tests"
    copy_one = original + "\n" + injected_interpreter + "\n"
    assert _offenders(copy_one) == [(line_count + 1, injected_interpreter)]

    injected_runner = f"{runner_word} tests/test_demo1a_profile_conditions.py"
    copy_two = original + "\n\n" + injected_runner + "\n"
    assert _offenders(copy_two) == [(line_count + 2, injected_runner)]


def test_the_bound_interpreter_is_not_flagged() -> None:
    """The other side of the non-vacuity argument: the sweep must not be refusing everything.
    The repository-relative bound spelling every Phase 23 document uses is not an offender."""
    runner_word = "py" + "test"
    bound = f"./.venv/Scripts/python.exe -m {runner_word} -q -p tests.aa4_suite_netblock tests"
    assert _offenders(bound) == [], bound

    prose = "The condition map is pure, and the membership rule reads only the map."
    assert _offenders(prose) == []


def test_no_phase_twenty_three_document_carries_a_carriage_return_or_a_raw_separator() -> None:
    """T-23-07, D23-23: no `23-*.md` carries a CR, NUL, U+2028 or U+2029 byte sequence, read from
    raw bytes (a text-mode read would translate a CR away)."""
    paths = _globbed_paths()
    assert paths, "the glob found nothing -- this gate would pass vacuously"
    offences = {
        path.name: found for path in paths if (found := _raw_byte_offences(path.read_bytes()))
    }
    assert offences == {}, offences


def test_the_raw_byte_check_fires_on_a_planted_carriage_return() -> None:
    """Non-vacuity for the raw-byte check: clean in-memory bytes report nothing, and each of the
    four kinds planted into an in-memory copy of `23-CONTEXT.md` is reported, alone, by name."""
    clean = (_PHASE_TWENTY_THREE_DIR / "23-CONTEXT.md").read_bytes()
    assert _raw_byte_offences(clean) == []
    for kind, sequence in _RAW_BYTE_KINDS:
        planted = clean + b"planted" + sequence + b"line\n"
        assert _raw_byte_offences(planted) == [kind], kind
