# Phase 48: Entry Seal Path - Research

**Researched:** 2026-11-04, read-only, at HEAD `35ec38d6ac`. Nothing was run under pytest, nothing was committed, and the porcelain count was 268.
**Domain:** the run-service entry module `src/hayes_verify/run_service_entry.py`. That covers the seal path, the resume (VERIFY) path, the library `run()` contract and the `main` command, plus the crash-matrix pins that bind them.
**Confidence:** HIGH for the measured pins and code paths. MEDIUM for the proposed structure. Each design point marked below as a developer stop is something only the developer can settle.

## Summary

Every figure here was measured from the tree by AST scripts or by reading files. The scripts are `research48-rows.py`, `research48-callers.py` and `research48-estimates.py`, all in the session scratchpad. Line numbers are HEAD's. The CONTEXT citations still match HEAD: `_run_opened`'s inner try is at `:1499-1585`, `_seal` at `:695-759` and `main`'s ledger read at `:1934-1940`.

The ruled design needs **no new `_seal` call site**, and the verify_failed rows do not change. The total seal-site count stays 14. Under the recommended structure for D48-03 half 1 ("Design B" below), the single HSEAL-07 pin edit is a **re-ordering** of `_run_opened`'s eight sites: RAISED moves from ordinal 7 to 4. The other changes are three `SEAL_PLANT_SITES` ordinals and one `EXTRA_SEAL_PLANT_SITES` ordinal. Every plant key and every row is unchanged. The crash matrix has 104 rows before the phase and 104 after, because D48-05 and D48-06 add no publish and the boundaries count publishes only.

Four findings change the plan's shape.

1. **CR43-08 is not absent at HEAD.** `_seal`'s D45-03 backstop calls `retained.package_binding_problem` (`run_service_retained.py:749-771`). For a manifest with a null binding, that compares `package.bindings.fixture_corpus_sha256` with `manifest["fixture_corpus_sha256"]` (`:752-757`). That is exactly `_expected_package_corpus`'s comparison, so D48-01's pre-publish raise also implements D48-02, with no new code. The cost is the cause name: a fixture-only corpus difference is recorded as `RETAINED_OUTER_RECORD_ABSENT`, as HEAD's backstop records it today.
2. **D48-06 breaks every ledger-race test, because each one relies on a stale empty set.** After the union, a stale set journals and does not open a run. That is the ruled outcome. But the race seal (`_run_opened` ordinal 1) then becomes unreachable without a simulated race. Four tests change set-up:
   - the crash-matrix `race` path, rows 57-60 and every all-source exclusivity test;
   - `test_run_service_resume.py:877` and `:893`;
   - `test_run_service_single_use.py:192`.

   The context says "No caller changes" and "One ledger read is added to the crash-matrix boundaries". Neither describes this.
3. **D48-05 has a developer stop (Q8).** No existing refusal code at exit 33 or 35 fits "bound-file drift". Its existing refusal code is `SVC_BOUND_FILE_DIGEST_MISMATCH`, at **exit 34**, which the ruling's "(exit 33 or 35)" does not name. "Different corpus" and "wrong --fixture-dir" have no refusal code of their own. `SVC_FIXTURE_MANIFEST_UNREADABLE` (35) fits them only by the R45 Q3 precedent, which is an overload.
4. **D48-03 forces assertion changes in eight more existing tests**, beyond the authorized handler pin and exit table. They are listed in § Forced assertion changes.

**Primary recommendation:** plan three sequential plans, because all three edit `run_service_entry.py`.

- **48-01**, the pre-publish point and handler: D48-01, D48-02, D48-03, D48-04 and D48-06. It holds the single crash-matrix commit.
- **48-02**, the resume path and docstring: D48-05 and D48-07. It is gated on the D48-05 code stop.
- **48-03**, the D48-08 gate run and the records.

Before execution, the orchestrator puts two things to the developer: the forced-assertion list, and the D48-05 and D48-06 readings.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

All answers below were given by the developer through the orchestrator's own `AskUserQuestion` in the
main session on 2026-11-04, in two calls (verbatim in `48-DISCUSSION-LOG.md`). An option marked
"(Recommended)" was the orchestrator's recommendation; selecting it is the developer's ruling. The
orchestrator re-read the cited code at HEAD a066f886d8 before asking (`run_service_entry.py:179-185`,
`:700-745`, `:1101-1157`, `:1498-1585`, `:1586-1602`, `:1928-1964`).

**Start ruling Q8 applies throughout:** a ruled option authorizes only the codes, counts and assertions
it names; any other code, count or assertion change is a developer stop.

#### Pre-publish point of `_run_opened`
- **D48-01 (CR45-W2, HSEAL-01):** "Raise in the inner try (Recommended)". After `_acquire_document`, the
  retained-binding problem (`_retained_package_problem`) raises `retained.RetainedSetRefusedError`
  inside the existing inner `try`, as `_retained_target_problem` already does at `:1505-1508`, so it
  routes to the existing `SVC_FIXTURE_ASSEMBLY_REFUSED` seal site. **No new seal site and no new
  code.** `_seal`'s D45-03 check (`:717-723`) stays as a backstop; its docstring's "designed residue"
  sentence is corrected to match. Accepted cost: under a concurrent tree change the R43-26
  bound-files reason wins over the binding reason.
- **D48-02 (CR43-08, HSEAL-02):** "Before publish, existing code (Recommended)". At the same
  pre-publish point, a package whose `bindings.fixture_corpus_sha256` differs from
  `_expected_package_corpus(manifest, retained_set_directory)` seals FAILED
  `SVC_FIXTURE_ASSEMBLY_REFUSED` through the existing site, mirroring the resume check at
  `:1140-1146`. **No new code.** (B12's T-43-34 moves with this; the Phase 51 packet reports its
  new state.)

#### Handler and `main` (CR43-07, HSEAL-03)
- **D48-03:** "Both, new code + exit (Recommended)".
  - Half 1: each terminal record is built before any publish and outside the broad
    `except Exception` (`:1573`), so a coded FAILED cause is never re-coded
    `SVC_RUN_RAISED_UNEXPECTEDLY`.
  - Half 2: `main` gains a guard so that a second failure inside the handler prints exactly one JSON
    envelope with **one new fixed reason code and one new exit**, never a traceback (D43-17).
  - **Authorized by name under Q8:** exactly one new envelope reason code, exactly one new exit
    constant (the ruled exit table grows 7 -> 8), and the handler-count pin `{"exception": 2}` -> 3.
    The planner chooses the code's spelling and the exit's number (not 0, 30-35) and states them;
    nothing else in the exit table changes. Any further code, exit or count change is a stop.
- **D48-04 (T-44-136, HSEAL-05):** "Make it unreachable (Recommended)". With D48-03 half 1, no fault
  after publish can reach RAISED; the existing T5 / 44-24 test becomes a regression guard showing the
  residue is unreachable. (B12's T-43-89 moves with CR43-07; the packet reports it.)

#### Resume path (WR44-03, HSEAL-04)
- **D48-05:** "Unbound inputs refuse, run stays open (Recommended)". `_verified_rebuild` (and its
  caller in `_existing_run`) distinguishes **"the supplied inputs do not bind to the manifest"**
  (a missing or wrong `--fixture-dir`, a different corpus, bound-file drift, a retained set that does
  not match) from **"a manifest-bound rebuild differs"**. The unbound case returns a refusal envelope
  (exit 33 or 35, whichever the existing table assigns to the condition) and leaves the consumed run
  unsealed for a later invocation; only a bound rebuild that differs seals FAILED
  `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION`. The crash-matrix `verify_failed` rows and at most the
  `_existing_run` seal list change, inside the single HSEAL-07 pin edit. **The option names no new
  code:** the refusal envelope must use an existing reason code; if none fits, that is a developer
  stop (Q8). D44-14's text and the code must agree afterwards (roadmap criterion 3), with a named test
  per verify-failure cause.

#### Library contract (W1, HSEAL-06)
- **D48-06:** "Union with a fresh read (Recommended)". `run()` keeps its `consumed_ids` parameter and
  also reads the ledger (`store.read_consumed_ids`), using the union. No caller changes. One ledger
  read is added to the crash-matrix boundaries (authorized). A named test passes a stale set and shows
  a spent authorization is journaled, not opened. A ledger read refusal behaves as `main`'s does
  (`:1934-1938`).

#### Docstring (CR43-09)
- **D48-07:** "Docstring names the read (Recommended)". The module docstring's list (`:5-8`) names the
  retained index read (`retained.INDEX_NAME`, `:420`), and a test pins the list: it fails if the module
  reads a file the docstring does not name.

#### Test scope
- **D48-08:** "Run-service files + crash matrix (Recommended)". The phase gate is one background run
  of every `tests/test_run_service_*.py` (crash matrix included) plus `tests/test_v6_closing_packet.py`
  and `tests/test_v6_closing_gate.py`. The governed six-shard suite waits for Phase 51.

### Claude's Discretion
- Plan split and waves; the new code's spelling and exit number under D48-03; whether D48-01 and D48-02
  share one helper; the exact test names. Every plan names its permitted paths
  (`.planning/v6.1-DISPATCH-RULE.md`).

### Deferred Ideas (OUT OF SCOPE)
- CR45R2-I2 (B21), B15 (GC43-IN-05/07) and CR45-I3 — owned by Phase 49 or the 51 gate per
  `47-DEBT-DISPOSITION.md`; not in this phase.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description (REQUIREMENTS.md:42-55) | Research support |
|----|-------------|------------------|
| HSEAL-01 | A retained-binding refusal leaves no `package.json` beside its terminal record (CR45-W2) | § D48-01/02 design; `test_run_service_retained_seal.py:151` changes; the record bytes are unchanged (measured equivalence) |
| HSEAL-02 | A fresh run checks the package corpus binding before publish (CR43-08) | `package_binding_problem` already does the comparison (`run_service_retained.py:752-757`); a shared helper is recommended |
| HSEAL-03 | No coded FAILED cause is re-coded RAISED, and `main` prints one envelope for every outcome (CR43-07) | § D48-03 Design B; new code and exit: every file that changes is listed |
| HSEAL-04 | VERIFY_PACKAGE_THEN_SEAL and D44-14's text agree (WR44-03) | § D48-05 cause map; the existing-code finding is a **developer stop** |
| HSEAL-05 | The T-44-136 RAISED-after-publish residue is unreachable | § T5 rewrite (`test_run_service_crash_matrix.py:9468`) |
| HSEAL-06 | The `run()` consumed-set contract (W1) is enforced, and a test pins it | § D48-06: read placement, the four race set-ups, the refusal mirror |
| HSEAL-07 | The seal call-site pin changes once, and each changed site has a load-bearing leg | § Measured pin deltas (Design B: one reorder edit, 14 sites) |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- **Threat-model rule.** Every `mitigate` row names an executable check (a test name, a schema constraint or a command), or else carries `accept` with a rationale. A gate the plan describes but no task creates is a violation. A `checkpoint:human-verify` is never satisfied by agent text and is never auto-approved.
- **Interpreter.** Use `./.venv/Scripts/python.exe` only, never bare `python` (T-1-28). The guard hook denies it.
- **Protected worktree (T-1-11).** Do not run `git clean`, `git reset`, `git stash`, `git checkout --` or `git merge-base` (the guard also denies merge-base). Do not run `ruff check --fix` or repo-wide ruff. Lint only the edited files.
- **Scope.** No live run, push, merge, dispatch or promotion. Every criterion must be checkable by a fixture test, code inspection or a written record.
- **Lane E.** Edits to CLAUDE.md are append-only. Phase 48 touches CLAUDE.md never.
- Never stage `CLAUDE.md` or `tests/demo3_run_request_draft.py` (CONTEXT § Specifics). The porcelain baseline is 268, measured.
- **v6.1 dispatch rule** (`.planning/v6.1-DISPATCH-RULE.md:24-39`). Every PLAN.md carries `## Permitted paths (v6.1 dispatch rule)`. The following are always forbidden: `pyproject.toml`, `.gitignore`, any `conftest.py`, `tests/__init__.py`, `generated/`, `contracts/`, `../ems` and `scripts/`. `scripts/` is a stop under the agent reading.

## Architectural Responsibility Map

| Capability | Primary tier | Secondary | Rationale |
|---|---|---|---|
| Pre-publish binding check (D48-01/02) | Entry module, `_run_opened` | Retained module (`package_binding_problem`, read only) | The entry decides; the retained module computes the binding |
| Seal/handler structure (D48-03 h1) | Entry `_run_opened` | Terminal builder (`terminal_record_for`, unchanged) | Only the control flow changes; no terminal-module edit |
| Single envelope (D48-03 h2) | Entry `main` and `exit_code_of` | — | The command tier owns stdout and exit |
| Unbound-input refusal (D48-05) | Entry `_existing_run` VERIFY branch | `_verified_rebuild` docstring | Refuse before any write; the rebuild stays the "bound differs" judge |
| Ledger union (D48-06) | Entry `run()` | Store `read_consumed_ids` (unchanged) | No store edit, so the line pins are safe |
| Read list (D48-07) | Entry module docstring | Test in `test_run_service_entry_gates.py` | A static AST gate |

## Standard Stack

The phase installs no package. It uses the existing stack only: venv CPython **3.12.10** and pytest **8.4.2**, both measured. Pytest's `addopts = "--basetemp=.pytest-temp"` (`pyproject.toml:28`) is in-repo, so two pytest runs must never overlap (memory: fixed basetemp collides).

## Package Legitimacy Audit

Not applicable: the phase installs no external package. **Packages removed:** none. **Packages flagged:** none.

## Measured Pin Deltas

### 1. Seal call sites (HSEAL-07)

At HEAD, `globals()["_seal"]` is called 14 times. The pin `== 14` is at `test_run_service_crash_matrix.py:5142`. `research48-rows.py` produced this table:

| Function | Ordinal | Line | `reason_code` (unparsed) | Source (`SEAL_CALL_SITE_SOURCES`, `:4426-4441`) |
|---|---|---|---|---|
| `_existing_run` | 0 | 1289 | `terminal.SVC_RESUME_AUTHORIZATION_REFUSED` | spent |
| `_existing_run` | 1 | 1305 | `terminal.SVC_RESUME_INPUT_CHANGED` | drift |
| `_existing_run` | 2 | 1315 | `terminal.SVC_RESUME_AUTHORIZATION_REFUSED` | resume_auth |
| `_existing_run` | 3 | 1387 | `"None"` (explicit) | verify |
| `_existing_run` | 4 | 1394 | None (`**interrupted`) | verify_failed |
| `_existing_run` | 5 | 1401 | None | interrupted |
| `_run_opened` | 0 | 1442 | `code` | input |
| `_run_opened` | 1 | 1473 | `RESUME_AUTHORIZATION_REFUSED` | race |
| `_run_opened` | 2 | 1526 | `BOUND_FILES_CHANGED_DURING_RUN` | assembly_changed |
| `_run_opened` | 3 | 1533 | `FIXTURE_ASSEMBLY_REFUSED` | assembly_refused |
| `_run_opened` | 4 | 1544 | `BOUND_FILES_CHANGED_DURING_RUN` | bound_changed |
| `_run_opened` | 5 | 1557 | `PACKAGE_PUBLISH_REFUSED` | package_refused |
| `_run_opened` | 6 | 1564 | `"None"` (SEALED) | clean, resume |
| `_run_opened` | 7 | 1574 | `RUN_RAISED_UNEXPECTEDLY` | raised |

Every place an ordinal is referenced (all in the crash matrix):

- `SEAL_PLANT_SITES`, `:3385-3396`;
- `EXTRA_SEAL_PLANT_SITES`, `:3919-3924`;
- `SEAL_CALL_SITE_SOURCES`, `:4426-4441`;
- the checks at `:4688-4711` and `:5123-5142`.

A sited plant matches on the AST span of its ordinal (`:3449-3467`). It also matches on a 5-tuple key whose last element is the **name of the exception being handled** when `_seal` is called (`:3454-3461`). Moving a seal into or out of an `except` clause therefore changes a plant key (`SEAL_PLANTS` `:2026`, `FRESH_FAILED_PLANTS` `:2809-2836`) even when the ordinal stays the same.

| Decision | Site change | Row change |
|---|---|---|
| D48-01 | **None.** The raise sits in the inner try after `_acquire_document` and goes to `_run_opened` 3 (assembly_refused), via `RetainedSetRefusedError` ⊂ `FixtureRunRefusedError` (`run_service_retained.py:159`) | None. The crash-matrix fixture-only clean package binds |
| D48-02 | **None** (shared helper; see below) | None |
| D48-03 h1 | **Design B (recommended):** `_run_opened` keeps 8 sites with the same reason multiset, re-ordered so that RAISED is ordinal 4. **Design C:** no site change, but `FRESH_FAILED_PLANTS["raised"][4]` changes from `"KeyError"` to `None` | None (boundaries and envelopes unchanged) |
| D48-03 h2 | None (`main` has no seal) | None |
| D48-04 | None (T5 is a test) | T5 is not a row |
| D48-05 | **None**, if the unbound pre-check returns an envelope before `_verified_rebuild` (`_existing_run` stays at 6) | **verify_failed rows 83-86 unchanged.** Their fault is an uncoded `build_document` KeyError over bound inputs (`:4483-4489`), still "bound rebuild differs", so it still seals FAILED at `_existing_run` 4 |
| D48-06 | None | The rows are unchanged, but the **race source's set-up must change** (see § D48-06) |
| D48-07 | None | None |

**Does "raise in the inner try" (D48-01) change any site?** No.

**Does D48-03 half 1 move or add sites?** It adds none. It must move the SEALED, bound_changed and package_refused seals out of the broad try's body. Python then forces one of two trade-offs:

- **Design B** flattens the nested try into one `try` whose handlers are `except FixtureRunRefusedError` (assembly_changed and assembly_refused seals), `except StoreRefusedError: raise` and `except Exception` (the RAISED seal, still inside the handler). The coded seals go in the `else:` clause. A failure inside a sibling handler or inside `else:` is not caught by that try's other handlers. Every plant key is preserved, but ordinals 4-7 re-order.
  - New `EXPECTED_SEAL_CALL_SITES["_run_opened"]`: `["code", "terminal.SVC_RESUME_AUTHORIZATION_REFUSED", "terminal.SVC_BOUND_FILES_CHANGED_DURING_RUN", "terminal.SVC_FIXTURE_ASSEMBLY_REFUSED", "terminal.SVC_RUN_RAISED_UNEXPECTEDLY", "terminal.SVC_BOUND_FILES_CHANGED_DURING_RUN", "terminal.SVC_PACKAGE_PUBLISH_REFUSED", "None"]`.
  - `SEAL_CALL_SITE_SOURCES`: `(_run_opened,4)` is raised, `5` bound_changed, `6` package_refused, `7` clean and resume.
  - `SEAL_PLANT_SITES`: raised becomes 4, bound_changed 5, package_refused 6.
  - `EXTRA_SEAL_PLANT_SITES["resume"]` becomes `("_run_opened", 7, "_existing_run")`.
  - The total stays 14 and `:5142` is unchanged. **This is the one HSEAL-07 pin edit, and it meets criterion 5 literally.**
- **Design C** sets a flag in `except Exception`, then seals in source order after the try, with RAISED last. The pin is byte-unchanged, so criterion 5's "change in a single commit" would be met vacuously. The RAISED plant key loses its `KeyError`, because the seal now runs outside the handler.

### 2. Boundary rows (measured)

The tables are in `test_run_service_crash_matrix.py`. The before and after counts are:

| Table | Lines | Rows (before) | Rows (after) |
|---|---|---|---|
| `ROWS` | :76 | 24 (1-24) | 24 |
| `RECOVERY_ROWS` | :1037 | 16 (25-40) | 16 |
| `VERIFY_ROWS` | :1584 | 4 (41-44) | 4 |
| `SEAL_ROWS` | :2055 | 18 (45-62; race 57-60) | 18 |
| `FRESH_FAILED_ROWS` | :2838 | 20 (63-82) | 20 |
| `EXTRA_SEAL_ROWS` | :4117 | 22 (83-104; verify_failed 83-86) | 22 |
| **Total** | | **104** | **104** |

The boundaries are publishes through `store._publish_exclusive` only (`recording_seam` `:234`, `crashing_seam` `:244`, `EXPECTED_BOUNDARIES` `:58-71`). A ledger *read* is not a boundary, so D48-06's "one ledger read added to the boundaries" adds no row. D48-05's refusal writes nothing, so it adds no row either.

### 3. Exit and code (D48-03)

The pins on the exit table, the code sets and the handler count are:

| Pin | Location | Reads | Change |
|---|---|---|---|
| Exit constants 0, 30-35 | `run_service_entry.py:179-185` | — | Add `EXIT_<NEW> = 36` **after** `:185`, so the source-order tuple appends |
| `exit_code_of` | `:1695-1717` | — | One `if reason == SVC_<NEW>: return EXIT_<NEW>` before `:1717` |
| `ENTRY_EXIT_VALUES` | `tests/test_run_service_entry_gates.py:153` | worktree | `(0,30,…,35)` becomes `(0,30,…,35,36)` (authorized: table 7→8) |
| Disjointness | `test_run_service_entry_gates.py:538-541` | worktree | `MEASURED_OTHER_EXIT_VALUES = {0, 2-14, 20-27}` (`:152`), so 36 is free; extend `{30..35}` at `:539` to include 36 |
| Handler profile | `test_run_service_entry_gates.py:547` | worktree | `{"exception": 2}` becomes 3 (authorized) |
| **Second handler-count pin** | `tests/test_run_service_ledger.py:635` `len(_exception_handlers(tree)) == 2` | worktree | Becomes 3. It is the same count but a second assertion that the ruling does not name, so confirm it. `:636` (`_run_opened` == 1) and `:637` (`run` == []) stay if the guard is in `main` |
| Exit list | `tests/test_run_service_entry.py:1344-1353` | worktree | 7 names become 8 (authorized). Add a synthetic case at `:1331-1340` and the code to `entry_codes` (`:1356-1368`, disjointness) |
| `OUTCOMES` | `tests/test_run_service_command.py:220-228` | worktree | Keep unchanged. Add a **new** test for the eighth outcome, so the change stays additive |
| `SERVICE_FIGURES` (exits 7) | `tests/test_v6_closing_packet.py:1649-1672` | **K** | No change. `_code_value` reads K's tree once the ledger records K (`:538-548`), and `**Freeze commit K:** 06438fc021…` is recorded once at `46-RED-OBSERVATIONS.md:3074` (measured) |
| `defined_test_names`, EXIT_NAMES derived blocks | `tests/v6_closing_packet.py:1700-1710`, `:1754-1757` | **K** | No change (test renames are safe for the v6 gate) |
| Envelope schema | — | — | None exists (no `RUN_SERVICE_RESULT_ENVELOPE` in `schemas/`) |

**The new code's spelling and exit (neutral proposal).** Reason `SVC_COMMAND_RAISED_UNEXPECTEDLY` with `EXIT_COMMAND_RAISED = 36`. Measured: the reason is not success-shaped under `demo1a_contracts.is_success_shaped`, which is substring-based, so avoid `OK`, `VALID`, `COMPLETE`, `DONE` and the like. It is disjoint from `STATE_OF_CODE`, `REFUSAL_CODES`, `JOURNAL_REASON_CODES` and the store codes, and it is 31 characters long. Alternatives that pass the same checks are `SVC_ENTRY_RAISED_UNEXPECTEDLY` and `SVC_COMMAND_FAILED_UNEXPECTEDLY`.

Do not add the code to `terminal.STATE_OF_CODE`. That would change the terminal schema enums and is unauthorized. Avoid exit 1, which is Python's uncaught-exception exit, and 0 and 30-35, which the ruling excludes. 36 is adjacent to the ruled range and free in every other module.

**Files that must change for D48-03:**

- `src/hayes_verify/run_service_entry.py`: the constants, `exit_code_of`, `main`, `_run_opened`, the `_seal` docstring, the module docstring at `:97-99` (R43-04), `:113-114` and `:144-146`, and the `main` docstring at `:1897-1909`;
- `tests/test_run_service_entry_gates.py`;
- `tests/test_run_service_entry.py`;
- `tests/test_run_service_ledger.py`;
- `tests/test_run_service_command.py` (new test);
- `tests/test_run_service_crash_matrix.py` (pin and T5).

### 4. D48-05: existing codes, and a map of each verify-failure cause

At HEAD, the VERIFY branch (`_existing_run` `:1372-1394`) calls `_verified_rebuild` (`:1101-1157`). That function returns None for **every** failure, and the caller seals FAILED interrupted at `_existing_run` 4.

| Cause | Current path | Existing code candidate | Exit by the existing table |
|---|---|---|---|
| Missing `--fixture-dir` (absent or no manifest) | Retained run: `_retained_target_problem` → `RETAINED_SET_UNREADABLE` (`:517-518`) → raise → `:1136` None. Null binding: `_rebuild_document` → `load_fixture` (`demo3_fixture_run.py:151`) raises OSError → `:1154` None, or a demo3 refusal → `:1137` None | `SVC_FIXTURE_MANIFEST_UNREADABLE` (R44-28 precedent: RESUME unreadable fixture, `:1268-1272`) | **35**, fits |
| Wrong `--fixture-dir` (readable, other fixture) | Bytes differ at `:1142`, or the retained base differs → `:1136` | No refusal code. `SVC_FIXTURE_CORPUS_MISMATCH` is a BLOCKED stop code with **no exit mapping** (`exit_code_of` raises ValueError) | none |
| Different corpus | `:1140-1148` (bytes or corpus binding differ) → None | As above. `SVC_FIXTURE_MANIFEST_UNREADABLE` only by the R45 Q3 overload (a fresh-path readable-but-refused retained set, `:1640-1646`) | 35, overloaded |
| Bound-file drift | `_bound_files_unchanged` False at `:1145`, or demo3 refuses → None | `SVC_BOUND_FILE_DIGEST_MISMATCH` (`BOUND_FILE_CODES`, `:197`) | **34**, outside "33 or 35" |
| Retained set omitted, other or mismatched | `_retained_target_problem` non-None → raise → `:1136` None (`:1125-1129`) | `SVC_FIXTURE_MANIFEST_UNREADABLE` (R45 Q3 precedent, `:1639`, `:1646`) | **35**, fits by precedent |
| Manifest-bound rebuild differs (bytes, `_document_bindings_pinned`, sealed-record builder, uncoded error) | `:1140-1155` → None | — (stays FAILED interrupted, `_existing_run` 4) | 31 |
| Applicability records unbound (library only) | Bytes differ → None | `SVC_APPLICABILITY_NOT_BOUND` | 34. **Not named by the ruling** |

None of the exit-33 store codes fits. `STORE_LOG_NOT_INTACT` would misstate an intact log, and it is the R44-13 duplicate answer after FAILED.

**Verdict: DEVELOPER STOP (Q8).** Bound-file drift has an existing code only at exit 34, which the ruling's "(exit 33 or 35)" excludes. Wrong-fixture and different-corpus have no exact refusal code. `SVC_FIXTURE_MANIFEST_UNREADABLE` reaches them only by overloading "unreadable". Through `main`, bound-file drift never reaches VERIFY, because `main` refuses at 34 first (`:1927-1932`, R44-10). It is library-only.

The agent reading to put to the developer, which is not a ruling, has three parts:

- (a) `SVC_FIXTURE_MANIFEST_UNREADABLE`/35 covers fixture-unreadable, wrong fixture, different corpus and retained mismatch, by the R44-28 and R45 Q3 precedents;
- (b) bound-file drift is either `SVC_BOUND_FILE_DIGEST_MISMATCH`/34, or it stays in "bound rebuild differs" and seals FAILED;
- (c) unbound applicability stays FAILED.

**D44-14 agreement.** D44-14 (`44-CONTEXT.md:147-153`) already says "rebuilding it from the manifest-bound inputs … otherwise FAILED". With the pre-check, the code matches that text literally. Record the agreement in Phase 48's records. Do not edit `44-CONTEXT.md`, which is completed-phase text read at K by the v6 packet.

### 5. D48-06: the ledger read

`main` (`:1934-1940`) handles a ledger read refusal this way: `store.StoreRefusedError` → `envelope = _envelope(reason_code=exc.code)` → exit 33, and `run` is not called. The store reader is `run_service_store.py:859-881`. It refuses the whole read with `STORE_LEDGER_NOT_INTACT` for any non-canonical record, refuses a root with `ROOT_REFUSAL_CODES`, and creates nothing.

The recommended mirror in `run()` goes after the `is_utc_instant` check (`:1615-1616`) and before `_existing_run` (`:1617`). It reads the ledger and returns `_envelope(reason_code=exc.code)` on `StoreRefusedError`. It forms the union **only when `type(consumed_ids) is frozenset`**. Otherwise the original object passes through, so the existing TypeError caller paths are byte-unchanged (`test_run_service_resume.py:928` passes `set()` and expects TypeError).

The refused-root envelope equals the probe's (`:1213-1215`). Through `main`, the order is unchanged, because `main` already reads first.

There is one library-only order change: a stage-1-refused request with a refused root and an unreadable fixture now answers 33 instead of 35, matching `main`.

`_existing_run` needs no union for correctness. Its resume decision uses `_ledger_class` on the authorization's own record (`:956-968`), so another run's record always yields SEAL_BLOCKED_SPENT. The union is harmless there.

The test callers of `run()` that pass `consumed_ids` were measured by `research48-callers.py`. In the crash matrix, `_run` is called 16 times with an explicit set. `test_run_service_resume.py` has `_run` ×4 and `_next` ×1. `test_run_service_single_use.py` has `_run` ×6. The default helper `_run` in `test_run_service_entry.py:301-306` passes `frozenset()`, and every file imports it. **Stale-set callers that reach the race seal, and that D48-06 turns into journal entries:**

- `test_run_service_resume.py:877` `test_the_ledger_race_loser_seals_blocked_at_once_and_consumes_nothing`, `:893` `test_the_race_loser_seal_is_load_bearing` (three `_run(..., consumed_ids=frozenset())` legs);
- `test_run_service_single_use.py:192` `test_sc3_a_second_consumption_attempt_leaves_the_ledger_byte_identical` (`:201-206`);
- crash matrix `SEAL_TABLE["empty_consumed"] = ("race",)` (`:2334`), applied in `_seal_arguments` (`:2352-2361`) and so in every `_run_sealing` caller (`:2364`, the drivers `:2457`, `:5610`, and every all-source exclusivity test).

To keep the race site reachable with its assertions byte-unchanged, simulate the race and leave the set-up order alone. For the sealing invocation only, rebind `store.read_consumed_ids` to a stale-read stand-in (`lambda **_k: frozenset()`). That models a read made before the other run's ledger publish. `_existing_run` reads `store.read_consumption`, which is a different function, so only the new read is stale. Stage 3 passes, the run opens, `publish_consumption` loses with `STORE_RECORD_EXISTS`, and the race seal fires as now. In the crash matrix, this belongs in the same `_run_sealing` try/finally that already restores `_publish_exclusive` (`:2373-2381`). Restoring it there keeps T-44-75's no-rebinding checks clean.

**Agent reading: confirm with the orchestrator.** This is a set-up change, not an assertion change, and D48-06's ruling forces it.

### 6. D48-07: the files the entry module reads itself

Measured by AST:

| Line | Function | Read | Named in `:5-8`? |
|---|---|---|---|
| 420 | `_expected_package_corpus` | `(directory / retained.INDEX_NAME).read_bytes()` | **no** (CR43-09) |
| 593 | `_bound_files_pinned` | `(Path(repository_root) / relative).read_bytes()` | yes ("five bound files") |
| 788 | `_read_pinned_bytes` | `(… / PINNED_APPLICABILITY_RELATIVE_PATH).read_bytes()` | yes ("pinned applicability file") |
| 838 | `_read_json_file` (`main` `:1917-1918`) | `Path(path).read_bytes()` | yes ("request and authorization files") |

There is no `open(`, `read_text`, `iterdir`, `glob`, `stat`, `exists`, `is_file` or `is_dir` in the module (measured).

**The test.** Put it in `tests/test_run_service_entry_gates.py`:

- A hand-written table `ENTRY_READ_SITES = {function: docstring phrase}` with exactly the four rows above.
- `_entry_read_sites(tree)` returns the owner of every `Call` whose `func` is an `Attribute` with `attr` in `{read_bytes, read_text, open, iterdir, glob, rglob, stat, lstat, exists, is_file, is_dir}`, or a `Name` call `open`. The broad set fails closed.
- Assert `_entry_read_sites(ast.parse(ENTRY text)) == set(ENTRY_READ_SITES)`, and assert that each phrase is in `ast.get_docstring(tree)`.

The **load-bearing leg is in memory**, following the accepted pattern (memory: the classifier denies on-disk disarm). It has two plants:

- Parse the entry text with an added `def _planted(p): return Path(p).read_text()`. It must report an unnamed site.
- Parse the entry text with the retained-index phrase removed from the docstring. It must fail the phrase check.

If D48-02 is built with `_expected_package_corpus`, that function gains a second fresh-path caller. Its read site is still `:420`, so the table is unchanged.

### 7. T-44-136 / T5

T5 is `test_a_raised_seal_beside_its_package_finishes_under_r44_110`, at `tests/test_run_service_crash_matrix.py:9468-9522`. It uses `_r44_110_sealed_seal_raising` (`:9453-9465`) and the constants `R44_110_*` (`:9404-9411`). Its record is `44-24-SUMMARY.md:92-98`, which says "fault-only reachable … No real source of the fault is exercised".

After D48-03 half 1, the planted KeyError at `_seal(SEALED)` comes after `publish_package` and escapes `run()`. Through `main`, it becomes the new code at exit 36. It is never RAISED.

As a regression guard, T5 asserts:

- the escape, and that no terminal or FAILED record is written;
- that the store holds `package.json` with the last event `0006-EVALUATING.json`;
- that the next invocation is VERIFY_PACKAGE_THEN_SEAL → SEALED, exit 0, publishing `["terminal.json", "0007-SEALED.json"]`, with the package bytes unchanged;
- that a further duplicate is RETURN_DUPLICATE with exit 0.

The crash legs at `(10,"after")` and `(11,"before")` become vacuous: there is no publish after the package before the escape. Replace them with crash legs on the **next** invocation's SEALED seal, or drop them and record why.

Rename the test, for example to `test_a_fault_after_the_package_publish_never_seals_raised`. Renames are safe for the v6 gate, which reads test names at K. Phase 51 reports the rename. `_finishable_beside_stray_package`'s RAISED arm (`:1032`) becomes dead for fresh runs but stays, because it is unauthorized to touch. The planted-residue tests `:9244`, `:9329` and `:9350` are unaffected.

### 8. Certified pins

| Item | Phase 48 touches it? | Evidence |
|---|---|---|
| `tests/test_run_service_pins.py` (45 files: `aa4_`, `demo1a_`, `demo1b_`, `demo2_`, `demo3_` and 2 named, `:32-39`) | **No**: `run_service_*` is outside the set (`:10-11`), and the only src edit is `run_service_entry.py` | read |
| `MEASURED_LOCATION_SITES` (store `:167`, `:200`, `:317`; `test_run_service_entry_gates.py:108-123`) | **No**: no store edit | — |
| `docs/run_service/TERMINAL_RECORD_GOLDEN.json` (SEALED) | No: the SEALED record is unchanged | — |
| `schemas/run_service_terminal_record.schema.json` enums | No: no new stop or cause code | — |
| Transport sha (`test_run_service_retained_gates.py:211`, `:266-268`) | No | — |
| Crash-matrix module-name lists (`:4797`, `:5399`, `:7921`, `:8024`) | No: no new module | — |
| `test_every_swept_src_file_matches_its_head_blob` (`:8720`) | **Hazard**: it fails while the src edit is uncommitted. Commit src before running the crash matrix | read |
| `ENTRY_DYNAMIC_NAME_ACCESS` (`:5827`) | No: string-keyed `globals()["…"]` is exempt (`:5949-5953`) | read |
| `FIRST_REFUSAL_CALLS` (`:6617-6631`) | No, provided `_first_refusal` calls keep their text | read |
| `BOUND_CHAIN_GLOBALS` (`:5229-5245`) | No: do not edit `_bound_files_pinned`, `_bound_files_unchanged` or `_first_refusal` | read |
| Shard partition AST floor (`test_suite_shard_partition.py:392`) | **Headroom**: shard-6 records 1735 against an AST floor of 1602, measured, leaving 133. New tests must stay under that, or shard-6 goes red | measured |
| New test **files** | **Forbidden in practice**: `test_every_test_file_is_assigned_to_exactly_one_shard` (`:338`) fails on an unassigned file, and `tests/suite_shards.json` follows the shard procedure | read |

### 9. Runtime of the D48-08 gate

There are 41 files: 39 `tests/test_run_service_*.py` plus the 2 v6 closing tests. All of them are in shard-6 (`tests/suite_shards.json`).

- The single-file estimates (`tests/suite_estimates.json`) sum to **874.1 s, about 14.6 min**. The largest are `test_v6_closing_packet.py` at 270.1 s, the crash matrix at 264.2 s (687 tests), `test_run_service_applicability_pin.py` at 72.5 s, `test_v6_closing_gate.py` at 72.4 s and `test_run_service_retained.py` at 48.1 s.
- In-suite at Phase 45, shard-6 (91 files, a superset without the v6 tests) took **1901.88 s** (`SUITE-MEASURE-PHASE-45.json`).
- **Range to quote: 15-60 min.** `workflow.test_gate_timeout` is 2400 s (`.planning/config.json`), so the gate can exceed it. Run it with `run_in_background` only, never in the foreground (memory: the executor watchdog kills foreground runs after 600 s of silence), and never alongside a second pytest run (basetemp).

## Forced Assertion Changes (beyond the authorized names)

The ruled options **force** each of these, but none is named by them. Under Q8 and the governance-hardening memory ("forced assertion changes go to the developer"), the orchestrator should put the list to the developer **before** execution.

| # | Test (file:line) | Forced by | Change |
|---|---|---|---|
| F1 | `test_run_service_retained_seal.py:151` `test_the_next_invocation_after_an_outer_record_refusal_is_not_intact` and the module docstring `:9-10` | D48-01 | With no residue, the next invocation is RETURN_DUPLICATE FAILED, **exit 31, not 33**. The name becomes false |
| F2 | `test_run_service_entry.py:656` `test_a_sealed_builder_refusal_leaves_no_package_beside_a_failed_record`, disarmed leg (`:680-683`) | D48-03 h1 | The disarmed `_sealed_record_for` now makes the SEALED builder's ValueError **escape** run(), instead of RAISED beside the package |
| F3 | `test_run_service_ledger.py:635` `== 2` | D48-03 h2 | Becomes 3. It is the same count as the authorized pin, but a second assertion |
| F4 | Crash matrix T5 `:9468` | D48-04 | Rewritten as the regression guard (named by D48-04) |
| F5 | `test_run_service_resume.py:877`, `:893`; `test_run_service_single_use.py:192`; crash matrix `race` set-up | D48-06 | Set-up only (the stale-read stand-in); the assertions are preserved |
| F6 | `test_run_service_resume.py:361` second leg (`_planted_unusable_corpus`, `rebuilt == [1]`) | D48-05 | It becomes the unbound refusal with `rebuilt == [0]`; the run stays unsealed |
| F7 | `test_run_service_retained_recovery.py:174-184` (VERIFY without the set → FAILED) | D48-05 | Becomes the refusal envelope (35 under reading (a)) |
| F8 | `test_run_service_retained_gaps.py:444` `test_the_rebuild_target_recheck_is_load_bearing`, refused and restored legs (`:484-493`) | D48-05 | FAILED interrupted becomes the refusal envelope. The disarmed leg stays SEALED if the pre-check uses `_retained_target_problem` |
| F9 | Crash matrix `SEAL_PLANT_SITES` and `EXTRA_SEAL_PLANT_SITES` ordinals (Design B), or the `FRESH_FAILED_PLANTS["raised"]` key (Design C) | D48-03 h1 | See § 1 |

## Architecture Patterns

### Data flow after the phase

```
main(argv) ──parse/paths/files/pinned/bound──► (35/34 envelopes, nothing written)
   │  ledger read (exit 33 on refusal)
   ▼
 try: run(...)  ── except Exception ──► envelope SVC_<NEW>, exit 36   [D48-03 h2]
   │
run(): instant check ─► ledger read ∪ consumed_ids (33 on refusal) [D48-06]
   ─► _existing_run ─┬─ duplicate / not intact / store refusal (0,30,31 / 33)
   │                 ├─ VERIFY: unbound-input pre-check ─► refusal envelope, run left open [D48-05]
   │                 │          └─ _verified_rebuild ─► SEALED | FAILED interrupted (bound differs)
   │                 └─ RESUME ─► _run_opened
   ─► fresh: acceptance checks ─► submit_request ─► _run_opened
_run_opened: input checks ─► ledger publish/race ─► CONSUMED
   try:   ACQUIRING, EVALUATING; target check; document = acquire;
          pre-publish binding check (raise RetainedSetRefusedError) [D48-01/02];
          pinned = bound-files-unchanged and document-bindings-pinned; if pinned: _sealed_record_for
   except FixtureRunRefusedError ─► seal BOUND_CHANGED | ASSEMBLY_REFUSED   (sibling handler)
   except StoreRefusedError: raise
   except Exception ─► seal RAISED      (a second failure escapes ─► main guard)
   else:  if not pinned ─► seal BOUND_CHANGED
          publish_package (StoreRefusedError ─► seal PACKAGE_PUBLISH_REFUSED)
          seal SEALED                    (any failure escapes ─► main guard; next run VERIFYs)
```

### Pattern 1: Design B handler structure (recommended for D48-03 half 1)

Python's rule decides this: an exception raised inside an `except` clause or an `else` clause is not caught by the *other* handlers of the same `try`. It is the only structure that keeps every 44-15 plant key (the `handled` element at `:3454`) while taking all the coded seals out of the broad body. Keep the call pattern of `_bound_files_unchanged` and `_document_bindings_pinned` identical: on refusal call the first once, and on success call the first and then the second only if the first is true. A known widening: a `FixtureRunRefusedError` raised by the post-acquisition predicates would now route to ASSEMBLY_REFUSED. They never raise it (`:584-621`, `:762-777`), but the docstring should say so.

### Pattern 2: one shared pre-publish helper (D48-01 and D48-02)

Add `_pre_publish_problem(manifest, document, retained_set_directory)`, which returns `globals()["_retained_package_problem"](...)`. Call it, looked up by name, right after `_acquire_document` inside the try, and raise `retained.RetainedSetRefusedError(problem, "<fixed phrase>")`. A distinct seam name gives D48-01 its own in-memory load-bearing leg. Rebinding `_pre_publish_problem` to return None shows that the `_seal` backstop fires and the old residue returns. Rebinding `_retained_package_problem` instead disarms both, which is the existing leg at `test_run_service_retained_seal.py:119`.

The equivalence was measured. For a null binding, `package_binding_problem` (`run_service_retained.py:752-757`) and `_expected_package_corpus` (`:412-413`) make the same comparison. For a retained binding, both check the set digest and then the index `materialised_manifest_sha256` (`:760-766` against `:416-424`). The FAILED record is therefore **byte-identical** to HEAD's backstop record; only `package.json` is absent. If the developer wants `_expected_package_corpus` called literally, a cause code must be chosen. That is unnamed, so it is a stop.

### Anti-patterns to avoid

- **A new `_seal` call site, or a nested `def` in `_run_opened`.** `_seal_call_sites` walks nested defs, and a nested def changes the caller's `co_name` that the plants match.
- **The RAISED seal inside `except Exception` placed textually before the coded seals, without updating the ordinals.**
- **Adding the new code to the terminal module.** It is envelope-only.
- **Placing the guard in `run()`.** `test_run_service_ledger.py:637` asserts `run` has no `except Exception`.
- **A new test file.** It breaks the shard partition.
- **`with pytest.MonkeyPatch.context() as monkeypatch:`.** A v4.1 sweep refuses it (memory).
- **On-disk disarm legs.** Use in-memory `test_<rule>_is_load_bearing`.

## Don't Hand-Roll

| Problem | Don't build | Use instead | Why |
|---|---|---|---|
| Corpus or retained binding check | A new comparison in the entry | `_retained_package_problem` → `retained.package_binding_problem` | Already total, already pinned by tests, and the records stay byte-identical |
| A ledger read | Own directory listing | `store.read_consumed_ids` | Link checks, temp filtering and refusal codes (`run_service_store.py:859-881`) |
| Seal-site discovery in tests | Line numbers | `_seal_call_sites()` (`:3347`) | AST spans; line pins drift |
| An exact copy of a function for a disarm leg | A hand-written pre-fix copy | The R44-113 compile-from-source pattern (`:9525-9543`) | It cannot drift from the file |

## Common Pitfalls

1. **Running the crash matrix before committing src.** `:8720` fails on any src drift. Commit `run_service_entry.py` first.
2. **Treating the D48-02 text literally.** Calling `_expected_package_corpus` forces a cause-code choice, which is a Q8 stop. Use the shared helper.
3. **The race path silently journals.** After D48-06, without the stale-read stand-in, rows 57-60 report a journal entry and the `race` source never reaches `_run_opened` 1. `test_every_seal_call_site_is_pinned_and_named` keeps passing, because it does not drive sources. Only the row and boundary tests catch it.
4. **The union swallowing caller errors.** Union only when `type(consumed_ids) is frozenset`.
5. **The backstop residue under concurrency.** After D48-01, a retained set that changes between the pre-check and `_seal` still downgrades with a package beside the record. Roadmap criterion 1 needs that residue "accepted, then recorded verbatim". The ruling accepts only the R43-26 reason precedence. **This is an open question for the developer.**
6. **The replay outcome moves.** A fixture-only FAILED ASSEMBLY_REFUSED record with a retained-binding cause and no package now replays as `REPLAY_STOP_DIFFERS` (`:1857-1865`: demo3 rebuilds without refusing). At HEAD it was `REPLAY_SEAL_INCONSISTENT`, because a package sat beside the record. No test pins it (grep). Report it, and do not fix it, because it is unauthorized.
7. **CRLF edits.** Write LF. Memory: Edit normalizes LF in mixed files, and `.gitignore` is pinned.
8. **The full suite is out of scope.** D48-08 only; the governed six-shard suite is Phase 51's.
9. **The line-length gate.** Ruff-clean long string literals go red only in the full suite. Keep new lines at 100 characters or fewer.

## Code Examples

The Design B skeleton for `_run_opened` after CONSUMED. It is a sketch for the planner, not verbatim code to copy:

```python
    try:
        try:
            for state in (lifecycle.ACQUIRING, lifecycle.EVALUATING):
                store.append_event(run_id=run_id, entered_state=state, entered_at_utc=now, **roots)
            problem = globals()["_retained_target_problem"](
                manifest, retained_set_directory, fixture_directory
            )
            if problem is not None:
                raise retained.RetainedSetRefusedError(problem, "the set and the manifest")
            document = globals()["_acquire_document"](...)           # unchanged arguments
            problem = globals()["_pre_publish_problem"](manifest, document, retained_set_directory)
            if problem is not None:                                  # D48-01 / D48-02
                raise retained.RetainedSetRefusedError(problem, "the package and the manifest")
            pinned = globals()["_bound_files_unchanged"](repository_root) and globals()[
                "_document_bindings_pinned"
            ](document)
            if pinned:
                globals()["_sealed_record_for"](...)
        except fixture_run.FixtureRunRefusedError as exc:
            if not globals()["_bound_files_unchanged"](repository_root):
                return globals()["_seal"](... SVC_BOUND_FILES_CHANGED_DURING_RUN ...)   # ord 2
            return globals()["_seal"](... SVC_FIXTURE_ASSEMBLY_REFUSED, cause_code=exc.code ...)  # 3
        except store.StoreRefusedError:
            raise
        except Exception:  # noqa: BLE001 -- R43-04
            return globals()["_seal"](... SVC_RUN_RAISED_UNEXPECTEDLY ...)            # ord 4
        else:
            if not pinned:
                return globals()["_seal"](... SVC_BOUND_FILES_CHANGED_DURING_RUN ...)  # ord 5
            try:
                store.publish_package(chain.record_bytes(document), run_id=run_id, **roots)
            except store.StoreRefusedError as exc:
                return globals()["_seal"](... SVC_PACKAGE_PUBLISH_REFUSED ...)      # ord 6
            return globals()["_seal"](terminal_state=lifecycle.SEALED, ...)          # ord 7
    except store.StoreRefusedError as exc:
        return _envelope(submission=store.SUBMISSION_RUN_OPENED, run_id=run_id, reason_code=exc.code)
```

The `main` guard. It is the only new `except Exception`, so the count goes from 2 to 3:

```python
                    try:
                        envelope = run(...)          # unchanged arguments
                    except Exception:  # noqa: BLE001 -- D48-03: one envelope, never a traceback
                        envelope = _envelope(reason_code=SVC_COMMAND_RAISED_UNEXPECTEDLY)
```

**Rehearsal before editing.** Write the proposed entry text to a `research48-`/`plan48-` scratch copy. Run the AST counter over it: `research48-rows.py` accepts a root, so point a scratch root's `src/hayes_verify/run_service_entry.py` at the copy. Confirm the 14 sites and their order, `handler_profile` = 3, the exit tuple and the four read sites before touching the tree.

## State of the Art

| Old (HEAD) | After Phase 48 | Ruling |
|---|---|---|
| A binding refusal after publish leaves `package.json` beside FAILED; the next run answers 33 forever | Refused before publish; the next run is a duplicate with exit 31 | D48-01 |
| A coded seal failure is re-coded RAISED | It escapes; `main` prints SVC_<NEW>, exit 36; the next run seals FAILED interrupted (no package) or VERIFYs to SEALED (package present) | D48-03 |
| A stale `consumed_ids` opens a run that seals the race BLOCKED | It is journaled `SVC_AUTHORIZATION_ALREADY_CONSUMED` (exit 32) | D48-06 |
| VERIFY over unbound inputs seals FAILED beside a possibly valid package | A refusal envelope; the run stays consumed and unsealed | D48-05 (code pending the stop) |

## Assumptions Log

| # | Claim | Section | Risk if wrong |
|---|---|---|---|
| A1 | The stale-read stand-in for `store.read_consumed_ids` is acceptable as a set-up change, not an assertion change | § 5, F5 | If ruled an assertion change, it is a stop before 48-01 |
| A2 | `test_run_service_ledger.py:635` falls under the authorized handler-count change | § 3, F3 | If not, it is a stop |
| A3 | Design B is preferred over C because criterion 5 says "change in a single commit" | § 1 | Under Design C the pin is unchanged and criterion 5's wording must be read as "at most once" |
| A4 | A deliberately planted `terminal_record_for` failure is an acceptable "failure in each coded FAILED seal" (criterion 2). No real demo3 code fails `CAUSE_CODE_PATTERN` (the measured literal refusal-code scan found none) | § 7 | A real fault source would have to be found |
| A5 | The v6 closing tests read every service figure at K, with no worktree leg that moves | § 3 | `test_py_and_gate_values_are_bound_to_this_repository` plants a before-K leg, for the lifecycle module only (`test_v6_closing_packet.py:1415-1440`). The D48-08 gate is the check |
| A6 | Exit 36 is free and conventional enough | § 3 | The planner states it, so the developer sees it at the gate |

## Open Questions (developer stops are marked STOP)

1. **STOP, D48-05 codes.** See § 4: the bound-file drift exit (34) is outside "33 or 35", and the corpus and wrong-fixture causes reach `SVC_FIXTURE_MANIFEST_UNREADABLE` only by overload. Recommendation: ask before planning 48-02, offering readings (a), (b) and (c) neutrally.
2. **The CR45-W2 residue under concurrency** (Pitfall 5). Is the backstop residue accepted? Criterion 1 needs a verbatim acceptance if it is.
3. **The cause name for a fixture-only corpus difference.** It is `RETAINED_OUTER_RECORD_ABSENT`, as at HEAD (Pattern 2). This is an agent reading; surface it.
4. **The forced assertion changes F1-F9.** Put them to the developer in one question before execution.
5. **The replay moving to `REPLAY_STOP_DIFFERS`** (Pitfall 6). Report it, or put it to the developer. It is not authorized as a fix here.
6. **Unbound applicability records on VERIFY** (library only). Not named by the ruling; they stay "rebuild differs" (FAILED) unless ruled.

## Environment Availability

| Dependency | Required by | Available | Version | Fallback |
|---|---|---|---|---|
| venv CPython | everything | ✓ | 3.12.10 | — |
| pytest | tests | ✓ | 8.4.2 | — |
| git (four-verb reader, `git show`) | the HEAD-blob sweep, the v6 K reads | ✓ | (the repository's) | — |
| Git Bash | commands | ✓ (intermittent start-up crash, memory) | — | PowerShell |

No dependency is missing.

## Validation Architecture

### Test framework

| Property | Value |
|---|---|
| Framework | pytest 8.4.2 on CPython 3.12.10 (venv) |
| Config | `pyproject.toml:25-28` (`testpaths = ["tests"]`, `--basetemp=.pytest-temp`); `.planning/config.json` `test_command` |
| Quick run (per file) | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/<file>.py` |
| Phase gate (D48-08, background only) | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_run_service_*.py tests/test_v6_closing_packet.py tests/test_v6_closing_gate.py` |

### Phase requirements → test map

All of these are new tests, placed in existing files. They are the Wave 0 gaps.

| Req | Behaviour | Type | Command (file) | Exists? |
|---|---|---|---|---|
| HSEAL-01 | A retained-binding refusal leaves no `package.json`; the record is byte-identical to HEAD's backstop | unit/integration | `tests/test_run_service_retained_seal.py` (about 3.5 s) | ❌ new, plus F1 |
| HSEAL-01 | `_pre_publish_problem` is load-bearing (in memory: rebind to None → residue returns) | load-bearing | same | ❌ |
| HSEAL-02 | A fixture-only package whose corpus differs → FAILED ASSEMBLY_REFUSED with no package | integration | same | ❌ |
| HSEAL-03 | A failure planted in each of assembly_changed, assembly_refused, bound_changed, package_refused and SEALED is never RAISED | integration | `tests/test_run_service_entry.py` (about 20 s) | ❌ |
| HSEAL-03 | AST: no coded `_seal` sits in the body of a `try` that has an `except Exception` handler, plus a planted-source leg | static + load-bearing | `tests/test_run_service_entry_gates.py` (about 2 s) | ❌ |
| HSEAL-03 | `main` prints one envelope with `SVC_<NEW>` and exit 36 when the handler's seal fails, with no traceback (`err == ""`) | integration | `tests/test_run_service_command.py` (about 5 s) | ❌ |
| HSEAL-03 | The exit table is 8 entries; the handler profile is 3 | static | `test_run_service_entry_gates.py`, `test_run_service_entry.py:1328`, `test_run_service_ledger.py:631` | ✅ edited |
| HSEAL-04 | One named test per cause: missing fixture dir, wrong fixture dir, different corpus, bound-file drift, retained set omitted or other, and a bound rebuild that differs (still FAILED) | integration | `tests/test_run_service_resume.py` (about 13 s), `tests/test_run_service_retained_recovery.py` (about 5 s) | ❌ (STOP first) |
| HSEAL-04 | The unbound pre-check is load-bearing (in memory) | load-bearing | `test_run_service_resume.py` | ❌ |
| HSEAL-05 | T5 as a regression guard | integration | `tests/test_run_service_crash_matrix.py::…` (the file takes about 264 s; background) | ✅ rewritten |
| HSEAL-06 | A stale set → journaled, not opened; a ledger refusal → 33 with nothing written; the union is load-bearing | integration | `tests/test_run_service_single_use.py` (about 4 s), `tests/test_run_service_ledger.py` (about 2 s) | ❌ |
| HSEAL-07 | The pin edit and the site, source and plant agreement | static | `test_run_service_crash_matrix.py::test_every_seal_call_site_is_pinned_and_named` | ✅ edited |
| CR43-09 | Docstring read list == the AST read sites, plus two plants | static | `test_run_service_entry_gates.py` | ❌ |
| Pins | 45 certified files byte-unchanged | regression | `tests/test_run_service_pins.py` (about 5 s) | ✅ |

### Sampling rate

- **Per task commit:** the quick runs of the edited files, never the crash matrix in the foreground.
- **Per plan end:** the crash matrix in the background (264 s or more), after committing src.
- **Phase gate:** the D48-08 command in the background (15-60 min), with no concurrent pytest. Never judge it from a piped exit code (memory).

### Wave 0 gaps

The new tests in the table above, written in existing files (no new test file, because of the shard partition). The AST-floor headroom for shard-6 is 133 items.

## Security Domain

| ASVS | Applies | Control |
|---|---|---|
| V5 Input validation | yes | The unbound-input pre-check (D48-05); the existing refusal codes |
| V7 Errors and logging | yes | `main` guard: one envelope with codes only, no traceback and no path (D43-17) |
| V4 Access control | yes | The single-use authorization: the ledger union (D48-06), the exclusive link |
| V2 / V3 / V6 | no | — |

| Threat (proposed STRIDE row) | STRIDE | Mitigation, to be named in the plan by a test the same plan creates |
|---|---|---|
| A traceback leaks a path or detail when the handler fails | Information disclosure | `main` guard. The test asserts `err == ""`, one envelope, `SVC_<NEW>`, exit 36 |
| A coded cause is lost (re-coded RAISED) | Repudiation | The per-seal plant test plus the AST structural rule test |
| An inner document is sealed or left without its outer record | Tampering | The `_pre_publish_problem` tests and the load-bearing leg; the backstop remains |
| A stale consumed set lets a spent authorization open a run | Elevation | The stale-set journal test and the union load-bearing leg |
| A consumed run is burned FAILED beside a valid package because inputs were unbound | Denial of service | The per-cause D48-05 tests |
| A consumed run whose bound inputs can never be resupplied stays unsealed forever | Denial of service | **accept** candidate (the cost the D48-05 ruling names: "run stays open"), with the rationale recorded |

## Recommended Plan Split

1. **48-01: the pre-publish point, the handler and the ledger union** (D48-01, D48-02, D48-03, D48-04, D48-06). Wave 1.
   - **Task 1:** the src edit and its rehearsal.
   - **Task 2:** the non-crash-matrix tests: `retained_seal`, `entry`, `entry_gates`, `ledger`, `command`, `resume` (race), `single_use`.
   - **Task 3:** the **single crash-matrix commit**: the pin (Design B), T5, and the race stand-in in `_run_sealing`. Run it in the background after Task 1 is committed.

   Its stops are F1-F5 and F9, which need developer confirmation before dispatch.
2. **48-02: the resume path and the docstring** (D48-05, D48-07). Wave 2, after 48-01, because it edits the same file.
   - Blocked on Open Question 1.
   - Tasks: the VERIFY pre-check and docstrings (`:109-111`, `:1112-1121`, `:1183-1192`, `:5-8`), the per-cause tests (F6-F8), and the read-site gate.
   - It does not touch the crash matrix. Confirm that verify_failed rows 83-86 still pass.
3. **48-03: the gate and the records** (D48-08). Wave 3.
   - The background gate run.
   - The written D44-14 agreement record, the T-43-34 and T-43-89 movement notes for Phase 51, the replay-outcome note, and the pin-delta evidence (`git diff` showing the crash-matrix pin lines changed in exactly one commit).

### Permitted paths (v6.1 dispatch rule): the lists the plans should carry

- **48-01**, `src/`: `src/hayes_verify/run_service_entry.py`. `schemas/`: none. `tests/`: `tests/test_run_service_crash_matrix.py`, `tests/test_run_service_entry.py`, `tests/test_run_service_entry_gates.py`, `tests/test_run_service_ledger.py`, `tests/test_run_service_command.py`, `tests/test_run_service_resume.py`, `tests/test_run_service_single_use.py`, `tests/test_run_service_retained_seal.py`.
- **48-02**, `src/`: `src/hayes_verify/run_service_entry.py`. `schemas/`: none. `tests/`: `tests/test_run_service_resume.py`, `tests/test_run_service_retained_recovery.py`, `tests/test_run_service_retained_gaps.py`, `tests/test_run_service_entry_gates.py`.
- **48-03**, `src/`: none. `schemas/`: none. `tests/`: none.

## Sources

### Primary (HIGH: read or measured in this session)

- `src/hayes_verify/run_service_entry.py` (the whole file, HEAD), `run_service_retained.py:54-159`, `:388-394`, `:439-448`, `:749-771`, `run_service_terminal.py:1-160`, `:318-360`, `run_service_store.py:337-341`, `:433-448`, `:859-881`, `demo3_fixture_run.py:134-152`, `demo1a_contracts.py:303-325`.
- `tests/test_run_service_crash_matrix.py`: `:56-76`, `:229-250`, `:521-600`, `:1883-2060`, `:2298-2420`, `:2692-2840`, `:3330-3530`, `:3828-4175`, `:4402-4712`, `:5123-5165`, `:5782-6020`, `:6617-6660`, `:6766-6800`, `:6944-7010`, `:8024-8077`, `:8380-8475`, `:8720-8840`, `:9370-9624`.
- `tests/test_run_service_entry_gates.py:1-160`, `:256-325`, `:500-560`; `tests/test_run_service_entry.py:296-310`, `:387-460`, `:650-700`, `:1300-1400`; `tests/test_run_service_ledger.py:315-400`, `:495-540`, `:620-640`; `tests/test_run_service_command.py:200-360`, `:730-790`; `tests/test_run_service_resume.py:361-440`, `:780-935`, `:1280-1460`; `tests/test_run_service_single_use.py:185-250`; `tests/test_run_service_retained_seal.py`; `tests/test_run_service_retained_recovery.py:159-232`; `tests/test_run_service_retained_gaps.py:400-495`; `tests/test_run_service_pins.py:1-60`; `tests/test_suite_shard_partition.py:171-196`, `:338-420`.
- `tests/test_v6_closing_packet.py:520-560`, `:1595-1680`, `:680-730`, `:1415-1440`, `:1915-1950`, `:2477-2486`; `tests/v6_closing_packet.py:1671-1800`, `:2580-2620`; `tests/v6_closing_gate.py:42-47`, `:1584-1596`; `46-RED-OBSERVATIONS.md:3074`.
- `tests/suite_estimates.json`, `tests/suite_shards.json`, `.planning/suite-runtime/SUITE-MEASURE-PHASE-45.json`, `pyproject.toml:25-28`, `.planning/config.json`.
- `.planning/phases/48-entry-seal-path/48-CONTEXT.md`, `REQUIREMENTS.md:40-55`, `ROADMAP.md:2132-2161`, `v6.1-MILESTONE-START-RULINGS.md:124-208`, `v6.1-DISPATCH-RULE.md`, `44-CONTEXT.md:147-153`, `44-RULINGS-REVIEW.md:127-139`, `44-24-SUMMARY.md:80-110`, `47-DEBT-DISPOSITION.md:170-185`, `:240-260`, `:305-320`, `CLAUDE.md`.

### Secondary

- The scoping table (`scope61-table.md`): design input only. Its B13 claim ("`run` seals SEALED without comparing") is **stale since Phase 45**; see Summary finding 1.

## Metadata

**Confidence:**

- Pins and rows: HIGH (AST-measured).
- Code paths: HIGH (read).
- The Design B structure: MEDIUM. It is reasoned from Python semantics and the plant mechanism, and was not executed.
- Runtime: MEDIUM. The estimates and one in-suite measurement disagree by about 2×.

**Valid until:** any commit touching `run_service_entry.py` or the crash matrix. Re-measure with `research48-rows.py` before planning if HEAD moves.
