---
phase: 29-live-contracts-schema-widening
reviewed: 2026-09-28T00:00:00Z
depth: standard
round: 2
scope: verification-only (closure of 29-REVIEW.md CR-01, CR-02, WR-01..WR-04; regressions; ALLOWED_DEMO1A_ATTRIBUTES widening)
diff_base: 3bf5b66b11
files_reviewed: 4
files_reviewed_list:
  - src/hayes_verify/demo1b_contracts.py
  - tests/test_demo1b_contracts.py
  - tests/test_demo1b_contracts_hardening.py
  - tests/test_demo1b_review_gate_record.py
findings:
  critical: 0
  warning: 0
  info: 2
  total: 2
status: clean
---

# Phase 29: Code Review Report, Round 2 (verification only)

**Reviewed:** 2026-09-28
**Depth:** standard
**Files Reviewed:** 4
**Status:** clean

## Narrative Findings (AI reviewer)

## Summary

This round checks commits `a25b34bd61..525c47db32`, reviewed as `git diff 3bf5b66b11 HEAD` over
the four files above. The diffstat touches only those four files plus `29-REVIEW-FIX.md`. No
schema or fixture changed.

**Method.** I re-ran round 1's own probe inputs against the fixed code. The probes were scratch
scripts run with `./.venv/Scripts/python.exe -B` from the session scratchpad, and they wrote
nothing into the repository. I also ran each in-scope pytest file once, one process at a time.
Before each run, the venv-interpreter count was `0`. No run used `--basetemp`.

| File | Result |
|---|---|
| `tests/test_demo1b_contracts.py` | `17 passed in 0.19s` |
| `tests/test_demo1b_contracts_hardening.py` | `15 passed in 0.24s` |
| `tests/test_demo1b_review_gate_record.py` | `23 passed in 4.32s` |

**Result.** All six round-1 findings are CLOSED, and I found no regression. The widened
`ALLOWED_DEMO1A_ATTRIBUTES` is read-only and matches exactly what the module uses. There are two
Info items. Neither weakens an enforced invariant.

## 1. Closure of round-1 findings

### CR-01: CLOSED

`_read_schema_bytes` (`src/hayes_verify/demo1b_contracts.py:72-93`) refuses names in four ways:
- a non-bare name: empty, or containing `/`, `\`, `..` or `:`, or absolute, or with
  `Path(name).name != name`;
- a name without the `demo1b_` prefix;
- a resolved candidate whose parent is not `SCHEMA_DIR`;
- a resolved file name without the `demo1b_` prefix.

**Round 1's probe inputs, re-run:**

| Input | Result |
|---|---|
| `demo1b_x/../demo1a_target_contract.schema.json` | `REFUSED` |
| `demo1b_x/../demo1a_contract_defs.schema.json` | `REFUSED` |
| `demo1b_x\..\demo1a_target_contract.schema.json` | `REFUSED` |
| `demo1b_/..` (IN-03) | `REFUSED`, now `LiveContractSchemaPathError` rather than `PermissionError` |
| `demo1b_..` | `REFUSED` |

The parametrization at `tests/test_demo1b_contracts.py:204-222` carries all of these, plus a drive
letter, an absolute path and `""`.

### CR-02: CLOSED

`_module_import_problems` now requires:
- that every module name match `ALLOWED_PLAIN_IMPORT_MODULES` or `ALLOWED_FROM_IMPORT_MODULES`
  exactly;
- no relative import;
- no `as` alias on a `demo1a_contracts` import.

Every `demo1a_contracts` reference must be the base of an allowlisted attribute read. That covers
the bare name, any alias bound to it, and a dotted `.demo1a_contracts` reach.

**Round 1's three sources, re-run:**

| Source | Result |
|---|---|
| `from hayes_verify import demo1a_contracts` + `import hayes_verify.demo1a_git_reader` | `["disallowed import: 'hayes_verify.demo1a_git_reader'"]` |
| `import hayes_verify.demo1a_contracts` + `hayes_verify.demo1a_contracts._read_schema_bytes('x')` | `disallowed import`, `disallowed demo1a_contracts use: '_read_schema_bytes'`, `never imported` |
| `from hayes_verify import demo1a_contracts as d` + `d._read_schema_bytes('x')` | `disallowed alias ... 'd'`, `disallowed demo1a_contracts use: '_read_schema_bytes'`, `never imported` |
| `getattr(demo1a_contracts, '_read_schema_bytes')` (noted in round 1) | `['disallowed demo1a_contracts use: <bare reference>']` |

`tests/test_demo1b_contracts.py:307-349` asserts each of these by its exact problem string, not by
`!= []`.

### WR-01: CLOSED

`APPROVED_BLOBS` (`tests/test_demo1b_review_gate_record.py:1001-1014`) pins four blob ids. The
test re-derives each pin through `blob_at_commit(APPROVAL_COMMIT, ...)` and compares it with the
raw-byte blob id of the working-tree file.

**Probe:**
- For all four files, `pin == derived` is `True` and `raw == pin` is `True`.
- Appending one byte to a copy is reported: `... blob c5c8fb26... != approved 694b7aa1...`.
- `_approved_blob_problems({})` reports every path, so it fails closed.
- `core.autocrlf` is `false`, and no gitattributes apply to these paths. The raw-byte comparison is
  therefore well-defined here.

This covers both schemas (round 1's actual gap) as well as both fixtures.

### WR-02: CLOSED

`_unrecorded_ruling_problems` mirrors Phase 27's CR-04 guard. The record at `9674daa5e1` is read
through `blob_at_commit` and `read_blob_bytes`.

**Non-vacuity, probed.** At the approval commit:
- `ruled_selection` gives `{'LIVE_TARGET': 'Approve', 'LIVE_PACKAGE': 'Approve'}`, and the test
  asserts this, so the loop is never empty.
- `_record_asked_question` and `_record_offered_options_line` return non-empty strings for both
  items, so those two legs are not `None == None`.

**Detection, probed.** Each of these, applied in memory, is reported and names the right item:
- an item-scoped edit to the question line;
- an item-scoped edit to the options line;
- deleting an item heading.

The RED control covers:
- reverting an item to `NOT YET RULED`;
- changing `"Approve"` to `"Reject"`;
- changing the provenance line.

The working-tree record equals the approval-commit text. The record was not touched.

### WR-03: CLOSED

`build_registry` (`demo1b_contracts.py:138-150`) raises `ValueError` on a repeated `$id`.

**Round 1's probe, re-run.** The live target `$id` was set to `demo1a_target_contract`'s:
`DUP REFUSED schema $id '.../demo1a_target_contract.schema.json' is carried by both ...`.

`load_contract_schemas` (`:116-121`) pins each demo1b `$id` to `SCHEMA_ID_PREFIX + name`. Both
committed schemas satisfy the pin. The hardening file carries negative controls for both
behaviours: three duplicate-`$id` cases and five wrong-`$id` cases.

### WR-04: CLOSED

`live_package_semantic_problems` (`:188-200`) delegates to
`demo1a_contracts.package_semantic_problems`. `live_assessment_package_problems` (`:203-213`)
returns schema errors first, and semantic problems only when the schema is clean.

**Round 1's three probes, re-run.** Each is shape-valid (`[]`), and each is refused
semantically:

| Probe | Semantic result |
|---|---|
| `PASS` + 5 | `PER_STATE_COUNTS_DISAGREE_WITH_RESULTS: ['PASS']` |
| `target_id` changed | `TARGET_ID_DISAGREES_WITH_EMBEDDED_CONTRACT: ...'TARGET-something-else'...` |
| digest `"0"*64` | `EMBEDDED_TARGET_CONTRACT_DIGEST_MISMATCH: ... recomputed '5a5aebce...'` |

The committed live fixture yields `[]` at both layers. A monkeypatch leg shows the delegation is
load-bearing.

## 2. Regressions

**(a) Existing checks.** No existing check was broken or weakened:
- The original `planted_sources` `!= []` loop is still present.
- The `ALLOWED_IMPORT_ROOTS` root check is kept alongside the new exact-name check.
- The real module still yields `_module_import_problems(source) == []`.
- Empty source still yields `['demo1a_contracts is never imported']`.

One named test now reaches its assertion through a different clause than before. See R2-IN-01.
The invariant it names is still enforced.

**(b) Legitimate current use.** Nothing legitimate is refused:
- `load_schema` loads both real demo1b schemas.
- `load_contract_schemas` returns all six schemas (four demo1a, two demo1b) with the `$id` pins
  satisfied.
- `build_registry` accepts the real set.
- The committed live target fixture gives `[]` from `live_target_contract_errors`.
- The committed live package fixture gives `[]` from `live_assessment_package_errors`, from
  `live_package_semantic_problems` and from `live_assessment_package_problems`.
- A legitimate `demo1a_contracts.load_contract_schemas()` source still yields `[]`.

**(c) Fail-open on own input.** None of the new checks fails open on its own input:
- `_approved_blob_problems` is fail-closed on a missing key, on `None`, and on `{}`.
- `_unrecorded_ruling_problems` could only be vacuous if the approval-commit text parsed as
  unruled. The test asserts both items are `"Approve"` there first.
- The `$id` pin compares with `!=` against an exact string. A missing `$id` compares `None` and is
  refused, and that case is tested.
- The duplicate-`$id` check runs before resources are added.

## 3. The `ALLOWED_DEMO1A_ATTRIBUTES` widening

`package_semantic_problems` was added to the allowlist. It is read-only, and it is exactly what the
module uses.

**Read-only by inspection.** `demo1a_contracts.py:334-499` reads only through `.get` and indexing,
and it builds only local lists, sets and dicts. It performs no I/O.

**Read-only by probe:**
- The package passed in compares equal to a deep copy taken before the call.
- A spy on `builtins.open` recorded zero calls during `live_package_semantic_problems`.

**Exactly what the module uses.** The measured set of `demo1a_contracts.<attr>` reads in the
module is `{'load_contract_schemas', 'package_semantic_problems'}`, which equals the allowlist. The
module test asserts this equality at `tests/test_demo1b_contracts.py:271-280`. It also asserts that
every member is public and exists.

## Info

### R2-IN-01: No test reaches the CR-01 post-resolution clauses

**File:** `src/hayes_verify/demo1b_contracts.py:84-93`; `tests/test_demo1b_contracts.py:229-231`

**Issue:** The new syntactic bare-name refusal at `:72-81` now catches every traversal input. That
leaves two clauses unreachable without a symlink or junction under `schemas/`:
- the `candidate.parent != resolved_dir` clause;
- the resolved-name `demo1b_` clause.

`test_the_loader_refuses_a_name_resolving_outside_the_schema_directory`
(`"demo1b_x/../../pyproject.toml"`) now passes through the `:72-81` clause. It asserts only the
exception type, not the message, so deleting `:84-93` would leave every test green.

T-29-08's invariant is still enforced, by the syntactic clause. This is untested defense-in-depth,
not an open path.

**Fix:** Add `match="not a bare file name"` to that test so it states which clause fires. Keep
`:84-93` as documented defense-in-depth, or drop them. A dedicated test would need a symlink
fixture, which Windows makes unreliable. Adding a test function to this file also needs the packet
constraint table updated, so if one is wanted, place it in `tests/test_demo1b_contracts_hardening.py`.

### R2-IN-02: The test module docstring still says demo1a is reached through exactly one call

**File:** `tests/test_demo1b_contracts.py:7-9, 13-15`

**Issue:** The docstring says the module "reaches the demo1a namespace through exactly one
read-only call, `demo1a_contracts.load_contract_schemas()`". It also calls any reach "beyond
`load_contract_schemas`" a problem. Since WR-04, the module makes a second read-only call,
`package_semantic_problems`, and the allowlist names it. The production module's docstring was
updated, but this one was not.

**Fix:** Change the docstring to name both calls and to point at `ALLOWED_DEMO1A_ATTRIBUTES` as the
authority.

---

_Reviewed: 2026-09-28_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
