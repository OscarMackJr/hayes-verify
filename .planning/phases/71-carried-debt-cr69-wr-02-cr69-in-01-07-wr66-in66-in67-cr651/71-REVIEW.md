---
phase: 71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651
reviewed: 2026-12-04T00:00:00Z
depth: standard
files_reviewed: 18
files_reviewed_list:
  - docs/v67_run_package/RUN_PACKAGE.md
  - docs/v67_run_package/WALKTHROUGH.md
  - schemas/run_service_manifest.schema.json
  - schemas/run_service_request.schema.json
  - src/hayes_verify/riskmvp_fetch.py
  - src/hayes_verify/run_service_entry.py
  - tests/suite_shards.json
  - tests/test_demo1a_profile_boundaries.py
  - tests/test_ems_v2_output_regen.py
  - tests/test_riskmvp_fetch.py
  - tests/test_run_service_applicability_pin.py
  - tests/test_run_service_entry_gates.py
  - tests/test_v61_closing_packet.py
  - tests/test_v66_gate_records.py
  - tests/test_v66_ruled_reds.py
  - tests/test_v67_gate_records.py
  - tests/test_v67_repin.py
  - tests/test_v67_run_package.py
findings:
  critical: 0
  warning: 7
  info: 8
  total: 15
status: issues_found
---

# Phase 71: Code Review Report

**Reviewed:** 2026-12-04
**Depth:** standard (Phase 71 diff hunks `c416443f0d..HEAD` and the code they touch)
**Files Reviewed:** 18
**Status:** issues_found

## Narrative Findings (AI reviewer)

## Summary

I reviewed the Phase 71 hunks of all 18 files: the D71-02 store/retained-set overlap refusal in
`run_service_entry.py`, the CR70-IN-01 interrupt-cleanup print in `riskmvp_fetch.py`, and the test
and helper changes for CR69-WR-02, CR69-IN-01..07, WR66-01..11, IN66-01, IN67-01..05, CR651-*,
CR70-*, plus R71-E3's stub-scanner rework. Nothing was run except one pure, no-I/O probe of
`path_key`/`paths_overlap` through `./.venv/Scripts/python.exe -B -I`, with the script in the
scratchpad. No pytest, git-mutating command or network access was used.

R71-E3 holds: the boundaries file has no `import sys` and no `THIS_MODULE`, and its three legs
pass stub scanners. The four other files that still bind `sys.modules[__name__]` do not name
`demo1b_run`, so sweep rule (l) does not apply to them.

The main concerns:

- **WR-01:** the new overlap refusal fails open for the `\\.\UNC\` device spelling of a UNC path,
  although the code and RUN_PACKAGE.md both claim `\\.\` is normalised. The probe confirmed this.
- **WR-02:** the go/no-go ordering rules (v6.6 O3, and the v6.7 RGATE R1-R3 rehearsed for Phase
  73) fire only on an exact `"Go"` selection. Yet both checkers accept a free-text selection, so a
  free-text "Go" with a declining or absent owner record passes.
- **WR-03, WR-04:** the new reader self-checks (WR66-10 and WR66-11) can be bypassed by an import
  alias or a computed module name, which is the same concatenation idiom this file uses for itself.

No finding is a BLOCKER. No shipped refusal is bypassed on the documented operating path, which is
forward-slash absolute paths and exact option labels. Each warning is a fail-open on a spelling or
form that the check claims to cover.

## Warnings

### CR71-WR-01: Overlap refusal fails open for `\\.\UNC\host\share\...` (claimed `\\.\` normalisation is incomplete)

**File:** `src/hayes_verify/run_service_entry.py:971-995` (also `docs/v67_run_package/RUN_PACKAGE.md:33-37`)
**Issue:** `path_key` rewrites `UNC\` to a `\\` drive only when the drive that `PureWindowsPath`
returns already contains `UNC\host\share`. That is true for `\\?\UNC\...` but not for
`\\.\UNC\...`. CPython 3.12 parses `\\.\UNC\host\share\r` with drive `\\.\UNC`. After the 4-char
strip the drive becomes `UNC`, and the key is `('unc', 'host', 'share', 'r')` instead of
`('\\\\host\\share', 'r')`.

The probe measured this (3.12.10): `paths_overlap(r"\\.\UNC\host\share\r", "//host/share/r/retained")`
and `paths_overlap("//./UNC/host/share/r", ...)` both return **False**. The same pair with `\\?\UNC\`
returns True. `\\.\UNC\server\share` is a valid Win32 device path to that share, so a store root
spelled this way can sit above the retained set and pass `_store_retained_overlap`.

The docstring ("one `\\?\` or `\\.\` prefix is reduced (`UNC\` becomes a `\\` drive)") and
RUN_PACKAGE.md ("the `\\?\` and `\\.\` prefixes normalised") both overstate the coverage.
`OVERLAP_TABLE` has no `\\.\UNC` row, so no test sees the gap.
**Fix:** Normalise on the string before `PureWindowsPath` sees it, or handle the `\\.\UNC` drive
explicitly:
```python
drive = pure.drive
rest = list(pure.parts[1:]) if pure.root else list(pure.parts)
if drive[:4] in _EXTENDED_PREFIXES:
    drive = drive[4:]
    if drive.upper() == "UNC" and len(rest) >= 2:          # \\.\UNC\host\share\...
        drive, rest = "\\\\" + rest[0] + "\\" + rest[1], rest[2:]
    elif drive[:4].upper() == "UNC\\":                     # \\?\UNC\host\share\...
        drive = "\\\\" + drive[4:]
```
Then add `("//./UNC/host/share/r", "//host/share/r/retained", True)` and the backslash spelling
to `OVERLAP_TABLE`. Also add an expected-False `..` escape row such as
`("C:/s/r/retained/../x", _R, False)`.

### CR71-WR-02: "Go" ordering rules match only the exact label, but free-text selections are accepted, so a free-text Go skips them

**File:** `tests/test_v67_gate_records.py:131-147` (R1, R2, R3); `tests/test_v66_gate_records.py:172-187` (O3)
**Issue:** `_is_go` is `_selected(gonogo) == "Go"`, and O3 tests `go_selected == '... "Go"'`. The
form check deliberately accepts free text. G10 refuses an unoffered selection only when notes is
`none`, and `test_every_rgate_answered_form_is_well_formed` asserts that
`"A typed answer of the developer's own"` plus a note is well formed for RGATE-03.

So an RGATE-03 record that selects `"Go, proceed"` (with any note) and sits beside a declining
owner record, or a non-adopted amendment, gets zero R1/R2/R3 problems. The v6.6 O3 rule has the
same hole. These are the helpers Phase 73 binds to the real blocking-gate records (D71-04). The
ordering rule "Go needs the approving owner selection and the adopted amendment" fails open on
any Go not spelled exactly as the label.

R2 and O3 already fail closed on the owner side, because any selection other than the exact
approve label counts as not approving. The Go side is the reverse.
**Fix:** Make the Go side fail closed: treat every selection other than the exact `No-go` label
as a Go for R1-R3/O3.
```python
def _is_go(gonogo: str | None) -> bool:
    return gonogo is not None and _selected(gonogo) != "No-go"
```
Mirror this in O3 (`go_selected != f'{S_PREFIX}"No-go"'`), and add a planted free-text-Go case to
`_ORDER_NAMES` and to `test_the_go_needs_the_approving_owner_selection_is_load_bearing`.

### CR71-WR-03: The WR66-11 reader-import self-check misses computed and aliased dynamic imports

**File:** `tests/test_demo1a_profile_boundaries.py:1211-1262`
**Issue:** `reader_import_problems` flags a dynamic import only when the callee is exactly
`__import__`, `import_module` or `importlib.import_module`, **and** the first argument is a string
`ast.Constant` that contains the stem. Each of these passes the check:

- `importlib.import_module("hayes_verify.ems_v2_" + "decision_reader")` (a `BinOp`). This is the
  very concatenation idiom the file uses to avoid a contiguous token.
- an f-string (`JoinedStr`).
- `import importlib as il; il.import_module(...)`.
- `from importlib import import_module as im; im(...)`.
- `importlib.util.spec_from_file_location(..., _MODULE_DIR / ("ems_v2_" + "decision_reader" + ".py"))`.

The test docstring claims it refuses an import "statically or dynamically". Because the stem is
deliberately never contiguous in this file, a constant-only scanner cannot see the most likely
form of a dynamic import here.
**Fix:** Flag any call whose resolved callee name is `import_module`, `__import__`,
`spec_from_file_location`, `run_path` or `exec_module`, whatever its argument. Alternatively, flag
any expression whose constant-folded string value (concatenated `Constant` parts of a `BinOp` or
`JoinedStr`) contains the stem. Add a `"ems_v2_" + "decision_reader"` plant and an aliased-importlib
plant to `test_the_reader_import_check_is_load_bearing`.

### CR71-WR-04: `decision_reader_collection_names` ignores import aliases, unlike the routing predicate it backs

**File:** `tests/test_demo1a_profile_boundaries.py:1156-1164` (compare `:619-622`)
**Issue:** The WR66-10 pin walks only `ast.Name` and `ast.Attribute`. In
`from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES as KNOWN`, every later use is `KNOWN`,
and the import itself is an `ast.alias`, so the pin reports `[]` and the exemption stays hidden.
The file's own routing predicate at `:619-622` checks `alias.name`/`alias.asname` for this reason.
The new pin is therefore weaker than the sweep whose exemption it is meant to bound.
**Fix:** Add the same alias branch:
```python
elif isinstance(node, (ast.Import, ast.ImportFrom)):
    for alias in node.names:
        found |= {alias.name, alias.asname} & _OUTCOME_COLLECTION_NAMES
```
Add an aliased-import plant to `test_the_decision_reader_outcome_pin_is_load_bearing`.

### CR71-WR-05: WR66-09 makes the F8a routing sweep blind to an uncommitted module

**File:** `tests/test_demo1a_profile_boundaries.py:525-554, 1094`
**Issue:** `_routing_population()` now filters the working-tree outside-glob list to the modules
tracked at **HEAD**. A newly added `src/hayes_verify/*.py` that assigns an outcome without the
fallback is now invisible to `test_the_outside_glob_routing_exemptions_are_the_measured_set` until
it is committed. Executors run their verify set before committing, so SEC-23-01's "a tenth
outside-glob outcome assigner is red" now fires only after the defect lands.

The fix also aligns only the *names*. `_fallback_bypasses(_MODULE_DIR, outside)` still reads each
module's *working-tree* content, so F7a (HEAD) and F8a (working tree) still measure different
bytes for a modified tracked module. That is the remainder of WR66-09.
**Fix:** Keep the tracked filter for the population. Also add a separate assertion that every
untracked `*.py` in `_MODULE_DIR` is either absent or not a fallback bypass, so a new bypassing
module is red before its commit. Alternatively, read the module contents from the HEAD blobs so
F7a and F8a measure the same bytes, and disclose the pre-commit blind spot in the docstring.

### CR71-WR-06: The CR651R2-I1 leg prints "RED … AssertionError" when no AssertionError occurs

**File:** `tests/test_run_service_applicability_pin.py:1457-1482` (print at `:1477`)
**Issue:** In `test_a_test_only_seam_liar_stamp_is_refused_on_a_fresh_run`, the disarmed leg
asserts `terminal_state == "SEALED"` and then prints
`RED test_a_test_only_seam_liar_stamp_is_refused_on_a_fresh_run AssertionError` unconditionally.
No `pytest.raises(AssertionError)` wraps anything, so the printed AssertionError never happened.

This phase uses printed RED lines as evidence (71-10's SUMMARY counts "3 RED lines"). A RED line
that is a constant string, rather than the name of a caught exception, is the
"substituted RED" pattern the project tracks.
**Fix:** Either restructure the leg as armed-assert under `pytest.raises(AssertionError)` and
print `type(red.value).__name__`, or print what was actually observed:
`print("\nDISARMED liar_seam_stamp SEALED")`.

### CR71-WR-07: The CR651-W1 fix checks that the commit is an ancestor and the ruling id is a heading, but never binds them to each other

**File:** `tests/test_ems_v2_output_regen.py:193-202, 1392-1399, 1440-1451`
**Issue:** After the fix, a row passes if (a) its commit is any ancestor of HEAD and (b) its ruling
id is any `##`/`###` heading of the file mapped in `RULING_FILES`. Nothing checks that the ruling
named admits *this path at this commit*.

`RULING_FILES` is a test-local dict that whoever adds a row edits in the same commit, so the
heading check is self-attested. The CR651-W1 defect ("accepts any commit naming a well-formed
ruling id") is narrowed to "any ancestor commit naming any existing ruling". It is not closed.
The parent-bytes check still constrains the commit, but the ruling-to-row binding is absent.
**Fix:** Require the ruling section (the text between the heading and the next heading) to name
the row's short commit hash and path, for example
`commit[:10] in section and Path(path).name in section`. Add a leg that pairs a real ancestor
commit with a real but unrelated heading (for example `R67-03` on the CRASH row).

## Info

### CR71-IN-01: The control-id exact-`str` clause has no behavioural leg

**File:** `src/hayes_verify/run_service_entry.py:621`; `tests/test_run_service_applicability_pin.py:1426-1428`
**Issue:** `MANIFEST_LEGS` disarms `type(manifest) is not dict` and `type(ids) is not list`, but
not `any(type(control_id) is not str ...)`. `control_id` is pinned only by the AST subject set.
A plain list of same-length `_LiarEqStr` ids would reach `control_ids != ids`.
**Fix:** Add a `("control_id_type", (("type(control_id) is not str", "False"),))` leg with a plant
whose manifest ids are `_LiarEqStr` values of different text.

### CR71-IN-02: Two in-memory checks re-state their own construction instead of observing the code they name

**File:** `tests/test_v61_closing_packet.py:71-82`; `tests/test_v66_gate_records.py:190-197, 324-339`
**Issue:** `test_the_scope_section_clone_redirects_the_names_the_real_function_reads` rebuilds
the same `names` dict that `_pre_swap_scope_section` builds and checks its own literal, so a
change to the clone's dict is never seen. The O3 leg swaps in `_order_without_o3`, a hand copy
of the O1/O2 body, rather than disarming the real function's O3 clause, and the copy can drift.
**Fix:** Have `_pre_swap_scope_section` take its redirect map from one module constant that the
test reads. Derive the O3-disarmed function from `gate_order_problems`' source with a single
clause replacement (the `_applicability_bound_loosened` pattern).

### CR71-IN-03: `record_problems`' `digest` parameter is dead, and P6 is still not section-scoped

**File:** `tests/test_v67_repin.py:242, 264-279, 336-338`
**Issue:** After IN67-02, P7 compares against `APPROVED_PROFILE_DIGEST`, and `digest` is read
nowhere. The caller's "argument follows the planted packet" shim now passes an ignored value.
P6 counts Source paragraphs across the whole record, not inside the CP-n section that IN67-02
named.
**Fix:** Drop the parameter (and the shim), or document it as ignored. Scope the Source search to
`_section(lines, n)` if section scoping is still intended.

### CR71-IN-04: CR69-IN-06 is fixed for entries but not for questions or containers

**File:** `tests/test_ems_v2_output_regen.py:2669-2690`
**Issue:** A question that is not a dict raises `AttributeError` on `question.get`. A truthy
non-iterable `edits`/`overlay` (for example `5`) raises `TypeError`. Field value types (`line`
not an int) are unchecked. These are the error classes the item said should be `TableError`.
**Fix:** Check `type(question) is dict` and that `edits`/`overlay` are lists before iterating, and
raise `TableError(f"question {qid!r} ...")`.

### CR71-IN-05: Case folding uses `str.lower()`, not an upper-case fold like NTFS's upcase table

**File:** `src/hayes_verify/run_service_entry.py:995`
**Issue:** The probe showed that `paths_overlap("C:/s/\u017f", "C:/s/S/retained")` and the
`\u0131`/`I` pair are False, because `lower()` keeps `ſ` and `ı`. NTFS compares through its
`$UpCase` table. Whether these specific pairs collide on NTFS is unverified here, but `upper()`
(`ſ`→`S`, `ı`→`I`) is closer to it and would fail closed.
**Fix:** Use `.upper()` (or `casefold()` followed by `upper()`) in the key, and add a row.

### CR71-IN-06: The overlap refusal exists only in `main()`

**File:** `src/hayes_verify/run_service_entry.py:2152-2156` (`run` :1803, `replay` :1954)
**Issue:** `run(..., retained_set_directory=...)` and `replay(...)` accept overlapping roots
without the check. RUN_PACKAGE.md says "The run service itself refuses", which is true only for
the `-m` command.
**Fix:** Say "the `-m` command refuses" in RUN_PACKAGE.md, or move the check into a shared guard
that `run`/`replay` also call.

### CR71-IN-07: Raw working-tree bytes are compared with git blobs (line-ending sensitive)

**File:** `tests/test_v66_gate_records.py:318-323`; `tests/test_v67_gate_records.py:204-207`
**Issue:** `test_v66_gate_records_equal_ruling_commit_blobs` and `_owner_bytes_text` compare
`path.read_bytes()` with blob content and blob ids. A checkout with `core.autocrlf=true`
materialises these `.md` files as CRLF and turns both red without any record change. The same
file's `_present` normalises CRLF for this reason.
**Fix:** Compare `git cat-file blob HEAD:<path>` with `git cat-file blob <commit>:<path>` (a
committed-state check), or normalise CRLF on the working bytes first.

### CR71-IN-08: The module docstring line wrap is broken

**File:** `tests/test_v66_gate_records.py:6-7`
**Issue:** "...and in the 69-09 record\nform: a" leaves `form: a` at column 0 inside the bulleted
docstring paragraph.
**Fix:** Re-wrap the bullet so its continuation lines keep the two-space indent.

---

_Reviewed: 2026-12-04_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
