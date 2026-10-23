---
phase: 43-terminal-records-the-run-entry
reviewed: 2026-10-23T00:00:00Z
depth: deep
review_kind: round-3 confirmation re-review of 43-REVIEW-GAPCLOSURE.md (GC43-WR-01, GC43-WR-02, GC43-IN-01..IN-04)
diff_range: 13012a4f10..86a67fd93e
commits: [7144b90e74, b5a3a0dab8, 86a67fd93e]
finding_prefix: GC43B-
files_reviewed: 8
files_reviewed_list:
  - tests/test_run_service_entry_gates.py
  - tests/suite_estimates.json
  - src/hayes_verify/run_service_entry.py
  - src/hayes_verify/run_service_terminal.py
  - schemas/run_service_terminal_record.schema.json
  - tests/test_run_service_entry.py
  - tests/test_run_service_replay.py
  - tests/test_run_service_terminal.py
findings:
  critical: 0
  warning: 2
  info: 4
  total: 6
status: issues_found
---

# Phase 43: Gap-Closure Code Review Report, Round 3

**Reviewed:** 2026-10-23
**Depth:** deep
**Files Reviewed:** 8
**Status:** issues_found
**Finding prefix:** `GC43B-` (`GC43B-CR-NN` critical, `GC43B-WR-NN` warning, `GC43B-IN-NN` info).
`43-REVIEW.md` (`CR43-`) and `43-REVIEW-GAPCLOSURE.md` (`GC43-`) are not modified.

## Summary

**Scope.** I reviewed `git diff 13012a4f10 86a67fd93e` over the eight files named above. I used no
commit-message fallback. `git diff --stat 86a67fd93e HEAD -- src schemas tests` is empty, so HEAD
`c3bc47dc8c` has the same bytes. I read the whole current `run_service_entry.py`, along with:
- the parts of `demo3_fixture_run.py` that `run` and `replay` depend on (`_read_bound_inputs`
  :169-187, `_document_valid` :324-339, `_assemble` :448-498, `build_document` :509-560);
- the store's `absolute`/`realpath` sites (:165-167, :198-200, :313-321);
- `run_service_terminal._cause_ok` (:296-299);
- the test helpers `_case`, `_run`, `_sealed_state`, `_checker` and `_replay`, and the `_Counting`
  wrapper.

**Rulings.** R43-21..R43-24 are binding. I do not re-open the recheck-plus-replay-code method
(R43-22) or the code name (R43-24). The 43-11 ruling that the `_paths_absolute` docstring stays is
also respected. Every fix below is either additive or explicitly marked as needing a ruling.

**Probes.** These ran only under `./.venv/Scripts/python.exe`, and every store, repository and
plant was written under
`C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\d8ab641d-c3cd-4009-90f6-6d8560686b17\scratchpad\43-review-3\`:
- `sites.py`: an independent closure walk, the site count, and a plant matrix;
- `wr01.py`: probes A-H for the window, SEALED replay, FAILED replay, `main`, and `is_absolute`;
- `refusal.py`: demo3-refusal-by-change, and the cwd reads.

I ran no pytest. The worktree porcelain count is 268 before and after, which equals the 43-12
SUMMARY's N0.

**Result.** All six round-2 items are CLOSED or CLOSED as ruled, except GC43-IN-04, which is
PARTIALLY CLOSED. The 15-site count reproduces exactly, and the schema matches R43-24's
pre-registered figures (85877 B, `e1f08fb6…7056`, 22 enum additions, LF only). I found no fail-open
reachable without a concurrent writer to the caller's own repository root.

I found two new Warnings:
1. **A restore inside the build defeats the recheck.** A record changed inside `build_document` and
   restored before the recheck seals SEALED with exit 0 through `main`. The package is exactly the
   CR43-02 defect package that the new test calls the disarmed outcome. The accept row T-43-84
   rests on the claim that demo3 does not expose the digests it read, and that claim is false.
2. **A change that makes demo3 refuse is never coded CHANGED_DURING_RUN.** It is coded as an
   assembly refusal instead, and no tree replays that FAILED run to `()`.

## Round-2 verdicts

| ID | Verdict | Evidence | Attack tried and result |
|----|---------|----------|-------------------------|
| GC43-WR-01 | **CLOSED as ruled (R43-22, R43-24). Residual: GC43B-WR-01** | Recheck `run_service_entry.py:718-725`, after `build_document` returns (:705-709) and before `_sealed_record_for` (:726), `publish_package` (:730) and `_seal(SEALED)` (:739). `_bound_files_unchanged` :348-351 runs `_RUN_BOUND_FILE_CHECKS` (:219-221), which reads all five files (:331-345). SEALED replay check :863-864, before the rebuild (:867). Code table: `run_service_terminal.py:79,90,107`. Schema: 21 row enums plus 1 top-level, `oneOf/2` only. Tests: `test_run_service_entry.py:811` (7 in-build variants FAILED; disarm gives SEALED `09f45171…`; restore; clean golden); `test_run_service_replay.py:373`, `:449`. | **After the recheck, before seal** (probe C: criteria changed inside `_sealed_record_for`, persisting): SEALED, exit 0, package `94826fc0…` = clean. The package is already in memory, so it is correct. Replay over that changed tree gives `('REPLAY_BOUND_FILES_NOT_PINNED',)`; over the restored tree it gives `()`. **Between recheck and publish** (probe D: test-only schema set to `{}` inside `publish_package`): the same result, clean package, and replay gives NOT_PINNED then `()`. **SEALED replay** (probe E): each of the five files appended, `{}`, deleted, and replaced by a directory, 20/20 variants, gives `('REPLAY_BOUND_FILES_NOT_PINNED',)`. That includes `{}` for **both** schemas; the restored tree gives `()`. **FAILED replay with the new code** (probe F): the run leaves `events/`, `manifest.json` and `terminal.json` (no package), exit 31. Replay gives `('REPLAY_STOP_DIFFERS',)` over the changed tree and `()` over the pinned tree, exactly as R43-24's option text says. Unbound records over the pinned tree give `REPLAY_STOP_DIFFERS`. **Not closed:** a change made and then restored *inside* the build, before :718, seals SEALED with exit 0 (GC43B-WR-01). |
| GC43-WR-02 | **CLOSED** | `test_run_service_entry_gates.py:103-119` (15 sites), `:208-219` (`module_location_sites`, one entry per node, never deduplicated), `:393` (`sites == list(MEASURED_LOCATION_SITES)`), `:462` (planted second `.absolute()`). Docstring :15-18 corrected. | **Count:** an independent closure walk (my own import resolver, not `first_party_closure_paths`) gives the same 16 modules. A full AST walk over all 16 gives exactly 15 sites, equal to the pinned tuple and to the gate's own output. **Plants:** `.absolute()`, `.resolve()`, `Path.cwd()` and `os.getcwd()` appended to each of the 16 modules make the gate RED in 16/16 for each spelling (64/64). The old pair gate stays green on any second `.absolute()` in the store or demo3, as round 2 said. **Residual (Info, GC43B-IN-01):** `from os.path import abspath as _ap` and `getattr(p, "abs" + "olute")()` are green in 16/16, under both the old gate and the new one. |
| GC43-IN-01 | **CLOSED** | `run_service_entry.py:85-93` | Checked against `main` :938-973. The order is: parse (:940); path flags (:941-942); request and authorization reads (:944-945); instant and commit (:949-952); pinned file (:954-955); bound files (:956-957); `run` (:961). `run`'s two pre-run refusals are exit 35 (:626-628) and exit 34 (:629-640). Every clause is true. |
| GC43-IN-02 | **CLOSED** | `run_service_entry.py:931-936` | Same order. "0, 30-34, or 35" matches `exit_code_of` :762-784 over every envelope `run` returns. "never resolved" is true for `main` (`Path(parsed[...])` :965,969,970). |
| GC43-IN-03 | **CLOSED** | `run_service_entry.py:19-20`, `:61` | The bound-file chain runs first (:671), then `_INPUT_CHECKS` (:673). "(exits 33, 34 and 35)" now includes the pre-run exit 34. |
| GC43-IN-04 | **PARTIALLY CLOSED. Residual: GC43B-IN-03** | `run_service_entry.py:5-8`, `:70-73` | :5-8 is true: the only imports are `json`, `sys` and `pathlib` (:98-101); the own reads are at :340, :503 and :553; the fixture is read through `fixture_run.load_fixture` (:254). :70-73 attributes the cwd dependence to the store only. But the entry's own `_bound_files_pinned` opens a relative root against the cwd. `refusal.py`: `_bound_files_pinned(Path("repo"))` is `True` from the case's parent directory and `False` from another cwd, before any store call. `_fixture_manifest`'s docstring (:253) still says "the one read seam of this module", which contradicts :6-8. **The ruled `_paths_absolute` docstring (:587-592, formerly 572/579) is true.** Probe H: `C:x` False, `\x` False, `/x` False, `C:` False, `""` False, NUL-bearing False, `C:\x`, `C:/x`, UNC and `\\?\` True. A non-dict input and a non-str value are False, and nothing raised. `PureWindowsPath.is_absolute` reads no cwd. |

## Warnings

### GC43B-WR-01 (Warning): a bound record changed and restored inside `build_document` seals SEALED, exit 0, with the CR43-02 defect package; T-43-84's accept rationale is false

**File:** `src/hayes_verify/run_service_entry.py:705-725`, with `demo3_fixture_run.py:174-175`
(digest of the bytes demo3 read) and `:476-490` (copied into `document["bindings"]`), and
`.planning/phases/43-terminal-records-the-run-entry/43-12-PLAN.md:661` (T-43-84).

**Issue:** The R43-22 recheck reads the tree as it is at :718. It never compares the tree with the
bytes `build_document` actually used. A writer can alter a record before
`_read_bound_inputs` (:531) and restore it before :718. The recheck then passes, and SEALED is
published.

Reproduced (`wr01.py`):
- **Probe A** (criteria appended `\n` inside `_read_bound_inputs`, restored in `finally`): the
  result is SEALED, exit 0, with package `09f4517152e8…8bc5`. That is byte-identical to
  `DISARMED_PACKAGE_SHA256`, the very package `test_the_bound_file_recheck_is_load_bearing` (:811)
  asserts appears *only* when the recheck is disarmed. `seal_problems` gives `()`.
- **Probe A2** (one criterion removed from the criteria object, then restored): SEALED, exit 0,
  with a materially different package `17f6aa3b…`.
- **Probe G**: the same ABA through `main` with absolute flags gives exit 0, with envelope
  `package_sha256` `09f45171…`.

Only replay over the pinned tree notices:
`('REPLAY_PACKAGE_DIFFERS', 'REPLAY_TERMINAL_DIFFERS')`.

T-43-84 accepts this window because "closing the window inside the build would need the digests
of the bytes demo3 itself read, which certified demo3 … does not expose". That is false for the
three records. `_read_bound_inputs` hashes the exact bytes it parsed (:174-175), and `_assemble`
copies those digests into `document["bindings"]["design_record"|"design_ruling_record"|"criteria_record"]["sha256"]`
(:477-490). In probe A, `bindings.criteria_record.sha256` differs from
`PINNED_BOUND_FILE_SHA256S`, and the other two match. The record half of the window can therefore
be closed in the entry without touching demo3. Only the schema half is genuinely unexposed. Probe B
(package schema `{}` only while `_document_valid` reads it) gives the clean package `94826fc0…`, so
the schema half is harmless here.

Under CLAUDE.md, an `accept` row needs a rationale, and this one rests on a false factual premise.
This is the bound-file twin of CR43-08, which is still unruled (SEALED without checking the
package's own corpus binding).

**Fix:** This addition is cheap and stays within R43-22's ruled code. It uses the same FAILED stop
and is placed right after the recheck:
```python
_BINDING_OF_BOUND_FILE: Final[tuple[tuple[str, str], ...]] = (
    ("design_record", "docs/demo3/PER_CONTROL_DESIGN_RECORD.json"),
    ("design_ruling_record", "docs/demo3/DESIGN_RULING_RECORD.json"),
    ("criteria_record", "docs/demo3/CRITERIA_RULING_RECORD.json"),
)

def _document_bindings_pinned(document: object) -> bool:
    bindings = document.get("bindings") if isinstance(document, dict) else None
    if not isinstance(bindings, dict):
        return False
    for key, relative in _BINDING_OF_BOUND_FILE:
        held = bindings.get(key)
        if not isinstance(held, dict) or held.get("sha256") != PINNED_BOUND_FILE_SHA256S[relative]:
            return False
    return True
```
Then require `globals()["_document_bindings_pinned"](document)` alongside
`_bound_files_unchanged` at :718. Add an ABA leg (change in `_read_bound_inputs`, restore in
`finally`) to `test_the_bound_file_recheck_is_load_bearing`, with a disarm/restore leg on the new
predicate. This changes when SEALED is reached, so put it to the developer. If it is declined,
T-43-84's rationale must at least be corrected to say that the record digests *are* exposed and
the check was declined.

### GC43B-WR-02 (Warning): a mid-run bound-file change that makes demo3 refuse is sealed as SVC_FIXTURE_ASSEMBLY_REFUSED, not the new code, and that honest FAILED run replays REPLAY_STOP_DIFFERS over both the changed and the pinned tree

**File:** `src/hayes_verify/run_service_entry.py:710-717` (the demo3-refusal handler runs before
the recheck at :718) and `:881-900` (the FAILED replay branch).

**Issue:** The recheck runs only when `build_document` *returns*. A change that makes demo3 refuse
goes to the `FixtureRunRefusedError` handler instead. The run is sealed FAILED
`SVC_FIXTURE_ASSEMBLY_REFUSED`, with a demo3 cause. That code says the fixture assembly refused,
not that a bound file changed during the run.

Replay cannot confirm that record on any tree:
- Over the changed tree, `_RUN_BOUND_FILE_CHECKS` fires first (:881), so the result is
  `REPLAY_STOP_DIFFERS`.
- Over the pinned tree, `build_document` succeeds (:893-900), so the result is
  `REPLAY_STOP_DIFFERS` again.

Reproduced (`refusal.py`):

| In-build change | Sealed as | Replay, changed tree | Replay, pinned tree |
|-----------------|-----------|----------------------|---------------------|
| criteria to `{}` | FAILED ASSEMBLY_REFUSED, cause BOUND_INPUT_UNREADABLE | STOP_DIFFERS | STOP_DIFFERS |
| criteria to `not json` | the same | STOP_DIFFERS | STOP_DIFFERS |
| package schema to `{"type": "array"}` | FAILED ASSEMBLY_REFUSED, cause DOCUMENT_SCHEMA_INVALID | STOP_DIFFERS | STOP_DIFFERS |

A package schema of `[]` gives `SVC_RUN_RAISED_UNEXPECTEDLY`, because demo3 raises an uncaught
error. That run replays `()` over the pinned tree.

The FAILED-branch ordering predates these commits (43-09). The new code R43-24 names, however,
covers only the "returned" half of "changed during the run". T-43-82 tests only that half. This
fails closed (exit 31, no package), but replay reports a true record as differing. That is the
repudiation class T-43-82 exists to prevent.

**Fix:** In the `FixtureRunRefusedError` handler (:710), consult
`globals()["_bound_files_unchanged"](repository_root)` first. On False, seal FAILED
`SVC_BOUND_FILES_CHANGED_DURING_RUN` with a null cause instead of the assembly refusal. That run
then replays `()` over the pinned tree and `REPLAY_STOP_DIFFERS` over the changed tree, exactly as
R43-24 describes for the code. This widens which runs get the ruled code, so it needs a developer
ruling. Otherwise, add an `accept` row that names the unreplayable ASSEMBLY_REFUSED case.

## Info

### GC43B-IN-01 (Info): the location gate is blind to aliased and dynamic spellings in all 16 modules, and its line pins invite blind re-pinning

**File:** `tests/test_run_service_entry_gates.py:208-219`, `:103-119`, docstring `:15-18`

**Issue:** `sites.py`'s plant matrix shows that `from os.path import abspath as _ap; _ap("b")`,
`from os import getcwd as _gc; _gc()` and `getattr(Path("b"), "abs" + "olute")()` are green in
16/16 modules under both the old and the new gate. The `ImportFrom` alias is an `ast.alias`, not a
`Name` or `Attribute`, and the call goes through the alias. The docstring still says the
path-resolving calls are "exactly the fifteen measured … sites". This is a pre-existing limit of a
name-based gate, not a regression.

Separately, pinning absolute line numbers means any unrelated edit above a site in the store, the
sink or the contracts turns the gate RED. The natural repair is to re-pin, and a re-pin could
absorb a new site without anyone looking at it.

**Fix:** Also scan `ast.ImportFrom` aliases whose `name` is in `LOCATION_NAMES`, and
`getattr`/`__import__` calls with a string argument. Alternatively, pin a per-module `Counter` of
names in place of line numbers, and keep the plant leg. Qualify the docstring as "by name".

### GC43B-IN-02 (Info): the location-site gate's "disarm" leg is self-referential

**File:** `tests/test_run_service_entry_gates.py:462-485` (the disarm is at :481)

**Issue:** `monkeypatch.setitem(globals(), "module_location_sites", collapsed)` rebinds the test
module's own helper and then asserts that the replacement is blind. It does not disarm the
assertion at :393, and no production change can make it fail. The real evidence is the planted
second `.absolute()` (:463-476), and that is real. It plants only in `run_service_store`, though.
The 43-11 SUMMARY's "the gate is blind to it only while sites are collapsed to pairs in memory"
describes a tautology.

**Fix:** Drop the setitem leg, or replace it with a plant matrix over all eight pinned modules.
`sites.py` shows that every one goes RED.

### GC43B-IN-03 (Info): the IN-04 cwd sentence names the store as the only place a relative root meets the cwd; `_fixture_manifest` still claims to be the module's one read seam

**File:** `src/hayes_verify/run_service_entry.py:70-73`, `:253`, and reads at `:340`, `:254`

**Issue:** ":70-73: a relative root reaches the store and is made absolute against the caller's
working directory." The entry's own reads also resolve against the cwd:
- `_bound_files_pinned` (:340), before CONSUMED and again in the recheck;
- `_acceptance_digest` → `load_fixture` (:254), before the store is touched;
- `build_document`.

`refusal.py` shows that `_bound_files_pinned(Path("repo"))` is True or False depending only on the
cwd. Separately, `_fixture_manifest`'s docstring "the one read seam of this module" (:253)
contradicts the corrected :6-8, which lists four kinds of files the module reads itself.

**Fix:** Change :71-73 to "`run` takes its root arguments as given, so a relative root is opened
against the caller's working directory by this module's own reads, by demo3 and by the store".
Change :253 to "the one fixture read seam of this module".

### GC43B-IN-04 (Info): the new tests empty only the package schema; the test-only schema's `{}` case is untested in both new tests

**File:** `tests/test_run_service_entry.py:811` (`variants`), `tests/test_run_service_replay.py:397`

**Issue:** Both tests append `\n` to all five files, but they set `{}` (and `{}\n`) only on
`FIXTURE_RUN_PACKAGE.schema.json`. The round-2 question named "the two schemas (`{}`)". Probe E
shows that `{}` on `FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json` is caught today, so this is a
coverage gap only.

**Fix:** Add `("FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json", lambda _d: b"{}")` to both
`variants` lists, and bump the `len(variants) == 7` assertions.

## Status changes to earlier unruled findings

Noted only where these three commits changed them.

- **GC43-IN-07: widened.** The bound-file predicate family now has four codes:
  - `SVC_BOUND_FILE_DIGEST_MISMATCH` (command, exit 34);
  - `SVC_BOUND_FILES_NOT_PINNED` (BLOCKED);
  - `SVC_BOUND_FILES_CHANGED_DURING_RUN` (FAILED);
  - `REPLAY_BOUND_FILES_NOT_PINNED` (replay).

  The FAILED name is ruled (R43-24), and the rest is unchanged.
- **GC43-IN-08: further stale.** `43-VALIDATION.md`'s TERM-04 cell says the replay file has
  "(6 tests)". It now has 9 (`suite_estimates.json:68`).
- **GC43-IN-05, GC43-IN-06: unchanged.**
- **CR43-07: widened by one site.** The new coded FAILED seal (:719-725) is also inside the
  `except Exception` (:748). A non-store failure inside it is re-sealed as RAISED_UNEXPECTEDLY, or
  ends exit 33 on the second publish.
- **CR43-08: unchanged.** GC43B-WR-01 is its bound-file twin, and the same fix pattern applies
  (compare the document's own bindings).
- **CR43-09: closed in effect.** :5-8 now lists the module's own reads (see GC43B-IN-03 for the one
  remaining contradiction at :253).
- **CR43-10: unchanged.**
- **CR43-11: widened by one path.** Exit 31 `SVC_BOUND_FILES_CHANGED_DURING_RUN` is not in the env
  recorder's `OUTCOMES` (`test_run_service_command.py:220-228`). By inspection,
  `_bound_files_unchanged` → `_bound_files_pinned` uses only `pathlib` and `chain.sha256_hex`.

## Narrative notes on what holds

- Every new check is looked up by name at call time (`globals()["_bound_files_unchanged"]`, :718
  and :863), and each has an in-memory disarm/restore leg that goes RED:
  - run: `test_run_service_entry.py:811`, leg 2 gives SEALED `09f45171…`;
  - SEALED replay: `test_run_service_replay.py:373`, leg 2 gives `()` for `{}`.

  Deleting the call at :718, or replacing `_bound_files_unchanged` with `_bound_files_pinned`
  directly, would turn the respective leg RED.
- `_Counting.refusals == []` (`test_run_service_replay.py:477`) does prove that `build_document` is
  not called, because `_Counting` appends `None` on every successful call (:122).
- `_case` creates a fresh `case{n}` directory per call, so the loop legs never share a mutated
  tree.
- The code table has 8 entries (BLOCKED 4, FAILED 4), and `_cause_ok` (`run_service_terminal.py:296-299`)
  forces a null cause for the new code, because it is not in `CAUSED_CODES`.
- `suite_estimates.json` counts are consistent with the files:
  - entry: 19 plain tests plus the 17 MATRIX rows, 36 in all;
  - gates: 14;
  - replay: 9;
  - terminal: 14.

---

_Reviewed: 2026-10-23_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
