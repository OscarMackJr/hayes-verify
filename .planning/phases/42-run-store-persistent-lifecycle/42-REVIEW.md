---
phase: 42-run-store-persistent-lifecycle
reviewed: 2026-10-19T02:53:22Z
depth: standard
files_reviewed: 14
files_reviewed_list:
  - src/hayes_verify/run_service_chain.py
  - src/hayes_verify/run_service_store.py
  - schemas/run_service_manifest.schema.json
  - schemas/run_service_event.schema.json
  - schemas/run_service_journal_entry.schema.json
  - tests/test_run_service_chain.py
  - tests/test_run_service_chain_gates.py
  - tests/test_run_service_store.py
  - tests/test_run_service_store_gates.py
  - tests/test_run_service_store_records.py
  - tests/test_run_service_store_journal.py
  - tests/test_demo1a_profile_boundaries.py
  - tests/suite_shards.json
  - tests/suite_estimates.json
findings:
  critical: 2
  warning: 5
  info: 6
  total: 13
status: issues_found
---

# Phase 42: Code Review Report

**Reviewed:** 2026-10-19
**Depth:** standard, plus two read-only probe scripts run with `./.venv/Scripts/python.exe` (module
origin confirmed as `C:\temp\standars\hayes-verify\src\hayes_verify`). Every store the probes made was
under the session scratchpad. Every junction they made was removed in a `finally` block. No pytest
was run, and no file in the repository was touched apart from this report.
**Files Reviewed:** 14. For `tests/test_demo1a_profile_boundaries.py`, `tests/suite_shards.json` and
`tests/suite_estimates.json`, only the Phase 42 hunks from `git diff 1ee5716727 HEAD` were reviewed.
**Status:** issues_found

## Summary

The pure builders, the event and journal verifiers' ordering logic, the exclusive publish and the
three append guards behave as documented on the inputs the plans pre-registered. The Phase 42 hunks
in the tripwire and shard files are correct: 54 -> 56, two names added, `== 35` unchanged, and six
files in shard-6 with estimates.

There are two fail-opens.

1. **Links below the root.** The store checks only the store root itself for links. A junction at
   `<store_root>/journal` or `<store_root>/runs` is followed, and the records land inside a protected
   tree.
2. **Manifest not bound.** `verify_chain` does not tie the log to its manifest. A non-manifest byte
   string, a foreign `run_id` or a mix of `run_id`s all verify as `()`. `append_event` inherits this
   through `_log_intact`.

The SC3 no-delete AST gate is real, but it does not see four mutation forms. One of them is the
`globals()[name](...)` dispatch the store already uses five times. The manifest and journal schemas
are looser than their builders in ways the agreement tests never probe.

Rulings checked: R42-01..R42-06 and D42-01..D42-20. Neither critical finding contradicts a ruling.
R42-06 rules on links *above* the store root (an ancestor component), not on links *below* it.
T-42-07 accepts concurrent forks, so concurrency is not reported as a defect. R42-04 accepts the tail
limit, so the tail limit is not reported either.

## Critical Issues

### CR42-01: Links below the store root are followed, so records can be written into `evidence/`, `generated/` or `.planning/`

**File:** `src/hayes_verify/run_service_store.py:310-314, 457, 476-498, 561-581` (and `_records_in`
`:375-380` on the read side)

**Issue:** `_require_root` runs the D42-01 chain on `store_root` alone. After that, every write path
builds `root / "runs" / <run_id> / "events"` or `root / "journal"`. It then calls `mkdir(...,
exist_ok=True)` and `_publish_exclusive`, and never checks whether any of these components is a
junction or symlink. `mkdir(exist_ok=True)` accepts an existing junction silently, and `mkstemp` and
`os.link` write through it.

Probe (fake repository under the scratchpad, read-only for the real tree):

- `<store2>/journal` is a junction to `<fake repo>/evidence/captured`. `submit_request(42, None, ...)`
  returned `('REQUEST_JOURNALED', '000001-SVC_REQUEST_NOT_AN_OBJECT.json')`, and that file was
  created in `<fake repo>/evidence/captured/`.
- `<store3>/runs` is a junction to `<fake repo>/evidence/runs_captured`. An accepted
  `submit_request` returned `RUN_OPENED`. `manifest.json` and `events/0001..0003-*.json` were created
  under `<fake repo>/evidence/runs_captured/SVC-fce1b7.../`.

`store_root_refusal` returned `None` for both roots, because the root directories themselves are
plain. This defeats the D42-01 guarantee and the T-42-08 / T-42-29 threat rows ("the store root
lands in evidence/ ..."). The records land there even though the root does not.

This case is not covered by R42-06. That ruling's question named a root "UNDER a junction" and
accepted it because "identity resolution still catches protected trees". Here no identity
resolution runs on the paths actually written. No test plants a link below the root.

**Fix:** Before any `mkdir` or publish, check every store-owned directory component from the root
down to the record's parent with `lstat`. Refuse when a component is a link or junction, or when
`os.path.realpath(record_path.parent)` is not under `os.path.realpath(store_root)`. For example:

```python
def _require_plain_below(root: Path, directory: Path) -> None:
    current = root
    for part in directory.relative_to(root).parts:
        current = current / part
        if os.path.lexists(current) and (_is_link(current) or _is_reparse_link(current)):
            raise StoreRefusedError(STORE_WRITE_FAILED, detail=f"link below the store root: {part}")
```

Call it in `write_manifest` (before `mkdir`), `append_event`, and the journal leg of
`submit_request`, and use it on reads too. Adding a new `STORE_*` code, or changing what
`STORE_WRITE_FAILED` means, is a new developer stop under D42-01's "each refusal has its own code".
Add a planted-junction test for `runs/`, `runs/<id>/`, `events/` and `journal/`.

### CR42-02: `verify_chain` does not bind the log to its manifest: garbage manifest, foreign `run_id` and mixed `run_id`s all verify `()`

**File:** `src/hayes_verify/run_service_chain.py:386-436` (`:399`, `:408`, `:423-425`);
`src/hayes_verify/run_service_store.py:396-400, 478-487`

**Issue:** `verify_chain` uses the manifest only as `sha256_hex(manifest)`. It never parses it, and
never checks it is a canonical `RUN_SERVICE_MANIFEST` record. It never compares any event's `run_id`
with the manifest's `run_id`, or with the other events' `run_id`s. Probe results:

| Input | `verify_chain` |
|---|---|
| manifest `b"not a manifest at all"`, events chained from its digest | `()` |
| real manifest for run A, events all carrying `run_id` `SVC-bbbb...` | `()` |
| real manifest, event 1 `run_id` A, event 2 `run_id` `SVC-cccc...` | `()` |
| `manifest=None`, `events=()` | `()` |

The store then trusts this. `_log_intact` is `verify_chain(...) == ()`. Neither `append_event` nor
`read_run` checks that `manifest.json` names the directory's run id. Two consequences:

- **Transplant.** Copy `runs/A/` to `runs/B/`. Then `read_run(run_id=B)` returns run A's manifest and
  history, `verify_chain` is `()`, and `append_event(run_id=B, ...)` extends it. The new event carries
  `run_id` B, while every earlier event carries A, and the result still verifies `()`.
- **Non-manifest accepted.** A manifest that binds nothing is accepted as the root of the chain. The
  probe wrote `{"record_kind": "RUN_SERVICE_MANIFEST", "run_id": "SVC-dddd...", "anything": [1, 2]}`
  through `write_manifest` (see WR42-01), and `append_event` then appended `0001-RECEIVED.json` to it.

D42-12 says altering the manifest "breaks the chain at event 1". That holds only for in-place edits
under a fixed directory. It does not hold for a whole run moved or relabelled. LIFE-02 ("an immutable
manifest ... binding the digest of every input") is not checked by any verifier. D42-16 says "the
codes cover *at least*" the listed ones, so adding these checks is within the ruling.

**Fix:** In `verify_chain`, parse the manifest with `_canonical_document`. Require
`set(doc) == MANIFEST_FIELDS`, `doc["record_kind"] == MANIFEST_RECORD_KIND`, and
`_matches(RUN_ID_PATTERN, doc["run_id"])`. Otherwise report `(CHAIN_MANIFEST_MISMATCH, 1)`, or a new
`CHAIN_MANIFEST_MALFORMED` at 0. Then require `document["run_id"] == manifest_doc["run_id"]` for
every well-formed event, and report a mismatch at that event's sequence. In `append_event` and
`read_run`, also require the manifest's `run_id` to equal the `run_id` argument. Add planted
controls for all four rows above.

## Warnings

### WR42-01: `write_manifest` publishes any dict that has `record_kind` and a well-formed `run_id`, and the write-once rule then reserves that run id permanently

**File:** `src/hayes_verify/run_service_store.py:448-461`

**Issue:** The only checks are `type(manifest) is dict`, `record_kind == RUN_SERVICE_MANIFEST` and the
`run_id` pattern. Two probes:

- P4: `write_manifest({"record_kind": "RUN_SERVICE_MANIFEST", "run_id": "SVC-" + "d"*64, "anything":
  [1, 2]})` succeeded.
- P4c: a real manifest with `run_id` replaced by `"SVC-" + "e"*64` also succeeded, so the directory
  name is not the request digest.

Both records violate `run_service_manifest.schema.json`. `write_manifest` is a public function: it is
listed in `PUBLIC_FUNCTIONS` and gated for required roots. Because the record is write-once, a bogus
manifest at `runs/<run_id_for(R)>/` makes every later legitimate `submit_request(R, ...)` raise
`STORE_RECORD_EXISTS`, with no way to recover.

**Fix:** Either make it private (`_write_manifest`, called only by `submit_request` after
`manifest_for`), or validate it fully: `set(manifest) == chain.MANIFEST_FIELDS`, every digest field
`DIGEST_PATTERN`, `profile_document_sha256 == APPROVED_PROFILE_DIGEST`, `control_ids ==
sorted(APPROVED_CONTROL_IDS)`, the pin equal to the confirmed triple, and `hayes_code_commit`
`COMMIT_SHA_PATTERN`. Raise `ValueError` before any `mkdir`.

### WR42-02: A wrong, missing or non-repository `repository_root` silently disables the protected-tree refusals

**File:** `src/hayes_verify/run_service_store.py:190-213, 223-242, 255-268`

**Issue:** No predicate checks that `repository_root` exists or is a directory. With no `evidence/`,
`generated/` or `.planning/` beneath it, `_identity_reaches` finds `held == []` and returns `False`
(do not refuse). The text comparison only matches paths spelled under the wrong root. Probes against
the real tree, using `store_root_refusal` only:

- `store_root=REPO/evidence`, `repository_root=C:\does\not\exist` -> `None`
- `store_root=REPO/evidence`, `repository_root=REPO/src` -> `None`
- `store_root=REPO/evidence`, `repository_root=REPO/CLAUDE.md` (a file) -> `None`

The real `evidence/` is accepted as a store root in all three cases. This is the T-1-28 failure
shape: a sibling worktree, or a mistyped root, passed as `repository_root` leaves this repository's
protected trees unguarded. The predicate's own docstring promises to refuse "when identity cannot be
decided". R42-05 ruled on which roots under a valid repository are refused. It did not rule on
validating `repository_root`, so this does not contradict it.

**Fix:** Fail closed when `repository_root` is not an existing directory that is not a link, for
example as the first leg of `_root_outside_named_trees` (`return False`). A dedicated
`STORE_REPOSITORY_ROOT_INVALID` code would be cleaner but needs a developer ruling, because the code
set is ruled. Add rows for the three probes to the pre-registered table.

### WR42-03: The SC3 no-delete AST gate does not see four mutation forms, including the store's own `globals()[...]` dispatch idiom

**File:** `tests/test_run_service_store_gates.py:62-75, 174-239`

**Issue:** `record_mutation_problems` finds calls by the callee's bare `Name.id` / `Attribute.attr`.
I appended each plant below to the test's own `_CLEAN_STORE`, and each one returned `[]`:

- `globals()['_remove_temporary'](record_path)`: removes a record path, and is not counted as a
  second `_remove_temporary` call site.
- `getattr(os, 'un' 'link')(record_path)`: the callee is a `Call`, so `_callee_name` returns `None`.
- `kill = os.unlink` then `kill(record_path)`: only *calls* named `unlink` are counted.
- `os.ftruncate(fd, 0)`: `ftruncate` is not in `BANNED_CALLS`, which has `truncate` only.

`import_closure`'s `FORBIDDEN_CALLS` contains neither `getattr` nor `globals`, so the closure test
does not catch them either. A full walk of the store finds `globals()` on 5 lines: `:193`, `:236`,
`:238`, `:298` and `:307`. The first form is therefore the idiom a future edit is most likely to
use. T-42-11 / T-42-30 name this gate as the enforcement of R42-01. It holds today only because the
module happens not to use these forms.

**Fix:** Add `ftruncate` to `BANNED_CALLS`. Flag every `Name` or `Attribute` *reference* (not only
calls) to `unlink` and `_remove_temporary` outside the one permitted site. Flag any `Subscript` of a
`globals()`/`vars()`/`locals()` call, and any `getattr` call, whose string argument contains `unlink`,
`remove`, `rename`, `replace`, `rmtree` or `truncate`. Alternatively ban `getattr` in the store
outright. Add the four plants above to `MUTATION_PLANTS`.

### WR42-04: The manifest and journal schemas are looser than their builders beyond the declared hand-stricter set, and the agreement tests cannot see it

**File:** `schemas/run_service_manifest.schema.json:22-62`;
`schemas/run_service_journal_entry.schema.json:74-81`; `tests/test_run_service_chain.py:253-293`

**Issue:** The declared hand-stricter set is the seven calendar or out-of-range instants. Probe
results with `Draft202012Validator`:

- **Manifest, duplicates.** The schema accepts a manifest whose `control_ids` are one id repeated 21
  times. There is no `uniqueItems` and no value pin.
- **Manifest, unapproved ids.** It accepts 21 unapproved ids (`EMS-CTRL-100..120`).
- **Manifest, EMS pin.** It accepts `ems_authority_pin.ems_commit = "1"*40`. `ems_commit` and
  `authority_blob` are pattern-only.
- **Journal stage.** The journal schema accepts `stage: 3` on `SVC_REQUEST_NOT_AN_OBJECT`. `stage` is
  an enum, not tied to `reason_code`. `verify_journal` refuses this (the `stage_changed` plant), so
  the hand check is stricter here too.

`manifest_for` can emit none of these, because stage 2 pins all three values. The schema also pins
`profile_document_sha256` with `const`, so the schema is internally inconsistent about which bound
inputs it pins. `test_the_manifest_builder_agrees_with_its_schema` is mutation-only: every mutation
it plants is one the schema already rejects. No builder-input case exists for the control set or the
pin. The journal agreement test's `_naive_entry` always computes the correct stage. A consumer that
validates a manifest by schema alone (Phase 43/44) would accept a manifest no accepted request could
have produced.

**Fix:** Pin the ruled values: `ems_commit` and `authority_blob` `const`, and `control_ids` as a
`const` of the sorted 21 (or `uniqueItems: true` with `items.enum`). Tie `stage` to `reason_code`
with an `allOf` of `if`/`then` blocks, or with three `oneOf` variants keyed by `reason_code` enum
subsets. Alternatively add these as declared hand-stricter labels, which needs a ruling. Then add a
builder-input or naive-document case for each to the agreement tests.

### WR42-05: Read failures escape as raw `OSError` with the operating-system message, bypassing the `StoreRefusedError` contract

**File:** `src/hayes_verify/run_service_store.py:375-380, 480, 511, 562`

**Issue:** `_records_in` calls `(directory / name).read_bytes()` on every entry whose name ends in
`.json`, including directories. The manifest reads at `:480` and `:511` are also unguarded. Probe:
create a directory named `events/0009-X.json` in an opened run, then call `read_run`. It raised a raw
`PermissionError`. `append_event` and `submit_request` would raise the same: the journal leg reads
`journal/` the same way at `:562`.

`StoreRefusedError`'s docstring states "The detail never carries an operating-system error message,
only its type name". The write paths honour this through `_write_failed`, but the read paths do not.
Callers that catch `StoreRefusedError` see an unexpected exception type carrying a path-bearing OS
message. The verifier never runs, although an unreadable entry is exactly a "malformed record".

**Fix:** Wrap the reads: `except OSError as exc: raise _write_failed("read", exc) from exc` (or a
ruled `STORE_READ_FAILED`). Alternatively skip non-regular files in the listing and return them as
`(name, b"")`, so `verify_chain` / `verify_journal` reports them `MALFORMED` and the append guards
refuse with `STORE_LOG_NOT_INTACT` / `STORE_JOURNAL_NOT_INTACT`.

## Info

### IN42-01: `journal_entry_for` documents `TypeError` for an unserialisable submitted value, but other exception types also escape

**File:** `src/hayes_verify/run_service_chain.py:257-262`; test
`tests/test_run_service_store_journal.py:632-636`

**Issue:** A self-referencing dict raises `ValueError` (probe P7: circular reference), and very deep
nesting raises `RecursionError`. A dict with mixed key types raises `TypeError` (P8). Nothing is
written in any of these cases, because the raise happens before `mkdir`. However, T-42-40's test
covers only `{1, 2}`, and a caller following the docstring would catch only `TypeError`.

**Fix:** Document all three exception types, or normalise them to `TypeError` inside
`journal_entry_for`. Add a circular case to `test_a_non_json_request_raises_before_any_write`.

### IN42-02: The module docstring says there is "no existence pre-check", but two existence pre-checks are present

**File:** `src/hayes_verify/run_service_store.py:24-28` vs `:416-440`

**Issue:** `_sequence_free` and `_journal_sequence_free` are existence pre-checks on a name prefix.
The link enforces only the full name. Two writers at one sequence with different states or reason
codes both publish successfully, which forks the log. This is accepted by T-42-07 and is not a
defect, but the docstring overstates what the link enforces.

**Fix:** Reword the docstring: "the link enforces the name. A sequence number is guarded only by the
pre-check, which a concurrent writer can race (T-42-07, Phase 44)."

### IN42-03: Neither verifier checks that `entered_at_utc` is non-decreasing

**File:** `src/hayes_verify/run_service_chain.py:386-478`

**Issue:** A probe chain with RECEIVED at `2026-10-18T12:00:00Z` followed by VALIDATED at
`1999-01-01T00:00:00Z` verifies `()`. No ruling requires this check. The note is here so that
Phase 43/44 decides it deliberately.

**Fix:** None required now. If adopted, add it as a coded finding under D42-16's "at least".

### IN42-04: Write-once is enforced by name only

**File:** `src/hayes_verify/run_service_store.py:322-327, 355-356`

**Issue:** `_remove_temporary` swallows `OSError`. If the unlink fails after a successful
`os.link`, a second hard link to the record survives as `.record-*.tmp`. `_records_in` hides it.
Records are never marked read-only, so the bytes stay writable through either name. No public path
of the module does this, so this is an observation about the guarantee's strength, not a reachable
overwrite.

**Fix:** Consider clearing write permission on the record after the link (`os.chmod(record_path,
stat.S_IREAD)`). That is not a banned call, but check it against the R42-01 gate. Also consider
surfacing a leftover temporary name in `_records_in` rather than hiding it.

### IN42-05: A failure part-way through acceptance leaves a half-opened run that the caller cannot tell apart from "nothing written"

**File:** `src/hayes_verify/run_service_store.py:549-560`

**Issue:** If `append_event` raises `STORE_WRITE_FAILED` after `write_manifest` succeeded, a run
directory remains with a manifest and 0-2 events. The caller receives the same code that a failure
before any write would produce, and resubmitting the same request is `STORE_RECORD_EXISTS`. The crash
matrix is Phase 44's (CONTEXT § Phase Boundary). This is noted here for that phase.

**Fix:** Deferred to Phase 44. At minimum, document in `submit_request` that a `StoreRefusedError`
raised after the manifest leaves a partial run.

### IN42-06: A UNC spelling of an ordinary directory is refused with `STORE_ROOT_UNDER_PROTECTED_TREE`

**File:** `src/hayes_verify/run_service_store.py:216-220, 236-237`; pinned at
`tests/test_run_service_store.py:522`

**Issue:** The refusal is correct (fail closed), but the code misdescribes the reason. Every
non-drive-letter root reports "under protected tree". The row is pinned in the pre-registered table,
so a change would be a developer stop.

**Fix:** None required. If it is ever revisited, a locality code would make the refusal reason
accurate.

---

_Reviewed: 2026-10-19T02:53:22Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
