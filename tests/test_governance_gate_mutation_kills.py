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


def _module_level_test_names(module: ModuleType) -> list[str]:
    return [
        name
        for name in dir(module)
        if name.startswith("test_") and callable(getattr(module, name))
    ]


def _requires_positional_args(candidate: Callable) -> bool:
    try:
        signature = inspect.signature(candidate)
    except (TypeError, ValueError):
        return True
    return any(
        parameter.default is inspect.Parameter.empty
        and parameter.kind
        in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)
        for parameter in signature.parameters.values()
    )


def _module_level_zero_arg_tests(module: ModuleType) -> list[tuple[str, Callable]]:
    """Every module-level `test_*` callable in `module` whose signature takes zero required
    positional arguments -- the subset `run_module_tests` actually runs. Shared with
    `excluded_parametrized_test_names` (GE-08) so the two can never disagree about which names
    were considered.
    """
    return [
        (name, getattr(module, name))
        for name in _module_level_test_names(module)
        if not _requires_positional_args(getattr(module, name))
    ]


def excluded_parametrized_test_names(module: ModuleType) -> list[str]:
    """GE-08's repair: the names `run_module_tests` excludes because their signature requires a
    positional argument (a parametrized test pytest resolves via `@pytest.mark.parametrize`,
    which this in-process harness does not replicate) -- so a caller can state the bound the
    baseline-green assertion actually checks, rather than overclaiming "every targeted module".
    """
    included = {name for name, _candidate in _module_level_zero_arg_tests(module)}
    return [name for name in _module_level_test_names(module) if name not in included]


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
    for name, candidate in _module_level_zero_arg_tests(module):
        try:
            candidate()
        except pytest.skip.Exception:
            continue
        except AssertionError as exc:
            fails[name] = str(exc)
        except BaseException as exc:  # noqa: BLE001 -- pytest's own outcomes derive from
            # BaseException, not Exception (GE-04): a bare `except Exception` here would let a
            # pytest.fail(...) or a `pytest.raises(...)` block that did not raise (both raise
            # subclasses of _pytest.outcomes.OutcomeException, which derives from BaseException,
            # not Exception -- measured: `issubclass(pytest.fail.Exception, Exception)` is
            # `False`) propagate straight out of this function, aborting the whole sweep silently
            # with every later mutant never evaluated. Catching BaseException here is required
            # because of that, not merely permissive.
            fails[name] = f"{type(exc).__name__}: {exc}"
    return fails


# ---- Mutant replacement factories ---------------------------------------------------------------

def _fence_blind_mask(lines: list[str]) -> list[bool]:
    return [False] * len(lines)


# GE-01-neutral closer, shared by every mutant below that does NOT intend to mutate the closer's
# own indentation bound: 0-3 leading spaces, a bare run of the same fence character, nothing
# else. Measured (Task 4): before this shared helper existed, M-02..M-06 each closed on a bare
# `line.strip()` -- the pre-GE-01 shape -- which meant every one of them ALSO broke the two new
# closer spec cases as an unintended side effect, defeating each mutant's "sole named killer"
# claim. Using this helper isolates each mutant back to its own single dimension.
def _bounded_closer_run(line: str, fence_char: str, fence_len: int) -> bool:
    match = checkpoint_gate._FENCE_CLOSE_RE.match(line.rstrip())
    return bool(match and match.group(1)[0] == fence_char and len(match.group(1)) >= fence_len)


def _make_lenient_closer_mask(open_re: re.Pattern[str]) -> Callable:
    """The closer accepts an info-string-shaped line of the same character -- violates the
    "closer must stay bare" rule both gates' own docstrings call load-bearing (GD-03). Bounded to
    0-3 leading spaces (matched on `rstrip()`), same as the real closer, so this mutant stays
    isolated to the info-string dimension alone.
    """
    lenient_close_re = re.compile(r"^ {0,3}(`{3,}|~{3,})")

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
            closer_match = lenient_close_re.match(line.rstrip())
            if closer_match:
                crun = closer_match.group(1)
                if crun[0] == fence_char and len(crun) >= fence_len:
                    fence_char = None
                    fence_len = 0
        return result

    return mask


def _make_cross_character_closer_mask(open_re: re.Pattern[str]) -> Callable:
    """A run of the *other* fence character closes the fence too (GD-03, GD-07). Bounded to 0-3
    leading spaces, same as the real closer, so this mutant stays isolated to the
    cross-character dimension alone.
    """
    cross_close_re = re.compile(r"^ {0,3}(`{3,}|~{3,})[ \t]*$")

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
            closer_match = cross_close_re.match(line.rstrip())
            if closer_match and len(closer_match.group(1)) >= fence_len:
                fence_char = None
                fence_len = 0
        return result

    return mask


_TWO_CHAR_OPEN_RE = re.compile(r"^ {0,3}(`{2,})[^`]*$|^ {0,3}(~{2,}).*$")
_TWO_CHAR_CLOSE_RE = re.compile(r"^ {0,3}(`{2,}|~{2,})[ \t]*$")


def _two_character_run_mask(lines: list[str]) -> list[bool]:
    """A two-character run opens (and closes) a fence -- CommonMark requires three or more
    (GD-07). Bounded to 0-3 leading spaces on both sides, so this mutant stays isolated to the
    character-count dimension alone.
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
        closer_match = _TWO_CHAR_CLOSE_RE.match(line.rstrip())
        if closer_match and closer_match.group(1)[0] == fence_char and (
            len(closer_match.group(1)) >= fence_len
        ):
            fence_char = None
            fence_len = 0
    return result


_BACKTICK_INFO_OPEN_RE = re.compile(r"^ {0,3}(`{3,}).*$|^ {0,3}(~{3,}).*$")


def _backtick_in_info_string_mask(lines: list[str]) -> list[bool]:
    """A backtick opener's own info string may itself contain a backtick -- CommonMark forbids
    this (GD-07). Its closer uses the real, bounded closer -- this mutant is isolated to the
    opener's info-string dimension alone.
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
        if _bounded_closer_run(line, fence_char, fence_len):
            fence_char = None
            fence_len = 0
    return result


_UNBOUNDED_OPEN_RE = re.compile(r"^\s*(`{3,})[^`]*$|^\s*(~{3,}).*$")


def _unbounded_opener_indent_mask(lines: list[str]) -> list[bool]:
    """The opener accepts any indentation, not just CommonMark's 0-3-space bound (GD-06). Its
    closer uses the real, bounded closer -- this mutant is isolated to the opener's own
    indentation dimension alone (distinct from M-09, which isolates the CLOSER's).
    """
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
        if _bounded_closer_run(line, fence_char, fence_len):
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


def _make_unbounded_closer_mask(open_re: re.Pattern[str]) -> Callable:
    """M-09 (`unbounded_closer_indent`): today's shipped, pre-GE-01 closer algorithm -- the
    closer's own bound is removed, matched on `line.strip()` instead of `_FENCE_CLOSE_RE` on
    `line.rstrip()`. Reintroduces GE-01, the fourth consecutive recurrence this phase's own
    fifth wave exists to close.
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
            stripped = line.strip()
            if stripped and set(stripped) == {fence_char} and len(stripped) >= fence_len:
                fence_char = None
                fence_len = 0
        return result

    return mask


def _drifted_fence_opener_indices(lines: list[str]) -> set[int]:
    """M-10 (`drifted_mirror`): the checkpoint module's `_fence_opener_indices` with its own
    opener bound removed -- an unpinned-mirror-shaped drift, credited to
    `test_every_registered_mirror_agrees_with_the_function_it_mirrors`.
    """
    openers: set[int] = set()
    fence_char: str | None = None
    fence_len = 0
    for index, line in enumerate(lines):
        if fence_char is None:
            match = _UNBOUNDED_OPEN_RE.match(line.rstrip())
            if match:
                run = match.group(1) or match.group(2)
                fence_char, fence_len = run[0], len(run)
                openers.add(index)
            continue
        closer = checkpoint_gate._FENCE_CLOSE_RE.match(line.rstrip())
        if closer and closer.group(1)[0] == fence_char and len(closer.group(1)) >= fence_len:
            fence_char = None
            fence_len = 0
    return openers


def _spec_cases_without_exclusive_closer_case(module: ModuleType) -> tuple:
    """M-11 (`spec_case_deleted`): `module._FENCE_SPEC_CASES` with the exclusive-edge closer case
    removed -- the shape `test_every_declared_bound_is_exercised_on_both_sides` exists to catch.
    """
    return tuple(
        case
        for case in module._FENCE_SPEC_CASES
        if case[0] != "four_space_indented_closer_does_not_close"
    )


def _make_uncited_bound_claim_mask(original: Callable) -> Callable:
    """M-12 (`uncited_bound_claim`): a thin wrapper DELEGATING to `original` -- so the
    conformance test still passes and only the docstring gate fails, which is what makes the
    credit discriminating -- whose `__doc__` carries a Family-A bound sentence citing no
    registered spec case.
    """

    def wrapper(lines: list[str]) -> list[bool]:
        return original(lines)

    wrapper.__doc__ = (
        "A delimiter indented 0-3 spaces is a fence delimiter for this closer, with no case "
        "cited."
    )
    return wrapper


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
            # GE-02's credit (Task 2): the rebound corpus-mask test now calls the REAL
            # _fenced_line_mask, so M-01 kills it too -- proof, by the harness itself, that the
            # binding restored in Task 2 is genuine rather than merely restored by inspection.
            MutantTarget(
                checkpoint_gate,
                "_fenced_line_mask",
                _fence_blind_mask,
                "test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries",
                "an index the opener scan called an opener is not masked by _fenced_line_mask",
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
    Mutant(
        "M-09",
        "unbounded_closer_indent",
        (
            MutantTarget(
                checkpoint_gate,
                "_fenced_line_mask",
                _make_unbounded_closer_mask(checkpoint_gate._FENCE_OPEN_RE),
                _SPEC_CASE_TEST,
                "fence mask spec case 'four_space_indented_closer_does_not_close' did not conform",
            ),
            MutantTarget(
                checkpoint_gate,
                "_fenced_line_mask",
                _make_unbounded_closer_mask(checkpoint_gate._FENCE_OPEN_RE),
                "test_the_opener_and_closer_indentation_bounds_are_symmetric",
                "indent 4: opener bounded=False, closer bounded=True",
            ),
            MutantTarget(
                debt_closure_gate,
                "_fenced_line_mask",
                _make_unbounded_closer_mask(debt_closure_gate._FENCE_OPEN_RE),
                _SPEC_CASE_TEST,
                "fence mask spec case 'four_space_indented_closer_does_not_close' did not conform",
            ),
            MutantTarget(
                debt_closure_gate,
                "_fenced_line_mask",
                _make_unbounded_closer_mask(debt_closure_gate._FENCE_OPEN_RE),
                "test_the_opener_and_closer_indentation_bounds_are_symmetric",
                "indent 4: opener bounded=False, closer bounded=True",
            ),
        ),
    ),
    Mutant(
        "M-10",
        "drifted_mirror",
        (
            MutantTarget(
                checkpoint_gate,
                "_fence_opener_indices",
                _drifted_fence_opener_indices,
                "test_every_registered_mirror_agrees_with_the_function_it_mirrors",
                "an opener index is not masked by the original function",
            ),
        ),
    ),
    Mutant(
        "M-11",
        "spec_case_deleted",
        (
            MutantTarget(
                checkpoint_gate,
                "_FENCE_SPEC_CASES",
                _spec_cases_without_exclusive_closer_case(checkpoint_gate),
                "test_every_declared_bound_is_exercised_on_both_sides",
                "exclusive case 'four_space_indented_closer_does_not_close' is not registered",
            ),
            MutantTarget(
                debt_closure_gate,
                "_FENCE_SPEC_CASES",
                _spec_cases_without_exclusive_closer_case(debt_closure_gate),
                "test_every_declared_bound_is_exercised_on_both_sides",
                "exclusive case 'four_space_indented_closer_does_not_close' is not registered",
            ),
        ),
    ),
    Mutant(
        "M-12",
        "uncited_bound_claim",
        (
            MutantTarget(
                checkpoint_gate,
                "_fenced_line_mask",
                _make_uncited_bound_claim_mask(checkpoint_gate._fenced_line_mask),
                "test_no_unregistered_bound_claim_appears_in_the_fence_docstrings",
                "cites no registered spec case",
            ),
            MutantTarget(
                debt_closure_gate,
                "_fenced_line_mask",
                _make_uncited_bound_claim_mask(debt_closure_gate._fenced_line_mask),
                "test_no_unregistered_bound_claim_appears_in_the_fence_docstrings",
                "cites no registered spec case",
            ),
        ),
    ),
)

# GE-07's exclusivity pin (Step 6): the number of `"fence mask spec case"` occurrences each
# mutant's spec-conformance credit is expected to produce, pinned rather than left as an
# unenforced comment. `1` for M-02..M-06 (each is the sole named killer of exactly one case);
# `2` for M-09 (it breaks both new closer cases -- a measured fact, not a tidy one, per
# `14-14-PLAN.md` `<measured_facts>` item 5); M-01's figure is DERIVED from a run (it breaks most
# of the table) rather than predicted -- measured `12` of 14 cases, in both gate modules.
_EXPECTED_BROKEN_SPEC_CASE_COUNT: dict[str, int] = {
    "M-01": 12,
    "M-02": 1,
    "M-03": 1,
    "M-04": 1,
    "M-05": 1,
    "M-06": 1,
    "M-09": 2,
}

# GE-05's repair: derived from `_MUTANTS` (order-preserving, de-duplicated) so this list and the
# mutant sweep's own set of targeted modules can never disagree -- a future mutant naming a fifth
# module can no longer escape the baseline-green assertion below by the list simply not being
# updated.
_ALL_TARGET_MODULES: tuple[ModuleType, ...] = tuple(
    dict.fromkeys(target.module for mutant in _MUTANTS for target in mutant.targets)
)


# ---- Tests --------------------------------------------------------------------------------------


def test_all_target_modules_is_derived_from_the_registry_and_covers_every_mutant() -> None:
    """GE-05's own named check: `_ALL_TARGET_MODULES` cannot silently disagree with `_MUTANTS`
    because it is derived from it. Asserts the derivation is genuinely a set-equality (order
    aside) with every module named by any target across every mutant, and that the derivation
    would catch a synthetic fifth module a future mutant might target -- so this is a property of
    the derivation, not a coincidence of today's four modules.
    """
    expected = {target.module for mutant in _MUTANTS for target in mutant.targets}
    assert set(_ALL_TARGET_MODULES) == expected, (
        f"_ALL_TARGET_MODULES {set(_ALL_TARGET_MODULES)} does not match the modules _MUTANTS' "
        f"own targets name: {expected}"
    )
    assert len(_ALL_TARGET_MODULES) == len(set(_ALL_TARGET_MODULES)), (
        "_ALL_TARGET_MODULES contains a duplicate -- dict.fromkeys should have de-duplicated it"
    )

    # Non-vacuity: a synthetic registry naming a fifth, previously-unseen module must appear in
    # the derivation -- proving the derivation is live, not a coincidence of the real four.
    class _SyntheticFifthModule:
        pass

    synthetic_module = _SyntheticFifthModule()
    synthetic_target = MutantTarget(
        synthetic_module, "attr", lambda: None, "killer", "sub"  # type: ignore[arg-type]
    )
    synthetic_mutant = Mutant("M-99", "synthetic", (synthetic_target,))
    synthetic_derived = tuple(
        dict.fromkeys(
            target.module for mutant in (*_MUTANTS, synthetic_mutant) for target in mutant.targets
        )
    )
    assert synthetic_module in synthetic_derived, (
        "non-vacuity: a synthetic fifth module named by a synthetic mutant did not appear in the "
        "derived module list"
    )


def test_every_declared_mutant_is_killed_by_its_named_control() -> None:
    """For each declared mutant, for each of its targets: apply the mutant, run the target
    module's suite, and assert the named killer is among the failures **and** that its message
    contains the declared substring. A survivor -- either the named test not failing at all, or
    failing without the declared substring -- fails this test, naming the mutant, the module, the
    expected killer, and what actually happened, so a regression says which control stopped
    enforcing.

    **GE-07's exclusivity pin.** For every target crediting `_SPEC_CASE_TEST`
    (`test_the_fence_mask_conforms_to_the_declared_specification`), the number of
    `_FENCE_SPEC_CASES` entries the mutant genuinely breaks is measured **directly** -- by
    re-driving the target module's own mask against its own spec table under the same mutant,
    never by counting a substring inside the exception's `str()`. Pytest's own assertion-rewrite
    import hook applies to `checkpoint_gate`/`debt_closure_gate` too (they are imported by this,
    a pytest-collected, module), and rewrites `assert not mismatches, "\n".join(mismatches)` to
    append its own repr of `mismatches` to the message -- measured to inflate a substring count
    taken from `str(exc)` by a pytest-version-dependent, non-obvious amount. Re-deriving the count
    from the spec table directly sidesteps that entirely and is what
    `_EXPECTED_BROKEN_SPEC_CASE_COUNT` is checked against.
    """
    problems: list[str] = []
    for mutant in _MUTANTS:
        for target in mutant.targets:
            with apply_mutant(target.module, target.attribute, target.replacement):
                fails = run_module_tests(target.module)
                if target.killer_test == _SPEC_CASE_TEST and mutant.mutant_id in (
                    _EXPECTED_BROKEN_SPEC_CASE_COUNT
                ):
                    broken = [
                        name
                        for name, lines, expected_mask in target.module._FENCE_SPEC_CASES
                        if target.module._fenced_line_mask(list(lines)) != list(expected_mask)
                    ]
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
                continue
            if target.killer_test == _SPEC_CASE_TEST and mutant.mutant_id in (
                _EXPECTED_BROKEN_SPEC_CASE_COUNT
            ):
                expected_count = _EXPECTED_BROKEN_SPEC_CASE_COUNT[mutant.mutant_id]
                if len(broken) != expected_count:
                    problems.append(
                        f"{mutant.mutant_id} ({mutant.name}) in {target.module.__name__}: "
                        f"expected exactly {expected_count} broken spec case(s), directly "
                        f"measured {len(broken)}: {broken}"
                    )
    assert not problems, "\n".join(problems)


def test_the_mutation_harness_is_not_vacuous_and_restores_every_module() -> None:
    """The mandatory control (T-14-117): without this, a harness that reported failure
    unconditionally, or one that leaked a mutant into the session, would satisfy the test above.

    Asserts the unmutated baseline is fully green -- over every zero-argument module-level test;
    parametrized tests are excluded, see `run_module_tests` and `excluded_parametrized_test_names`
    (GE-08's repair: the prior docstring claimed "every targeted module" with no qualification,
    while two of `test_aa4_evidence_contract`'s own tests were never run at all) -- for every
    targeted module both before and after the full sweep, and that every mutated attribute is
    byte-identical (by `is`, since these are functions/patterns, not strings) to its original
    afterwards -- T-14-116's own named check.

    **GE-04's non-vacuity leg.** A synthetic module carrying one zero-argument test whose
    `pytest.raises` block does not raise must be recorded by `run_module_tests` as a failure
    (a "DID NOT RAISE" kill) rather than letting `pytest.fail.Exception` escape -- proving the
    `BaseException` catch in `run_module_tests` genuinely fires, not merely that it compiles.
    """
    baseline_before = {module: run_module_tests(module) for module in _ALL_TARGET_MODULES}
    for module, fails in baseline_before.items():
        excluded = excluded_parametrized_test_names(module)
        assert not fails, (
            f"unmutated baseline (zero-argument tests only -- parametrized tests {excluded!r} "
            f"are excluded, see run_module_tests) is not green before the sweep in "
            f"{module.__name__}: {fails}"
        )

    class _SyntheticDidNotRaiseModule:
        """GE-04's non-vacuity leg fixture: a fake module object carrying one zero-argument
        `test_*` callable whose `pytest.raises` block does not raise."""

        @staticmethod
        def test_a_block_that_never_raises() -> None:
            with pytest.raises(AssertionError):
                pass  # deliberately does not raise -- triggers pytest's own DID NOT RAISE outcome

    synthetic_fails = run_module_tests(_SyntheticDidNotRaiseModule())
    assert "test_a_block_that_never_raises" in synthetic_fails, (
        "GE-04 non-vacuity: a synthetic module whose pytest.raises block did not raise was not "
        "recorded as a failure by run_module_tests -- the BaseException catch did not fire"
    )
    assert "DID NOT RAISE" in synthetic_fails["test_a_block_that_never_raises"], (
        f"GE-04 non-vacuity: expected a 'DID NOT RAISE' message, got: "
        f"{synthetic_fails['test_a_block_that_never_raises']!r}"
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


_LEDGER_ROW_RE = re.compile(r"^\| (M-\d\d) \|")


def _ledger_rows(text: str | None = None) -> tuple[tuple[str, str, str, str, str], ...]:
    """Parse `14-MUTATION-LEDGER.md`'s table into `(id, name, surface, control, message)`
    5-tuples, one per row. Raises a named `AssertionError` naming the path if the ledger is
    missing (when `text` is not supplied), in the shape `_closure_document_text`'s GC-04 guard
    uses -- never a bare `FileNotFoundError`.

    **GE-03's repair.** The prior regex (`re.findall` over the whole document text) applied no
    fence mask -- WR-01's own defect, inside the one file in this phase that should not have
    shipped it. Lines are masked with the checkpoint gate's REAL `_fenced_line_mask`, reached
    through the module attribute at call time (`checkpoint_gate._fenced_line_mask(...)`, never a
    fresh copy declared in this module -- a fresh copy here would be exactly the unregistered
    mirror `test_no_unregistered_fence_state_machine_mirror_exists` exists to forbid, and this
    module is outside that gate's scope, so nothing would catch it). This harness is not itself a
    mutant target and no ledger test runs inside `apply_mutant`, so the borrowed mask can never
    itself be a mutated one.

    `text`, when supplied, is used instead of reading `LEDGER_PATH` -- the synthetic-fenced-row
    leg in `test_the_mutation_kill_ledger_matches_the_registry` uses this to prove the
    fence-awareness without needing to write a scratch file.
    """
    if text is None:
        assert LEDGER_PATH.is_file(), f"mutation ledger not found: {LEDGER_PATH}"
        text = LEDGER_PATH.read_text(encoding="utf-8")
    lines = text.splitlines()
    fenced = checkpoint_gate._fenced_line_mask(lines)
    rows: list[tuple[str, str, str, str, str]] = []
    for line, is_fenced in zip(lines, fenced):
        if is_fenced or not _LEDGER_ROW_RE.match(line):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 5:
            continue
        rows.append((cells[0], cells[1], cells[2], cells[3], cells[4]))
    return tuple(rows)


def test_the_mutation_kill_ledger_matches_the_registry() -> None:
    """Parses `14-MUTATION-LEDGER.md`'s five-column table and asserts it cannot drift from
    `_MUTANTS` -- not merely that the ID and name *sets* agree (GE-06's finding: two independent
    sets leave the ID-to-name pairing and both evidentiary columns free to say anything; a ledger
    pairing `M-01 | drop_node_level` and `M-08 | fence_blind` passed every assertion the prior
    version made). This version parses all five columns into a mapping keyed by mutant ID and
    asserts: the key set equals the registry's ID set; per mutant, the ledger's name equals the
    registry's name; the control column names **every** `killer_test` among that mutant's targets;
    and the message column contains **every** declared `message_substring`.
    """
    rows = {row[0]: row[1:] for row in _ledger_rows()}
    registry_ids = {mutant.mutant_id for mutant in _MUTANTS}
    assert set(rows) == registry_ids, (
        f"ledger ID set {set(rows)} does not match _MUTANTS' ID set {registry_ids}"
    )
    assert len(rows) == len(_ledger_rows()), (
        "duplicate mutant ID in the ledger -- collapsed by the dict keying above"
    )
    for mutant in _MUTANTS:
        name, _surface, control, message = rows[mutant.mutant_id]
        assert name == mutant.name, (
            f"{mutant.mutant_id}: ledger names {name!r}, registry names {mutant.name!r}"
        )
        for target in mutant.targets:
            assert target.killer_test in control, (
                f"{mutant.mutant_id}: ledger's control column {control!r} does not name "
                f"{target.killer_test!r}"
            )
            assert target.message_substring in message, (
                f"{mutant.mutant_id}: ledger's message column does not contain the substring "
                f"the registry asserts on: {target.message_substring!r}"
            )

    # GE-03's non-vacuity leg: a row-shaped line inside a fence must not be counted.
    fenced_synthetic_text = (
        "| M-01 | fence_blind | x | y | z |\n"
        "```markdown\n"
        "| M-09 | phantom | a | b | c |\n"
        "```\n"
    )
    fenced_rows = _ledger_rows(fenced_synthetic_text)
    assert [row[0] for row in fenced_rows] == ["M-01"], (
        f"GE-03 non-vacuity: a row-shaped line inside a fence was counted: {fenced_rows}"
    )
