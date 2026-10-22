---
phase: 43-terminal-records-the-run-entry
reviewed: 2026-10-22T19:29:45Z
depth: deep
review_kind: gap-closure re-review of 43-REVIEW.md (CR43-01..CR43-06)
diff_range: d51818aa36..819efe0d1e
finding_prefix: GC43-
files_reviewed: 10
files_reviewed_list:
  - src/hayes_verify/run_service_entry.py
  - src/hayes_verify/run_service_terminal.py
  - schemas/run_service_terminal_record.schema.json
  - tests/test_run_service_command.py
  - tests/test_run_service_entry.py
  - tests/test_run_service_entry_gates.py
  - tests/test_run_service_entry_sources.py
  - tests/test_run_service_replay.py
  - tests/test_run_service_terminal.py
  - tests/suite_estimates.json
findings:
  critical: 0
  warning: 2
  info: 8
  total: 10
status: issues_found
---

# Phase 43: Gap-Closure Code Review Report

**Reviewed:** 2026-10-22T19:29:45Z
**Depth:** deep
**Files Reviewed:** 10
**Status:** issues_found
**Finding prefix:** `GC43-` (`GC43-CR-NN` critical, `GC43-WR-NN` warning, `GC43-IN-NN` info).
`43-REVIEW.md` and its `CR43-` IDs are not modified.

## Summary

**Scope.** I reviewed `git diff d51818aa36 819efe0d1e` over the ten files above, which were named
explicitly; I used no commit-message fallback. I confirmed that these files are byte-identical at
HEAD `85e81fdb96` (`git diff --stat 819efe0d1e HEAD` over the src and test files is empty). I read
the whole current `run_service_entry.py`, along with:
- the callees the fixes depend on: `demo3_fixture_run.load_fixture`, `fixture_corpus_sha256`,
  `_read_bound_inputs`, `_document_valid` and `build_document`;
- the store's `submit_request` and `read_sealed_files`;
- the gate helper `_named_reads`.

**Rulings.** R43-15..R43-20 are taken as binding. None of the findings below re-opens a ruled
choice. Residual run-id occupancy by the post-open bound-file and fixture checks is accepted in
T-43-68 and T-43-72, and is not re-raised here.

**Probes.** These ran under `./.venv/Scripts/python.exe`, with every store, repository and fixture
under the session scratchpad `...\scratchpad\43-review\` (`probe_gc43.py`, `probe_gc43b.py`,
`sites.py`). Each "reproduced" below was observed there. I ran no pytest.

**Result.** All six round-1 findings CR43-01..CR43-06 are CLOSED as ruled. I found no fail-open
that reaches SEALED or exit 0 through `main` without a concurrent tree mutation. Every new check
has an in-memory disarm/restore leg that goes RED.

I found two new Warnings:
1. **Replay of SEALED runs does not re-check the bound-file pin.** A tree changed between `run`'s
   pin check and `build_document` seals SEALED with exit 0, and replay over that same tree then
   returns `()`.
2. **The extended location gate counts `(module, name)` pairs, not sites.** It reports 8 where
   there are 15 sites, so a new `.absolute()` call in the store or in demo3 passes it.

## Round-1 verdicts (CR43-01..CR43-06)

| ID | Verdict | Evidence | Attack tried and result |
|----|---------|----------|-------------------------|
| CR43-01 | **CLOSED** | `run_service_entry.py:166-172` (`_PATH_FLAGS`), `:569-581` (`_paths_absolute`, `Path.is_absolute`, empty string refused), `:908-909` (applied before `_read_json_file`, so nothing is read). Test: `test_run_service_command.py:809` runs 15 argv lists (relative, empty, drive-relative `C:x`, root-relative `\x`, all-relative) from a cwd where the relative forms name real directories. It has a disarm leg (`_paths_absolute -> True` seals SEALED, `f92ab076...`) and a restore leg. Gate: `test_run_service_entry_gates.py:112-123` adds `absolute`/`resolve`/`realpath`/`abspath`; the planted-module test is at `:400`. | Through `main`: `--store-root "C:"` gives exit 35. `<abs>\..\store` (absolute with `..`) gives exit 0 and resolves no cwd. Forward-slash absolute is accepted. No relative or empty form reaches a read. **Residual (Info, GC43-IN-04):** `run()` itself still accepts relative roots and resolves them against the cwd (probe PC: `run(..., store_root=Path("store"), repository_root=Path("repo"))` gives SEALED, exit 0). R43-15 scoped the refusal to `main`. The gate is weaker than its docstring says (GC43-WR-02). |
| CR43-02 | **CLOSED** for `main`, as ruled (R43-18). **Residual: GC43-WR-01** | `PINNED_BOUND_FILE_SHA256S` (`:145-161`) is exactly the five paths `build_document` reads (`demo3_fixture_run.py:50-54,127-131,169-178,324-334`). `main` checks it at `:923-924` (exit 34, nothing written). `run` checks it at `:653` before `_INPUT_CHECKS` and CONSUMED (BLOCKED `SVC_BOUND_FILES_NOT_PINNED`). Replay re-derives that stop for BLOCKED and FAILED (`:851-852`). Tests: `test_run_service_command.py:583` and `:627` (disarm leg gives SEALED `09f45171...`); `test_run_service_entry.py:727` and `:765`; `test_run_service_replay.py:347`. | Appended newline, deletion, a directory in place of a file, and `{}` schemas are all refused by `main` and by `run`. **However:** a tree changed after `run`'s pin check and before `build_document` seals SEALED, exit 0, package `09f45171...` (probe PF, reproduced). Replay over the same tree then returns `()`, because the SEALED branch (`:830-848`) never calls `_bound_files_pinned`. Replay of a clean SEALED run over a tree whose package schema is `{}` or reformatted also returns `()` (probe PA). See GC43-WR-01. |
| CR43-03 | **CLOSED** as ruled (R43-16, R43-20: presence only) | `run_service_terminal.py:544-549` (`_package_presence_ok`) and `:579-581`. `package_bytes` is now a required keyword, and all 4 call sites pass it (full grep: `run_service_entry.py:796`, `test_run_service_entry.py:302`, `test_run_service_terminal.py:645,710`). Replay maps the mismatch at `:802-805`. The SEALED record is built before publish at `:700-702` (`_sealed_record_for`, `:459-474`). Tests: `test_run_service_terminal.py:700` (disarm and restore on `_package_presence_ok`); `test_run_service_entry.py:553` (disarm `_sealed_record_for`, and the package reappears beside FAILED); `test_run_service_replay.py:268` (planted package gives `REPLAY_SEAL_INCONSISTENT`). | A package beside BLOCKED gives TERMINAL_PACKAGE_PRESENCE_MISMATCH. The same holds beside FAILED (including the two ruled FAILED cases). A missing package beside SEALED gives the mismatch, or REPLAY_PACKAGE_ABSENT in replay. A builder refusal inside SEALED leaves no package. A non-store exception from `_seal(SEALED)` after `publish_package` re-seals FAILED next to a package, and the cross-check now reports that, so it is detected and not a fail-open. **Residual (Info, GC43-IN-06):** a SEALED run whose `package.json` content is swapped passes `seal_problems` (probe PE gives `()`). That is within the ruled "presence only", and replay catches it. |
| CR43-04 | **CLOSED** | `_acceptance_digest` `:245-253` now calls `_manifest_is_object` (`:256-258`), which agrees with `_fixture_readable` (`:295-302`). Matrix row `fixture_manifest_null_before_run` (`test_run_service_entry.py` MATRIX). Test `:792` covers `null`, `[]` and `42`, each exit 35 with nothing written. It has a disarm leg (BLOCKED 30, run dir, `0004-BLOCKED.json`) and a restore leg. | `null`, `[]` and `42` each give exit 35 with no run directory. A BOM-prefixed or invalid UTF-8 manifest gives a `ValueError`, then None, then exit 35. `{}` passes acceptance and then FAILS `FIXTURE_MANIFEST_UNUSABLE` after CONSUMED, which is the existing ruled `failed_assembly_manifest_unusable` path and not the R43-03 class. |
| CR43-05 | **CLOSED** as ruled (R43-17, R43-19) | `_pre_run_applicability_refusal` `:344-376` runs at `:611-622`, before `submit_request`. It only runs for a request `evaluate_request` accepts. It uses the same `chain.manifest_for` arguments the store uses (`run_service_store.py:730-737`), so it sees the manifest the store would write. Exit 34 mapping `:750-755`. Tests: `test_run_service_entry.py:834` (5 legs: refused with nothing written; corrected retry in the same store seals; disarm reproduces P7, BLOCKED 30 then 33; restore; a contract-refused request is still journaled); `test_run_service_entry_sources.py:276`. | Mis-cited and seam-stamped records give exit 34, with no `runs/` and no journal. The corrected retry gives SEALED. A bad commit and a non-frozenset `consumed_ids` with unbound records still raise the store's ValueError/TypeError (R42-02 precedence kept). An absent store root with unbound records gives **34** where bound records give **33**: a precedence change with nothing written either way (GC43-IN-05). The remaining post-open BLOCKs that occupy the run id are accepted in T-43-68 and T-43-72. |
| CR43-06 | **CLOSED** | `test_run_service_entry_sources.py:191`: renamed to what it proves, and it now pins each plant's `(package_sha256, bindings.fixture_corpus_sha256)` (`PLANT_DIGESTS`). It checks the corpus digest against the planted directory, and checks that both digests differ from the clean pair, with the committed golden as a negative control. | Deleting the plant leaves the clean digests, and `PLANT_DIGESTS[plant]` fails, so RED. A demo3 change that alters the masked rows changes `package_sha256`, also RED. **Residual (Info, GC43-IN-08):** `43-VALIDATION.md:65` still names the removed node. |

**Refused-before-submission writes.** I checked every pre-run refusal path in `run` and `main`:
- the argument and path refusals (`:906-909`);
- the request and authorization reads;
- the pinned-file chain and the bound-file chain (`:921-926`);
- `_acceptance_digest is None` (`:608-610`);
- the pre-run applicability copy (`:611-622`).

Each returns before `submit_request`, and no store function is called on these paths. The probes
found no `runs/` or `journal/` directory and no file under the store root on any of them.

## Warnings

### GC43-WR-01 (Warning): replay of a SEALED run never re-checks the R43-18 bound-file pin, so a tree changed after `run`'s check seals SEALED with exit 0 and replays clean

**File:** `src/hayes_verify/run_service_entry.py:653` (the run's single check), `:686-691`
(`build_document` re-reads the five files later) and `:830-848` (the SEALED replay branch, which
has no `_bound_files_pinned` call; compare the BLOCKED/FAILED branch `:851-852`).

**Issue:** `run` checks `_bound_files_pinned(repository_root)` once, before CONSUMED.
`build_document` then re-reads all five files (`demo3_fixture_run.py:531,557` via
`_read_bound_inputs` and `_document_valid`). Nothing compares the assembled document's
`bindings.*.sha256` with `PINNED_BOUND_FILE_SHA256S`. The SEALED replay branch rebuilds from the
supplied root without consulting the pin at all.

Reproduced (`probe_gc43b.py`): `CRITERIA_RULING_RECORD.json` got an appended newline inside
`build_document`, after the pin check. The run returned `SEALED`, exit 0, package `09f45171...`.
That is exactly the CR43-02 defect package the disarm legs pin. `replay` over the same (altered)
tree returned `()`. Only replay over the pinned tree noticed:
`('REPLAY_PACKAGE_DIFFERS', 'REPLAY_TERMINAL_DIFFERS')`.

Separately (`probe_gc43.py` PA): a clean SEALED run, replayed over a tree whose
`FIXTURE_RUN_PACKAGE.schema.json` is `{}` or has a trailing newline, returns `()`. The package's
`bindings` carry digests for the three records only (`demo3_fixture_run.py:127-131,173-176`),
never for the two schemas. So a schema substitution is invisible to the byte comparison as well.

No 43-09 threat row covers the check-then-use window or the SEALED replay branch. T-43-65 covers
only the pre-submission and pre-CONSUMED checks. Replay is the detection mechanism this phase
relies on for the corpus race (T-43-34). For the bound files it vouches for whatever tree it is
handed. This is the same class as CR43-08, which is still unruled.

**Fix:**
- In replay's SEALED branch, add the run's own chain before the rebuild, as a new finding, for
  example `REPLAY_BOUND_FILES_NOT_PINNED`:
  ```python
  if _first_refusal(_RUN_BOUND_FILE_CHECKS, repository_root) is not None:
      found.add(REPLAY_BOUND_FILES_NOT_PINNED)
  ```
- In `run`, close the window cheaply after `build_document` returns and before
  `_sealed_record_for`. Either re-run `_first_refusal(_RUN_BOUND_FILE_CHECKS, repository_root)`,
  or compare `document["bindings"][...]["sha256"]` for the three records against the table.
- On a mismatch, seal FAILED. A new replay code, or a new FAILED stop code, is a D43-12 table
  change and needs a developer ruling, so put it to the developer. At minimum, add an `accept`
  threat row naming the window and the SEALED-replay gap.

### GC43-WR-02 (Warning): the extended location gate counts `(module, name)` pairs, not sites; its "eight measured sites" are 15 sites, and a new `.absolute()` in the store or demo3 passes unseen

**File:** `tests/test_run_service_entry_gates.py:16-17` (docstring: "exactly the eight measured
sites"), `:90-101` (`MEASURED_LOCATION_READS`), `:168-177` (`_named_reads` collects into a `set`
of `(module, name)`), and `:361` (`len(module_location_reads(closure)) == 8`).

**Issue:** `_named_reads` deduplicates by `(module, name)`, so the length assertion is just the size
of the pinned set restated. A full AST walk (`sites.py`, over the eight modules the pins name)
finds 15 sites under the 8 pairs:
- `run_service_store`: `absolute` at 200 and 317, `realpath` at 167.
- `demo3_fixture_run`: `absolute` at 590 and 673.
- `aa4_run_record_sink`: `__file__` at 43, `resolve` at 43, 91, 92 and 150.
- `demo1a_contracts`: `__file__` at 42, `resolve` at 42, 78 and 79.
- `demo1a_assessment_package_writer`: `realpath` at 146.

A new `Path(x).absolute()` added anywhere in `run_service_store` or `demo3_fixture_run`, or a
new `.resolve()` in the sink or contracts, adds no new pair. The gate stays green. Those are
exactly the calls through which the cwd reached a run in CR43-01. The 43-07 summary's "eight
measured reads pinned" repeats the miscount. The R43-15 mitigation (`main` refuses non-absolute
input) still holds for the command. The weakness is in the gate that T-43-48 names as the
module-location half, which therefore does not enforce "exactly the measured sites" as claimed.

**Fix:** Make `_named_reads` (or a sibling used only by the location gate) return
`(module, name, lineno)` sites. Pin `MEASURED_LOCATION_READS` as the 15 sites, or pin a
`Counter` of pairs with the measured counts above. Assert equality, and add a planted second
`.absolute()` in a copy of a pinned module to `test_the_location_gate_reports_each_path_resolving_call`
so the count can go RED. Correct the docstring at `:16-17`.

## Info

### GC43-IN-01 (Info): the module docstring's command paragraph is stale ("reads only the pinned applicability file")

**File:** `src/hayes_verify/run_service_entry.py:78-83`

**Issue:** Lines 78-80 say "Before submission it reads only the pinned applicability file under
the repository root". In fact `main` also:
- reads the request and authorization files (`:911-912`);
- reads the five bound files through `_bound_files_pinned` (`:924`, `:328`), with exit 34
  `SVC_BOUND_FILE_DIGEST_MISMATCH`;
- leads, through `run`, to the fixture manifest read and the pre-run applicability exit 34.

Lines 82-83, which carry the R43-15 refusal, were appended after "It then calls `run`" (`:80-81`).
That reads as if the absolute-path check comes last, but it is the first check after parsing
(`:908`).

**Fix:** Rewrite `:78-83` in actual order: parse; absolute and non-empty paths (35); request and
authorization reads, instant and commit (35); pinned applicability file (34); the five bound files
(34); then `run`.

### GC43-IN-02 (Info): `main`'s "Order:" docstring omits the bound-file check and `run`'s pre-run exit 34

**File:** `src/hayes_verify/run_service_entry.py:900-903`

**Issue:** "Order: the arguments, the request and authorization files, the instant and the commit
(each exit 35), the pinned applicability file (exit 34), then `run` (0, 30-33, or 35 ...)". It is
missing:
- the bound-file check (`:924`, exit 34);
- `run`'s new pre-run `SVC_APPLICABILITY_NOT_BOUND` exit 34 (`:621-622`);
- the path check's position. The R43-15 sentence is appended at `:903` rather than placed first
  in the order.

**Fix:** List "path flags absolute (35)" first and "the five bound files (34)" after the pinned
file. Change `run`'s outcomes to "0, 30-34, or 35".

### GC43-IN-03 (Info): the module docstring's SC1 classes and input-check paragraph omit the gap-closure paths

**File:** `src/hayes_verify/run_service_entry.py:16-24`, `:54-56`

**Issue:**
- `:54-56` (R43-11) says a request refused before a run leaves "one journal entry (exit 32), or no
  file at all (exits 33 and 35)". The pre-run applicability refusal is a third no-file class, at
  exit 34 (`:621-622`).
- `:16-20` says the input checks run "after the run is opened and before CONSUMED", but does not
  mention that the R43-18 bound-file chain (`_RUN_BOUND_FILE_CHECKS`, `:207-209`, `:653`) runs
  first. That is stated only in the R43-18 bullet at `:42-43`.

**Fix:** Change `:56` to "(exits 33, 34 and 35)". Add one clause at `:17` naming the bound-file
chain that precedes the three input checks.

### GC43-IN-04 (Info): CR43-09 is still open and wider; the "opens no file" and "no working directory" claims are false for `run`

**File:** `src/hayes_verify/run_service_entry.py:4-6`, `:65-66`; reads at `:328`, `:485`, `:535`

**Issue:** `:5-6` still says the module "opens no file ... and imports no filesystem module of its
own". The gap commits added five more direct reads (`_bound_files_pinned`, `:328`), on top of the
three CR43-09 named.

`:65-66` says the module reads "no working directory". That holds for `main` after R43-15, but
`run()` still accepts relative roots and resolves them against the cwd. Probe PC: from a scratch
cwd, `run(..., store_root=Path("store"), repository_root=Path("repo"))` gives SEALED, exit 0, with
`runs/` written under the cwd. R43-15 scoped the refusal to `main`, so this is a documentation
finding, not a request to re-rule.

**Fix:** Reword `:5-6` to "writes only through the store; reads the command's input files, the
pinned file and the five bound files". Qualify `:65-66` to say that `run` treats its root
arguments as given, and that only `main` refuses relative paths.

### GC43-IN-05 (Info): the pre-run applicability copy outranks the store's root check

**File:** `src/hayes_verify/run_service_entry.py:611-635`

**Issue:** Reproduced (`probe_gc43b.py`): with an absent `store_root`, unbound records return
`SVC_APPLICABILITY_NOT_BOUND` (exit 34), while bound records return `STORE_ROOT_ABSENT` (exit 33).
Nothing is written either way, and the bad-commit and non-frozenset `consumed_ids` caller errors
still propagate first. Even so, the exit for one store condition now depends on an unrelated
input. The precedence is not stated in R43-19 or in the docstrings.

**Fix:** Either document the precedence at `:45-48`, or run `store`'s root check (a read-only
`_require_root`-equivalent) before the pre-run copy. The second option is a behaviour change, so
put it to the developer.

### GC43-IN-06 (Info): `seal_problems` binds package presence only, so the SC1 checker passes a SEALED run whose package content was swapped

**File:** `src/hayes_verify/run_service_terminal.py:544-549`, `:579-581`

**Issue:** Probe PE: overwriting a SEALED run's `package.json` with other bytes gives
`seal_problems` = `()`. The terminal record already carries `package_sha256`, so the cross-check
could compare it. The ruled scope is "presence" (R43-16 option text; the module docstring at
`:32-34` says so), and replay reports `REPLAY_PACKAGE_DIFFERS`, so this is recorded and not
re-litigated.

**Fix:** If wanted later, add a content check: for SEALED, require
`sha256(package_bytes) == record["package_sha256"]`. That is a new seal finding and needs a
ruling.

### GC43-IN-07 (Info): one bound-file condition has two codes, and "DIGEST_MISMATCH" also names an absent or unreadable file

**File:** `src/hayes_verify/run_service_entry.py:124,130,162-164,207-209`;
`run_service_terminal.py:73`

**Issue:** The same predicate yields two codes: `SVC_BOUND_FILE_DIGEST_MISMATCH` (command, exit 34)
and `SVC_BOUND_FILES_NOT_PINNED` (run, BLOCKED). A deleted file reports `..._DIGEST_MISMATCH`
(`:329-330`, as tested at `test_run_service_command.py:583`). The applicability file, by contrast,
separates `..._UNREADABLE` from `..._DIGEST_MISMATCH` (`:120-121`). This is not a correctness
defect, but an operator reading exit 34 cannot tell a missing file from a changed one.

**Fix:** Document it in the R43-18 bullet (`:38-44`), or note it for the Phase 44 code-table
review.

### GC43-IN-08 (Info): a live validation record still names a removed test node

**File:** `.planning/phases/43-terminal-records-the-run-entry/43-VALIDATION.md:65` (outside the
reviewed file list; reported because CLAUDE.md requires named checks to exist)

**Issue:** The TERM-03 row names
`tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_a_named_condition_never_pass_or_fail`,
which 43-08 renamed to `::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate`
(`test_run_service_entry_sources.py:191`). The 43-08 summary records the supersession in a table,
but the VALIDATION row was not changed. A validate-phase run by node id would report "not found".
The TERM-04 row also says `tests/test_run_service_replay.py` "(6 tests)". It is now 7
(`suite_estimates.json`: "7 passed").

**Fix:** Update the two cells in `43-VALIDATION.md` (append-only or line-neutral, per the
planning-doc conventions).

## Status of the deferred Info findings (CR43-07..CR43-11)

Unruled. Noted only where the gap commits changed them.

- **CR43-07: partly changed.** The SEALED terminal record is now built before `publish_package`
  (`:700-702`), so a SEALED builder refusal no longer leaves a package beside FAILED. That part
  moved into CR43-03 and is closed. Unchanged: the two coded FAILED seals and `_seal(SEALED)` are
  still inside the `except Exception` (`:682-729`), and a second failure in the handler's `_seal`
  still escapes `main` without an envelope.
- **CR43-08: unchanged.** GC43-WR-01 is its bound-file analogue.
- **CR43-09: widened.** See GC43-IN-04.
- **CR43-10: unchanged.**
- **CR43-11: widened.** The gap commits added three exit paths that the env recorder's `OUTCOMES`
  (`test_run_service_command.py:220-228`) does not drive:
  - exit 35 for a relative or empty path flag;
  - exit 34 `SVC_BOUND_FILE_DIGEST_MISMATCH`;
  - exit 34 `SVC_APPLICABILITY_NOT_BOUND` before a run.

  By inspection, none of the three reads the environment: `_paths_absolute`,
  `_bound_files_pinned` and `_pre_run_applicability_refusal` call only `pathlib`, `chain`,
  `request_contract` and `fixture_run.document_kind_of`. The claim "on any exit path" covers even
  less than before.

## Narrative notes on what holds

- Every new refusal predicate is looked up by name at call time and has an in-memory
  disarm/restore leg that goes RED:
  - `_paths_absolute`: `test_run_service_command.py:809`
  - `_manifest_is_object`: `test_run_service_entry.py:792`
  - `_bound_files_pinned`, both chains: `test_run_service_command.py:627`,
    `test_run_service_entry.py:765`, `test_run_service_replay.py:347`
  - `_pre_run_applicability_refusal`: `test_run_service_entry.py:834`
  - `_sealed_record_for`: `test_run_service_entry.py:553`
  - `_package_presence_ok`: `test_run_service_terminal.py:700`

  Deleting `main`'s bound-file call alone would turn `test_the_bound_files_are_checked_before_submission`
  RED (BLOCKED 30, not 34), so both chains are independently load-bearing.
- The schema change is exactly 22 enum additions of `SVC_BOUND_FILES_NOT_PINNED` (21 row
  `reason_code` enums plus one top-level). It is checked against `BLOCKED_CODES` by
  `test_the_code_table_is_complete_and_shaped`.
- `suite_estimates.json`: the six edited test files' counts (15, 34, 13, 9, 7 and 14 passed)
  agree with the test functions added or renamed in the diff.

---

_Reviewed: 2026-10-22T19:29:45Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
