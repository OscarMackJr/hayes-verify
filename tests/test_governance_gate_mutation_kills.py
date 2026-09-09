"""The mutation harness `14-13-PLAN.md`'s `<the_lesson>` makes a standing gate rather than a
one-off review technique.

**What mutation testing proves that a passing suite does not.** A test that passes tells a reader
nothing about whether it enforces anything -- only that the code, as it stands today, happens to
satisfy it. Three consecutive gap-closure waves in this phase each shipped a control that passed
while enforcing nothing: a fence mask with zero negative spec cases (wave 12's own
`_FENCE_SPEC_CASES`), an "indented fence" leg indenting the wrong line so it could never fail
(GD-02), and a docstring claiming a regression pin that did not exist (GD-05). Every one of those
was caught only by asking, directly, which test notices when the code is deliberately broken. This
module makes that question executable and permanent: it applies a named mutant to a named
attribute of a named module, runs that module's own test suite in-process, and asserts a named
test fails with a named message substring. A mutant that survives is a finding about the
*controls*, never a reason to delete the mutant.

**This module imports the four gate modules it drives one-directionally; those modules still
import nothing from each other.** `tests/test_governance_coverage_phase_fourteen_checkpoint.py`
and `tests/test_governance_coverage_phase_fourteen_debt_closure.py` remain self-contained siblings
(neither imports the other -- a stated design property of both, unpinned by this harness's own
existence). `tests/test_aa4_evidence_contract.py` and `tests/test_aa4_live_runtime_purity.py`
likewise share no import. This module is the only one that imports all four, following the
precedent `tests/test_aa4_live_runtime_purity.py` already uses to import
`tests/test_aa4_launcher_purity.py` by bare module name (pytest's default "prepend" import mode
puts `tests/` on `sys.path`, so a sibling test module imports like any other).

**Why this is not GD-07's error.** GD-07's finding is that two *specifications*
(`_FENCE_SPEC_CASES` in the checkpoint and debt-closure modules) declared as independent were the
same table, so agreement between them was never corroboration. A mutation harness is a
*falsification driver*, not a specification: it makes no claim of independence from the modules it
drives, and its purpose is the opposite of the spec tables' -- not "does this match a sibling
declaration" but "does breaking this code make a named test fail." Declaring `_MUTANTS` once, in
this one module, and driving both gate modules' own already-declared, independently-written
controls through it, is corroboration in exactly the sense GD-07 found missing: the checkpoint
gate's and the debt-closure gate's controls are written by different authorship history, in
different modules, and this harness is the first thing that has ever asked both "what kills you"
in the same run.

**A mutant surviving is a finding about the controls, never a reason to delete the mutant.** If a
future edit makes a declared mutant survive, the correct response is to strengthen the control
that used to kill it -- restoring the row a `git blame` would show was deleted is itself a finding.
"""

from __future__ import annotations

import ast
import contextlib
import inspect
import re
from collections.abc import Callable
from dataclasses import dataclass
from types import ModuleType

import pytest
import test_aa4_evidence_contract as evidence_contract_gate
import test_aa4_live_runtime_purity as live_runtime_purity_gate
import test_governance_coverage_phase_fourteen_checkpoint as checkpoint_gate
import test_governance_coverage_phase_fourteen_debt_closure as debt_closure_gate

REPO_ROOT = checkpoint_gate.REPO_ROOT
LEDGER_PATH = REPO_ROOT / ".planning" / "phases" / "14-v1-0-debt-triage" / "14-MUTATION-LEDGER.md"


@contextlib.contextmanager
def apply_mutant(module: ModuleType, attribute: str, replacement: Callable):
    """Swap `module.attribute` for `replacement`, restoring the original in a `finally` -- so a
    mutant can never leak into the pytest session that collected these same modules by these same
    names (T-14-116). `getattr`/`setattr` on the module object mutate its own `__dict__`, which is
    exactly the namespace every function defined in that module resolves its globals against, so
    a function calling `attribute(...)` inside that module picks up the swapped value without
    needing to be re-defined or re-imported.
    """
    original = getattr(module, attribute)
    setattr(module, attribute, replacement)
    try:
        yield
    finally:
        setattr(module, attribute, original)


def run_module_tests(module: ModuleType) -> dict[str, str]:
    """Run every zero-parameter module-level `test_*` callable in `module`, in-process, and
    return a mapping of name to failure message for those that raised.

    In-process, not by nested pytest: `pyproject.toml` pins a fixed `--basetemp=.pytest-temp`
    shared by every process in this working directory, so a nested pytest session would collide
    with the live session's own `tmp_path` (the same hazard `_resolve_citation`'s own docstring
    in `tests/test_governance_coverage_phase_fourteen_debt_closure.py` already declines for the
    same reason).

    A parametrized test (a module-level `test_*` name whose underlying callable requires
    arguments -- pytest resolves those at collection time via `@pytest.mark.parametrize`, which
    this harness does not replicate) is skipped rather than treated as a pass or a failure: its
    signature is inspected first, and any callable with a required positional parameter is
    excluded. A `pytest.skip.Exception` raised by a callable that does take zero arguments is
    likewise treated as neither a pass nor a failure and excluded from the returned mapping, so
    `tests/test_governance_coverage_phase_fourteen_checkpoint.py::
    test_the_phase_fourteen_checkpoint_summary_is_present_once_it_exists` (which skips before
    `14-02-SUMMARY.md` exists) can never be mistaken for a kill.
    """
    fails: dict[str, str] = {}
    for name in dir(module):
        if not name.startswith("test_"):
            continue
        candidate = getattr(module, name)
        if not callable(candidate):
            continue
        try:
            signature = inspect.signature(candidate)
        except (TypeError, ValueError):
            continue
        requires_args = any(
            parameter.default is inspect.Parameter.empty
            and parameter.kind
            in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)
            for parameter in signature.parameters.values()
        )
        if requires_args:
            continue
        try:
            candidate()
        except pytest.skip.Exception:
            continue
        except AssertionError as exc:
            fails[name] = str(exc)
        except Exception as exc:  # noqa: BLE001 -- a non-AssertionError failure is still a kill
            fails[name] = f"{type(exc).__name__}: {exc}"
    return fails


# ---- Mutant replacement factories ---------------------------------------------------------------

def _fence_blind_mask(lines: list[str]) -> list[bool]:
    return [False] * len(lines)


def _make_lenient_closer_mask(open_re: re.Pattern[str]) -> Callable:
    """The closer accepts an info-string-shaped line of the same character -- violates the
    "closer must stay bare" rule both gates' own docstrings call load-bearing (GD-03).
    """

    def mask(lines: list[str]) -> list[bool]:
        result = [False] * len(lines)
        fence_char: str | None = None
        fence_len = 0
        for index, line in enumerate(lines):
            if fence_char is None:
                match = open_re.match(line.rstrip())
                if match:
                    run = match.group(1) or match.group(2)
                    fence_char, fence_len = run[0], len(run)
                    result[index] = True
                continue
            result[index] = True
            closer_match = open_re.match(line.strip())
            if closer_match:
                crun = closer_match.group(1) or closer_match.group(2)
                if crun and crun[0] == fence_char and len(crun) >= fence_len:
                    fence_char = None
                    fence_len = 0
        return result

    return mask


def _make_cross_character_closer_mask(open_re: re.Pattern[str]) -> Callable:
    """A run of the *other* fence character closes the fence too (GD-03, GD-07)."""

    def mask(lines: list[str]) -> list[bool]:
        result = [False] * len(lines)
        fence_char: str | None = None
        fence_len = 0
        for index, line in enumerate(lines):
            if fence_char is None:
                match = open_re.match(line.rstrip())
                if match:
                    run = match.group(1) or match.group(2)
                    fence_char, fence_len = run[0], len(run)
                    result[index] = True
                continue
            result[index] = True
            stripped = line.strip()
            if stripped and set(stripped) in ({"`"}, {"~"}) and len(stripped) >= fence_len:
                fence_char = None
                fence_len = 0
        return result

    return mask


_TWO_CHAR_OPEN_RE = re.compile(r"^ {0,3}(`{2,})[^`]*$|^ {0,3}(~{2,}).*$")


def _two_character_run_mask(lines: list[str]) -> list[bool]:
    """A two-character run opens (and closes) a fence -- CommonMark requires three or more
    (GD-07).
    """
    result = [False] * len(lines)
    fence_char: str | None = None
    fence_len = 0
    for index, line in enumerate(lines):
        if fence_char is None:
            match = _TWO_CHAR_OPEN_RE.match(line.rstrip())
            if match:
                run = match.group(1) or match.group(2)
                fence_char, fence_len = run[0], len(run)
                result[index] = True
            continue
        result[index] = True
        stripped = line.strip()
        if stripped and set(stripped) == {fence_char} and len(stripped) >= fence_len:
            fence_char = None
            fence_len = 0
    return result


_BACKTICK_INFO_OPEN_RE = re.compile(r"^ {0,3}(`{3,}).*$|^ {0,3}(~{3,}).*$")


def _backtick_in_info_string_mask(lines: list[str]) -> list[bool]:
    """A backtick opener's own info string may itself contain a backtick -- CommonMark forbids
    this (GD-07).
    """
    result = [False] * len(lines)
    fence_char: str | None = None
    fence_len = 0
    for index, line in enumerate(lines):
        if fence_char is None:
            match = _BACKTICK_INFO_OPEN_RE.match(line.rstrip())
            if match:
                run = match.group(1) or match.group(2)
                fence_char, fence_len = run[0], len(run)
                result[index] = True
            continue
        result[index] = True
        stripped = line.strip()
        if stripped and set(stripped) == {fence_char} and len(stripped) >= fence_len:
            fence_char = None
            fence_len = 0
    return result


_UNBOUNDED_OPEN_RE = re.compile(r"^\s*(`{3,})[^`]*$|^\s*(~{3,}).*$")


def _unbounded_opener_indent_mask(lines: list[str]) -> list[bool]:
    """The opener accepts any indentation, not just CommonMark's 0-3-space bound (GD-06)."""
    result = [False] * len(lines)
    fence_char: str | None = None
    fence_len = 0
    for index, line in enumerate(lines):
        if fence_char is None:
            match = _UNBOUNDED_OPEN_RE.match(line.rstrip())
            if match:
                run = match.group(1) or match.group(2)
                fence_char, fence_len = run[0], len(run)
                result[index] = True
            continue
        result[index] = True
        stripped = line.strip()
        if stripped and set(stripped) == {fence_char} and len(stripped) >= fence_len:
            fence_char = None
            fence_len = 0
    return result


def _unbounded_marker_re(marker: str) -> re.Pattern[str]:
    """The marker regex drops its 0-3-space bound entirely -- any leading whitespace is accepted,
    reproducing the pre-GD-01 unbounded acceptance (GD-01, M-07).
    """
    return re.compile(rf"^\s*{re.escape(marker)}(?![A-Za-z0-9_])")


def _drop_node_level_import_targets(source_text: str, **_ignored) -> set[str]:
    """`_import_targets` reverted to ignoring `ast.ImportFrom.level` entirely -- the pre-GD-04
    shape, measured in `14-13-PLAN.md`'s `<measured_facts>` item 1 to miss every relative-import
    form (M-08).
    """
    tree = ast.parse(source_text)
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                targets.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            targets.add(node.module)
            for alias in node.names:
                if alias.name != "*":
                    targets.add(f"{node.module}.{alias.name}")
    return targets


# ---- The registry ---------------------------------------------------------------------------


@dataclass(frozen=True)
class MutantTarget:
    module: ModuleType
    attribute: str
    replacement: Callable
    killer_test: str
    message_substring: str


@dataclass(frozen=True)
class Mutant:
    mutant_id: str
    name: str
    targets: tuple[MutantTarget, ...]


_SPEC_CASE_TEST = "test_the_fence_mask_conforms_to_the_declared_specification"
_CROSS_CHAR_SUBSTRING = (
    "fence mask spec case 'closer_of_the_other_character_does_not_close' did not conform"
)
_BACKTICK_INFO_SUBSTRING = (
    "fence mask spec case 'backtick_in_a_backtick_info_string_is_not_an_opener' did not conform"
)

_MUTANTS: tuple[Mutant, ...] = (
    Mutant(
        "M-01",
        "fence_blind",
        (
            MutantTarget(
                checkpoint_gate,
                "_fenced_line_mask",
                _fence_blind_mask,
                _SPEC_CASE_TEST,
                "fence mask spec case 'bare_backtick' did not conform",
            ),
            MutantTarget(
                debt_closure_gate,
                "_fenced_line_mask",
                _fence_blind_mask,
                _SPEC_CASE_TEST,
                "fence mask spec case 'bare_backtick' did not conform",
            ),
        ),
    ),
    Mutant(
        "M-02",
        "lenient_closer",
        (
            MutantTarget(
                checkpoint_gate,
                "_fenced_line_mask",
                _make_lenient_closer_mask(checkpoint_gate._FENCE_OPEN_RE),
                _SPEC_CASE_TEST,
                "fence mask spec case 'info_string_line_does_not_close_a_fence' did not conform",
            ),
            MutantTarget(
                debt_closure_gate,
                "_fenced_line_mask",
                _make_lenient_closer_mask(debt_closure_gate._FENCE_OPEN_RE),
                _SPEC_CASE_TEST,
                "fence mask spec case 'info_string_line_does_not_close_a_fence' did not conform",
            ),
        ),
    ),
    Mutant(
        "M-03",
        "cross_character_closer",
        (
            MutantTarget(
                checkpoint_gate,
                "_fenced_line_mask",
                _make_cross_character_closer_mask(checkpoint_gate._FENCE_OPEN_RE),
                _SPEC_CASE_TEST,
                _CROSS_CHAR_SUBSTRING,
            ),
            MutantTarget(
                debt_closure_gate,
                "_fenced_line_mask",
                _make_cross_character_closer_mask(debt_closure_gate._FENCE_OPEN_RE),
                _SPEC_CASE_TEST,
                _CROSS_CHAR_SUBSTRING,
            ),
        ),
    ),
    Mutant(
        "M-04",
        "two_character_run",
        (
            MutantTarget(
                checkpoint_gate,
                "_fenced_line_mask",
                _two_character_run_mask,
                _SPEC_CASE_TEST,
                "fence mask spec case 'two_backticks_are_not_a_fence' did not conform",
            ),
            MutantTarget(
                debt_closure_gate,
                "_fenced_line_mask",
                _two_character_run_mask,
                _SPEC_CASE_TEST,
                "fence mask spec case 'two_backticks_are_not_a_fence' did not conform",
            ),
        ),
    ),
    Mutant(
        "M-05",
        "backtick_in_info_string",
        (
            MutantTarget(
                checkpoint_gate,
                "_fenced_line_mask",
                _backtick_in_info_string_mask,
                _SPEC_CASE_TEST,
                _BACKTICK_INFO_SUBSTRING,
            ),
            MutantTarget(
                debt_closure_gate,
                "_fenced_line_mask",
                _backtick_in_info_string_mask,
                _SPEC_CASE_TEST,
                _BACKTICK_INFO_SUBSTRING,
            ),
        ),
    ),
    Mutant(
        "M-06",
        "unbounded_opener_indent",
        (
            MutantTarget(
                checkpoint_gate,
                "_fenced_line_mask",
                _unbounded_opener_indent_mask,
                _SPEC_CASE_TEST,
                "fence mask spec case 'four_space_indent_is_code_not_a_fence' did not conform",
            ),
            MutantTarget(
                debt_closure_gate,
                "_fenced_line_mask",
                _unbounded_opener_indent_mask,
                _SPEC_CASE_TEST,
                "fence mask spec case 'four_space_indent_is_code_not_a_fence' did not conform",
            ),
        ),
    ),
    Mutant(
        "M-07",
        "unbounded_marker_scan",
        (
            MutantTarget(
                checkpoint_gate,
                "_marker_line_re",
                _unbounded_marker_re,
                "test_the_marker_scan_declines_an_indented_code_block",
                "unbounded_marker_scan",
            ),
        ),
    ),
    Mutant(
        "M-08",
        "drop_node_level",
        (
            MutantTarget(
                evidence_contract_gate,
                "_import_targets",
                _drop_node_level_import_targets,
                "test_the_import_target_extractor_resolves_relative_imports",
                "a relative import form escaped resolution",
            ),
            MutantTarget(
                live_runtime_purity_gate,
                "_import_targets",
                _drop_node_level_import_targets,
                "test_the_import_target_extractor_resolves_relative_imports",
                "a relative import form escaped resolution",
            ),
        ),
    ),
)

_ALL_TARGET_MODULES: tuple[ModuleType, ...] = (
    checkpoint_gate,
    debt_closure_gate,
    evidence_contract_gate,
    live_runtime_purity_gate,
)


# ---- Tests --------------------------------------------------------------------------------------


def test_every_declared_mutant_is_killed_by_its_named_control() -> None:
    """For each declared mutant, for each of its targets: apply the mutant, run the target
    module's suite, and assert the named killer is among the failures **and** that its message
    contains the declared substring. A survivor -- either the named test not failing at all, or
    failing without the declared substring -- fails this test, naming the mutant, the module, the
    expected killer, and what actually happened, so a regression says which control stopped
    enforcing.
    """
    problems: list[str] = []
    for mutant in _MUTANTS:
        for target in mutant.targets:
            with apply_mutant(target.module, target.attribute, target.replacement):
                fails = run_module_tests(target.module)
            actual_message = fails.get(target.killer_test)
            if actual_message is None:
                problems.append(
                    f"{mutant.mutant_id} ({mutant.name}) survived in {target.module.__name__}: "
                    f"named killer {target.killer_test!r} did not fail"
                )
                continue
            if target.message_substring not in actual_message:
                problems.append(
                    f"{mutant.mutant_id} ({mutant.name}) in {target.module.__name__}: "
                    f"{target.killer_test!r} failed but its message did not contain "
                    f"{target.message_substring!r} -- got: {actual_message!r}"
                )
    assert not problems, "\n".join(problems)


def test_the_mutation_harness_is_not_vacuous_and_restores_every_module() -> None:
    """The mandatory control (T-14-117): without this, a harness that reported failure
    unconditionally, or one that leaked a mutant into the session, would satisfy the test above.

    Asserts the unmutated baseline is fully green for every targeted module both before and after
    the full sweep, and that every mutated attribute is byte-identical (by `is`, since these are
    functions/patterns, not strings) to its original afterwards -- T-14-116's own named check.
    """
    baseline_before = {module: run_module_tests(module) for module in _ALL_TARGET_MODULES}
    for module, fails in baseline_before.items():
        assert not fails, (
            f"unmutated baseline is not green before the sweep in {module.__name__}: {fails}"
        )

    originals = {
        (mutant.mutant_id, target.module, target.attribute): getattr(
            target.module, target.attribute
        )
        for mutant in _MUTANTS
        for target in mutant.targets
    }

    for mutant in _MUTANTS:
        for target in mutant.targets:
            with apply_mutant(target.module, target.attribute, target.replacement):
                run_module_tests(target.module)
            restored = getattr(target.module, target.attribute)
            expected = originals[(mutant.mutant_id, target.module, target.attribute)]
            assert restored is expected, (
                f"{mutant.mutant_id}: {target.module.__name__}.{target.attribute} was not "
                f"restored to its original object after apply_mutant's context exited"
            )

    baseline_after = {module: run_module_tests(module) for module in _ALL_TARGET_MODULES}
    for module, fails in baseline_after.items():
        assert not fails, (
            f"unmutated baseline is not green after the sweep in {module.__name__}: {fails}"
        )


def _ledger_rows() -> tuple[tuple[str, str], ...]:
    """Parse `14-MUTATION-LEDGER.md`'s table into `(id, mutant_name)` pairs. Raises a named
    `AssertionError` naming the path if the ledger is missing, in the shape
    `_closure_document_text`'s GC-04 guard uses -- never a bare `FileNotFoundError`.
    """
    assert LEDGER_PATH.is_file(), f"mutation ledger not found: {LEDGER_PATH}"
    text = LEDGER_PATH.read_text(encoding="utf-8")
    rows = re.findall(r"^\| (M-\d\d) \| ([^|]+) \|", text, re.MULTILINE)
    return tuple((row_id, name.strip()) for row_id, name in rows)


def test_the_mutation_kill_ledger_matches_the_registry() -> None:
    """Parses `14-MUTATION-LEDGER.md`'s table and asserts its ID and mutant-name set equals
    `_MUTANTS`', so the document cannot drift from the code.
    """
    ledger_rows = _ledger_rows()
    ledger_ids = {row_id for row_id, _name in ledger_rows}
    ledger_names = {name for _id, name in ledger_rows}
    registry_ids = {mutant.mutant_id for mutant in _MUTANTS}
    registry_names = {mutant.name for mutant in _MUTANTS}
    assert ledger_ids == registry_ids, (
        f"ledger ID set {ledger_ids} does not match _MUTANTS' ID set {registry_ids}"
    )
    assert ledger_names == registry_names, (
        f"ledger mutant-name set {ledger_names} does not match _MUTANTS' name set {registry_names}"
    )
    assert len(ledger_rows) == len(_MUTANTS), (
        f"ledger has {len(ledger_rows)} rows, _MUTANTS has {len(_MUTANTS)} entries -- a "
        f"duplicate or missing row"
    )
