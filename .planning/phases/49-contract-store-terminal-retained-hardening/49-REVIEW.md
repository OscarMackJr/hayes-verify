---
phase: 49-contract-store-terminal-retained-hardening
reviewed: 2026-11-05T22:30:00Z
depth: deep
diff_base: e4f54e6ec2^
files_reviewed: 25
files_reviewed_list:
  - schemas/run_service_authorization.schema.json
  - schemas/run_service_manifest.schema.json
  - schemas/run_service_request.schema.json
  - src/hayes_verify/run_service_entry.py
  - src/hayes_verify/run_service_lifecycle.py
  - src/hayes_verify/run_service_request.py
  - src/hayes_verify/run_service_retained.py
  - src/hayes_verify/run_service_store.py
  - src/hayes_verify/run_service_terminal.py
  - tests/test_run_service_authorization.py
  - tests/test_run_service_entry.py
  - tests/test_run_service_entry_gates.py
  - tests/test_run_service_identity.py
  - tests/test_run_service_lifecycle.py
  - tests/test_run_service_replay.py
  - tests/test_run_service_request.py
  - tests/test_run_service_resume.py
  - tests/test_run_service_retained.py
  - tests/test_run_service_retained_gaps.py
  - tests/test_run_service_retained_gaps_two.py
  - tests/test_run_service_retained_gates.py
  - tests/test_run_service_store_journal.py
  - tests/test_run_service_store_records.py
  - tests/test_run_service_store_sealed.py
  - tests/test_run_service_terminal.py
findings:
  critical: 0
  warning: 5
  info: 3
  total: 8
status: issues_found
---

# Phase 49: Code Review Report

**Reviewed:** 2026-11-05T22:30:00Z
**Depth:** deep
**Files Reviewed:** 25
**Status:** issues_found

## Narrative Findings (AI reviewer)

## Summary

The review covered the Phase 49 diff `git diff e4f54e6ec2^ HEAD` over the 25 listed files
(1099 insertions, 63 deletions). I traced each changed path into its callers: `_manifest_bytes`
into `read_run`, then `_on_disk_state`, then `_existing_run`; `_package_content_ok` into
`seal_problems` and `_bound_problems`; `_source_names_retained` against
`demo3_fixture_run.source_slot_problems`; and the `.git` pattern into `chain.py:378`, the three
schemas and `repository_name_of`.

No Critical finding. I found no way to bypass these hardened rules:

- **Contract:** the `.git` lookahead in all four places it is spelled; `is_legal`; the sorted
  `required` list.
- **Terminal:** `_condition_matches_row`, which runs only after `_condition_ok` and stops early
  on the first failure, so it cannot raise.
- **Retained:** the allowlist and the `re.sub` segment rule, `method == "GET"`, the int
  `schema_version` check, and RecursionError.

On their realistic inputs these rules refuse what they should.

The main finding is in the store. D49-04 swapped `Path.is_file()` for `os.path.lexists()` so that
a non-file manifest is no longer reported as "absent". But `lexists` turns every `OSError` into
"absent". As a result, a manifest whose `lstat` fails with a permission or sharing error is now
STORE_RUN_ABSENT, where before Phase 49 it was STORE_LOG_NOT_INTACT. That is the same "tampering
hidden as no run" outcome that D49-04 set out to close, and I reproduced it (CR49-W1). Other
findings:

- The non-file rule stops at the manifest, and the new `_terminal_record_present` disagrees with
  `read_sealed_files` (CR49-W2).
- Two new tests have a weak leg: the `is_legal` disarm is a tautology (CR49-W4), and the T-49-32
  "odd package" leg pins nothing (CR49-W5).
- One test needs a git-ignored evidence directory (CR49-W3).

## Warnings

### CR49-W1: `_manifest_bytes` now reports an unreadable manifest as STORE_RUN_ABSENT (regression of D49-04's intent)

**File:** `src/hayes_verify/run_service_store.py:458` (also `:649`, `_terminal_record_present`)

**Issue:** The CPython 3.12 `ntpath.lexists` (`Lib/ntpath.py:299-305`) is
`try: os.lstat(path) except (OSError, ValueError): return False`. Any `lstat` failure therefore
reads as "absent": `PermissionError`, a Windows `ERROR_ACCESS_DENIED` or `ERROR_SHARING_VIOLATION`,
or an `EIO`. The pre-Phase-49 body called `Path.is_file()`. That swallows only
`ENOENT/ENOTDIR/EBADF/ELOOP` (`pathlib._ignore_error`) and raises everything else, which the
`except OSError` turned into STORE_LOG_NOT_INTACT.

Reproduced with `./.venv/Scripts/python.exe`, with `os.lstat` and `os.stat` patched to raise
`PermissionError(13)` for `manifest.json`:

```
new body -> STORE_RUN_ABSENT
old body -> OSError -> LOG_NOT_INTACT PermissionError
```

Downstream, `_on_disk_state` (`run_service_entry.py:964-966`) maps STORE_RUN_ABSENT to `None`.
`_existing_run` (`:1306`) then returns `None`, so an existing run whose manifest cannot be stat'd
takes the **fresh-run path** instead of exit 33 STORE_LOG_NOT_INTACT. That path re-runs stage 3
and journals a refusal, which is a write, for a run that already exists. `_link_free` (`:351`)
also uses `lexists`, so the link guard does not catch this either.

`_terminal_record_present` (`:649`) has the same flaw: an `lstat` error on `terminal.json` answers
False, and `publish_package` goes ahead into a terminal run. That is the opposite of D49-03.

**Fix:**
```python
import stat as _stat

def _manifest_bytes(manifest_path: Path, run_id: str) -> bytes:
    try:
        status = os.lstat(manifest_path)
    except (FileNotFoundError, NotADirectoryError):
        raise StoreRefusedError(STORE_RUN_ABSENT, detail=run_id) from None
    except (OSError, ValueError) as exc:
        raise _read_failed(STORE_LOG_NOT_INTACT, exc) from exc
    if not _stat.S_ISREG(status.st_mode):
        raise StoreRefusedError(STORE_LOG_NOT_INTACT, detail=run_id)
    try:
        return manifest_path.read_bytes()
    except OSError as exc:
        raise _read_failed(STORE_LOG_NOT_INTACT, exc) from exc
```
Apply the same lstat-or-refuse shape to `_terminal_record_present`. Any error other than
`FileNotFoundError` should refuse STORE_LOG_NOT_INTACT, never answer False. Add a test that
patches `os.lstat` to raise `PermissionError` and asserts STORE_LOG_NOT_INTACT from `read_run`.

### CR49-W2: A non-file at `package.json` or `terminal.json` still reads as absent, and the new terminal guard disagrees with the reader

**File:** `src/hayes_verify/run_service_store.py:712-713` (pre-existing lines), `:649` (new)

**Issue:** D49-04 closed "non-file reads as absent" for the manifest only. `read_sealed_files`
still uses `is_file()`, so a directory planted at `runs/<id>/package.json` reads as
`package=None`. Failing state: a BLOCKED run with a directory at `package.json` gives
`seal_problems(..., package_bytes=None) == ()`, so `seal_intact` is True and the tampering is
hidden. That is the defect class D49-04 fixed for the manifest.

The new `_terminal_record_present` uses `lexists`, so with a directory at `terminal.json`:

- `publish_package` refuses STORE_RECORD_EXISTS ("a terminal record exists");
- `read_sealed_files` returns `terminal=None`, so recovery sees `terminal_present: False` and
  heads for VERIFY_PACKAGE_THEN_SEAL, whose package publish is then refused.

The two functions answer opposite things about the same path.

**Fix:** In `read_sealed_files`, use the same lstat rule as CR49-W1 for each file: absent is None;
present but not a regular file, or unreadable, is STORE_LOG_NOT_INTACT. Add a test that plants a
directory at `package.json` in a BLOCKED run and at `terminal.json` in an open run.

### CR49-W3: The forged-method test depends on a git-ignored evidence directory

**File:** `tests/test_run_service_retained_gaps.py:236-257`

**Issue:** `RECORDED_RETAINED_RESPONSES` points at
`evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/retained_responses`. `git ls-files` lists 0
files there, and `git check-ignore -v` reports `.gitignore:12:evidence/`. On any checkout without
that local run directory, `assert len(records) == 12` fails. That checkout is any clean clone, CI,
or a tree after the run directory is archived.

Because the assertion sits in the same test as the POST, `get` and None plants, the unit
regression guard for T-45-62 goes red for an environmental reason. This is the first
`test_run_service_*` test to read that ignored directory; the demo1b tests only compare the path
as a string.

**Fix:** Split the test in two:

1. Keep the three plants as `test_a_retained_response_with_a_forged_method_is_refused`.
2. Move the "12 of 12 recorded files carry GET" check into its own test. Either guard it with
   `pytest.mark.skipif(not RECORDED_RETAINED_RESPONSES.is_dir(), ...)` and a reason naming the
   ignored path, or copy the 12 provenance JSONs (not the bodies) into a tracked fixture.

### CR49-W4: `test_the_is_legal_type_guard_is_load_bearing` disarms nothing in production

**File:** `tests/test_run_service_lifecycle.py:253-264`

**Issue:** The "disarm" rebinds `lifecycle.is_legal` to a local `unguarded` function and then calls
`lifecycle.is_legal(["RECEIVED"], VALIDATED)`. That only proves the test's own stand-in raises
TypeError, which is a tautology. It never runs the production function with its guard removed,
because the guard is inline and there is no name to rebind.

The only production assertion is the last line. It duplicates
`test_is_legal_is_false_for_non_str_states`, which already fails if either `type(...) is str`
clause is deleted (`["RECEIVED"]` is unhashable). The test is named for a negative control it does
not perform. This is the shape the "Executors substitute ImportError for RED" memory warns about.

**Fix:** Either delete the disarm leg and say in the docstring that the guard's evidence is
`test_is_legal_is_false_for_non_str_states`, or make the disarm reach production. One way:
extract the guard as `_both_states_are_str(from_state, to_state)` and call it through
`globals()`, so the test can rebind that name and see TypeError from the real `is_legal`.

### CR49-W5: `seal_problems` returns `()` for a non-bytes package under SEALED, and the T-49-32 leg pins nothing

**File:** `src/hayes_verify/run_service_terminal.py:600`, `tests/test_run_service_terminal.py:839-840`

**Issue:** `_package_content_ok` returns True when `type(package_bytes) is not bytes`.
`_package_presence_ok` (`:583-588`) treats any non-None value as "present". So
`seal_problems(sealed_log, sealed, PACKAGE_BYTES.decode("utf-8"))` is `()`: a str package passes
both the presence check and the content check. The docstring calls `package_bytes` "the run's
`package.json` bytes, or None", and `seal_problems` claims to be total. Total means it never
raises, but a malformed argument should not come back as "consistent".

The test leg added for T-49-32 asserts only `type(as_text) is tuple`. That holds under every
possible behaviour, so it cannot catch either this fail-open or a future regression.
`_sealed_consistent` reaches this today only with `bytes | None` from `read_sealed_files`, so
nothing in production triggers it now.

**Fix:** In `_package_content_ok`, treat a non-bytes, non-None package under SEALED as a mismatch:
```python
if entered_state != lifecycle.SEALED or package_bytes is None:
    return True
if type(package_bytes) is not bytes:
    return False
```
Then pin the leg:
`assert as_text == ("TERMINAL_PACKAGE_CONTENT_MISMATCH",)`.

## Info

### CR49-I1: "every target surface" does not exercise the manifest hand check

**File:** `tests/test_run_service_request.py:850`

**Issue:** `test_a_dot_git_target_is_refused_by_every_target_surface` drives stage 1 and the
authorization hand check. The three schema patterns are covered in
`test_run_service_retained_gates.py`. The fifth surface, `chain.manifest_is_well_formed`
(`run_service_chain.py:378`), is never called with a `.git` target in any test. It shares the
constant, so it is correct today, but nothing would fail if it were respelled.

**Fix:** Add `assert chain.manifest_is_well_formed(dict(manifest, target_repository=TARGET + ".git")) is False`.

### CR49-I2: The `.git` rule retroactively makes stored manifests malformed

**File:** `src/hayes_verify/run_service_request.py:57`, `schemas/run_service_manifest.schema.json:151`

**Issue:** The rule tightens the manifest check that replay and resume apply to stored runs
(`chain.py:378`), with no schema version bump. A stored manifest with a `.git` target written
before Phase 49 would now fail `manifest_is_well_formed`. No such store exists in this milestone,
and both fixture run ids are pinned unchanged (`test_run_service_identity.py:207`).

**Fix:** Write in the hardening record that the rule applies retroactively to stored manifests.
No code change.

### CR49-I3: The CR45-I3 guard covers only `None`; `""` resolves to the working directory

**File:** `src/hayes_verify/run_service_entry.py:388` (and `:474`, `:489`, `:1771`, which are not Phase 49 lines)

**Issue:** `retained_set_directory=""` passes the new `is None` guard. `Path("")` is `.`, so the
retained-set verifier reads the process working directory. The layout check refuses it with a
coded refusal, so this does not fail open. It is still an implicit cwd read, which the SC5 location
gate is meant to exclude, and the gate cannot see it because it is a value, not a name.

**Fix:** Refuse any value that is not a non-empty `str` or `Path` with RETAINED_SET_BINDING_DIFFERS,
in `_stage_two_arguments` and at the `run`/`replay` entry points.

---

_Reviewed: 2026-11-05T22:30:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
