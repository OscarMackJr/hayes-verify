"""The per-input by per-defect refusal grid for both DEMO-0 builders (Phase 19 plan 19-06,
T-19-38, T-19-39, TEST-02).

Phases 15-18's own tests prove each closed-phase module refuses on its own malformed input.
This file proves the SAME class of defect refuses against Phase 19's OWN builders --
`hayes_verify.demo0_summary` and `hayes_verify.demo0_report` -- reading their own seven-input (or,
for the report, summary-plus-narrative) surface, not by citing a Phase 15-18 test as if it covered
Phase 19's code too (D19-26).

**Grid shape.** For each of the seven summary inputs, six defect classes: an absent file, bytes
that do not parse as JSON, a JSON root that is not an object, an empty object, a schema violation
on a field the narrow required-field check below does not itself read, and the one declared
semantic contradiction for that input. For each declared required field (`hayes_verify.
demo0_summary.INPUT_REQUIRED_FIELDS`), removal and (where emptiness is not declared permitted)
emptying. For the report, the same defect classes against a summary copy, plus the narrative
defects plan 19-05 already declared reasons for.

Every case builds a `tmp_path` copy of the seven committed `generated/demo/*.json` inputs (plus,
for report cases, the committed summary and narrative), injects exactly one defect, runs the
target module's own `main()` against that copy, and asserts the refused exit code, the exact
reason on stderr, and that no output file exists -- except a field whose emptiness is declared
permitted, which is asserted ACCEPTED (exit 0, output written).

**Disclosed exceptions -- two inputs' `contradictory` case is schema-shadowed.** Each of the
seven `INPUT_CONTRADICTION_CHECKS` functions is implemented exactly as plan 19-06 Task 1
specifies. For two inputs, EVERY record that would trip the declared contradiction is ALSO
schema-invalid under the committed schema, and `INPUT_DEFECT_ORDER` ranks `INPUT_SCHEMA_INVALID`
ahead of `INPUT_SEMANTICALLY_CONTRADICTORY` -- so the genuine, measured runtime reason for these
two inputs' `contradictory` case is `INPUT_SCHEMA_INVALID`, recorded here as measured rather than
forced to agree with the other five inputs (CLAUDE.md's own rule: a claimed check must be shown
to actually fire, not merely asserted):

- `external_target_criteria`: `schemas/demo0_external_target_criteria.schema.json` locks
  `external_target_class` to `const: BLOCKED` and `candidates` to `maxItems: 0` (TGT-01's
  no-target guarantee for this milestone).
- `component_reuse_matrix`: `schemas/demo0_component_reuse_matrix.schema.json` locks
  `component_count` to `const: 14`, `components` to exactly 14 items, and each component's own
  `spec_item` to a `const` pinned to its array position (verified: `components[1].spec_item`
  forced equal to `components[0].spec_item` reports `2 was expected` -- a real schema error).

**Corrected 2026-09-14 (orchestrator measurement + developer ruling "kill M19-26").**
`runtime_gap_matrix` was originally believed to be a third schema-shadowed input, on the
assumption that `gap_number` is position-pinned the same way `component_reuse_matrix`'s
`spec_item` is. Measured directly: `schemas/demo0_runtime_gap_matrix.schema.json`'s `gap_record`
`$def` (used identically for every array position, no `prefixItems`) declares `gap_number` as a
bare `enum: [1, 2, 3]` with no `uniqueItems` on the `gaps` array and no per-position `const` --
only `gap_count`'s own `const: 3` and `gaps`' own `minItems`/`maxItems: 3` are locked. Setting
`gaps[1].gap_number` equal to `gaps[0].gap_number` (gap numbers `[1, 1, 3]`) therefore validates
with zero schema errors, and IS caught by `_runtime_gap_matrix_contradictions`'s own
duplicate-`gap_number` check -- the `runtime_gap_matrix-contradictory` case below now exercises
exactly that record and observes `INPUT_SEMANTICALLY_CONTRADICTORY`, not
`INPUT_SCHEMA_INVALID`. `_apply_contradictory`'s own injector asserts schema-validity inline so
this fact cannot silently regress.

See `19-06-SUMMARY.md` Deviations for the full disposition.

**Plan 19-10 (CR-02, T-19-38, T-19-39).** A present-but-null required field, and a non-list
`evaluator_code_manifest.files`, previously passed `load_summary_inputs` and produced a written
summary -- the CR-02 defect. Per the developer's 2026-09-15 ruling ("Authorize gap-closure fix"),
`None` is now treated as empty everywhere except the one audited legitimate null
(`authority_record`'s `/ems/latest_tag`, D15-18, a tagless repository), and `files` must be a
list. See `19-RECONCILIATION-DECISIONS.md` section 5 for the null-legitimacy audit this plan's
`INPUT_NULL_PERMITTED_POINTERS` is built from.

Reproduction command (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo0_terminal_refusals.py --basetemp=.pytest-temp-19
"""

from __future__ import annotations

import contextlib
import io
import json
import shutil
from pathlib import Path
from typing import Final

import pytest
import test_demo0_summary as _summary_tests
from jsonschema import Draft202012Validator

from hayes_verify import demo0_report, demo0_summary
from hayes_verify.demo0_execution_path_reconciliation import DEMO_READY_ANSWERS

_REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
_DEMO_DIR: Final[Path] = _REPOSITORY_ROOT / "generated" / "demo"
_NARRATIVE_PATH: Final[Path] = _REPOSITORY_ROOT / "docs" / "demo" / "DEMO_0_REPORT_NARRATIVE.json"

_FILENAME_BY_NAME: Final[dict[str, str]] = dict(demo0_summary.REQUIRED_INPUTS)
_INPUT_NAMES: Final[tuple[str, ...]] = tuple(name for name, _ in demo0_summary.REQUIRED_INPUTS)

# ---------------------------------------------------------------------------------------------
# A. Fixture plumbing: copy the committed inputs into tmp_path, apply exactly one defect.
# ---------------------------------------------------------------------------------------------


def _copy_inputs(tmp_path: Path) -> None:
    """Copies the seven committed `generated/demo/*.json` inputs and the committed narrative
    source into `tmp_path` -- one clean baseline every case mutates from. Deliberately does NOT
    copy `demo_0_summary.json`: that path is `run_summary`'s OUTPUT, and pre-seeding it there
    would make `output_exists` trivially true regardless of whether `main()` wrote anything."""
    demo_dir = tmp_path / "generated" / "demo"
    demo_dir.mkdir(parents=True)
    for _name, filename in demo0_summary.REQUIRED_INPUTS:
        shutil.copy2(_DEMO_DIR / filename, demo_dir / filename)
    docs_dir = tmp_path / "docs" / "demo"
    docs_dir.mkdir(parents=True)
    shutil.copy2(_NARRATIVE_PATH, docs_dir / "DEMO_0_REPORT_NARRATIVE.json")


def _copy_report_summary(tmp_path: Path) -> None:
    """Adds the committed `demo_0_summary.json` into `tmp_path` -- only report cases need this;
    `run_report`'s `--summary` reads it as an input, and it is never `run_report`'s output path
    (that is the `.md` report itself)."""
    demo_dir = tmp_path / "generated" / "demo"
    shutil.copy2(_DEMO_DIR / "demo_0_summary.json", demo_dir / "demo_0_summary.json")


def _apply_schema_invalid(_name: str, record: dict) -> None:
    """Universal schema-invalid injector: every one of the seven inputs' schemas (and the
    evaluator-code-manifest's `MANIFEST_KEYS` key-shape check) rejects an unexpected top-level
    key -- a field the narrow `INPUT_REQUIRED_FIELDS` check never reads."""
    record["__schema_invalid_defect__"] = True


def _apply_contradictory(name: str, record: dict) -> None:
    """One genuine violation of that input's own `INPUT_CONTRADICTION_CHECKS` entry -- schema
    -compatible where the committed schema allows it, and documented in the module docstring
    above for the three inputs where it does not."""
    if name == "authority_record":
        # Reordering keeps VALIDATED_CONTROL_IDS schema-valid (minItems/maxItems/uniqueItems
        # only -- no ordering constraint) while making the raw list disagree, by exact equality,
        # with EXPECTED_CONTROL_IDS's ascending order.
        population = record["population_gate_result"]
        population["VALIDATED_CONTROL_IDS"] = list(reversed(population["VALIDATED_CONTROL_IDS"]))
    elif name == "control_support_matrix":
        record["derived_counts"]["machine_ready_count"] = (
            record["derived_counts"]["machine_ready_count"] + 1
        )
    elif name == "execution_path_reconciliation":
        # Leaves the top-level generic_cli_demo_ready (and the published_gap it is schema-tied
        # to) untouched; makes every answer agree with DEMO_READY_ANSWERS instead, so the
        # recomputed derive_generic_cli_demo_ready(answers) flips to True while the stored flag
        # stays False -- the schema has no cross-field constraint tying `answer` to `demo_ready`.
        for answer in record["answers"]:
            answer["answer"] = DEMO_READY_ANSWERS[answer["question_id"]]
    elif name == "external_target_criteria":
        # Disclosed exception (module docstring above): also schema-invalid, observed reason is
        # INPUT_SCHEMA_INVALID.
        record["candidates"] = ["a-non-empty-candidate-value"]
    elif name == "evaluator_code_manifest":
        record["file_count"] = record["file_count"] + 1
    elif name == "component_reuse_matrix":
        # Disclosed exception (module docstring above): also schema-invalid, observed reason is
        # INPUT_SCHEMA_INVALID.
        record["component_count"] = record["component_count"] + 1
    elif name == "runtime_gap_matrix":
        # Corrected 2026-09-14 (orchestrator measurement + developer ruling): gap_number is a
        # bare enum with no per-position const and no uniqueItems on the gaps array, so
        # duplicating one (leaving gap_count and the array length untouched) stays schema-valid
        # while still tripping _runtime_gap_matrix_contradictions's own duplicate-gap_number
        # check. Asserted inline so this fact cannot silently regress.
        record["gaps"][1]["gap_number"] = record["gaps"][0]["gap_number"]
        _assert_schema_valid("runtime_gap_matrix", record)
    else:
        raise ValueError(f"no contradiction injector declared for {name!r}")


def _assert_schema_valid(name: str, record: dict) -> None:
    """Guards a `contradictory` injector's own claim to be schema-compatible: validates `record`
    against `name`'s own committed schema and fails loudly (never silently) if it is not."""
    schema_filename = demo0_summary.INPUT_SCHEMAS[name]
    assert schema_filename is not None, f"{name} has no declared JSON schema to validate against"
    schema_path = demo0_summary._REPOSITORY_ROOT / "schemas" / schema_filename
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    errors = list(Draft202012Validator(schema).iter_errors(record))
    assert not errors, (name, [f"{e.json_path}: {e.message}" for e in errors])


def inject(tmp_path: Path, name: str, defect: str) -> None:
    """Applies exactly one `defect` to the copy of input `name` inside `tmp_path`."""
    filename = _FILENAME_BY_NAME[name]
    path = tmp_path / "generated" / "demo" / filename
    if defect == "missing":
        path.unlink()
        return
    if defect == "unparseable":
        path.write_bytes(b"{not json")
        return
    if defect == "root_not_object":
        path.write_text("[]", encoding="utf-8")
        return
    if defect == "empty_object":
        path.write_text("{}", encoding="utf-8")
        return
    record = json.loads(path.read_text(encoding="utf-8"))
    if defect == "schema_invalid":
        _apply_schema_invalid(name, record)
    elif defect == "contradictory":
        _apply_contradictory(name, record)
    else:
        raise ValueError(f"unknown defect: {defect!r}")
    path.write_text(json.dumps(record), encoding="utf-8")


def _remove_pointer(record: dict, pointer: str) -> None:
    segments = pointer.strip("/").split("/")
    node = record
    for segment in segments[:-1]:
        node = node[segment]
    del node[segments[-1]]


def _empty_pointer(record: dict, pointer: str) -> None:
    segments = pointer.strip("/").split("/")
    node = record
    for segment in segments[:-1]:
        node = node[segment]
    key = segments[-1]
    current = node[key]
    if isinstance(current, str):
        node[key] = ""
    elif isinstance(current, list):
        node[key] = []
    elif isinstance(current, dict):
        node[key] = {}
    else:
        raise TypeError(f"cannot empty a non-container value at {pointer!r}: {current!r}")


def _null_pointer(record: dict, pointer: str) -> None:
    """Sets the resolved key to `None`, using the same walk as `_remove_pointer` (plan 19-10,
    CR-02)."""
    segments = pointer.strip("/").split("/")
    node = record
    for segment in segments[:-1]:
        node = node[segment]
    node[segments[-1]] = None


def inject_field(tmp_path: Path, name: str, pointer: str, mode: str) -> None:
    """Applies `mode` (`"absent"`, `"empty"` or `"null"`) to the declared required field
    `pointer` of input `name`'s copy inside `tmp_path`."""
    filename = _FILENAME_BY_NAME[name]
    path = tmp_path / "generated" / "demo" / filename
    record = json.loads(path.read_text(encoding="utf-8"))
    if mode == "absent":
        _remove_pointer(record, pointer)
    elif mode == "empty":
        _empty_pointer(record, pointer)
    elif mode == "null":
        _null_pointer(record, pointer)
    else:
        raise ValueError(f"unknown mode: {mode!r}")
    path.write_text(json.dumps(record), encoding="utf-8")


def _committed_value(name: str, pointer: str) -> object:
    filename = _FILENAME_BY_NAME[name]
    record = json.loads((_DEMO_DIR / filename).read_text(encoding="utf-8"))
    return demo0_summary._resolve_json_pointer(record, pointer)


# ---------------------------------------------------------------------------------------------
# B. run_summary / run_report: call each module's own `main()` against a `tmp_path` copy.
# ---------------------------------------------------------------------------------------------


def run_summary(tmp: Path) -> tuple[int, str, bool]:
    """Runs `hayes_verify.demo0_summary.main` with every path pointed into `tmp`, capturing
    stderr. Returns `(exit_code, stderr, output_exists)`."""
    output_path = tmp / "generated" / "demo" / "demo_0_summary.json"
    stderr = io.StringIO()
    with contextlib.redirect_stderr(stderr):
        exit_code = demo0_summary.main(
            [
                "--inputs-dir",
                str(tmp / "generated" / "demo"),
                "--output",
                str(output_path),
            ]
        )
    return exit_code, stderr.getvalue(), output_path.is_file()


def run_report(tmp: Path) -> tuple[int, str, bool]:
    """Runs `hayes_verify.demo0_report.main` with every path pointed into `tmp`, capturing
    stderr. Returns `(exit_code, stderr, output_exists)`."""
    output_path = tmp / "docs" / "demo" / "DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md"
    stderr = io.StringIO()
    with contextlib.redirect_stderr(stderr):
        exit_code = demo0_report.main(
            [
                "--repository-root",
                str(tmp),
                "--summary",
                str(tmp / "generated" / "demo" / "demo_0_summary.json"),
                "--narrative",
                str(tmp / "docs" / "demo" / "DEMO_0_REPORT_NARRATIVE.json"),
                "--output",
                str(output_path),
            ]
        )
    return exit_code, stderr.getvalue(), output_path.is_file()


# ---------------------------------------------------------------------------------------------
# C. Test 1 -- the seven-input by six-defect grid.
# ---------------------------------------------------------------------------------------------

_DEFECT_TYPES: Final[tuple[str, ...]] = (
    "missing",
    "unparseable",
    "root_not_object",
    "empty_object",
    "schema_invalid",
    "contradictory",
)

_EXPECTED_REASON_BY_DEFECT: Final[dict[str, str]] = {
    "missing": demo0_summary.INPUT_MISSING,
    "unparseable": demo0_summary.INPUT_UNPARSEABLE,
    "root_not_object": demo0_summary.INPUT_ROOT_NOT_OBJECT,
    "empty_object": demo0_summary.INPUT_REQUIRED_FIELD_ABSENT,
    "schema_invalid": demo0_summary.INPUT_SCHEMA_INVALID,
    "contradictory": demo0_summary.INPUT_SEMANTICALLY_CONTRADICTORY,
}

# Disclosed exceptions -- see module docstring.
_CONTRADICTORY_REASON_OVERRIDE: Final[dict[str, str]] = {
    "external_target_criteria": demo0_summary.INPUT_SCHEMA_INVALID,
    "component_reuse_matrix": demo0_summary.INPUT_SCHEMA_INVALID,
}

_INPUT_DEFECT_CASES: Final[tuple[tuple[str, str], ...]] = tuple(
    (name, defect) for name in _INPUT_NAMES for defect in _DEFECT_TYPES
)


@pytest.mark.parametrize(
    ("name", "defect"),
    _INPUT_DEFECT_CASES,
    ids=[f"{name}-{defect}" for name, defect in _INPUT_DEFECT_CASES],
)
def test_a_defective_summary_input_is_refused_and_writes_nothing(
    name: str, defect: str, tmp_path: Path
) -> None:
    _copy_inputs(tmp_path)
    inject(tmp_path, name, defect)
    exit_code, stderr, output_exists = run_summary(tmp_path)

    expected_reason = _EXPECTED_REASON_BY_DEFECT[defect]
    if defect == "contradictory":
        expected_reason = _CONTRADICTORY_REASON_OVERRIDE.get(name, expected_reason)

    assert exit_code == demo0_summary.EXIT_SUMMARY_REFUSED, (name, defect, exit_code, stderr)
    assert expected_reason in stderr, (name, defect, expected_reason, stderr)
    assert f"{name}:" in stderr, (name, defect, stderr)
    assert not output_exists, (name, defect, stderr)


# ---------------------------------------------------------------------------------------------
# D. Test 2 -- every declared required field, removed.
# ---------------------------------------------------------------------------------------------

_REQUIRED_FIELD_CASES: Final[tuple[tuple[str, str, bool], ...]] = tuple(
    (input_name, pointer, empty_permitted)
    for input_name, declarations in demo0_summary.INPUT_REQUIRED_FIELDS.items()
    for pointer, empty_permitted in declarations
)


@pytest.mark.parametrize(
    ("name", "pointer", "empty_permitted"),
    _REQUIRED_FIELD_CASES,
    ids=[f"{name}-{pointer}" for name, pointer, _empty_permitted in _REQUIRED_FIELD_CASES],
)
def test_a_required_field_that_is_absent_is_refused_and_writes_nothing(
    name: str, pointer: str, empty_permitted: bool, tmp_path: Path
) -> None:
    del empty_permitted  # absence is always refused, regardless of whether emptiness is permitted
    _copy_inputs(tmp_path)
    inject_field(tmp_path, name, pointer, "absent")
    exit_code, stderr, output_exists = run_summary(tmp_path)

    assert exit_code == demo0_summary.EXIT_SUMMARY_REFUSED, (name, pointer, exit_code, stderr)
    assert demo0_summary.INPUT_REQUIRED_FIELD_ABSENT in stderr, (name, pointer, stderr)
    assert pointer in stderr, (name, pointer, stderr)
    assert not output_exists, (name, pointer, stderr)


# ---------------------------------------------------------------------------------------------
# E. Test 3 -- every declared required field, emptied (excluding fields with no meaningful
#    "empty" value, and fields whose own declared children would confound a per-pointer read).
# ---------------------------------------------------------------------------------------------


def _has_declared_children(input_name: str, pointer: str) -> bool:
    pointers = [p for p, _ in demo0_summary.INPUT_REQUIRED_FIELDS[input_name]]
    return any(other != pointer and other.startswith(pointer + "/") for other in pointers)


def _emptiable_required_fields() -> tuple[tuple[str, str, bool], ...]:
    cases: list[tuple[str, str, bool]] = []
    for input_name, pointer, empty_permitted in _REQUIRED_FIELD_CASES:
        if _has_declared_children(input_name, pointer):
            continue
        value = _committed_value(input_name, pointer)
        if isinstance(value, (str, list, dict)):
            cases.append((input_name, pointer, empty_permitted))
    return tuple(cases)


_EMPTY_TEST_CASES: Final[tuple[tuple[str, str, bool], ...]] = _emptiable_required_fields()


@pytest.mark.parametrize(
    ("name", "pointer", "empty_permitted"),
    _EMPTY_TEST_CASES,
    ids=[f"{name}-{pointer}" for name, pointer, _empty_permitted in _EMPTY_TEST_CASES],
)
def test_a_required_field_that_is_empty_is_refused_unless_emptiness_is_permitted(
    name: str, pointer: str, empty_permitted: bool, tmp_path: Path
) -> None:
    _copy_inputs(tmp_path)
    inject_field(tmp_path, name, pointer, "empty")
    exit_code, stderr, output_exists = run_summary(tmp_path)

    if empty_permitted:
        assert exit_code == 0, (name, pointer, exit_code, stderr)
        assert output_exists, (name, pointer, stderr)
        return

    assert exit_code == demo0_summary.EXIT_SUMMARY_REFUSED, (name, pointer, exit_code, stderr)
    assert demo0_summary.INPUT_REQUIRED_FIELD_EMPTY in stderr, (name, pointer, stderr)
    assert pointer in stderr, (name, pointer, stderr)
    assert not output_exists, (name, pointer, stderr)


# ---------------------------------------------------------------------------------------------
# E.1 Test 3b -- every declared required field, set to a present null (plan 19-10, CR-02).
# ---------------------------------------------------------------------------------------------

_PINNED_NULL_PERMITTED: Final[frozenset[tuple[str, str]]] = frozenset(
    {("authority_record", "/ems/latest_tag")}
)


def _first_declared_child(input_name: str, pointer: str) -> str | None:
    """Returns the first pointer, in `INPUT_REQUIRED_FIELDS[input_name]` declaration order, that
    is a declared child of `pointer` (starts with `pointer + "/"`) -- or `None` if `pointer` has
    no declared children."""
    for other, _empty_permitted in demo0_summary.INPUT_REQUIRED_FIELDS[input_name]:
        if other.startswith(pointer + "/"):
            return other
    return None


_NULL_FIELD_CASES: Final[tuple[tuple[str, str], ...]] = tuple(
    (input_name, pointer)
    for input_name, declarations in demo0_summary.INPUT_REQUIRED_FIELDS.items()
    for pointer, _empty_permitted in declarations
)


@pytest.mark.parametrize(
    ("name", "pointer"),
    _NULL_FIELD_CASES,
    ids=[f"{name}-{pointer}" for name, pointer in _NULL_FIELD_CASES],
)
def test_a_required_field_that_is_null_is_refused_unless_null_is_permitted(
    name: str, pointer: str, tmp_path: Path
) -> None:
    _copy_inputs(tmp_path)
    inject_field(tmp_path, name, pointer, "null")
    exit_code, stderr, output_exists = run_summary(tmp_path)

    if (name, pointer) in _PINNED_NULL_PERMITTED:
        assert exit_code == 0, (name, pointer, exit_code, stderr)
        assert output_exists, (name, pointer, stderr)
        return

    child = _first_declared_child(name, pointer)
    if child is not None:
        assert exit_code == demo0_summary.EXIT_SUMMARY_REFUSED, (
            name,
            pointer,
            exit_code,
            stderr,
        )
        assert f"{name}: {demo0_summary.INPUT_REQUIRED_FIELD_ABSENT}: {child}" in stderr, (
            name,
            pointer,
            child,
            stderr,
        )
        assert not output_exists, (name, pointer, stderr)
        return

    assert exit_code == demo0_summary.EXIT_SUMMARY_REFUSED, (name, pointer, exit_code, stderr)
    assert f"{name}: {demo0_summary.INPUT_REQUIRED_FIELD_EMPTY}: {pointer}" in stderr, (
        name,
        pointer,
        stderr,
    )
    assert not output_exists, (name, pointer, stderr)


# ---------------------------------------------------------------------------------------------
# E.2 Test 3c -- a non-list evaluator_code_manifest `files` value (plan 19-10, CR-02).
# ---------------------------------------------------------------------------------------------

_MANIFEST_FILES_CASES: Final[tuple[str, ...]] = (
    "files-null-file_count-zero",
    "files-string-length-equal-to-file_count",
    "files-object-with-file_count-keys",
    "files-integer",
    "files-boolean",
)


def _apply_manifest_files_case(case: str, record: dict) -> None:
    if case == "files-null-file_count-zero":
        record["files"] = None
        record["file_count"] = 0
    elif case == "files-string-length-equal-to-file_count":
        record["files"] = "x" * record["file_count"]
    elif case == "files-object-with-file_count-keys":
        record["files"] = {str(i): i for i in range(record["file_count"])}
    elif case == "files-integer":
        record["files"] = 7
    elif case == "files-boolean":
        record["files"] = True
    else:
        raise ValueError(f"unknown manifest files case: {case!r}")


def _manifest_files_case_id(case: str) -> str:
    return f"test_a_non_list_manifest_files_value_is_refused_and_writes_nothing[{case}]"


_MANIFEST_FILES_EXPECTED: Final[dict[str, str]] = {
    "files-null-file_count-zero": (
        f"evaluator_code_manifest: {demo0_summary.INPUT_REQUIRED_FIELD_EMPTY}: /files"
    ),
    "files-string-length-equal-to-file_count": (
        f"evaluator_code_manifest: {demo0_summary.INPUT_SCHEMA_INVALID}: files is not a list"
    ),
    "files-object-with-file_count-keys": (
        f"evaluator_code_manifest: {demo0_summary.INPUT_SCHEMA_INVALID}: files is not a list"
    ),
    "files-integer": (
        f"evaluator_code_manifest: {demo0_summary.INPUT_SCHEMA_INVALID}: files is not a list"
    ),
    "files-boolean": (
        f"evaluator_code_manifest: {demo0_summary.INPUT_SCHEMA_INVALID}: files is not a list"
    ),
}


@pytest.mark.parametrize("case", _MANIFEST_FILES_CASES, ids=list(_MANIFEST_FILES_CASES))
def test_a_non_list_manifest_files_value_is_refused_and_writes_nothing(
    case: str, tmp_path: Path
) -> None:
    _copy_inputs(tmp_path)
    path = tmp_path / "generated" / "demo" / _FILENAME_BY_NAME["evaluator_code_manifest"]
    record = json.loads(path.read_text(encoding="utf-8"))
    _apply_manifest_files_case(case, record)
    path.write_text(json.dumps(record), encoding="utf-8")
    exit_code, stderr, output_exists = run_summary(tmp_path)

    assert exit_code == demo0_summary.EXIT_SUMMARY_REFUSED, (case, exit_code, stderr)
    assert _MANIFEST_FILES_EXPECTED[case] in stderr, (case, stderr)
    assert not output_exists, (case, stderr)


def test_null_is_permitted_only_where_the_input_schema_accepts_null() -> None:
    """Repeats section 5.1's schema measurement for all 31 declared pointers, treating the two
    schema-less `evaluator_code_manifest` pointers as never accepting null -- there is no schema
    to accept anything there, and the writer never produces a null for either (section 5.1)."""
    measured: set[tuple[str, str]] = set()
    for input_name, declarations in demo0_summary.INPUT_REQUIRED_FIELDS.items():
        schema_filename = demo0_summary.INPUT_SCHEMAS[input_name]
        if schema_filename is None:
            continue
        schema_path = demo0_summary._REPOSITORY_ROOT / "schemas" / schema_filename
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        for pointer, _empty_permitted in declarations:
            filename = _FILENAME_BY_NAME[input_name]
            record = json.loads((_DEMO_DIR / filename).read_text(encoding="utf-8"))
            _null_pointer(record, pointer)
            errors = list(Draft202012Validator(schema).iter_errors(record))
            if not errors:
                measured.add((input_name, pointer))

    assert measured == _PINNED_NULL_PERMITTED, measured
    declared = {
        (input_name, pointer)
        for input_name, pointers in demo0_summary.INPUT_NULL_PERMITTED_POINTERS.items()
        for pointer in pointers
    }
    assert measured == declared, (measured, declared)


# ---------------------------------------------------------------------------------------------
# F. Test 4 -- the report's own inputs: a summary copy, and the narrative source.
# ---------------------------------------------------------------------------------------------

_REPORT_SUMMARY_DEFECTS: Final[tuple[str, ...]] = (
    "missing",
    "unparseable",
    "schema_invalid",
    "contradictory",
)

_REPORT_SUMMARY_EXPECTED_REASON: Final[dict[str, str]] = {
    "missing": demo0_report.SUMMARY_MISSING,
    "unparseable": demo0_report.SUMMARY_UNPARSEABLE,
    "schema_invalid": demo0_report.SUMMARY_SCHEMA_INVALID,
    "contradictory": demo0_report.SUMMARY_SEMANTICALLY_CONTRADICTORY,
}


def _apply_report_summary_defect(tmp_path: Path, defect: str) -> None:
    path = tmp_path / "generated" / "demo" / "demo_0_summary.json"
    if defect == "missing":
        path.unlink()
        return
    if defect == "unparseable":
        path.write_bytes(b"{not json")
        return
    record = json.loads(path.read_text(encoding="utf-8"))
    if defect == "schema_invalid":
        record["__schema_invalid_defect__"] = True
    elif defect == "contradictory":
        record["demo_profile_status"] = (
            "BLOCKED" if record["demo_profile_status"] == "READY_FOR_SPECIFICATION" else
            "READY_FOR_SPECIFICATION"
        )
    else:
        raise ValueError(f"unknown report summary defect: {defect!r}")
    path.write_text(json.dumps(record), encoding="utf-8")


_NARRATIVE_DEFECTS: Final[tuple[str, ...]] = (
    "missing",
    "empty_block",
    "digit",
    "ruling_vocabulary",
)

_NARRATIVE_EXPECTED_SUBSTRING: Final[dict[str, str]] = {
    "missing": "narrative: not found",
    "empty_block": demo0_report.NARRATIVE_BLOCK_EMPTY,
    "digit": "contains a digit",
    "ruling_vocabulary": "contains ruling vocabulary",
}

_NARRATIVE_TARGET_SLUG: Final[str] = "current-architecture"


def _apply_report_narrative_defect(tmp_path: Path, defect: str) -> None:
    path = tmp_path / "docs" / "demo" / "DEMO_0_REPORT_NARRATIVE.json"
    if defect == "missing":
        path.unlink()
        return
    record = json.loads(path.read_text(encoding="utf-8"))
    if defect == "empty_block":
        record["blocks"][_NARRATIVE_TARGET_SLUG] = "   "
    elif defect == "digit":
        record["blocks"][_NARRATIVE_TARGET_SLUG] = record["blocks"][_NARRATIVE_TARGET_SLUG] + " 1"
    elif defect == "ruling_vocabulary":
        record["blocks"][_NARRATIVE_TARGET_SLUG] = (
            record["blocks"][_NARRATIVE_TARGET_SLUG] + " approved"
        )
    else:
        raise ValueError(f"unknown narrative defect: {defect!r}")
    path.write_text(json.dumps(record), encoding="utf-8")


_REPORT_CASES: Final[tuple[tuple[str, str], ...]] = tuple(
    [("summary", defect) for defect in _REPORT_SUMMARY_DEFECTS]
    + [("narrative", defect) for defect in _NARRATIVE_DEFECTS]
)


@pytest.mark.parametrize(
    ("input_name", "defect"),
    _REPORT_CASES,
    ids=[f"{input_name}-{defect}" for input_name, defect in _REPORT_CASES],
)
def test_a_defective_report_input_is_refused_and_writes_nothing(
    input_name: str, defect: str, tmp_path: Path
) -> None:
    _copy_inputs(tmp_path)
    _copy_report_summary(tmp_path)
    if input_name == "summary":
        _apply_report_summary_defect(tmp_path, defect)
    else:
        _apply_report_narrative_defect(tmp_path, defect)
    exit_code, stderr, output_exists = run_report(tmp_path)

    assert exit_code == demo0_report.EXIT_REPORT_REFUSED, (input_name, defect, exit_code, stderr)
    if input_name == "summary":
        assert _REPORT_SUMMARY_EXPECTED_REASON[defect] in stderr, (input_name, defect, stderr)
    else:
        assert _NARRATIVE_EXPECTED_SUBSTRING[defect] in stderr, (input_name, defect, stderr)
    assert not output_exists, (input_name, defect, stderr)


# ---------------------------------------------------------------------------------------------
# G. The section 14 arm map (D19-26, T-19-41).
# ---------------------------------------------------------------------------------------------

def _grid_case_id(name: str, defect: str) -> str:
    return f"test_a_defective_summary_input_is_refused_and_writes_nothing[{name}-{defect}]"


SECTION_FOURTEEN_ARM_MAP: Final[dict[str, tuple[str, ...]]] = {
    "malformed registry": (
        _grid_case_id("evaluator_code_manifest", "schema_invalid"),
        _grid_case_id("control_support_matrix", "schema_invalid"),
        _manifest_files_case_id("files-null-file_count-zero"),
    ),
    "missing required source": (
        _grid_case_id("authority_record", "missing"),
        _grid_case_id("control_support_matrix", "missing"),
        _grid_case_id("execution_path_reconciliation", "missing"),
        _grid_case_id("external_target_criteria", "missing"),
        _grid_case_id("evaluator_code_manifest", "missing"),
        _grid_case_id("component_reuse_matrix", "missing"),
        _grid_case_id("runtime_gap_matrix", "missing"),
        "tests/test_demo0_summary.py::test_an_unresolvable_ems_repository_is_refused",
    ),
    "unknown control ID": ("tests/test_demo0_summary.py::test_an_unknown_control_id_is_refused",),
    "unparseable catalog": (
        _grid_case_id("control_support_matrix", "unparseable"),
        _grid_case_id("authority_record", "unparseable"),
    ),
}


def test_every_section_fourteen_arm_maps_to_collected_cases() -> None:
    own_ids = {_grid_case_id(name, defect) for name in _INPUT_NAMES for defect in _DEFECT_TYPES}
    own_ids.update(_manifest_files_case_id(case) for case in _MANIFEST_FILES_CASES)
    for arm, cases in SECTION_FOURTEEN_ARM_MAP.items():
        assert cases, arm
        for case in cases:
            if case.startswith("tests/test_demo0_summary.py::"):
                function_name = case.split("::", 1)[1]
                assert hasattr(_summary_tests, function_name), (arm, case)
            else:
                assert case in own_ids, (arm, case)
