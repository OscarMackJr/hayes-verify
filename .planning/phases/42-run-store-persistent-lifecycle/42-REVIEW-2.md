---
phase: 42-run-store-persistent-lifecycle
round: 2
reviewed: 2026-10-19T00:00:00Z
depth: standard
diff: fcb7d3961f..6b3a203174
files_reviewed: 9
files_reviewed_list:
  - src/hayes_verify/run_service_chain.py
  - src/hayes_verify/run_service_store.py
  - schemas/run_service_journal_entry.schema.json
  - schemas/run_service_manifest.schema.json
  - tests/test_run_service_chain.py
  - tests/test_run_service_store.py
  - tests/test_run_service_store_gates.py
  - tests/test_run_service_store_journal.py
  - tests/test_run_service_store_records.py
findings:
  critical: 0
  warning: 4
  info: 2
  total: 6
status: issues_found
---

# Phase 42: Code Review Report, Round 2 (fix commits)

**Reviewed:** 2026-10-19
**Depth:** standard. Every claim below comes from read-only probe scripts run with
`./.venv/Scripts/python.exe` (module origin printed as
`C:\temp\standars\hayes-verify\src\hayes_verify\...`). The scripts are in the session scratchpad
with the prefix `r2-`. Every fake repository and store was made under the scratchpad. Every
junction was created with `mklink /J` and removed in a `finally` block; the probe printed
`junctions left: []`. No pytest was run. No repository file was touched apart from this report.
**Files Reviewed:** 9 (the diff `fcb7d3961f..6b3a203174`, 8 commits).
**Status:** issues_found

## Summary

Each round-1 probe case is closed, and each fix matches the meaning of the option the developer
selected in `42-RULINGS-REVIEW.md`. As that ruling directs, CR42-01's reuse of
`STORE_ROOT_IS_A_LINK` is not reported, and neither is WR42-02's reuse of
`STORE_ROOT_UNDER_PROTECTED_TREE`. No test assertion or pre-registered value was changed beyond the
two that were ruled forced. No new name collides with a reserved name.

Four warnings remain:

1. The new link check is a check-then-use. A junction swapped in after the last check still
   redirects a record into `evidence/`. The probe reproduced this.
2. The extended no-delete gate still misses eight simple forms. These include `from os import
   unlink as kill`, `os.renames`, and the store's own string-table dispatch through `globals()`.
3. `write_manifest` now validates shape. A shape-valid manifest that is inconsistent with its
   request digest still reserves the real request's run id permanently, which is WR42-01's stated
   consequence.
4. The manifest schema still accepts two documents that the hand check refuses: another
   `authority_blob`, and a `run_id` that is not `SVC-` + `request_digest`. No declared hand-stricter
   set records this.

## Round-1 findings: closure per probe case

| Round-1 | Probe case listed in 42-REVIEW.md | Round-2 result (run) | Closed? |
|---|---|---|---|
| CR42-01 | `<store>/journal` junction to `evidence/captured`, `submit_request(42, None, ...)` | `STORE_ROOT_IS_A_LINK`, target listing `[]` | Yes |
| CR42-01 | `<store>/runs` junction to `evidence/runs_captured`, accepted `submit_request` | `STORE_ROOT_IS_A_LINK`, target listing `[]` | Yes |
| CR42-01 | (extra) the same journal junction with the store root spelled `\\?\C:\...` or upper-cased | `STORE_ROOT_IS_A_LINK` for both, target `[]` | Yes |
| CR42-01 | components `runs`, `runs/<id>`, `events`, `journal` on read and write paths | covered by `test_a_link_below_the_store_root_is_refused_on_every_path`, with an in-memory disarm leg | Yes. Residual race: see R2-WR42-01 |
| CR42-02 | garbage manifest, events chained from its digest | `(('CHAIN_MANIFEST_MISMATCH', 1),)` | Yes |
| CR42-02 | real manifest A, all events `SVC-bbbb...` | `CHAIN_RUN_MISMATCH` at 1, 2, 3 | Yes |
| CR42-02 | event 2 `SVC-cccc...` | `(('CHAIN_RUN_MISMATCH', 2),)` | Yes |
| CR42-02 | `verify_chain(None, ())` | `(('CHAIN_MANIFEST_MISMATCH', 1),)` | Yes |
| CR42-02 | transplant `runs/A` to `runs/B`, then read and append | `STORE_LOG_NOT_INTACT` (test `test_a_run_copied_under_another_run_id_is_refused`, with a disarm leg) | Yes |
| CR42-02 | non-manifest written through `write_manifest`, then appended | now `ValueError` before the write; a pre-planted unbound manifest gives `STORE_LOG_NOT_INTACT` | Yes |
| WR42-01 | P4 `{"record_kind", "run_id", "anything"}` | `ValueError` | Yes |
| WR42-01 | P4c real manifest with `run_id` `SVC-eee...` | `ValueError` | Yes. The stated consequence (run-id squat) is still reachable: see R2-WR42-03 |
| WR42-02 | `store=REPO/evidence` with `repository_root` `C:\does\not\exist`, `REPO/src`, `REPO/CLAUDE.md` | `STORE_ROOT_UNDER_PROTECTED_TREE` for all three | Yes |
| WR42-03 | `globals()['_remove_temporary'](p)`, `getattr(os,'un' 'link')(p)`, `kill = os.unlink; kill(p)`, `os.ftruncate(fd,0)` | all four planted, all red | Yes for these four. Other simple forms evade: see R2-WR42-02 |
| WR42-04 | manifest `control_ids` one id x21 / 21 unapproved ids / `ems_commit = "1"*40` | schema rejects all three (`const` + `uniqueItems`); the `const` equals `sorted(APPROVED_CONTROL_IDS)` (probe: `True`) | Yes |
| WR42-04 | journal `stage: 3` on `SVC_REQUEST_NOT_AN_OBJECT` | the `allOf`/`if`/`then` rejects it; 60-cell agreement test, 0 disagreements | Yes. Sibling manifest gaps remain: see R2-WR42-04 |
| WR42-05 | directory `events/0009-X.json`, then `read_run` / `append_event` | `STORE_LOG_NOT_INTACT`, detail `read: PermissionError`, no path | Yes |
| WR42-05 | journal read leg (`journal/` holding a directory entry) | `STORE_JOURNAL_NOT_INTACT` (test `test_an_unreadable_journal_entry_refuses_with_store_journal_not_intact`) | Yes |

### Regression checklist (the brief's items 1-5)

1. **Fail-opens in the new checks.**
   - `_link_free` fails closed on `OSError`, `TypeError` and `ValueError`, and correctly passes a
     component that does not exist yet.
   - Extended-prefix and case-folded store-root spellings are refused (table above).
   - `manifest_is_well_formed` short-circuits on type before every indexed or `len` access. Missing
     fields fail on the key-set equality.
   - `_is_repository_root` fails closed. A `.git` file, the worktree form, is accepted, as the
     ruling says ("containing .git").
   - The read-error wrapping holds.
   - **TOCTOU: real.** See R2-WR42-01.
2. **AST gate.** The new rules are not vacuous: each of the four plants is red, and the bound-name
   leg fires on `ns = globals(); ns['_remove_temporary'](p)`. They are not over-broad either: the
   real store gives `[]`. However, eight simple forms evade the gate (R2-WR42-02), and two of its
   new legs have no planted control (R2-IN42-01).
3. **Schema/builder agreement.** Two undeclared disagreements remain: R2-WR42-04.
4. **Changed assertions.** `git diff fcb7d3961f 6b3a203174 -- tests/ | grep '^-[^-]'` shows the
   removed lines:
   - `assert len(codes) == 13`, which became 14. This change is ruled.
   - Two fixture docstrings, plus the `.git/` addition to `_fake_repository` and the records
     `_store`. This change is ruled.
   - The gate module docstring line.
   - `problems: list[str] = []`, which is code, not an assertion.

   No other pre-registered value or assertion changed. `len(mutations) == 11+1+8+2+1+1+1+1` is
   unchanged.
5. **Reserved names.** I ran `_reach_offenders` from `tests/test_demo1b_consumption_record.py` over
   the five phase test files: `{}`. None of them defines `_state_of` or `_tree_state`, and none
   carries a `demo1b_run`, `redirected_run_paths` or fragment needle. The commit `6b3a203174` rename
   to `_target_snapshot` clears the round-1 collision. `discovery_token_hits` and
   `outcome_token_hits` give `[]` for both changed source modules.

## Narrative Findings (AI reviewer)

## Warnings

### R2-WR42-01: The below-root link check is check-then-use: a junction swapped in after the last check still lands a record in `evidence/`

**File:** `src/hayes_verify/run_service_store.py:587-588` (`append_event`), `:544-550`
(`write_manifest`, including `mkdir(parents=True)` between the two checks), `:676-677`
(`submit_request` journal leg), `:374-398` (`_publish_exclusive`)

**Issue:** `_require_link_free` runs `lstat` on each component, and `_publish_exclusive` then
reopens the path by name twice: `tempfile.mkstemp(dir=record_path.parent)` and
`os.link(tmp_name, record_path)`. Neither call holds a handle on the checked directory or opens it
with reparse points suppressed, so any swap between the check and either call is followed.

Probe `r2-store-probe.py` P4:

1. Open a run in a plain store.
2. Wrap `tempfile.mkstemp` so that, just before the real call, it renames `events` away and makes
   `events` a junction to `<fake repo>/evidence/swapped`. This stands in for a concurrent local
   process acting in the window.
3. Call `append_event(CONSUMED)`.

Result: `('OK', '0004-CONSUMED.json')`, and `evidence/swapped` now holds `0004-CONSUMED.json`.
In `write_manifest`, a swap of `runs` between `:544` and `:546` also makes `mkdir(parents=True)`
create `SVC-.../events` inside the target. The second check at `:549` then refuses, but under the
no-delete rule those directories stay.

**Why it matters:** This is the same outcome CR42-01 was raised for: records in a protected tree.
It is reachable by any concurrent writer to the store. T-42-07 accepts concurrent *forks* of the
log. It does not accept link races, and the CR42-01 ruling does not address the window. Under
CLAUDE.md, the threat needs either a named enforcing check or an explicit `accept` row.

**Fix:** Either record an `accept` threat row for the link race with its rationale (Phase 44 owns
concurrency), or add a post-publish identity check:

```python
os.link(tmp_name, record_path)
if not _link_free(root, record_path.parent) or (
    _identity_of(record_path.parent) != _identity_of(expected_parent_held_before)
):
    raise StoreRefusedError(STORE_ROOT_IS_A_LINK, detail="a link below the store root")
```

This detects the swap; it cannot undo it, because of R42-01. Report it rather than claim the check
closes the race. A handle-based open (`FILE_FLAG_OPEN_REPARSE_POINT`) is the only true fix, and it
would be new design that needs a ruling.

### R2-WR42-02: The extended no-delete gate is still evaded by eight simple forms, including the store's own string-table dispatch

**File:** `tests/test_run_service_store_gates.py:64-78` (`BANNED_CALLS`), `:188-247`
(`_folded_string`, `dynamic_mutation_problems`), `:428-488` (`MUTATION_PLANTS`)

**Issue:** The fix matches literal strings only: a `Constant` or a `+` of constants, used as a
subscript of `globals()`/`vars()`/`locals()` or of a name bound to one, or as `getattr`'s second
argument. It flags only the names `unlink` and `_remove_temporary` when they are not callees.
Probe `r2-gate-probe.py` appended each body to the test's own `_CLEAN_STORE`, then ran
`record_mutation_problems` and `closure_problems` (with `STORE_TOPS`). Every row below returned
`gate=[] closure=[]`:

| Plant | Form |
|---|---|
| `from_import_alias` | `from os import unlink as kill` then `kill(path)`. The `ast.alias` is neither a `Name` nor an `Attribute`. |
| `os_renames` | `os.renames(path, other)`. It moves a record out of the log, and `renames` is not in `BANNED_CALLS` (exact-name match). |
| `table_dispatch` | `ns = globals()`, then `for _c, fname in (('X', '_remove_temporary'),): ns[fname](path)`. This is the shape of `_first_refusal`, `namespace[predicate_name](*arguments)` at `run_service_store.py:321-323`. |
| `getattr_variable_name` | `name = 'un' + 'link'; getattr(os, name)(path)` |
| `getattr_aliased` | `look = getattr; look(os, 'unlink')(path)` |
| `os_dict_subscript` | `os.__dict__['unlink'](path)` |
| `join_string` | `getattr(os, ''.join(['un', 'link']))(path)` |
| `fstring` | `getattr(os, f"un{'link'}")(path)` |

Controls that the fix does catch (both red): `ns = globals(); ns['_remove_temporary'](path)` and
`vars(os)['unlink'](path)`.

**Why it matters:** T-42-11 / T-42-30 name this gate as R42-01's enforcement. The `table_dispatch`
form is the store's existing idiom: adding one `(CODE, "_remove_temporary")` row to a check table
and dispatching it through `_first_refusal` is a natural future edit, and the gate cannot see it.
The import-alias and `os.renames` forms are a single plain statement each.

**Fix:**
- Add `renames` to `BANNED_CALLS`.
- Flag any `ImportFrom` whose alias names `unlink` or another banned name.
- Flag any string `Constant` anywhere in the store that contains a `MUTATING_NAME_PARTS` part,
  other than in docstrings and in the one `def _remove_temporary`. This catches table rows
  whatever the dispatch.
- Flag any `getattr` call, or any `getattr` name reference, whose second argument is not a literal.
- Flag any `__dict__` subscript.

Add the eight plants above to `MUTATION_PLANTS`.

### R2-WR42-03: `write_manifest` validates shape only, so a shape-valid manifest still squats the real request's run id permanently

**File:** `src/hayes_verify/run_service_store.py:528-551` (docstring `:531-532`);
`src/hayes_verify/run_service_chain.py:320-356`

**Issue:** `manifest_is_well_formed` checks that `run_id == "SVC-" + request_digest`. It does not
check, and cannot check, that `request_digest` is the digest of the `target_repository`,
`commit_sha` and other bound values in the same manifest, because `run_authorization_id` is not in
the manifest.

Probe `r2-squat-probe.py`:

1. Take `_manifest()` for the valid request.
2. Set `commit_sha = "0"*40` and `target_repository = "https://github.com/someone/else"`.
3. Call `write_manifest`. It returned `SVC-fce1b7ea...` (the real run id).
4. Call `submit_request(VALID_REQUEST, ...)`. It raised `STORE_RECORD_EXISTS`.

**Why it matters:** This is exactly the consequence WR42-01 reported ("a bogus manifest at
`runs/<run_id_for(R)>/` makes every later legitimate `submit_request(R, ...)` raise
`STORE_RECORD_EXISTS`, with no way to recover"). It is still reachable through the public
`write_manifest`. The docstring at `:531-532` says a manifest `manifest_for` "could not have
emitted ... raises ValueError". `manifest_for` could not have emitted this one for that digest, so
the docstring overstates the check. The selected ruling option was "validate the manifest's content
against manifest_for's shape/schema", so the fix matches the ruling, but the ruling's question did
not ask about this residual.

**Fix:** Correct the docstring to "a manifest whose shape `manifest_for` could not have emitted",
and record the residual for a developer disposition. The structural closure is round-1's other
option: make it private (`_write_manifest`), or change the signature to take
`(request, authorization, hayes_code_commit)` and build the manifest through `manifest_for`. Either
changes a public function and needs a ruling.

### R2-WR42-04: The manifest schema still accepts what the hand check refuses: another `authority_blob`, and a `run_id` that is not its request digest, with no declared hand-stricter set

**File:** `schemas/run_service_manifest.schema.json:63-68` (`authority_blob`: pattern only);
`src/hayes_verify/run_service_chain.py:341, 347` (hand pins); `tests/test_run_service_chain.py:300-342`

**Issue:** Probe `r2-store-probe.py` P5, using `Draft202012Validator(MANIFEST_SCHEMA)` against
`chain.manifest_is_well_formed`:

- `ems_authority_pin.authority_blob = "1"*40`: `schema=True hand=False`
- `run_id = "SVC-" + "e"*64` (not `request_digest`): `schema=True hand=False`

WR42-04 pinned `ems_commit` with `const`, with the description "pinned as the builder pins it". It
left the sibling `authority_blob` pattern-only, although stage 2 (`_ems_pin_matches`) and the new
`manifest_is_well_formed` both pin it to `CONFIRMED_AUTHORITY_BLOB`. The run-id/digest equality
cannot be expressed in JSON Schema. However, unlike the event and authorization schemas
(`EVENT_HAND_STRICTER_THAN_SCHEMA`, `HAND_STRICTER_THAN_SCHEMA`), the manifest has no declared
hand-stricter set and no test that enumerates schema-versus-hand disagreements.
`test_the_manifest_schema_pins_the_control_set_and_the_ems_commit` probes only four labels.

**Why it matters:** WR42-04's stated risk was a schema-only consumer (Phase 43/44) accepting a
manifest that no accepted request could produce. That risk still holds for these two labels. The
ruling text named "wrong ems_commit" and not `authority_blob`, but round-1 named both ("ems_commit
and authority_blob are pattern-only").

**Fix:** Add `"const": "26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b"` to `authority_blob`. This adds no
code, but it goes beyond the ruling's literal text, so confirm with the developer. Add a
`MANIFEST_HAND_STRICTER_THAN_SCHEMA = frozenset({"run_id:not_request_digest"})` with an agreement
test mirroring the event one: enumerate the labels, assert the disagreements equal the declared
set, and include an `authority_blob:other` label.

## Info

### R2-IN42-01: Two legs of the new gate rule have no planted control

**File:** `tests/test_run_service_store_gates.py:211-217` (bound-namespace leg), `:205` / `:199`
(`vars`, `locals` in `NAMESPACE_CALLS`), plants `:472-488`

**Issue:** All four WR42-03 plants use `globals()` directly, `getattr`, an alias, or `ftruncate`.
No plant exercises `ns = globals(); ns['...']`, `vars(...)` or `locals()`. Both legs work today:
the probe controls `ctrl_bound_namespace_literal` and `ctrl_vars` are red. But deleting either leg
would leave every test green.

**Fix:** Add plants `bound_namespace_remove_temporary` and `vars_unlink` to `MUTATION_PLANTS`.

### R2-IN42-02: A directory planted at `manifest.json` reads as "run absent" but writes as "record exists"

**File:** `src/hayes_verify/run_service_store.py:442-449` (`_manifest_bytes`)

**Issue:** Probe: open a run, move `manifest.json` aside, and make a directory with that name.
Results:

- `read_run`: `STORE_RUN_ABSENT`
- `append_event`: `STORE_RUN_ABSENT`
- `write_manifest`: `STORE_RECORD_EXISTS`

The run directory and its three events exist. The "unreadable record means not intact" reading of
ruling Q4 would make this `STORE_LOG_NOT_INTACT`, but `is_file()` is tested first. The store fails
closed either way, so this is not a fail-open.

**Fix:** Treat a non-file `manifest.json` that exists as unreadable:

```python
if manifest_path.exists() and not manifest_path.is_file():
    raise StoreRefusedError(STORE_LOG_NOT_INTACT, detail=run_id)
```

Keep `STORE_RUN_ABSENT` only for `not os.path.lexists(manifest_path)`.

---

_Reviewed: 2026-10-19_
_Reviewer: Claude (gsd-code-reviewer), round 2_
_Depth: standard_
