---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
reviewed: 2026-09-15T14:15:41Z
depth: standard
id_prefix: GC-
diff_base: 0c02a69a82
files_reviewed: 5
files_reviewed_list:
  - src/hayes_verify/demo0_summary.py
  - src/hayes_verify/demo0_report.py
  - tests/test_demo0_terminal_refusals.py
  - tests/test_demo0_report.py
  - tests/test_demo0_summary_mutation_kills.py
findings:
  critical: 0
  warning: 3
  info: 4
  total: 7
status: issues_found
---

# Phase 19 Gap-Closure Re-Review Report

**Reviewed:** 2026-09-15T14:15:41Z
**Depth:** standard
**Files Reviewed:** 5
**Diff base:** `0c02a69a82` (plans 19-10 and 19-11; commits `cafca14b45`, `21fed0fbd5`, `66c3cb9be4`, `88e0c2c0b5`; no later change to these five files up to HEAD `e526c854a1`)
**Status:** issues_found

## Summary

This re-review covers the diff from `0c02a69a82` to HEAD. Plan 19-10 closes CR-02 (null and non-list refusal in
`demo0_summary.py`). Plan 19-11 closes CR-01 (backslash and resolved-path citation confinement in
`demo0_report.py`). Every verdict below comes from reading the code directly, plus small probes run with
`./.venv/Scripts/python.exe`. The probes ran in memory or in temp directories outside the repository, and all were
removed afterwards. No pytest was run. The SUMMARY narratives were not used as evidence.

**Headline.** Both round-1 critical findings are closed for the exact vectors round 1 reported, so no critical
finding remains. Two residual gaps in CR-01's new confinement check were reproduced live:

- **A bypass.** `Path.parents` membership compares case-insensitively on Windows. A junction to a case-variant twin
  directory (`generated/DEMO`) inside a folder with per-directory case sensitivity escapes the citable directory.
  Setting that flag needed no elevation on this machine. See GC-WR-01.
- **A crash.** `Path.resolve()` raises `RuntimeError` on a symlink cycle. The new helper does not catch it, so it
  escapes as an ungoverned traceback. See GC-WR-02.

CR-02's fix is correct at the 31 declared pointers. Nulls nested *below* them are still accepted in the one
schema-less input, `evaluator_code_manifest`. One such null (`size_bytes`) reaches the manifest check and changes
nothing, silently. See GC-WR-03.

## Structural Findings (fallow)

None supplied for this re-review invocation (`<structural_findings>` block was absent).

## Prior findings — closure check

| ID | Verdict | Evidence |
|---|---|---|
| CR-01 | **Closed for the reported vector and for ordinary link escapes.** Residual bypass: GC-WR-01. Residual crash: GC-WR-02. | `demo0_report.py:370-371` refuses any backslash in the path half before any filesystem call. `:373-374` refuses when `_citation_resolves_inside_citable_dir` (`:336-348`) finds the resolved `generated/demo` missing from the resolved path's `parents`. Both checks run before `is_file()`/`read_text()` (`:376-379`). Probed live against `resolve_citation` (see the vector table below). |
| CR-02 | **Closed at every declared pointer and for a non-list `files`.** Residual: GC-WR-03 (nested nulls in the schema-less manifest). | `_is_empty_value` (`demo0_summary.py:313-321`) now treats `None` as empty. `_required_field_defects` (`:341-344`) refuses a null even at an `empty_permitted` pointer. It skips only `INPUT_NULL_PERMITTED_POINTERS` (`:308-310`, `/ems/latest_tag`). `_evaluator_code_manifest_structure_problems` (`:215-218`) refuses a non-list `files` before the per-entry loop, so a `str`/`dict`/`int`/`bool` never reaches `_evaluator_code_manifest_contradictions`' `len()`. The exact round-1 record (`files: null`, `file_count: 0`) now stops at `INPUT_REQUIRED_FIELD_EMPTY: /files`, because the required-field check runs first in `load_summary_inputs` (`:516-518`). |
| WR-01 | Still holds (not in this diff; out of scope, G-6) | `measure_external_repositories_modified` is untouched by the diff. |
| WR-02 | Still holds (out of scope, G-6) | Unwrapped schema reads remain at `demo0_summary.py:236-237` and `demo0_report.py:980`. GC-WR-02 is a *new* instance of the same ungoverned-exception class, introduced by this diff. |
| IN-01 | Still holds (out of scope, G-6) | `demo0_report.py:53-59` still re-declares the input filename literals. |

### CR-01 vector table (probed live, Python 3.12.10, Windows 11)

| Citation path half / setup | Result |
|---|---|
| `generated/demo/..\..\schemas\...` (round-1 exploit), mixed separators, subdirectory traversal | Refused `CITATION_OUTSIDE_CITABLE_DIR` (backslash rule) |
| `generated/demo/.. /.. /schemas/...`, `.../...`, `.. ./...`, fullwidth solidus `U+FF0F`, `generated/demo//server/share/x.json` | No escape; refused as "artifact not found" |
| `generated/demo/C:/Windows/...`, `generated/demo/?/C:/...`, embedded `\x00` | Refused `CITATION_OUTSIDE_CITABLE_DIR` (resolution raised `OSError`/`ValueError`, or the path was not confined) |
| `\\?\`, UNC, or drive-absolute path half | Unreachable: the path half must start with `generated/demo/`, and `\\?\` or UNC also needs a backslash |
| `Generated/Demo/a.json` | Refused (the textual prefix check is case-exact) |
| `CON.json`, `NUL.json`, `COM1.json`, `AUX.json` | Confined but `is_file()` is False, so refused "artifact not found"; no device read |
| File symlink `generated/demo/fl.json` pointing outside | Refused `CITATION_OUTSIDE_CITABLE_DIR` |
| Directory junction `generated/demo/link` pointing to `generated/demo-sibling` | Refused (plan 19-11's own test) |
| Junction at `generated/demo` **itself** pointing to `schemas/` | Resolves (`SECRET`). This is by design: both sides are resolved, so the check confines to wherever `generated/demo` points. Whoever controls that directory already controls every artifact. Not reported as a finding. |
| Junction `generated/demo/lnk` pointing to `generated/DEMO` inside a case-sensitive directory | **Resolves outside (`CASE-SIBLING`)**, see GC-WR-01 |
| Two-file symlink cycle `generated/demo/l1.json` <-> `l2.json` | **Uncaught `RuntimeError`**, see GC-WR-02 |
| NTFS alternate data stream `generated/demo/a.json:s.json` | Resolves the hidden stream's content, see GC-IN-01 |

### CR-02 nested-shape sweep (probed in memory against the committed inputs)

I set every structurally distinct node of each committed input to `null`, and every list node to a same-length
`str` and `dict`. Each variant then went through `load_summary_inputs`' per-input sequence (required fields,
control-ID integrity, schema, contradictions):

- **Schema-backed inputs.** A nested null is accepted only where the input schema declares the node nullable (for
  example `/source_ledger/*/content_declared_status`, `/components/*/carrier_classification`,
  `/gaps/*/nearest_d8_gap`). Those are legitimate measured nulls. The one other opening is the pre-existing
  unconstrained sub-objects (GC-IN-04). No variant raised an uncaught exception.
- **`evaluator_code_manifest` (schema-less).** Null is accepted at `/files/*/path`, `/files/*/sha256`,
  `/files/*/size_bytes`, `/files/*/git_classification`, `/baseline_statement`, `/pre_milestone_identity`,
  `/pre_milestone_identity_reason`, `/recorded_at_head_commit` and `/schema_version`. See GC-WR-03.
- **Recorded out of scope, not re-reported.** `file_count: 11.0` is already disclosed in 19-10. `file_count: true`
  beside a one-entry `files` list passes the same way (`True == 1`).

## Warnings

### GC-WR-01: Resolved-path confinement is case-insensitive, so a junction to a case-variant twin of `generated/demo` escapes

**Classification:** WARNING
**File:** `src/hayes_verify/demo0_report.py:343-348`

**Issue:** `_citation_resolves_inside_citable_dir` returns `citable in full.parents`. On Windows, `PureWindowsPath`
equality case-folds both sides, so `C:\x\generated\demo` compares equal to `C:\x\generated\DEMO`. NTFS supports
per-directory case sensitivity (`fsutil file setCaseSensitiveInfo <dir> enable`, also set automatically on
directories created from WSL). In such a directory, `generated/demo` and `generated/DEMO` are two distinct
directories. `Path.resolve()` returns the true on-disk case, `...\generated\DEMO\x.json`, and the case-folded
membership test still passes it. Reproduced live in a temp directory, with no elevation needed for either
`fsutil` call:

```
setCaseSensitiveInfo: 0 Case sensitive attribute on directory ...\cs is enabled.
distinct dirs: ['DEMO', 'demo']
junction to case-variant sibling              RESOLVED 'CASE-SIBLING'
```

The citation was `generated/demo/lnk/x.json#/k`, with `lnk` a junction to `generated/DEMO`. This is exactly the
link-escape class that T-19-70 and plan 19-11's truth ("a citation whose resolved path ... does not have the
resolved generated/demo directory among its parents is refused") set out to close. The test fixture uses
`demo-sibling`, which differs by more than case, so it cannot detect this. The reach is narrow: only case-variant
twins of the citable path, and the attacker must be able to plant a junction under `generated/demo`. That is why
this is a warning rather than a blocker.

**Fix:** Compare filesystem identity, or the exact resolved string, instead of case-folded `PurePath` equality:

```python
try:
    full = (Path(repository_root) / path_part).resolve()
    citable = (Path(repository_root) / CITABLE_ARTIFACT_DIR).resolve()
except (OSError, ValueError, RuntimeError):
    return False
citable_text = str(citable)
return any(str(parent) == citable_text for parent in full.parents)
```

`resolve()` returns on-disk case for existing components, so an exact string match separates `DEMO` from `demo`.
Stronger still: use `os.path.samefile(parent, citable)` over the existing parents. Add a test that enables case
sensitivity on a `tmp_path` subdirectory, creates `generated/DEMO` plus a junction to it, and asserts
`CITATION_OUTSIDE_CITABLE_DIR`. If `fsutil` is unavailable, the test must fail, not skip, consistent with the link
test's no-skip rule.

### GC-WR-02: A symlink cycle makes `resolve_citation` raise an uncaught `RuntimeError` instead of a governed refusal

**Classification:** WARNING
**File:** `src/hayes_verify/demo0_report.py:343-347` (and `claim_mismatches`, `:389-393`)

**Issue:** The new helper catches only `(OSError, ValueError)`. In Python 3.12, a non-strict `Path.resolve()` calls
`stat()` on the result and converts `ELOOP`/`ERROR_CANT_RESOLVE_FILENAME` into `RuntimeError("Symlink loop from
...")`. Reproduced live with two file symlinks pointing at each other under `generated/demo`:

```
symlink 2-cycle file           UNCAUGHT RuntimeError: Symlink loop from '...\generated\demo\l1.json'
claim_mismatches UNCAUGHT RuntimeError Symlink loop from '...'
```

`claim_mismatches` catches only `Demo0ReportRefusedError`. The exception therefore propagates through
`build_report` and past `main()`'s two `except` clauses as a traceback, not `EXIT_REPORT_REFUSED`. Nothing is
written, so this is not a fail-open. But this diff introduced the code path, and the helper's docstring ("Any
`OSError` or `ValueError` raised while resolving is treated as not confined") promises a governed outcome that it
only partly delivers. The same class as WR-02, newly added.

**Fix:** Add `RuntimeError` to the caught tuple (`except (OSError, ValueError, RuntimeError): return False`), update
the docstring, and add a symlink-cycle case to
`test_a_citation_resolving_through_a_link_outside_the_citable_directory_is_refused` or a sibling test. Where
symlink creation needs privilege, use a junction cycle (`a` -> `b`, `b` -> `a`) instead.

### GC-WR-03: Nulls nested below the declared pointers of the schema-less `evaluator_code_manifest` are still accepted

**Classification:** WARNING
**File:** `src/hayes_verify/demo0_summary.py:201-225` (`_evaluator_code_manifest_structure_problems`), `:290-293`

**Issue:** CR-02's fix applies null refusal only to the 31 declared pointers. `evaluator_code_manifest` has no JSON
schema, and its structural check verifies only key *names*: `MANIFEST_KEYS` at top level, and `MANIFEST_FILE_KEYS`
per entry. No value type is checked below `/files`, and no top-level value other than `files`/`file_count` is
checked. Probed in memory against the committed manifest: each of these passes every loader check (`ACCEPTED`):

- `files[*].path`, `files[*].sha256`, `files[*].size_bytes` or `files[*].git_classification` set to `null`;
- `baseline_statement`, `pre_milestone_identity`, `pre_milestone_identity_reason`, `recorded_at_head_commit` or
  `schema_version` set to `null`.

This is the round-1 CR-02 failure one level down: a manifest whose entries have lost their content is accepted as
well-formed. Downstream, `measure_source_control_semantics_changed` (`demo0_summary.py:1055`) calls
`compare_manifest_to_tree` (`demo0_execution_path_reconciliation.py:453-495`). Probed in memory:

| Variant | Loader | `compare_manifest_to_tree` |
|---|---|---|
| `files[0].path = null` | ACCEPTED | `DIFFERENT` (added 1, removed 1) |
| `files[0].sha256 = null` | ACCEPTED | `DIFFERENT` (changed 1) |
| all `path = null` | ACCEPTED | `DIFFERENT` (added 11, removed 1; the `None` keys collapse into one dict entry) |
| `files[0].size_bytes = null` | ACCEPTED | **`MATCH`**, silently; `size_bytes` is never compared |

Most variants push the counter toward `DIFFERENT`, which fails closed. Nothing flips to `READY`, so this is not a
blocker. But a null `size_bytes`, `git_classification` or top-level identity field is accepted, and its loss is
never surfaced. `recorded_at_head_commit: null` also flows into `check_evaluator_code_manifest`'s `claim_scope`
text as `"... snapshot at None"`. The 2026-09-15 ruling authorized "None is treated as empty; files must be a
list". Whether that extends to entry values is the developer's call, so this is reported, not presumed in scope.

**Fix (if authorized):** Extend `_evaluator_code_manifest_structure_problems` with per-entry value type checks,
mirroring the Phase 17 writer:

```python
for index, entry in enumerate(files):
    if not isinstance(entry, dict) or list(entry.keys()) != list(MANIFEST_FILE_KEYS):
        problems.append(...)
        continue
    if not isinstance(entry["path"], str) or not entry["path"]:
        problems.append(f"files[{index}].path is not a non-empty string")
    if not isinstance(entry["sha256"], str) or not re.fullmatch(r"[0-9a-f]{64}", entry["sha256"]):
        problems.append(f"files[{index}].sha256 is not a 64-hex digest")
    if type(entry["size_bytes"]) is not int:
        problems.append(f"files[{index}].size_bytes is not an integer")
```

Also add top-level value-type checks for the remaining `MANIFEST_KEYS`. Better still, author a
`demo0_evaluator_code_manifest.schema.json` so the input stops being the one schema-less exception. Add grid cases
per entry field, and a mutant for each new branch.

## Info

### GC-IN-01: A colon in the path half resolves an NTFS alternate data stream of an in-directory artifact

**Classification:** info (no directory escape)
**File:** `src/hayes_verify/demo0_report.py:68`, `:370-379`

**Issue:** `CITATION_FORBIDDEN_PATH_CHARACTERS` holds only a backslash. `generated/demo/a.json:s.json#/k` starts with
`generated/demo/`, ends with `.json`, resolves inside the citable directory, and reads the NTFS alternate data
stream (ADS) `s.json` of `a.json`. Reproduced live: `ADS inside  RESOLVED 'ADS-STREAM'`. There is no directory
escape. But a claim can then resolve against content that is absent from the artifact's visible bytes and
invisible to git, weakening the guarantee that a citation reads the committed artifact.

**Fix:** Replace the denylist with an allowlist on the path half, for example
`re.fullmatch(r"generated/demo/[A-Za-z0-9_.\-/]+\.json", path_part)`. That refuses `\`, `:`, `?`, `*`, NUL and
other unexpected characters in one rule, and M19-35 can target the pattern.

### GC-IN-02: The confinement check and the read use different path objects (check-then-use)

**Classification:** info
**File:** `src/hayes_verify/demo0_report.py:373-379`

**Issue:** Confinement is judged on `(root / path_part).resolve()`, but the file is opened through the unresolved
`Path(repository_root) / path_part`. A junction swapped between the two calls is followed at read time without
being re-checked. Exploiting this needs a concurrent local writer under `generated/demo`.

**Fix:** Return the resolved path from the helper and open exactly that path. Optionally re-check `samefile` after
opening.

### GC-IN-03: M19-36's killer reports a link-creation failure as "DID NOT RAISE"

**Classification:** info
**File:** `tests/test_demo0_summary_mutation_kills.py` (`_kill_m19_36`); `tests/test_demo0_report.py` (link test's `pytest.fail` on link-creation failure)

**Issue:** The link test calls `pytest.fail(...)` when neither a junction nor a symlink can be created.
`_kill_m19_36` converts every `pytest.fail.Exception` into `AssertionError("DID NOT RAISE
Demo0ReportRefusedError: ...")`, which matches M19-36's `message_substring`. In the one-shot `observe_red` helper
that the ledger's Observed RED evidence is captured with, an environment that cannot create links would therefore
be recorded as a kill. The parametrized harness is not fooled: its unmutated `killer()` call
(`test_demo0_summary_mutation_kills.py:947`) would raise first.

**Fix:** In the killer, re-raise unless `"DID NOT RAISE" in str(exc)`, or have the link test raise a distinct
exception type for fixture setup failure.

### GC-IN-04: Unconstrained schema sub-objects accept null and non-list shapes (pre-existing, outside the diff)

**Classification:** info
**File:** `schemas/demo0_control_support_matrix.schema.json` (`candidate_field_diffs[*].candidate_value` / `published_value`), `schemas/demo0_runtime_gap_matrix.schema.json` (`criteria[*].facts`)

**Issue:** The nested sweep found that `.../candidate_value/source_paths` and
`.../facts/functions_with_both_tokens` accept `null`, a string, or an object, and that
`candidate_value`/`published_value` themselves accept `null`. Neither `demo0_summary.py` nor `demo0_report.py`
reads these fields (grep finds no reference to `candidate_field_diffs`, `source_paths` or
`functions_with_both_tokens`), so no Phase 19 derivation is affected. The `facts` looseness was already reported
as Phase 18 GC-IN-01. Listed here only so the "nested nulls" question has a complete answer.

**Fix:** None required for Phase 19. Tighten those schemas if a later phase starts consuming these fields.

---

_Reviewed: 2026-09-15T14:15:41Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
