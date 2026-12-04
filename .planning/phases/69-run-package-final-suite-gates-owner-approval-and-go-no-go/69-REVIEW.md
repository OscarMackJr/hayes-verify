---
phase: 69
reviewed: 2026-12-04T00:00:00Z
depth: standard
diff_base: dfa8c9f310c532a2a9a57a08f8d0cd2007057e61
files_reviewed: 17
files_reviewed_list:
  - src/hayes_verify/riskmvp_fetch.py
  - src/hayes_verify/run_service_terminal.py
  - schemas/run_service_terminal_record.schema.json
  - docs/run_service/TERMINAL_RECORD_GOLDEN.json
  - docs/v66_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md
  - docs/v66_run_package/RUN_AUTHORIZATION_DRAFT.json
  - docs/v66_run_package/RUN_PACKAGE.md
  - docs/v66_run_package/RUN_REQUEST_DRAFT.json
  - docs/v66_run_package/WALKTHROUGH.md
  - tests/test_riskmvp_fetch.py
  - tests/test_v66_gate_records.py
  - tests/test_v66_run_package.py
  - tests/test_ems_v2_output_regen.py
  - tests/test_run_service_crash_matrix.py
  - tests/test_run_service_terminal.py
  - tests/suite_shards.json
  - .planning/v6.6-DISPATCH-RULE.md (read only, as the input of the seam test)
findings:
  critical: 0
  warning: 4
  info: 7
  total: 11
status: issues_found
---

# Phase 69: Code Review Report

**Reviewed:** 2026-12-04
**Depth:** standard
**Files Reviewed:** 16 in scope, plus the dispatch rule the seam test reads
**Status:** issues_found

## Summary

Scope: `git diff dfa8c9f310 HEAD` for the files the caller listed. The git log was not used to
choose files. No pytest was run. The gate-record and command-line predicates were evaluated
against the committed records and RUN_PACKAGE.md by importing the test modules in
`./.venv/Scripts/python.exe`. All three returned `[]`.

**Rename retry (69-16).** `_rename_into_place` is correct as ruled. It makes 7 attempts inside the
loop, each followed by its wait after a PermissionError, then an eighth bare attempt that
propagates. That is 8 attempts with waits 0.05, 0.1, 0.2, 0.4, 0.8, 1.0 and 1.0 s, 3.55 s in total.
Only `PermissionError` is caught. Any other `OSError`, including `FileExistsError` when `out`
appears in a race, leaves the loop at once and is wrapped as `FETCH_OUTPUT_REFUSED`/`rename` by the
unchanged `except OSError` in `fetch_retained_set`. The `finally` block is byte-identical to P0.
On Windows, `winerror 5` maps to `PermissionError`, so the ruled case is the one that is caught. The
test covers clean, transient(3), permanent(20) with 12 failures left unconsumed, a bare `OSError`,
and a mixed run. It counts attempts and waits through the `_sleep` seam, so nothing sleeps.

**Terminal label (69-03).** The const is added consistently to `TERMINAL_FIELDS`, the builder,
`_scalars_ok`, all three schema branches (`const` and `required`) and the golden. The field-set
check runs before `_scalars_ok`, so a record without the label is reported as
`TERMINAL_FIELDS_MISMATCH`, not as a KeyError.

**Scope and credentials.** No reviewed file starts a run, a fetch or a network call. The new
tests only parse the two `!` lines with the pure `_parse_arguments` functions. The fetch tests go
through the recorded opener fixture with a fake token from `monkeypatch.setenv`. The drafts
contain no token value, only the variable name `HAYES_FETCH_GITHUB_TOKEN`, and no window value.
The authorization draft is invalid under the real schema by construction (D69-01), and the test
asserts that.

**Main concerns.**
- The gate-record checks still pass vacuously now that both gates are ruled.
- The amendment draft gives a CLAUDE.md byte offset that falls mid-word in the committed file.
- The run package's command lines share one placeholder between the fetch output parent and the
  store root, and the fetch `--out` / run `--retained-set` agreement is not checked.
- The temp sibling the retry is meant to protect can still be left behind silently.

No Critical issue could be proven.

## Structural Findings (fallow)

Not provided for this review.

## Narrative Findings (AI reviewer)

## Warnings

### CR69-WR-01: After the retries are exhausted, the unchanged cleanup can silently leave the temp sibling it promises to remove

**File:** `src/hayes_verify/riskmvp_fetch.py:740-753, 766-773` (cleanup at 771-772, unchanged from P0)
**Issue:** The retry exists because, on Windows, a scanner or indexer holds a just-written file in
`<out>.partial` (R69-14). When all 8 attempts fail, the same lock very likely also blocks
`shutil.rmtree(temp, ignore_errors=True)` in the `finally` block. `ignore_errors=True` hides this,
so the command reports `refusal: FETCH_OUTPUT_REFUSED` / `detail: rename` and leaves a partial
`set.partial` behind. That contradicts the module docstring ("on any refusal the temp sibling is
removed, so no partial set is left") and the `fetch_retained_set` docstring ("nothing is left").
The next invocation then fails `_output_problem` (line 671, temp sibling exists) with a bare
`FETCH_OUTPUT_REFUSED` and no detail, so the developer cannot tell why. The new test cannot catch
this: its injected PermissionError affects `Path.rename` only, and `rmtree` always succeeds in the
test, so `_listing(out.parent) == []` holds by construction. The `finally` block was correctly left
unchanged as the ruling requires, so this is a gap in what was ruled, not a deviation from it.
**Fix:** This needs a ruling, because the cleanup is pinned. Either retry the cleanup over the same
`RENAME_RETRY_WAITS_SECONDS` through `_sleep`, or keep the cleanup and report a leftover:
```python
finally:
    if os.path.lexists(temp):
        shutil.rmtree(temp, ignore_errors=True)
        if os.path.lexists(temp):
            leftover = True  # surface as detail "rename; temp sibling left" instead of silence
```
Add a test leg in which `shutil.rmtree` also fails, and assert the reported state.

### CR69-WR-02: The gate-record tests pass vacuously when a ruled record is deleted, and the two selections are never cross-checked

**File:** `tests/test_v66_gate_records.py:224-235, 148-155, 242`
**Issue:** `test_the_owner_approval_record_is_absent_or_verbatim` and
`test_the_go_no_go_record_is_absent_or_verbatim` `return` when the file is absent ("not
performed"). Both gates are now ruled and committed (`bc00f8ef1a`, `24dbfe1c27`), so a deleted or
renamed `69-CHECKPOINT-OWNER.md` or `69-CHECKPOINT-GONOGO.md` turns both tests green. A deleted
owner record together with a deleted go/no-go record also passes `gate_order_problems(None, None)`.
`gate_order_problems` also never relates the two selections. A go/no-go record selecting `"Go"`
passes after an owner record selecting `"Do not approve"`; line 243 constructs that exact pair and
line 246 asserts `[]` for it. G7 checks only that a selection is quoted and non-empty. It does not
check that the selection is one of the offered labels or a free-text answer.
**Fix:** Now that the gates are ruled, pin presence. For example, assert that
`_blob("bc00f8ef1a", OWNER_RECORD_PATH)` equals the working bytes (and the same for GONOGO at
`24dbfe1c27`), or pin each record's sha256. Add an order rule: `"Go"` requires the owner
selection `"Approve the run package"`. Make this rule load-bearing with the in-memory pair already
built at line 243.

### CR69-WR-03: The amendment draft's "past byte 8091" lands mid-word in the committed CLAUDE.md

**File:** `docs/v66_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md:4`, `docs/v66_run_package/WALKTHROUGH.md:9-11`, pinned by `tests/test_v66_run_package.py:64-66, 249-250`
**Issue:** The committed `HEAD:CLAUDE.md` is 9477 bytes. Byte 8091 falls inside the v4.1
amendment sentence, between "bound mechanically to th" and "e verbatim ruled values" (measured
with `git show HEAD:CLAUDE.md | head -c 8091`). The offset holds only for the uncommitted 8091-byte
working copy that 69-RESEARCH.md:208 records as the developer's pending swap-in. The walkthrough
tells the developer to append "past byte 8091, append-only". Followed against the committed file,
that instruction either splices the amendment into the middle of a word or truncates the last
1386 bytes (the v4.1 amendment's remainder). The test pins the ambiguous wording
(`BYTE_STATEMENT`), which locks the hazard in place rather than detecting it. Under Lane E,
CLAUDE.md edits must be append-only at the end of the file.
**Fix:** Make the draft and walkthrough say "appended at the end of CLAUDE.md". If an offset must
stay, name the file it applies to by sha256 (`0555b210…` for the swap-in) and state that it does
not apply to HEAD's 9477-byte file. Update `BYTE_STATEMENT` to match.

### CR69-WR-04: The two `!` commands share one placeholder between the fetch output and the store root, and nothing checks that `--out` equals `--retained-set`

**File:** `docs/v66_run_package/RUN_PACKAGE.md:31-32`, `tests/test_v66_run_package.py:78-83, 143-164`
**Issue:**
- `<ABS NEW DIR>` appears as the parent of the fetch `--out`, as `--store-root`, and as the parent
  of `--retained-set`.
- The fetch refuses an `--out` whose parent does not exist (`_output_problem`, `riskmvp_fetch.py:669`),
  so `<ABS NEW DIR>` must already exist and is not "new".
- After the fetch, the store root already holds the retained set as a foreign subdirectory.
  Nothing in the package or its tests shows that the run service accepts a store root in that
  state.
- `COMMAND_SAMPLES` maps every occurrence to the same `C:/sample/v66-run-store`, which encodes the
  conflation as the tested form.
- `command_problems` parses each line on its own. A package whose fetch `--out` and run
  `--retained-set` differ would still pass, so the claim "the exact `!` fetch and run commands"
  rests on an unchecked agreement between the two lines.

**Fix:** Use distinct placeholders, for example `--out <ABS RETAINED PARENT>/retained-riskmvp-42aa362c`
and `--store-root <ABS NEW STORE ROOT>`. Extend `command_problems` to compare the fetch's parsed
`out` with the run's parsed `retained_set`, and the run's `store_root` with that value's parent,
and add a disarm leg for each comparison.

## Info

### CR69-IN-01: The retry test patches the `_sleep` seam with `raising=False`

**File:** `tests/test_riskmvp_fetch.py:1760`
**Issue:** `raising=False` is a leftover from the RED commit `fc14832f24`, written before the seam
existed. Now that `_sleep` exists, removing or renaming it would make the patch silently create a
new attribute. The test still fails, because `waits` stays `[]`, but only after a real 3.55 s of
`time.sleep` per leg, with a misleading message.
**Fix:** Drop `raising=False`. Optionally also assert that `refused.__cause__.__cause__` is the
last injected PermissionError, to pin "propagates unchanged".

### CR69-IN-02: `_sleep` is a mutable module-level test seam in a production module

**File:** `src/hayes_verify/riskmvp_fetch.py:736`
**Issue:** The docstring marks this as an agent pick, not a ruling. Any importer can rebind
`riskmvp_fetch._sleep`, and the module has no other mutable seams of this kind.
**Fix:** Accept and document it. Alternatively pass `sleep` as a keyword argument of
`_rename_into_place` with a default of `time.sleep`.

### CR69-IN-03: The no-instant check in the amendment test only catches a bare 20-character Z instant

**File:** `tests/test_v66_run_package.py:253-258`
**Issue:** The check accepts only whitespace-delimited words exactly 20 characters long after
stripping `` `",. ``, with `T` at index 10 and `Z` at 19. An instant wrapped in `()` or `:`, an
offset form (`+00:00`), fractional seconds, or a date-only window passes unseen. The window-key
names are caught separately, so this is a weak negative rather than a hole.
**Fix:** Use `re.search(r"\d{4}-\d{2}-\d{2}(T[\d:.]+(Z|[+-]\d{2}:\d{2}))?", text)`, and add a
load-bearing leg that plants one instant.

### CR69-IN-04: The `synthetic` branch of `label_problems` is never disarmed

**File:** `tests/test_v66_run_package.py:172-173, 279-291`
**Issue:** The load-bearing test exercises "not carried verbatim" and "lacks <cid>". It never
exercises "lacks the word synthetic", so that branch could be deleted with the suite staying green.
**Fix:** Add a leg in which `label.replace("synthetic", "placeholder")` is expected to give
exactly `[f"{name}: label lacks the word synthetic"]`.

### CR69-IN-05: The synthetic-controls label hardcodes four IDs that nothing ties to the controls actually assessed over placeholders

**File:** `src/hayes_verify/run_service_terminal.py:166-170`, `tests/test_v66_run_package.py:57-62`
**Issue:** `SYNTHETIC_CONTROLS_LABEL` and the test's `SYNTHETIC_IDS` are two copies of the same
literal. If the set of controls assessed over a supplied placeholder changes, for example through
the fixture corpus or the applicability triple, the label goes stale and every test stays green.
**Fix:** Derive or check the four IDs against the source that makes those controls synthetic, such
as the fixture records marked as placeholders, in one test.

### CR69-IN-06: Malformed Phase 69 table entries raise KeyError or TypeError instead of TableError

**File:** `tests/test_ems_v2_output_regen.py` (`edits_table_69`, the `edit["new"] == edit["old"]`, `whole["new_sha256"]` and `entry_["new"]` lookups)
**Issue:** An edit or overlay entry without `new`/`old`, or a `whole` that is not a dict, raises
KeyError or TypeError. `phase_69_step` and `_main_apply69` catch only RecordError, TableError,
NoOpEdit and SiteMismatch. The result is a traceback instead of "refused" with exit 3. This still
fails closed.
**Fix:** Wrap the per-question validation in `except (KeyError, TypeError) as exc: raise
TableError(...)`.

### CR69-IN-07: The seam test checks declared `files_modified`, not the files actually changed, and the run commands mix a relative interpreter with absolute repository paths

**File:** `tests/test_v66_gate_records.py:314-352`, `docs/v66_run_package/RUN_PACKAGE.md:31-32`
**Issue:**
- `_files_modified` reads only plan frontmatter. A plan that edits a file it does not list passes.
  The list also stops at the first line not starting with `  - `, so a comment inside the list
  truncates it.
- Separately, the two command lines use the cwd-relative `./.venv/Scripts/python.exe` together
  with the hardcoded `C:/temp/standars/hayes-verify` for `--fixture-dir` and `--repository-root`.
  Run from the sibling worktree (T-1-28), the sibling's interpreter and code would assess against
  this repository's root.

**Fix:** Optionally compare against `git diff --name-only <P0> HEAD` restricted to non-`.planning/`
paths. Have WALKTHROUGH.md state the required cwd, or use an absolute interpreter path built from
the same repository root.

---

_Reviewed: 2026-12-04_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
