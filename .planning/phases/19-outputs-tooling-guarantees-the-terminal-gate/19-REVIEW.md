---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
reviewed: 2026-09-14T00:00:00Z
depth: standard
files_reviewed: 15
files_reviewed_list:
  - docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md
  - docs/demo/DEMO_0_REPORT_NARRATIVE.json
  - generated/demo/demo_0_summary.json
  - schemas/demo0_summary.schema.json
  - src/hayes_verify/demo0_report.py
  - src/hayes_verify/demo0_summary.py
  - tests/test_demo0_report.py
  - tests/test_demo0_suite_baseline_survival.py
  - tests/test_demo0_summary.py
  - tests/test_demo0_summary_mutation_kills.py
  - tests/test_demo0_summary_schema.py
  - tests/test_demo0_terminal_determinism.py
  - tests/test_demo0_terminal_gate_no_ruling.py
  - tests/test_demo0_terminal_refusals.py
  - tests/test_portfolio_enforced_claim_gate.py
findings:
  critical: 2
  warning: 2
  info: 1
  total: 5
status: issues_found
---

# Phase 19: Code Review Report

**Reviewed:** 2026-09-14T00:00:00Z
**Depth:** standard
**Files Reviewed:** 15
**Status:** issues_found

## Summary

`demo0_summary.py` and `demo0_report.py` are unusually well-defended for the class of defect this
milestone cares about: the terminal predicate (`derive_terminal_status`), the no-ruling guard
(`ruling_vocabulary_hits`, the const-pinned `next_gate_record` schema), and the ordering/provenance
walkers are all real, exercised, and — where I could reproduce them live against the actual venv —
behave as documented (I reproduced `DEMO_0_STATUS: BLOCKED` /
`LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED` against the committed `generated/demo/demo_0_summary.json`
directly). The schema is genuinely restrictive (`additionalProperties: false` throughout,
`const`-pinned gate fields) and the negative-control tests in `test_demo0_summary_schema.py` and
`test_demo0_terminal_gate_no_ruling.py` prove the constraints actually fire, not merely exist.

That said, two concrete defects survive this defense, both reproduced live rather than inferred
from reading:

1. `demo0_report.resolve_citation`'s directory-confinement check can be bypassed with a
   backslash-separated citation path, letting `claim_mismatches` (and therefore anything that
   builds a claim string, including a future narrative author) read an arbitrary `.json` file
   outside `generated/demo/` on this Windows deployment. I ran the exploit against the live
   `_REPOSITORY_ROOT` and it returned `schemas/demo0_summary.schema.json`'s `title` field.
2. A malformed `demo_0_evaluator_code_manifest.json` (`"files": null` with a matching
   `"file_count": 0`) passes every one of `load_summary_inputs`'s defect checks silently — the
   required-field-empty check, the schema-less structural check, and the contradiction check all
   treat `null` as an acceptable, empty-but-legitimate list. I reproduced this directly against the
   real functions and the real committed manifest record. This directly contradicts the module's
   own stated invariant ("A missing, unparseable or non-object required input is a refusal that
   writes nothing"). Its practical blast radius is currently contained — the loaded
   `evaluator_code_manifest` record is used only for `input_digests` hashing in `build_summary`,
   never for terminal-status derivation — but the validation gap itself is real and unbounded to
   this one field; any other required field across any input that is present-but-`null` has the
   same gap, and only survives today because most such fields happen to be re-checked downstream
   by a contradiction function that also treats `None` as `[]`/`{}`.

Two further items are quality/robustness warnings rather than correctness blockers, plus one
DRY-violation info item.

## Critical Issues

### CR-01: `resolve_citation` directory confinement is bypassed by a backslash path separator

**File:** `src/hayes_verify/demo0_report.py:341-353`
**Issue:** The citable-directory guard splits the citation's path half on `/` only and rejects it
only if a *whole path segment* equals `..`:
```python
path_part, pointer_part = citation.split("#", 1)
segments = path_part.split("/")
if (
    not path_part.startswith(f"{CITABLE_ARTIFACT_DIR}/")
    or ".." in segments
    or not path_part.endswith(".json")
):
    raise Demo0ReportRefusedError(f"{CITATION_OUTSIDE_CITABLE_DIR}: {citation!r}")

full_path = Path(repository_root) / path_part
```
On this repository's actual deployment platform (Windows, per `CLAUDE.md`'s own environment
invariants), `pathlib.Path` treats `\` as a path separator too. A citation such as
`generated/demo/..\..\schemas\demo0_summary.schema.json#/title` starts with
`generated/demo/`, ends with `.json`, and contains no path segment that is *exactly* `..` (the
whole `..\..\schemas\demo0_summary.schema.json` is one segment when split on `/`), so it sails
through the guard. `Path(repository_root) / path_part` then resolves the embedded backslashes as
real separators and escapes `generated/demo/` entirely. I ran this live:
```
$ ./.venv/Scripts/python.exe -c "... resolve_citation('generated/demo/..\\..\\schemas\\demo0_summary.schema.json#/title', repository_root=_REPOSITORY_ROOT)"
EXPLOIT SUCCEEDED, resolved value: DEMO-0 summary (Phase 19 plan 19-01, OUT-03, OUT-04, AUTH-01)
```
`claim_mismatches` calls `resolve_citation` on every `**value** (source: `citation`)` match found
anywhere in the built report text, including the region after `GENERATED_END`, i.e. the merged
narrative blocks from `DEMO_0_REPORT_NARRATIVE.json`. Nothing currently checks a narrative block's
text against `CLAIM_PATTERN` (`load_narrative` only refuses a digit or ruling-vocabulary term), so
any future or malicious edit to the narrative source — or any other future caller of
`resolve_citation` — can smuggle a citation of this shape and have its resolved content embedded in
a `Demo0ReportInvalidError` message, which `main()` prints to stderr. This is a real path-traversal
/ information-disclosure gap in a function whose entire purpose (`CITATION_OUTSIDE_CITABLE_DIR`) is
to prevent exactly this.
**Fix:** Reject any backslash in the path half outright, and additionally resolve the final path and
assert it is still inside the citable directory (belt-and-suspenders against any other separator or
symlink trick):
```python
if "\\" in path_part:
    raise Demo0ReportRefusedError(f"{CITATION_OUTSIDE_CITABLE_DIR}: {citation!r}")
...
full_path = (Path(repository_root) / path_part).resolve()
citable_root = (Path(repository_root) / CITABLE_ARTIFACT_DIR).resolve()
if citable_root not in full_path.parents:
    raise Demo0ReportRefusedError(f"{CITATION_OUTSIDE_CITABLE_DIR}: {citation!r}")
```
Add a parametrized case to `test_a_citation_outside_the_citable_directory_is_refused`
(`tests/test_demo0_report.py:312-322`) covering a backslash-separated traversal payload, since the
existing three cases only exercise forward-slash `..` segments.

### CR-02: A malformed `evaluator_code_manifest` input (`"files": null`) is silently accepted, not refused

**File:** `src/hayes_verify/demo0_summary.py:293-298` (`_is_empty_value`), `206-222`
(`_validate_input_schema`'s schema-less branch for `evaluator_code_manifest`), `402-407`
(`_evaluator_code_manifest_contradictions`)
**Issue:** `_is_empty_value` only ever treats `str`/`list`/`dict` as capable of being "empty"; a
present `None` is never flagged:
```python
def _is_empty_value(value: object) -> bool:
    if isinstance(value, (str, list, dict)):
        return len(value) == 0
    return False
```
`evaluator_code_manifest` has no JSON Schema (`INPUT_SCHEMAS["evaluator_code_manifest"] is None`),
so its structural check is the hand-written branch in `_validate_input_schema`, which only inspects
`files` when it is already a `list`:
```python
files = record.get("files")
if isinstance(files, list):
    for index, entry in enumerate(files):
        ...
return problems
```
A `files: null` value silently produces zero problems here too. Finally,
`_evaluator_code_manifest_contradictions` uses `record.get("files") or []`, so `None` collapses to
`[]` and is compared against `file_count`; if `file_count` also happens to be `0`, no contradiction
is raised either. I reproduced this end-to-end against the real committed manifest record with only
`files`/`file_count` overwritten:
```
required field defects: []
schema errors: []
contradictions: []
```
i.e. a manifest that has lost its entire `files` array (e.g. a truncated write, or a bad merge) is
accepted by `load_summary_inputs` as if it legitimately described zero evaluator files, rather than
refused. This is exactly the "malformed input that still yields a READY/MET-looking" shape the
review brief calls out, even though today's blast radius is bounded: `build_summary` never reads
`inputs["evaluator_code_manifest"]["record"]`'s fields directly (only its `sha256`/`size_bytes` for
`input_digests`), so this specific manifest defect does not currently flip `DEMO_0_STATUS`. The
underlying gap in `_is_empty_value` is general, though: any required field elsewhere whose downstream
contradiction check also treats `None` as `[]`/`{}` (rather than comparing types) has the identical
silent-acceptance property.
**Fix:** Treat a present `None` as a defect for any field not explicitly `empty_permitted`, and make
the schema-less manifest check assert `files` is actually a list before treating a missing/wrong-type
value as zero entries:
```python
def _is_empty_value(value: object) -> bool:
    if value is None:
        return True
    if isinstance(value, (str, list, dict)):
        return len(value) == 0
    return False
```
and in `_validate_input_schema`'s no-schema branch:
```python
files = record.get("files")
if not isinstance(files, list):
    problems.append(f"'files' is not a list: {files!r}")
    return problems
```
Add a regression test mirroring the existing `INPUT_REQUIRED_FIELD_EMPTY`/`INPUT_SCHEMA_INVALID`
cases in `tests/test_demo0_summary.py`, driving `load_summary_inputs` against a copy of the fixture
tree with `demo_0_evaluator_code_manifest.json`'s `"files"` set to `null`, asserting
`Demo0SummaryRefusedError` is raised rather than a clean load.

## Warnings

### WR-01: `EXTERNAL_REPOSITORIES_MODIFIED`'s `no_contact` supporting-context entry always reports `MATCH`

**File:** `src/hayes_verify/demo0_summary.py:1096-1104`
**Issue:** `measure_external_repositories_modified` builds two command records; the first is
unconditionally stamped `"measured_status": "MATCH"` regardless of what `no_contact` actually
contains:
```python
no_contact = external_target.get("no_contact", {})
commands = [
    {
        "command": (
            "no_contact citations (supporting context -- prove the tooling cannot itself "
            f"reach ../ems, not that ../ems was not modified): {no_contact!r}"
        ),
        "measured_status": "MATCH",
    },
    ...
]
```
If `external_target_criteria`'s `no_contact` field were ever absent, empty, or internally
inconsistent (the module never validates its shape — it isn't in `INPUT_REQUIRED_FIELDS` for
`external_target_criteria`), this entry would still read `MATCH`, giving a false impression that the
supporting evidence was actually checked. The docstring is honest that this is "supporting context",
but a hardcoded status defeats the whole point of a `measured_status` field: a reader scanning the
`commands` table for `DIFFERENT` has no way to tell "checked and consistent" from "not actually
checked."
**Fix:** Either derive `measured_status` from a real check (e.g. `"MATCH"` only when `no_contact` is
a non-empty dict with the expected keys, `"DIFFERENT"`/refusal otherwise), or rename the field for
this entry to make clear it is not a measurement (e.g. omit `measured_status` from this
supporting-context entry via a distinct, non-`command_record`-shaped structure, or literally spell
out `"NOT_MEASURED"` if the schema's `command_record.measured_status` enum is widened to allow it).

### WR-02: A missing local schema file crashes with an unhandled `FileNotFoundError` instead of a governed refusal

**File:** `src/hayes_verify/demo0_summary.py:224-226`, `2487`; `src/hayes_verify/demo0_report.py:953`
**Issue:** Every other failure mode in this pair of modules is turned into a
`Demo0Summary(Refused|Invalid)Error` / `Demo0Report(Refused|Invalid)Error` that `main()` catches and
converts into a clean exit code (6 or 3). Reading the JSON Schema files themselves is not wrapped the
same way:
```python
schema_path = _REPOSITORY_ROOT / "schemas" / schema_filename
schema = json.loads(schema_path.read_text(encoding="utf-8"))   # demo0_summary.py:225
...
schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))    # demo0_summary.py:2487, write_summary
...
schema = json.loads(SUMMARY_SCHEMA_PATH.read_text(encoding="utf-8"))  # demo0_report.py:953
```
If any of `schemas/demo0_*.schema.json` is absent or unreadable (a partial checkout, a bad merge, a
misconfigured `--repository-root`), `read_text()` raises `FileNotFoundError`/`OSError` directly out
of `build_summary`/`write_summary`/`build_report`, which `main()`'s `except Demo0...Error` clauses do
not catch — the process exits with an unhandled traceback rather than `EXIT_SUMMARY_REFUSED` /
`EXIT_REPORT_REFUSED`. This doesn't create a fail-open (no artifact is produced either way), but it
does violate this module family's own stated discipline that every refusal path is a named, caught
error type.
**Fix:** Wrap each schema read in a `try`/`except (OSError, json.JSONDecodeError)` and re-raise as the
module's own refused/invalid error with a clear message naming the missing schema path.

## Info

### IN-01: Input-artifact filename constants are duplicated verbatim between `demo0_summary.py` and `demo0_report.py`

**File:** `src/hayes_verify/demo0_summary.py:1626-1630`, `src/hayes_verify/demo0_report.py:54-59`
**Issue:** Both modules independently declare the same five filename literals:
```python
# demo0_summary.py:1626-1630
_MATRIX_FILENAME: Final[str] = "demo_0_control_support_matrix.json"
_REUSE_MATRIX_FILENAME: Final[str] = "demo_0_component_reuse_matrix.json"
_EXECUTION_PATH_FILENAME: Final[str] = "demo_0_execution_path_reconciliation.json"
_EXTERNAL_TARGET_FILENAME: Final[str] = "demo_0_external_target_criteria.json"
_GAP_MATRIX_FILENAME: Final[str] = "demo_0_runtime_gap_matrix.json"
```
```python
# demo0_report.py:54-59
_AUTHORITY_RECORD_FILENAME: Final[str] = "demo_0_authority_record.json"
_MATRIX_FILENAME: Final[str] = "demo_0_control_support_matrix.json"
_EXEC_RECON_FILENAME: Final[str] = "demo_0_execution_path_reconciliation.json"
_EXTERNAL_TARGET_FILENAME: Final[str] = "demo_0_external_target_criteria.json"
_REUSE_MATRIX_FILENAME: Final[str] = "demo_0_component_reuse_matrix.json"
```
`demo0_report.py` already imports several names from `demo0_summary` (`RULING_VOCABULARY`,
`VOLATILE_FIELD_POINTERS`, `SCHEMA_PATH`, `_semantic_contradictions`), so the precedent for sharing
constants across the two modules exists; these five filenames are not among them. A future rename of
one of `REQUIRED_INPUTS`' filenames in `demo0_summary.py` would not be caught by any test that only
exercises `demo0_report.py` in isolation, since the two constants would simply drift apart silently
(both are plain string literals, not cross-checked anywhere in the reviewed test files).
**Fix:** Import the filename constants `demo0_report.py` needs from `demo0_summary.py` instead of
re-declaring them, the same way `SCHEMA_PATH`/`RULING_VOCABULARY`/`VOLATILE_FIELD_POINTERS` are
already shared.

---

_Reviewed: 2026-09-14T00:00:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
