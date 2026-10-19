---
phase: 42-run-store-persistent-lifecycle
reviewed: 2026-10-19T12:02:30Z
depth: deep
round: 3
scope: "git diff dc9e073bed..ffc3e4c6e9 (27958f8ea6, da5c1cb18e, ffc3e4c6e9), read against the full files"
files_reviewed: 7
files_reviewed_list:
  - src/hayes_verify/run_service_store.py
  - src/hayes_verify/run_service_chain.py
  - schemas/run_service_manifest.schema.json
  - tests/test_run_service_store_gates.py
  - tests/test_run_service_store.py
  - tests/test_run_service_store_records.py
  - tests/test_run_service_chain.py
findings:
  critical: 0
  warning: 4
  info: 1
  total: 5
status: issues_found
---

# Phase 42: Code Review Report, round 3

**Reviewed:** 2026-10-19T12:02:30Z
**Depth:** deep
**Files Reviewed:** 7
**Status:** issues_found

## Summary

This round reviews the 42-04 gap plan, which carries out the developer's round-2 rulings Q1-Q4
(`42-RULINGS-REVIEW-2.md`). Each ruling was checked against the diff, and each claim below was
reproduced with `./.venv/Scripts/python.exe`. The probe scripts are in the session scratchpad,
outside the repository:

- `probe_r3.py`
- `probe_r3_residual.py`
- `probe_r3_public.py`

They write planted modules under that scratchpad and call `record_mutation_problems` and
`closure_problems` (with `STORE_TOPS`) on them. The `_appended(...)` helper used below is the
gates file's own: it appends `def extra(path, fd, other):` and the planted body to
`_CLEAN_STORE`.

Ruling conformance:

| Ruling | Delivered | Departure |
|---|---|---|
| Q1 R2-WR42-02 "Fix now, test-only" | `renames` added to `BANNED_CALLS`; `mutating_import_problems` flags `from os/shutil import <mutating> [as x]`; two plants; disarm test. No source change. | None for the two named forms; both now fire (reproduced). The option text also says "renamed os functions"; see R3-WR42-01. |
| Q2 R2-WR42-01 "Accept, like T-42-07" | Docstrings in `_require_link_free` and `append_event`; T-42-44 `accept` row. | None. The diff hunks for these two functions change docstrings only, and no statement changed. |
| Q3 R2-WR42-03 "Make write_manifest private" | Renamed to `_write_manifest`; docstring fixed; 8 test call sites updated; no new codes. | None in source. The new test is weaker than its docstring claims; see R3-WR42-03. |
| Q4 R2-WR42-04 "Pin blob; declare run_id code-only" | Schema `const` equal to `request_contract.CONFIRMED_AUTHORITY_BLOB` (checked: `True`); two agreement tests. | None. |

R2-WR42-04 is sound:

- The `const` equals `run_service_request.CONFIRMED_AUTHORITY_BLOB`.
- The `confirmed` leg of `test_the_manifest_schema_pins_the_authority_blob` builds its manifest
  from the code's constant (`tests/test_run_service_chain.py:201`). If the constant and the
  schema drift apart, the test goes red.
- In `test_the_run_id_digest_binding_is_hand_stricter_than_the_schema`, `"SVC-" + "0"*64`
  matches `RUN_ID_PATTERN` (checked: `True`). So `manifest_is_well_formed` returns False only
  because of the digest comparison at `run_service_chain.py:338`. Removing that comparison would
  turn the test red.

R2-WR42-03: `write_manifest` is absent from `src/` (grep finds no match outside
`_write_manifest`). The module docstring does not mention it. The `_write_manifest` docstring
matches the body at `run_service_store.py:540-557`.

Threat rows T-42-44..48: every named test exists and passed. The 4 test files in scope ran with
`-p tests.aa4_suite_netblock` and gave `98 passed in 7.97s`, EXIT=0. T-42-44 is `accept`, with a
rationale. The remaining weakness is that T-42-47 and T-42-48 name checks that are narrower than
the components they claim to cover (R3-WR42-01..03).

## Warnings

### R3-WR42-01: The no-delete gate still misses a renamed os function bound by assignment, for every banned name except `unlink`

**File:** `tests/test_run_service_store_gates.py:245-253` (`dynamic_mutation_problems`, the
not-a-callee rule covers only `unlink` and `_remove_temporary`), `:265-286`
(`mutating_import_problems`, `ImportFrom` only)

**Issue:** WR42-03 caught `kill = os.unlink`, but only for `unlink`. R2-WR42-02 added the
`from ... import ... as` form only. A banned os or Path function that is bound to a name, passed
as a value, or called through `__call__` produces no problem. The closure gate does not catch
these either, because `os` and `pathlib` are in `STORE_TOPS`.

Reproduced. Each input is `_appended(<body>)`; the output is `record=` and `closure=`, with
missing-import noise removed:

| Input body | record | closure |
|---|---|---|
| `k = os.remove` / `k(path)` | `[]` | `[]` |
| `k = os.replace` / `k(other, path)` | `[]` | `[]` |
| `k = os.rename` / `k(path, other)` | `[]` | `[]` |
| `k = os.truncate` / `k(path, 0)` | `[]` | `[]` |
| `k = Path.replace` / `k(Path(other), path)` | `[]` | `[]` |
| `w = Path.write_text` / `w(Path(path), 'x')` | `[]` | `[]` |
| `list(map(os.remove, [path]))` | `[]` | `[]` |
| `os.remove.__call__(path)` | `[]` | `[]` |
| `from os import *` at the top, then `k = remove` / `k(path)` | `[]` | `[]` |

The ruling option Q1 reads "teaches the test to recognise imported **or renamed** os functions".
`k = os.remove` is plainly a renamed os function, and it has the same shape as the WR42-03
`aliased_unlink` plant. The plan read the option as the `as`-alias of an import only. That
reading is narrower than the option text, and it is not recorded as a deviation. T-42-48's
component names only the two forms in the question, so the gap has no threat row.

**Fix:** In `dynamic_mutation_problems`, flag any `Name` or `Attribute` whose identifier satisfies
`_is_mutating_name` (all banned names, not just `unlink`) when it is not the `func` of a `Call`.
Exempt the single `_remove_temporary` definition and its one call. Flag any `ImportFrom` of
`os`/`shutil` with `*`. Add each row above as a plant, and add an in-memory disarm leg. If the
developer reads "renamed" narrowly, ask under its own question and record an `accept` row. Do not
leave it implicit.

### R3-WR42-02: Six evasions that round 2 reproduced are still open, with no ruling and no threat row

**File:** `tests/test_run_service_store_gates.py:215-254`; `.planning/.../42-04-PLAN.md`
threat_model (T-42-48)

**Issue:** R2-WR42-02 listed eight forms. Ruling Q1 named two, and 42-04 fixed exactly those two.
42-VERIFICATION.md:149 lists the other six. Under the project rule, a ruling covers only what its
question named, so these six have no ruling, no fix and no `accept` row. Reproduced on the
current gate, with each input `_appended(<body>)`:

| Input body | record | closure |
|---|---|---|
| `ns = globals()` / `for _c, fname in (('X', '_remove_temporary'),): ns[fname](path)` (the `_first_refusal` idiom at `run_service_store.py:319-323`) | `[]` | `[]` |
| `name = 'un' + 'link'` / `getattr(os, name)(path)` | `[]` | `[]` |
| `look = getattr` / `look(os, 'unlink')(path)` | `[]` | `[]` |
| `os.__dict__['unlink'](path)` | `[]` | `[]` |
| `getattr(os, ''.join(['un', 'link']))(path)` | `[]` | `[]` |
| `getattr(os, f"un{'link'}")(path)` | `[]` | `[]` |

SC3 cannot be marked verified while these are open and unruled. Doing so would infer the
developer's approval of items the question never named. This is the CLAUDE.md "a partial ruling
closes only the part ruled on" case.

**Fix:** Do not mark SC3 verified on T-42-48 alone. Put these six forms, together with
R3-WR42-01 and R3-WR42-04, to the developer as a separately named question. Then either fix them
(the round-2 fix list still applies: flag string constants containing a mutating part outside
docstrings, non-literal `getattr` arguments, `getattr` name references and `__dict__`
subscripts), or record an `accept` row with a rationale.

### R3-WR42-03: `test_write_manifest_is_not_public` passes when a public route is reintroduced under any other name

**File:** `tests/test_run_service_store.py:364-382`

**Issue:** The test checks `hasattr(store, "write_manifest")` and looks only at `FunctionDef`
bodies that mention `_write_manifest` directly. Its docstring and T-42-47 say that
"`submit_request` is the only public function whose source reaches `_write_manifest`". I copied
the real store into the scratchpad, appended each variant, loaded the copy, pointed the test's
`store` global at it and ran the test:

| Appended text | public route exists | test |
|---|---|---|
| (none) | False | PASSED |
| `write_manifest = _write_manifest` | True | FAILED |
| `def publish_manifest(manifest, **roots): return _write_manifest(manifest, **roots)` | True | FAILED `['publish_manifest', 'submit_request']` |
| `publish_manifest = _write_manifest` | True | **PASSED** |
| `publish_manifest = lambda m, **r: _write_manifest(m, **r)` | True | **PASSED** |
| `def _relay(...): return _write_manifest(...)` + `def publish_manifest(...): return _relay(...)` | True | **PASSED** |

Each PASSED row reopens exactly the R2-WR42-03 squat: a public, shape-only manifest writer. The
source is correct today, so this is a weakness in the enforcing check for T-42-47, not a live
defect.

**Fix:**
- Assert that the set of public module attributes is exactly
  `{n for n in dir(store) if not n.startswith("_") and callable(getattr(store, n))}` minus the
  imported names and the error class, compared against `PUBLIC_FUNCTIONS`. This catches any
  alias or lambda.
- Assert `getattr(store, n) is not store._write_manifest` for every public `n`.
- Compute `reaching` transitively over private helpers: a public function reaches
  `_write_manifest` if it names any private function that reaches it.

### R3-WR42-04: A shell delete is seen by none of the store's gates

**File:** `tests/test_run_service_store_gates.py:66-81` (`BANNED_CALLS`); the closure helper's
`FORBIDDEN_CALLS` (`tests/test_aa4_launcher_purity.py:51-63`)

**Issue:** The input `_appended("    os.system('del ' + path)\n")` gave `record=[]`, `closure=[]`
and `net=[]` (from `network_reach_problems`). It deletes a record through the shell, and every
gate cited for SC3 (`record_mutation_problems`, `closure_problems`, `network_reach_problems`) is
silent. Only `os.system` was reproduced. The same applies by inspection to `os.popen`,
`os.spawn*`, `os.exec*` and `os.startfile`, which are not in either banned set.

**Fix:** Add `system`, `popen`, `startfile` and the `spawn*` and `exec*` names to `BANNED_CALLS`
(or to a process-call set checked by name prefix), with an `os_system` plant.

## Info

### R3-IN42-01: `os.open(path, flags=...)` passes the record gate; only the closure gate stops it

**File:** `tests/test_run_service_store_gates.py:145-155` (`_open_mode`)

**Issue:** The input `_appended("    os.close(os.open(path, flags=os.O_WRONLY | os.O_TRUNC))\n")`
gave `record=[]`, `closure=["dynamic/IO call sites: ['open']"]`. `_open_mode` looks for a
keyword named `mode`, but `os.open` names it `flags`, so the record gate's own write-mode check
cannot see it. This is not a live gap: `closure_problems` blocks every `open` call. But SC3's
"no open in a writing mode" depends on a different test.

**Fix:** Treat a `flags` keyword like `mode` in `_open_mode` (non-constant means `<dynamic>`), or
note in the gate's docstring that the closure gate covers `os.open`.

## Probe results that are not findings

These are reproduced and caught. They are recorded so they are not re-probed:

| Input | record | closure |
|---|---|---|
| `from os import unlink as kill` + `kill(path)` | `['mutating import: os.unlink as kill']` | `[]` |
| `os.renames(path, other)` | `['banned call: renames']` | `[]` |
| `from os import remove as r` + `r(path)` | `['mutating import: os.remove as r']` | `[]` |
| `import os as o` + `o.unlink(path)` | `['unlink sites: 2', 'unlink is not os.unlink', 'unlink outside _remove_temporary']` | `[]` |
| `from pathlib import Path as P` + `P(path).unlink()` | same three problems | `[]` |
| `from os import *` + `remove(path)` | `['banned call: remove']` | `[]` |
| `os.removedirs(path)` | `['banned call: removedirs']` | `[]` |
| `import shutil as s` + `s.rmtree(path)` | `['banned call: rmtree']` | `["extra imports: ['shutil']"]` |
| `__import__('os').remove(path)` | `['banned call: remove']` | `["dynamic/IO call sites: ['__import__']"]` |
| `importlib.import_module('os').remove(path)` | `['banned call: remove']` | `["extra imports: ['importlib']", "dynamic/IO call sites: ['import_module']"]` |
| `from shutil import move` + `move(other, path)` | `[]` | `["extra imports: ['shutil']"]` (closure-only) |

---

_Reviewed: 2026-10-19T12:02:30Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
