"""Mutation-kill proof that no conjunct of the DEMO-0 terminal predicate (D19-06) is inert, that
its precedence order (D19-09) is pinned, and that `demo_eligible_count` never gates the terminal
status (Phase 19 plan 19-04 Task 2, T-19-28, T-19-29).

Eighteen named mutants, `M19-01`..`M19-18` -- a fresh namespace, not a continuation of Phase 18's
`M18-` ids (this file mutates a different module's predicate: `hayes_verify.demo0_summary`, not
`hayes_verify.demo0_runtime_gap_matrix`). Reproduces
`tests/test_demo0_runtime_gap_matrix_mutation_kills.py`'s harness shape fresh -- a frozen `Mutant`
dataclass, `apply_constant_mutant` restoring in a `finally`, `LEDGER_PATH`, a parsed-and-pinned
Markdown ledger, and an `observe_red` one-liner helper -- never imported, per this plan's own
interfaces note.

**Two mutant shapes, one uniform kill contract.** Every mutant swaps a real module attribute
(`derive_terminal_status`, `TERMINAL_BLOCKING_REASONS`, or `_semantic_contradictions`) for a
broken replacement via `apply_constant_mutant`, so `observe_red` produces genuine, uncaught RED
for all eighteen -- there is no mutant here that merely varies an input against unmutated code.

- **`kind == "input"`** (`M19-01`..`M19-12`): the killer *returns* the observed
  `BLOCKING_REASON` (or, for `M19-12`, a marker naming which exception path fired) for one
  hand-built facts scenario. `test_every_declared_mutant_is_killed_by_its_named_control` asserts
  the unmutated call equals `message_substring` (the expected reason), then asserts the *mutated*
  call differs from it -- proving the swap genuinely changes what is observed, not merely that a
  string constant differs from itself.
- **`kind in {"ordering", "function"}`** (`M19-13`..`M19-18`): the killer asserts internally
  (`assert observed == expected, "expected ..., got ..."`) and is expected to pass unmutated and
  raise `AssertionError` (containing `message_substring`) under the mutation -- the same contract
  `test_demo0_runtime_gap_matrix_mutation_kills.py`'s own generic test uses.

`M19-13`, `M19-14` and `M19-15` are three *different* precedence claims (population outranks a
nonzero counter; a nonzero counter outranks an unresolved one; within a tier, section 17's order
decides) proven by the *same* mutation `M19-16` already declares (a reversed
`TERMINAL_BLOCKING_REASONS`) -- measured directly this session (see each killer's own docstring
for the reversed-order trace) rather than assumed. `M19-17` reuses `M19-01`'s own assertion
(wrapped for the assert-and-raise contract) against a *structurally different* defect -- a
wholesale reimplementation of `derive_terminal_status` that never inspects `control_population`
at all, rather than `M19-01`'s own narrow forward-and-override wrapper -- so the same check is
shown to generalise across two different ways the population conjunct could be dropped, not
tautologically tied to one code shape.

`M19-18`'s killer invokes
`tests/test_demo0_terminal_gate_no_ruling.py::test_the_writer_refuses_a_status_that_disagrees_with_
its_own_counters` in-process. That test's own `pytest.raises(...)` raises `pytest.fail.Exception`
(`_pytest.outcomes.Failed`) -- which does **not** subclass `AssertionError` -- when the expected
exception fails to fire; the wrapper here translates that into a genuine `AssertionError` so the
uniform `pytest.raises(AssertionError)` contract used by every other non-input mutant holds for
this one too.

Reproduction command (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo0_summary_mutation_kills.py --basetemp=.pytest-temp-19
"""

from __future__ import annotations

import contextlib
import copy
import inspect
import json
import re
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Final

import pytest
import test_demo0_report as _report_tests
import test_demo0_terminal_gate_no_ruling as _no_ruling
import test_demo0_terminal_refusals as _refusals

from hayes_verify import demo0_report as r
from hayes_verify import demo0_summary as m

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
LEDGER_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "19-outputs-tooling-guarantees-the-terminal-gate"
    / "19-MUTATION-LEDGER.md"
)


@contextlib.contextmanager
def apply_constant_mutant(module: object, attribute: str, replacement: object):
    """Swap `module.attribute` for `replacement`, restoring the original in a `finally` -- so a
    mutant can never leak into the pytest session that collected these same modules by these same
    names. Reproduced fresh from the Phase 18 harness shape; never imported."""
    original = getattr(module, attribute)
    setattr(module, attribute, replacement)
    try:
        yield
    finally:
        setattr(module, attribute, original)


@dataclass(frozen=True)
class Mutant:
    mutant_id: str
    kind: str  # "input" | "ordering" | "function" | "surviving"
    target: str
    mutation: str
    killer: str
    message_substring: str
    # Plan 19-06 (M19-30/M19-31): the module the swapped `target` attribute lives on. `None`
    # (every M19-01..M19-18 mutant) means `hayes_verify.demo0_summary` (module `m`).
    target_module: object = None


# ---- Shared fixtures --------------------------------------------------------------------------

_EXPECTED_POPULATION: Final[str] = f"{m.EXPECTED_CONTROL_COUNT}_OF_{m.EXPECTED_CONTROL_COUNT}"
_INCOMPLETE_POPULATION: Final[str] = (
    f"{m.EXPECTED_CONTROL_COUNT - 1}_OF_{m.EXPECTED_CONTROL_COUNT}"
)
_REAL_DERIVE: Final = m.derive_terminal_status


def _baseline_facts() -> dict:
    """Complete population, all five counters zero -- computes READY_FOR_SPECIFICATION."""
    return {
        "control_population": _EXPECTED_POPULATION,
        "counters": dict.fromkeys(m.COUNTER_NAMES, 0),
    }


def _derive_dict(facts: dict) -> dict:
    return m.derive_terminal_status(
        control_population=facts["control_population"], counters=facts["counters"]
    )


def _observe_reason(facts: dict) -> str | None:
    return _derive_dict(facts)["BLOCKING_REASON"]


def test_the_baseline_facts_compute_ready() -> None:
    assert _derive_dict(_baseline_facts()) == {
        "DEMO_0_STATUS": m.DEMO_0_STATUS_READY,
        "BLOCKING_REASON": None,
    }


# ---- A. Replacements (mutations) -----------------------------------------------------------


def _ignoring_population(*, control_population, counters):
    """`M19-01`'s replacement: forces `control_population` to the complete value before
    delegating to the real predicate -- simulating a defect where the population conjunct is
    never actually consulted."""
    del control_population
    return _REAL_DERIVE(control_population=_EXPECTED_POPULATION, counters=counters)


def _ignoring_counter(counter_name: str):
    """Returns a replacement for `derive_terminal_status` that forces `counters[counter_name]`
    to `0` before delegating -- simulating a defect where that one counter's conjunct is never
    actually consulted. Shared by the NONZERO proof (`M19-02`..`M19-06`) and the UNRESOLVED proof
    (`M19-07`..`M19-11`) for the same counter -- both are defeated by the identical override."""

    def _broken(*, control_population, counters):
        patched = dict(counters)
        patched[counter_name] = 0
        return _REAL_DERIVE(control_population=control_population, counters=patched)

    return _broken


def _lax_type_check_derive_terminal_status(*, control_population, counters):
    """`M19-12`'s replacement: a full reimplementation of `derive_terminal_status`'s shape using
    `isinstance(value, int)` instead of `type(value) is int`. `isinstance(False, int)` is `True`
    in Python (`bool` subclasses `int`), so this lax check lets a `False` counter slip through as
    a valid non-negative int -- the defect the real function's stricter `type()` check guards
    against."""
    for name in m.COUNTER_NAMES:
        value = counters.get(name)
        is_valid = (isinstance(value, int) and value >= 0) or value == m.COUNTER_UNRESOLVED
        if not is_valid:
            raise m.Demo0SummaryInvalidError(
                f"counter {name!r} has an invalid value {value!r}: must be a non-negative int "
                f"or {m.COUNTER_UNRESOLVED!r}"
            )
    for reason in m.TERMINAL_BLOCKING_REASONS:
        if reason == "CONTROL_POPULATION_INCOMPLETE":
            if control_population != _EXPECTED_POPULATION:
                return {"DEMO_0_STATUS": m.DEMO_0_STATUS_BLOCKED, "BLOCKING_REASON": reason}
            continue
        fired = False
        for name in m.COUNTER_NAMES:
            if reason == f"{name}_NONZERO":
                value = counters[name]
                fired = isinstance(value, int) and value > 0
                break
            if reason == f"{name}_UNRESOLVED":
                fired = counters[name] == m.COUNTER_UNRESOLVED
                break
        if fired:
            return {"DEMO_0_STATUS": m.DEMO_0_STATUS_BLOCKED, "BLOCKING_REASON": reason}
    return {"DEMO_0_STATUS": m.DEMO_0_STATUS_READY, "BLOCKING_REASON": None}


def _reversed_terminal_blocking_reasons() -> tuple[str, ...]:
    """`M19-13`..`M19-16`'s shared replacement: `TERMINAL_BLOCKING_REASONS` reversed end to end.
    Measured directly this session (see each killer's own docstring) to move each of three
    precedence scenarios to a *different* reason than the real, declared order produces."""
    return tuple(reversed(m.TERMINAL_BLOCKING_REASONS))


def _population_ignoring_wholesale_derive_terminal_status(*, control_population, counters):
    """`M19-17`'s replacement: a WHOLESALE reimplementation of `derive_terminal_status`'s shape
    that never inspects `control_population` at all -- structurally different from `M19-01`'s
    narrow forward-and-override wrapper, so `_kill_m19_01`'s own assertion is shown to catch two
    different ways the population conjunct could be dropped, not one specific code shape."""
    del control_population
    for name in m.COUNTER_NAMES:
        value = counters.get(name)
        if not (type(value) is int and value >= 0) and value != m.COUNTER_UNRESOLVED:
            raise m.Demo0SummaryInvalidError(f"counter {name!r} invalid: {value!r}")
    for name in m.COUNTER_NAMES:
        value = counters[name]
        if type(value) is int and value > 0:
            return {"DEMO_0_STATUS": m.DEMO_0_STATUS_BLOCKED, "BLOCKING_REASON": f"{name}_NONZERO"}
    for name in m.COUNTER_NAMES:
        if counters[name] == m.COUNTER_UNRESOLVED:
            return {
                "DEMO_0_STATUS": m.DEMO_0_STATUS_BLOCKED,
                "BLOCKING_REASON": f"{name}_UNRESOLVED",
            }
    return {"DEMO_0_STATUS": m.DEMO_0_STATUS_READY, "BLOCKING_REASON": None}


def _no_contradictions(_summary: dict) -> list[str]:
    """`M19-18`'s replacement: `_semantic_contradictions` forced to report no problems ever."""
    return []


# ---- B. Killers ---------------------------------------------------------------------------


def _kill_m19_01() -> str | None:
    facts = _baseline_facts()
    facts["control_population"] = _INCOMPLETE_POPULATION
    return _observe_reason(facts)


def _make_nonzero_killer(counter_name: str):
    def _kill() -> str | None:
        facts = _baseline_facts()
        facts["counters"][counter_name] = 1
        return _observe_reason(facts)

    return _kill


def _make_unresolved_killer(counter_name: str):
    def _kill() -> str | None:
        facts = _baseline_facts()
        facts["counters"][counter_name] = m.COUNTER_UNRESOLVED
        return _observe_reason(facts)

    return _kill


def _kill_m19_12() -> str:
    facts = _baseline_facts()
    facts["counters"]["SOURCE_CONTROL_SEMANTICS_CHANGED"] = False
    try:
        _derive_dict(facts)
    except m.Demo0SummaryInvalidError:
        return "Demo0SummaryInvalidError"
    return "NO_EXCEPTION_RAISED"


def _kill_m19_13_population_outranks_nonzero() -> None:
    """Measured directly this session: under the real order, population-incomplete-plus-SCSC=1
    fires `CONTROL_POPULATION_INCOMPLETE` (population is checked first). Under `M19-16`'s
    reversed order, the loop instead reaches `SOURCE_CONTROL_SEMANTICS_CHANGED_NONZERO` before
    ever reaching the (now-last) population arm."""
    facts = _baseline_facts()
    facts["control_population"] = _INCOMPLETE_POPULATION
    facts["counters"]["SOURCE_CONTROL_SEMANTICS_CHANGED"] = 1
    result = _derive_dict(facts)
    assert result["BLOCKING_REASON"] == "CONTROL_POPULATION_INCOMPLETE", (
        f"expected CONTROL_POPULATION_INCOMPLETE, got {result}"
    )


def _kill_m19_14_nonzero_outranks_unresolved() -> None:
    """Measured directly this session: under the real order, MERGES=1 plus SCSC=UNRESOLVED fires
    `MERGES_NONZERO` (every NONZERO arm precedes every UNRESOLVED arm). Under `M19-16`'s reversed
    order, every UNRESOLVED arm now precedes every NONZERO arm, and
    `SOURCE_CONTROL_SEMANTICS_CHANGED_UNRESOLVED` fires first instead."""
    facts = _baseline_facts()
    facts["counters"]["MERGES"] = 1
    facts["counters"]["SOURCE_CONTROL_SEMANTICS_CHANGED"] = m.COUNTER_UNRESOLVED
    result = _derive_dict(facts)
    assert result["BLOCKING_REASON"] == "MERGES_NONZERO", f"expected MERGES_NONZERO, got {result}"


def _kill_m19_15_tier_order_follows_section_seventeen() -> None:
    """Measured directly this session: under the real order, LIVE_ASSESSMENTS_EXECUTED and
    PUSHES both UNRESOLVED fires `LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED` (section 17's declared
    counter order, LIVE before PUSHES). Under `M19-16`'s reversed order, PUSHES's UNRESOLVED arm
    now precedes LIVE's, and `PUSHES_UNRESOLVED` fires instead."""
    facts = _baseline_facts()
    facts["counters"]["LIVE_ASSESSMENTS_EXECUTED"] = m.COUNTER_UNRESOLVED
    facts["counters"]["PUSHES"] = m.COUNTER_UNRESOLVED
    result = _derive_dict(facts)
    assert result["BLOCKING_REASON"] == "LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED", (
        f"expected LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED, got {result}"
    )


_PINNED_TERMINAL_BLOCKING_REASONS: Final[tuple[str, ...]] = (
    "CONTROL_POPULATION_INCOMPLETE",
    "SOURCE_CONTROL_SEMANTICS_CHANGED_NONZERO",
    "LIVE_ASSESSMENTS_EXECUTED_NONZERO",
    "EXTERNAL_REPOSITORIES_MODIFIED_NONZERO",
    "PUSHES_NONZERO",
    "MERGES_NONZERO",
    "SOURCE_CONTROL_SEMANTICS_CHANGED_UNRESOLVED",
    "LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED",
    "EXTERNAL_REPOSITORIES_MODIFIED_UNRESOLVED",
    "PUSHES_UNRESOLVED",
    "MERGES_UNRESOLVED",
)


def test_the_terminal_precedence_order_is_pinned() -> None:
    assert m.TERMINAL_BLOCKING_REASONS == _PINNED_TERMINAL_BLOCKING_REASONS, (
        f"TERMINAL_BLOCKING_REASONS precedence order changed: {m.TERMINAL_BLOCKING_REASONS!r}"
    )


def _kill_m19_01_assertion() -> None:
    """`M19-01`'s own killer, wrapped for the assert-and-raise contract `M19-17` needs (the
    plan's own text: "M19-17 ... is killed by M19-01's killer")."""
    observed = _kill_m19_01()
    assert observed == "CONTROL_POPULATION_INCOMPLETE", (
        f"expected CONTROL_POPULATION_INCOMPLETE, got {observed}"
    )


def _kill_m19_18_writer_disagreement_guard() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        try:
            _no_ruling.test_the_writer_refuses_a_status_that_disagrees_with_its_own_counters(
                Path(tmp_dir)
            )
        except pytest.fail.Exception as exc:
            raise AssertionError(f"DID NOT RAISE Demo0SummaryInvalidError: {exc}") from exc


# ---- A.1 Plan 19-06 (TEST-02): refusal-branch mutants M19-19..M19-31 -------------------------
#
# Each mutant here swaps a real attribute of `hayes_verify.demo0_summary` or
# `hayes_verify.demo0_report`, invoking a Task 1 grid case (or, for M19-29, a bespoke scenario
# using the grid's own helpers) from `tests/test_demo0_terminal_refusals.py` as its killer --
# never a same-file duplicate assertion. Two mutants (M19-23/M19-25, over
# `external_target_criteria`/`component_reuse_matrix`) are `kind == "surviving"`: their own
# input's schema locks the exact fields their contradiction check reads (a `const`/`maxItems: 0`
# for external_target_criteria; a `const` component count and per-position `const` spec_item for
# component_reuse_matrix -- see `tests/test_demo0_terminal_refusals.py`'s module docstring), so
# the grid's own `contradictory` case for these two inputs already observes
# `INPUT_SCHEMA_INVALID` before the contradiction check ever runs -- disabling that check changes
# nothing observable through this killer. Per the task's own instruction, this is recorded as a
# genuine finding, not silently forced to "pass" by picking a different mutation.
#
# M19-26 (runtime_gap_matrix) was ORIGINALLY believed to belong to this same surviving set, on
# the assumption that `gap_number` is position-pinned like `component_reuse_matrix`'s
# `spec_item`. Corrected 2026-09-14 by direct schema measurement (orchestrator) plus a developer
# ruling to kill it: `gap_number` is a bare `enum: [1, 2, 3]` with no `uniqueItems` on the `gaps`
# array and no per-position `const`, so a duplicate `gap_number` (leaving `gap_count` and the
# array length untouched) IS schema-valid and IS caught by
# `_runtime_gap_matrix_contradictions`'s own duplicate check. M19-26 is now `kind == "function"`,
# a genuine kill -- see `19-RED-OBSERVATIONS.md`'s "Plan 19-06 correction" section for the
# verbatim RED/GREEN evidence.


def _validate_input_schema_noop(record, *, input_name):
    """M19-19's replacement: `_validate_input_schema` always reports zero errors."""
    del record, input_name
    return []


def _contradiction_check_disabled(input_name: str) -> dict:
    """M19-20..M19-26's shared replacement shape: a full copy of `INPUT_CONTRADICTION_CHECKS`
    with `input_name`'s own entry replaced by a function that always returns `[]`. The whole DICT
    (not the individual `_..._contradictions` function) is the swapped attribute, because
    `load_summary_inputs` looks `INPUT_CONTRADICTION_CHECKS` up fresh by module-global name on
    every call -- swapping one function object would leave the dict's own stored reference, taken
    at import time, unaffected."""
    mutated = dict(m.INPUT_CONTRADICTION_CHECKS)
    mutated[input_name] = lambda _record: []
    return mutated


def _required_field_defects_noop(record, *, input_name):
    """M19-27's replacement: `_required_field_defects` always reports zero defects."""
    del record, input_name
    return []


def _parse_input_bytes_swallowing(data, *, input_name):
    """M19-28's replacement: an unparseable input silently becomes `{}` instead of refusing."""
    del input_name
    try:
        return json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return {}


def _control_id_integrity_noop(rows):
    """M19-29's replacement: `control_id_integrity` never raises."""
    del rows


_NEVER_MATCHES: Final[re.Pattern[str]] = re.compile(r"(?!)")


def _validate_summary_schema_noop(summary):
    """M19-31's replacement: `demo0_report._validate_summary_schema` always reports zero errors."""
    del summary
    return []


# ---- A.2 Plan 19-10 (CR-02): refusal-branch mutants M19-32..M19-34 ----------------------------
#
# Each mutant here restores one gap-closure branch's pre-fix body -- the exact defect CR-02
# closed -- and is killed by a Task 1 grid case from `tests/test_demo0_terminal_refusals.py`,
# never a same-file duplicate assertion.


def _is_empty_value_ignoring_none(value):
    """M19-32's replacement: `_is_empty_value`'s pre-gap-closure body -- `None` is never treated
    as empty, exactly the CR-02 defect this task's fix closed."""
    if isinstance(value, (str, list, dict)):
        return len(value) == 0
    return False


def _evaluator_code_manifest_structure_problems_list_only(record):
    """M19-33's replacement: `_evaluator_code_manifest_structure_problems`'s pre-gap-closure body
    -- a non-list `files` value raises no problem (the per-entry `MANIFEST_FILE_KEYS` check only
    ever ran when `files` was already a list)."""
    problems: list[str] = []
    if list(record.keys()) != list(m.MANIFEST_KEYS):
        problems.append(
            f"top-level keys {sorted(record.keys())} do not equal the declared "
            f"MANIFEST_KEYS {list(m.MANIFEST_KEYS)}"
        )
        return problems
    files = record.get("files")
    if isinstance(files, list):
        for index, entry in enumerate(files):
            if not isinstance(entry, dict) or list(entry.keys()) != list(m.MANIFEST_FILE_KEYS):
                problems.append(
                    f"files[{index}] keys do not equal the declared MANIFEST_FILE_KEYS "
                    f"{list(m.MANIFEST_FILE_KEYS)}"
                )
    return problems


# ---- A.3 Plan 19-11 (CR-01): refusal-branch mutants M19-35..M19-36 ----------------------------
#
# Each mutant here disables one of the two confinement rules Task 1 added to
# `demo0_report.resolve_citation`, and is killed by a Task 1 test from
# `tests/test_demo0_report.py`, never a same-file duplicate assertion. Both target
# `hayes_verify.demo0_report` (`target_module=r`), like M19-30 and M19-31 above.


def _citation_always_inside_citable_dir(path_part, *, repository_root):
    """M19-36's replacement: `_citation_resolves_inside_citable_dir` forced to always return
    True -- no resolved path, however far a link or junction carries it outside
    `generated/demo/`, is ever judged unconfined."""
    del path_part, repository_root
    return True


# ---- B.1 Plan 19-06 killers -------------------------------------------------------------------


def _kill_m19_19() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        _refusals.test_a_defective_summary_input_is_refused_and_writes_nothing(
            "control_support_matrix", "schema_invalid", Path(tmp_dir)
        )


def _make_contradiction_killer(input_name: str):
    def _kill() -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            _refusals.test_a_defective_summary_input_is_refused_and_writes_nothing(
                input_name, "contradictory", Path(tmp_dir)
            )

    return _kill


def _kill_m19_27() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        _refusals.test_a_required_field_that_is_absent_is_refused_and_writes_nothing(
            "authority_record", "/ems", False, Path(tmp_dir)
        )


def _kill_m19_28() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        _refusals.test_a_defective_summary_input_is_refused_and_writes_nothing(
            "authority_record", "unparseable", Path(tmp_dir)
        )


def _kill_m19_29() -> None:
    """Reproduces `tests/test_demo0_summary.py::test_an_unknown_control_id_is_refused`'s own
    scenario (an injected `EMS-CTRL-081` row) through `run_summary`'s stderr redirection instead
    of that test's own `capsys` fixture, which cannot be supplied to a plain, non-pytest-driven
    call the way `tmp_path` can."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        _refusals._copy_inputs(tmp_path)
        matrix_path = tmp_path / "generated" / "demo" / "demo_0_control_support_matrix.json"
        record = json.loads(matrix_path.read_text(encoding="utf-8"))
        extra = copy.deepcopy(record["rows"][0])
        extra["control_id"] = "EMS-CTRL-081"
        record["rows"].append(extra)
        matrix_path.write_text(json.dumps(record), encoding="utf-8")
        exit_code, stderr, output_exists = _refusals.run_summary(tmp_path)
        assert exit_code == m.EXIT_SUMMARY_REFUSED, (exit_code, stderr)
        assert m.CONTROL_ID_UNKNOWN in stderr, stderr
        assert not output_exists, stderr


def _kill_m19_30() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        _refusals.test_a_defective_report_input_is_refused_and_writes_nothing(
            "narrative", "digit", Path(tmp_dir)
        )


def _kill_m19_31() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        _refusals.test_a_defective_report_input_is_refused_and_writes_nothing(
            "summary", "schema_invalid", Path(tmp_dir)
        )


# ---- B.2 Plan 19-10 (CR-02) killers ------------------------------------------------------------


def _kill_m19_32() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        _refusals.test_a_required_field_that_is_null_is_refused_unless_null_is_permitted(
            "evaluator_code_manifest", "/file_count", Path(tmp_dir)
        )


def _kill_m19_33() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        _refusals.test_a_non_list_manifest_files_value_is_refused_and_writes_nothing(
            "files-string-length-equal-to-file_count", Path(tmp_dir)
        )


def _kill_m19_34() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        _refusals.test_a_required_field_that_is_null_is_refused_unless_null_is_permitted(
            "authority_record", "/ems/latest_tag", Path(tmp_dir)
        )


# ---- B.3 Plan 19-11 (CR-01) killers ------------------------------------------------------------


def _kill_m19_35() -> None:
    citation = "generated/demo/." + chr(92) + "demo_0_summary.json#/DEMO_0_STATUS"
    try:
        _report_tests.test_a_citation_outside_the_citable_directory_is_refused(citation)
    except pytest.fail.Exception as exc:
        raise AssertionError(f"DID NOT RAISE Demo0ReportRefusedError: {exc}") from exc


def _kill_m19_36() -> None:
    link_test = (
        _report_tests
    ).test_a_citation_resolving_through_a_link_outside_the_citable_directory_is_refused
    with tempfile.TemporaryDirectory() as tmp_dir:
        try:
            link_test(Path(tmp_dir))
        except pytest.fail.Exception as exc:
            raise AssertionError(f"DID NOT RAISE Demo0ReportRefusedError: {exc}") from exc


# ---- C. The registry ------------------------------------------------------------------------

_REPLACEMENTS: Final[dict[str, object]] = {
    "M19-01": _ignoring_population,
    "M19-02": _ignoring_counter("SOURCE_CONTROL_SEMANTICS_CHANGED"),
    "M19-03": _ignoring_counter("LIVE_ASSESSMENTS_EXECUTED"),
    "M19-04": _ignoring_counter("EXTERNAL_REPOSITORIES_MODIFIED"),
    "M19-05": _ignoring_counter("PUSHES"),
    "M19-06": _ignoring_counter("MERGES"),
    "M19-07": _ignoring_counter("SOURCE_CONTROL_SEMANTICS_CHANGED"),
    "M19-08": _ignoring_counter("LIVE_ASSESSMENTS_EXECUTED"),
    "M19-09": _ignoring_counter("EXTERNAL_REPOSITORIES_MODIFIED"),
    "M19-10": _ignoring_counter("PUSHES"),
    "M19-11": _ignoring_counter("MERGES"),
    "M19-12": _lax_type_check_derive_terminal_status,
    "M19-13": _reversed_terminal_blocking_reasons(),
    "M19-14": _reversed_terminal_blocking_reasons(),
    "M19-15": _reversed_terminal_blocking_reasons(),
    "M19-16": _reversed_terminal_blocking_reasons(),
    "M19-17": _population_ignoring_wholesale_derive_terminal_status,
    "M19-18": _no_contradictions,
    "M19-19": _validate_input_schema_noop,
    "M19-20": _contradiction_check_disabled("authority_record"),
    "M19-21": _contradiction_check_disabled("control_support_matrix"),
    "M19-22": _contradiction_check_disabled("execution_path_reconciliation"),
    "M19-23": _contradiction_check_disabled("external_target_criteria"),
    "M19-24": _contradiction_check_disabled("evaluator_code_manifest"),
    "M19-25": _contradiction_check_disabled("component_reuse_matrix"),
    "M19-26": _contradiction_check_disabled("runtime_gap_matrix"),
    "M19-27": _required_field_defects_noop,
    "M19-28": _parse_input_bytes_swallowing,
    "M19-29": _control_id_integrity_noop,
    "M19-30": _NEVER_MATCHES,
    "M19-31": _validate_summary_schema_noop,
    "M19-32": _is_empty_value_ignoring_none,
    "M19-33": _evaluator_code_manifest_structure_problems_list_only,
    "M19-34": {},
    "M19-35": (),
    "M19-36": _citation_always_inside_citable_dir,
}

_KILLERS: Final[dict[str, object]] = {
    "M19-01": _kill_m19_01,
    "M19-02": _make_nonzero_killer("SOURCE_CONTROL_SEMANTICS_CHANGED"),
    "M19-03": _make_nonzero_killer("LIVE_ASSESSMENTS_EXECUTED"),
    "M19-04": _make_nonzero_killer("EXTERNAL_REPOSITORIES_MODIFIED"),
    "M19-05": _make_nonzero_killer("PUSHES"),
    "M19-06": _make_nonzero_killer("MERGES"),
    "M19-07": _make_unresolved_killer("SOURCE_CONTROL_SEMANTICS_CHANGED"),
    "M19-08": _make_unresolved_killer("LIVE_ASSESSMENTS_EXECUTED"),
    "M19-09": _make_unresolved_killer("EXTERNAL_REPOSITORIES_MODIFIED"),
    "M19-10": _make_unresolved_killer("PUSHES"),
    "M19-11": _make_unresolved_killer("MERGES"),
    "M19-12": _kill_m19_12,
    "M19-13": _kill_m19_13_population_outranks_nonzero,
    "M19-14": _kill_m19_14_nonzero_outranks_unresolved,
    "M19-15": _kill_m19_15_tier_order_follows_section_seventeen,
    "M19-16": test_the_terminal_precedence_order_is_pinned,
    "M19-17": _kill_m19_01_assertion,
    "M19-18": _kill_m19_18_writer_disagreement_guard,
    "M19-19": _kill_m19_19,
    "M19-20": _make_contradiction_killer("authority_record"),
    "M19-21": _make_contradiction_killer("control_support_matrix"),
    "M19-22": _make_contradiction_killer("execution_path_reconciliation"),
    "M19-23": _make_contradiction_killer("external_target_criteria"),
    "M19-24": _make_contradiction_killer("evaluator_code_manifest"),
    "M19-25": _make_contradiction_killer("component_reuse_matrix"),
    "M19-26": _make_contradiction_killer("runtime_gap_matrix"),
    "M19-27": _kill_m19_27,
    "M19-28": _kill_m19_28,
    "M19-29": _kill_m19_29,
    "M19-30": _kill_m19_30,
    "M19-31": _kill_m19_31,
    "M19-32": _kill_m19_32,
    "M19-33": _kill_m19_33,
    "M19-34": _kill_m19_34,
    "M19-35": _kill_m19_35,
    "M19-36": _kill_m19_36,
}

_MUTANTS: Final[tuple[Mutant, ...]] = (
    Mutant(
        "M19-01", "input", "derive_terminal_status",
        "control_population forced to the complete value regardless of the caller's argument",
        "_kill_m19_01", "CONTROL_POPULATION_INCOMPLETE",
    ),
    Mutant(
        "M19-02", "input", "derive_terminal_status",
        "counters['SOURCE_CONTROL_SEMANTICS_CHANGED'] forced to 0 regardless of the caller's arg",
        "_make_nonzero_killer('SOURCE_CONTROL_SEMANTICS_CHANGED')",
        "SOURCE_CONTROL_SEMANTICS_CHANGED_NONZERO",
    ),
    Mutant(
        "M19-03", "input", "derive_terminal_status",
        "counters['LIVE_ASSESSMENTS_EXECUTED'] forced to 0 regardless of the caller's argument",
        "_make_nonzero_killer('LIVE_ASSESSMENTS_EXECUTED')", "LIVE_ASSESSMENTS_EXECUTED_NONZERO",
    ),
    Mutant(
        "M19-04", "input", "derive_terminal_status",
        "counters['EXTERNAL_REPOSITORIES_MODIFIED'] forced to 0 regardless of the caller's arg",
        "_make_nonzero_killer('EXTERNAL_REPOSITORIES_MODIFIED')",
        "EXTERNAL_REPOSITORIES_MODIFIED_NONZERO",
    ),
    Mutant(
        "M19-05", "input", "derive_terminal_status",
        "counters['PUSHES'] forced to 0 regardless of the caller's argument",
        "_make_nonzero_killer('PUSHES')", "PUSHES_NONZERO",
    ),
    Mutant(
        "M19-06", "input", "derive_terminal_status",
        "counters['MERGES'] forced to 0 regardless of the caller's argument",
        "_make_nonzero_killer('MERGES')", "MERGES_NONZERO",
    ),
    Mutant(
        "M19-07", "input", "derive_terminal_status",
        "counters['SOURCE_CONTROL_SEMANTICS_CHANGED'] forced to 0 regardless of the caller's arg",
        "_make_unresolved_killer('SOURCE_CONTROL_SEMANTICS_CHANGED')",
        "SOURCE_CONTROL_SEMANTICS_CHANGED_UNRESOLVED",
    ),
    Mutant(
        "M19-08", "input", "derive_terminal_status",
        "counters['LIVE_ASSESSMENTS_EXECUTED'] forced to 0 regardless of the caller's argument",
        "_make_unresolved_killer('LIVE_ASSESSMENTS_EXECUTED')",
        "LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED",
    ),
    Mutant(
        "M19-09", "input", "derive_terminal_status",
        "counters['EXTERNAL_REPOSITORIES_MODIFIED'] forced to 0 regardless of the caller's arg",
        "_make_unresolved_killer('EXTERNAL_REPOSITORIES_MODIFIED')",
        "EXTERNAL_REPOSITORIES_MODIFIED_UNRESOLVED",
    ),
    Mutant(
        "M19-10", "input", "derive_terminal_status",
        "counters['PUSHES'] forced to 0 regardless of the caller's argument",
        "_make_unresolved_killer('PUSHES')", "PUSHES_UNRESOLVED",
    ),
    Mutant(
        "M19-11", "input", "derive_terminal_status",
        "counters['MERGES'] forced to 0 regardless of the caller's argument",
        "_make_unresolved_killer('MERGES')", "MERGES_UNRESOLVED",
    ),
    Mutant(
        "M19-12", "input", "derive_terminal_status",
        "isinstance(value, int) replaces type(value) is int, admitting False as a valid counter",
        "_kill_m19_12", "Demo0SummaryInvalidError",
    ),
    Mutant(
        "M19-13", "ordering", "TERMINAL_BLOCKING_REASONS",
        "reversed end to end (shared with M19-14, M19-15, M19-16)",
        "_kill_m19_13_population_outranks_nonzero", "CONTROL_POPULATION_INCOMPLETE",
    ),
    Mutant(
        "M19-14", "ordering", "TERMINAL_BLOCKING_REASONS",
        "reversed end to end (shared with M19-13, M19-15, M19-16)",
        "_kill_m19_14_nonzero_outranks_unresolved", "MERGES_NONZERO",
    ),
    Mutant(
        "M19-15", "ordering", "TERMINAL_BLOCKING_REASONS",
        "reversed end to end (shared with M19-13, M19-14, M19-16)",
        "_kill_m19_15_tier_order_follows_section_seventeen",
        "LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED",
    ),
    Mutant(
        "M19-16", "ordering", "TERMINAL_BLOCKING_REASONS",
        "reversed end to end (shared with M19-13, M19-14, M19-15)",
        "test_the_terminal_precedence_order_is_pinned",
        "TERMINAL_BLOCKING_REASONS precedence order changed",
    ),
    Mutant(
        "M19-17", "function", "derive_terminal_status",
        "wholesale reimplementation that never inspects control_population",
        "_kill_m19_01_assertion", "CONTROL_POPULATION_INCOMPLETE",
    ),
    Mutant(
        "M19-18", "function", "_semantic_contradictions",
        "forced to always return [] (no contradiction is ever reported)",
        "_kill_m19_18_writer_disagreement_guard", "DID NOT RAISE",
    ),
    Mutant(
        "M19-19", "function", "_validate_input_schema",
        "replaced with a no-op that always returns []",
        "_kill_m19_19", "control_support_matrix",
    ),
    Mutant(
        "M19-20", "function", "INPUT_CONTRADICTION_CHECKS",
        "authority_record's entry replaced by a function that always returns []",
        "_make_contradiction_killer('authority_record')", "authority_record",
    ),
    Mutant(
        "M19-21", "function", "INPUT_CONTRADICTION_CHECKS",
        "control_support_matrix's entry replaced by a function that always returns []",
        "_make_contradiction_killer('control_support_matrix')", "control_support_matrix",
    ),
    Mutant(
        "M19-22", "function", "INPUT_CONTRADICTION_CHECKS",
        "execution_path_reconciliation's entry replaced by a function that always returns []",
        "_make_contradiction_killer('execution_path_reconciliation')",
        "execution_path_reconciliation",
    ),
    Mutant(
        "M19-23", "surviving", "INPUT_CONTRADICTION_CHECKS",
        "external_target_criteria's entry replaced by a function that always returns []",
        "_make_contradiction_killer('external_target_criteria')",
        "INERT: schema locks external_target_class const/candidates maxItems:0 -- the "
        "contradictory grid case is already INPUT_SCHEMA_INVALID before this check runs",
    ),
    Mutant(
        "M19-24", "function", "INPUT_CONTRADICTION_CHECKS",
        "evaluator_code_manifest's entry replaced by a function that always returns []",
        "_make_contradiction_killer('evaluator_code_manifest')", "evaluator_code_manifest",
    ),
    Mutant(
        "M19-25", "surviving", "INPUT_CONTRADICTION_CHECKS",
        "component_reuse_matrix's entry replaced by a function that always returns []",
        "_make_contradiction_killer('component_reuse_matrix')",
        "INERT: schema pins component_count and each component's spec_item by array position "
        "-- the contradictory grid case is already INPUT_SCHEMA_INVALID before this check runs",
    ),
    Mutant(
        "M19-26", "function", "INPUT_CONTRADICTION_CHECKS",
        "runtime_gap_matrix's entry replaced by a function that always returns []",
        "_make_contradiction_killer('runtime_gap_matrix')", "runtime_gap_matrix",
    ),
    Mutant(
        "M19-27", "function", "_required_field_defects",
        "replaced with a no-op that always returns []",
        "_kill_m19_27", "authority_record",
    ),
    Mutant(
        "M19-28", "function", "_parse_input_bytes",
        "an unparseable input silently becomes {} instead of raising",
        "_kill_m19_28", "authority_record",
    ),
    Mutant(
        "M19-29", "function", "control_id_integrity",
        "replaced with a no-op that never raises",
        "_kill_m19_29", "control_support_matrix",
    ),
    Mutant(
        "M19-30", "function", "_DIGIT_PATTERN",
        "replaced with a pattern that never matches (demo0_report)",
        "_kill_m19_30", "narrative",
        target_module=r,
    ),
    Mutant(
        "M19-31", "function", "_validate_summary_schema",
        "replaced with a no-op that always returns [] (demo0_report)",
        "_kill_m19_31", "summary",
        target_module=r,
    ),
    Mutant(
        "M19-32", "function", "_is_empty_value",
        "None no longer treated as empty (the pre-gap-closure body)",
        "_kill_m19_32", "evaluator_code_manifest",
    ),
    Mutant(
        "M19-33", "function", "_evaluator_code_manifest_structure_problems",
        "a non-list files value raises no problem (the pre-gap-closure body)",
        "_kill_m19_33", "files-string-length-equal-to-file_count",
    ),
    Mutant(
        "M19-34", "function", "INPUT_NULL_PERMITTED_POINTERS",
        "emptied, so the audited null at /ems/latest_tag is refused",
        "_kill_m19_34", "authority_record",
    ),
    Mutant(
        "M19-35", "function", "CITATION_FORBIDDEN_PATH_CHARACTERS",
        "emptied, so a backslash in the path half is no longer refused (demo0_report)",
        "_kill_m19_35", "DID NOT RAISE",
        target_module=r,
    ),
    Mutant(
        "M19-36", "function", "_citation_resolves_inside_citable_dir",
        "replaced with a function that always returns True (demo0_report)",
        "_kill_m19_36", "DID NOT RAISE",
        target_module=r,
    ),
)

assert tuple(mt.mutant_id for mt in _MUTANTS) == tuple(f"M19-{i:02d}" for i in range(1, 37)), (
    "_MUTANTS lost, gained, or reordered an entry"
)
assert sum(1 for mt in _MUTANTS if mt.kind == "input") == 12
assert sum(1 for mt in _MUTANTS if mt.kind == "ordering") == 4
assert sum(1 for mt in _MUTANTS if mt.kind == "function") == 18
assert sum(1 for mt in _MUTANTS if mt.kind == "surviving") == 2
assert set(_REPLACEMENTS) == {mt.mutant_id for mt in _MUTANTS}, (
    "_REPLACEMENTS drifted from _MUTANTS' id set"
)
assert set(_KILLERS) == {mt.mutant_id for mt in _MUTANTS}, "_KILLERS drifted from _MUTANTS' id set"


def _mutant_module(mutant: Mutant) -> object:
    return m if mutant.target_module is None else mutant.target_module


@contextlib.contextmanager
def apply_mutant(mutant: Mutant):
    """Applies `mutant`'s registered replacement over its declared `target` on
    `mutant.target_module` (`hayes_verify.demo0_summary` when unset), restoring the original in a
    `finally`."""
    replacement = _REPLACEMENTS[mutant.mutant_id]
    with apply_constant_mutant(_mutant_module(mutant), mutant.target, replacement):
        yield


def observe_red(mutant_id: str) -> None:
    """One-time RED helper (not a `test_*` name): applies the named mutant and calls its killer
    WITHOUT catching, so the defect's `AssertionError` propagates straight to the caller -- a
    bound-interpreter one-liner invoking this by name can be observed failing, non-interactively,
    before the killer is trusted (see `19-MUTATION-LEDGER.md`)."""
    mutant = next(mt for mt in _MUTANTS if mt.mutant_id == mutant_id)
    killer = _KILLERS[mutant.mutant_id]
    with apply_mutant(mutant):
        if mutant.kind == "input":
            observed = killer()
            assert observed == mutant.message_substring, (
                f"{mutant_id}: expected {mutant.message_substring!r}, observed {observed!r}"
            )
        else:
            killer()


# ---- D. Tests -------------------------------------------------------------------------------


@pytest.mark.parametrize("mutant", _MUTANTS, ids=[mt.mutant_id for mt in _MUTANTS])
def test_every_declared_mutant_is_killed_by_its_named_control(mutant: Mutant) -> None:
    """For `kind == "input"`: asserts the killer observes the expected reason unmutated, then
    asserts the mutated call observes something DIFFERENT (proving the swap is not vacuous). For
    `kind in {"ordering", "function"}`: the named killer must PASS unmutated and FAIL under the
    mutation, with `message_substring` present in the failure. For `kind == "surviving"`
    (plan 19-06, T-19-40's own disclosed finding): the named killer must PASS BOTH unmutated AND
    under the mutation -- proving, not merely asserting, that this specific input's schema
    shadows its own contradiction check (see `message_substring` for which arm)."""
    killer = _KILLERS[mutant.mutant_id]

    if mutant.kind == "input":
        observed = _run_leg(killer)
        assert observed == mutant.message_substring, (mutant.mutant_id, observed)
        with apply_mutant(mutant):
            mutated_observed = _run_leg(killer)
        assert mutated_observed != mutant.message_substring, (
            mutant.mutant_id,
            "mutation did not change the observed reason",
        )
        return

    if mutant.kind == "surviving":
        _run_leg(killer)  # passes unmutated
        with apply_mutant(mutant):
            _run_leg(killer)  # ALSO passes under the mutation -- the disclosed, inert finding
        return

    _run_leg(killer)  # unmutated: passes against the real system
    with apply_mutant(mutant), pytest.raises(AssertionError) as excinfo:
        _run_leg(killer)
    assert mutant.message_substring in str(excinfo.value), str(excinfo.value)


def test_the_terminal_precedence_order_is_pinned_directly() -> None:
    """The same assertion `M19-16`'s killer performs, run once here outside the mutation harness
    so an unparametrized collection of this whole file still exercises it directly (not only as
    a parametrized mutant id)."""
    test_the_terminal_precedence_order_is_pinned()


def test_demo_eligible_count_never_gates_the_terminal_status() -> None:
    signature = inspect.signature(m.derive_terminal_status)
    assert "demo_eligible_count" not in signature.parameters

    committed = json.loads(m.DEFAULT_OUTPUT_PATH.read_text(encoding="utf-8"))
    counters = {name: committed[name] for name in m.COUNTER_NAMES}
    before = m.derive_terminal_status(
        control_population=committed["CONTROL_POPULATION"], counters=counters
    )

    raised_eligible = committed["demo_eligible_count"] + 1
    raised_eligible_count_field = committed["DEMO_ELIGIBLE_CONTROL_COUNT"] + 1
    assert raised_eligible != committed["demo_eligible_count"]
    assert raised_eligible_count_field != committed["DEMO_ELIGIBLE_CONTROL_COUNT"]

    # derive_terminal_status has no eligibility parameter to pass the raised values to --
    # recomputing with the same control_population/counters is necessarily unaffected.
    after = m.derive_terminal_status(
        control_population=committed["CONTROL_POPULATION"], counters=counters
    )
    assert after == before


@pytest.mark.parametrize("bad_value", [False, None, 0.0, "0"])
def test_a_counter_that_is_not_an_integer_or_unresolved_is_refused(bad_value: object) -> None:
    facts = _baseline_facts()
    facts["counters"]["MERGES"] = bad_value
    with pytest.raises(m.Demo0SummaryInvalidError):
        _derive_dict(facts)


_LEDGER_ROW_RE: Final[re.Pattern[str]] = re.compile(r"^\| (M19-\d\d) \|")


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
    originals = {
        (id(_mutant_module(mutant)), mutant.target): getattr(_mutant_module(mutant), mutant.target)
        for mutant in _MUTANTS
    }
    for mutant in _MUTANTS:
        module = _mutant_module(mutant)
        with apply_mutant(mutant):
            pass
        restored = getattr(module, mutant.target)
        assert restored is originals[(id(module), mutant.target)], mutant.mutant_id


# ---- 51-32: no mutant may lie in or under the memoized milestone walk (R51-106 fix 4) ----

_WALK_PATH_SYMBOLS: Final[frozenset[str]] = frozenset(
    {
        "_default_walk",
        "walk_milestone_commits",
        "_read_commit_parents",
        "_is_ancestor_of",
        "_run_walk_git",
        "_walk_root_confirmed",
        "_require_walk_sha",
        "_WALK_COMMIT_SHA_RE",
        "_WALK_GIT_TIMEOUT_ERRORS",
        "WALK_GIT_TIMEOUT_ATTEMPTS",
        "_WALK_MEMO",
        "_walk_memo_key",
        "_copy_walk",
        "repository_root_confirmed",
        "resolve_head_commit",
        "BASELINE_COMMIT",
        "measure_counters",
        "measure_merges",
        "measure_pushes",
        "stream_git_object_provider",
    }
)


def _walk_targeting_mutants(mutants) -> list[str]:
    """The sorted ids of mutants whose target module is neither `demo0_summary` nor
    `demo0_report`, or whose target is a walk-path symbol (`_WALK_PATH_SYMBOLS`, read at call
    time). A memoized walk could hide such a mutant's effect from its killer."""
    return sorted(
        mt.mutant_id
        for mt in mutants
        if (_mutant_module(mt) is not m and _mutant_module(mt) is not r)
        or mt.target in _WALK_PATH_SYMBOLS
    )


def test_no_declared_mutant_targets_the_memoized_walk() -> None:
    assert _walk_targeting_mutants(_MUTANTS) == []
    missing = sorted(name for name in _WALK_PATH_SYMBOLS if not hasattr(m, name))
    assert missing == [], missing


def test_walk_target_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    planted = Mutant("M19-99", "function", "_read_commit_parents", "x", "x", "x")
    assert _walk_targeting_mutants((planted,)) == ["M19-99"]

    monkeypatch.setitem(globals(), "_WALK_PATH_SYMBOLS", frozenset())
    assert _walk_targeting_mutants((planted,)) == []

    monkeypatch.undo()
    assert _walk_targeting_mutants((planted,)) == ["M19-99"]


# ---- 51-33: a killer leg is retried on an environmental timeout (R51-106 fix 3) ----------------
# R51-107 `Harness-wide`: every killer leg of the generic test runs through `_run_leg`. R51-108
# `Raw and walk refusal`: the key is a raw TimeoutExpired or the WALK_GIT_TIMEOUT refusal only; a
# demo0_git_reader `TimeoutExpired: ` refusal is not retried (disclosed, not closed).


def test_a_raw_git_timeout_in_a_killer_leg_is_retried(monkeypatch: pytest.MonkeyPatch) -> None:
    mutant = next(mt for mt in _MUTANTS if mt.mutant_id == "M19-34")
    record: list[str] = []

    def fake() -> None:
        if m.INPUT_NULL_PERMITTED_POINTERS is _REPLACEMENTS["M19-34"]:
            record.append("mutated")
            raise AssertionError(("authority_record", "/ems/latest_tag", 6, "refused"))
        if not record:
            record.append("unmutated-timeout")
            raise m.stream_git_object_provider.subprocess.TimeoutExpired(["git"], 30)
        record.append("unmutated-ok")

    monkeypatch.setitem(_KILLERS, "M19-34", fake)
    test_every_declared_mutant_is_killed_by_its_named_control(mutant)
    assert record == ["unmutated-timeout", "unmutated-ok", "mutated"], record


def test_a_named_walk_timeout_in_a_killer_leg_is_retried(monkeypatch: pytest.MonkeyPatch) -> None:
    mutant = next(mt for mt in _MUTANTS if mt.mutant_id == "M19-34")
    record: list[str] = []
    walk_refusal = (
        f"Demo0SummaryRefusedError: walk_milestone_commits: {m.WALK_GIT_TIMEOUT}: "
        "git cat-file commit timed out"
    )

    def fake() -> None:
        if m.INPUT_NULL_PERMITTED_POINTERS is _REPLACEMENTS["M19-34"]:
            record.append("mutated")
            raise AssertionError(("authority_record", "/ems/latest_tag", 6, "refused"))
        if not record:
            record.append("unmutated-timeout")
            raise AssertionError(("authority_record", "/ems/latest_tag", 6, walk_refusal))
        record.append("unmutated-ok")

    monkeypatch.setitem(_KILLERS, "M19-34", fake)
    test_every_declared_mutant_is_killed_by_its_named_control(mutant)
    assert record == ["unmutated-timeout", "unmutated-ok", "mutated"], record


KILLER_LEG_TIMEOUT_ATTEMPTS: Final[int] = 3


class _KillerLegTimeoutPersisted(RuntimeError):
    """A killer leg's environmental timeout outlasted every attempt: an error, never a kill."""


def _is_environmental_timeout(exc: BaseException) -> bool:
    """R51-108 `Raw and walk refusal`: a raw TimeoutExpired, or the WALK_GIT_TIMEOUT refusal (in a
    killer's AssertionError, carried by stderr); nothing else, so a demo0_git_reader
    `TimeoutExpired: ` refusal is not retried (disclosed, not closed). R51-125: the key is the
    refusal prefix `walk_milestone_commits: WALK_GIT_TIMEOUT:`, never the bare token."""
    return isinstance(exc, m.stream_git_object_provider.subprocess.TimeoutExpired) or (
        f"walk_milestone_commits: {m.WALK_GIT_TIMEOUT}:" in str(exc)
    )


def _run_leg(leg: object) -> object:
    """Runs one killer leg, re-running it on an environmental timeout (R51-106 fix 3, R51-107
    `Harness-wide`), `KILLER_LEG_TIMEOUT_ATTEMPTS` attempts in all. Any other `Exception` is
    re-raised at once; a `BaseException` such as `pytest.fail.Exception` is never caught. A timeout
    that persists raises `_KillerLegTimeoutPersisted`: not an `AssertionError`, so never a kill."""
    attempts = KILLER_LEG_TIMEOUT_ATTEMPTS
    last: Exception | None = None
    for _attempt in range(attempts):
        try:
            return leg()
        except Exception as exc:
            if not _is_environmental_timeout(exc):
                raise
            last = exc
    raise _KillerLegTimeoutPersisted(
        f"killer leg {getattr(leg, '__name__', leg)!r}: an environmental timeout persisted "
        f"through {attempts} attempt(s); counted neither as a kill nor as a pass"
    ) from last


def _m19_34_mutant() -> Mutant:
    return next(mt for mt in _MUTANTS if mt.mutant_id == "M19-34")


def _walk_timeout_failure() -> AssertionError:
    """The shape a converted walk timeout leaves in the M19-34 killer: its AssertionError holds
    stderr, and stderr holds the WALK_GIT_TIMEOUT refusal. It also names `authority_record`,
    M19-34's message_substring, so only the retry key stops it from reading as a kill."""
    refusal = (
        f"Demo0SummaryRefusedError: walk_milestone_commits: {m.WALK_GIT_TIMEOUT}: "
        "git cat-file commit timed out"
    )
    return AssertionError(("authority_record", "/ems/latest_tag", 6, refusal))


def _leg_failing_first(exc: Exception) -> tuple[object, list[int]]:
    calls: list[int] = []

    def leg() -> str:
        calls.append(1)
        if len(calls) == 1:
            raise exc
        return "passed"

    return leg, calls


def _leg_always_failing(fail: object) -> tuple[object, list[int]]:
    calls: list[int] = []

    def leg() -> None:
        calls.append(1)
        fail()

    return leg, calls


def _m19_34_fake_timing_out_when_mutated(record: list[str]) -> object:
    def fake() -> None:
        if m.INPUT_NULL_PERMITTED_POINTERS is _REPLACEMENTS["M19-34"]:
            record.append("mutated")
            raise _walk_timeout_failure()
        record.append("unmutated-ok")

    return fake


def test_a_persisting_environmental_timeout_is_never_counted_as_a_kill(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[int] = []

    def leg() -> None:
        calls.append(1)
        raise _walk_timeout_failure()

    with pytest.raises(_KillerLegTimeoutPersisted) as excinfo:
        _run_leg(leg)
    assert len(calls) == KILLER_LEG_TIMEOUT_ATTEMPTS == 3, calls
    assert not isinstance(excinfo.value, AssertionError)
    assert m.WALK_GIT_TIMEOUT in str(excinfo.value.__cause__)

    record: list[str] = []
    monkeypatch.setitem(_KILLERS, "M19-34", _m19_34_fake_timing_out_when_mutated(record))
    with pytest.raises(_KillerLegTimeoutPersisted):
        test_every_declared_mutant_is_killed_by_its_named_control(_m19_34_mutant())
    assert record == ["unmutated-ok"] + ["mutated"] * KILLER_LEG_TIMEOUT_ATTEMPTS, record


def test_a_genuine_killer_failure_is_never_retried() -> None:
    residual = (
        "Demo0SummaryRefusedError: measure_counters: HAYES_REPOSITORY_UNRESOLVED: "
        "TimeoutExpired: Command 'git' timed out after 30 seconds"
    )

    def genuine_kill() -> None:
        raise AssertionError(
            ("authority_record", "/ems/latest_tag", 6, "INPUT_REQUIRED_FIELD_NULL")
        )

    def did_not_raise() -> None:
        pytest.fail("DID NOT RAISE Demo0SummaryRefusedError")

    def git_reader_residual() -> None:
        # R51-108: the disclosed residual -- a demo0_git_reader timeout inside another refusal.
        raise AssertionError(("authority_record", "/ems/latest_tag", 6, residual))

    for fail, expected in (
        (genuine_kill, AssertionError),
        (did_not_raise, pytest.fail.Exception),
        (git_reader_residual, AssertionError),
    ):
        leg, calls = _leg_always_failing(fail)
        with pytest.raises(expected):
            _run_leg(leg)
        assert calls == [1], (fail.__name__, calls)


def test_the_walk_timeout_reason_appears_in_no_mutant_message() -> None:
    for mt in _MUTANTS:
        assert m.WALK_GIT_TIMEOUT not in mt.message_substring, mt.mutant_id
        assert "TimeoutExpired" not in mt.message_substring, mt.mutant_id


def test_killer_leg_retry_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(globals(), "KILLER_LEG_TIMEOUT_ATTEMPTS", 1)
    leg, calls = _leg_failing_first(_walk_timeout_failure())
    with pytest.raises(_KillerLegTimeoutPersisted):
        _run_leg(leg)
    assert calls == [1], calls

    monkeypatch.undo()
    leg, calls = _leg_failing_first(_walk_timeout_failure())
    assert _run_leg(leg) == "passed"
    assert calls == [1, 1], calls


def test_killer_leg_timeout_key_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    timeout_expired = m.stream_git_object_provider.subprocess.TimeoutExpired
    monkeypatch.setitem(globals(), "_is_environmental_timeout", lambda exc: False)
    leg, calls = _leg_failing_first(timeout_expired(["git"], 30))
    with pytest.raises(timeout_expired):
        _run_leg(leg)
    assert calls == [1], calls

    monkeypatch.undo()
    leg, calls = _leg_failing_first(timeout_expired(["git"], 30))
    assert _run_leg(leg) == "passed"
    assert calls == [1, 1], calls


def test_killer_leg_persisting_error_kind_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class _CountedAsKill(AssertionError):
        """The disarm: a persisting timeout that IS an AssertionError naming `authority_record`."""

        def __init__(self, *args: object) -> None:
            super().__init__("authority_record", *args)

    record: list[str] = []
    monkeypatch.setitem(_KILLERS, "M19-34", _m19_34_fake_timing_out_when_mutated(record))
    monkeypatch.setitem(globals(), "_KillerLegTimeoutPersisted", _CountedAsKill)
    test_every_declared_mutant_is_killed_by_its_named_control(_m19_34_mutant())  # a "kill"
    assert record == ["unmutated-ok"] + ["mutated"] * KILLER_LEG_TIMEOUT_ATTEMPTS, record

    monkeypatch.undo()
    record.clear()
    monkeypatch.setitem(_KILLERS, "M19-34", _m19_34_fake_timing_out_when_mutated(record))
    with pytest.raises(_KillerLegTimeoutPersisted):
        test_every_declared_mutant_is_killed_by_its_named_control(_m19_34_mutant())
    assert record == ["unmutated-ok"] + ["mutated"] * KILLER_LEG_TIMEOUT_ATTEMPTS, record


# ---- 51-36: the environmental-timeout key is the refusal prefix (R51-125) ----


def test_an_assertion_quoting_the_walk_timeout_token_is_not_environmental() -> None:
    quoting = AssertionError(
        (
            "authority_record",
            "/ems/latest_tag",
            6,
            "stderr held no " + m.WALK_GIT_TIMEOUT + " refusal",
        )
    )
    assert _is_environmental_timeout(quoting) is False

    def quote_the_token() -> None:
        raise quoting

    leg, calls = _leg_always_failing(quote_the_token)
    with pytest.raises(AssertionError):
        _run_leg(leg)
    assert calls == [1], calls
    assert _is_environmental_timeout(_walk_timeout_failure()) is True
