---
phase: 29-live-contracts-schema-widening
fixed_at: 2026-09-28T19:31:19Z
review_path: .planning/phases/29-live-contracts-schema-widening/29-REVIEW.md
iteration: 1
findings_in_scope: 6
fixed: 6
skipped: 0
held_for_developer: 0
status: all_fixed
---

# Phase 29: Code Review Fix Report

**Fixed at:** 2026-09-28T19:31:19Z
**Source review:** .planning/phases/29-live-contracts-schema-widening/29-REVIEW.md
**Iteration:** 1

**Summary:**
- Findings in scope: 6 (CR-01, CR-02, WR-01..WR-04; fix scope critical_warning)
- Fixed: 6
- Skipped: 0
- Held for developer: 0

**The approved bytes did not change.** `schemas/demo1b_live_target_contract.schema.json`,
`schemas/demo1b_live_assessment_package.schema.json` and both files under
`tests/fixtures/demo1b/contracts/` are byte-identical to their blobs at the ruling commit
`9674daa5e1dd840ca81d33225881b3cb5c2b2020`. `git diff --quiet 9674daa5e1 -- <those paths>`
printed `FROZEN_EXIT=0`, and WR-01's new test now enforces this. No fix needed a byte of them,
so nothing is `held_for_developer`.

**No off-limits path was touched.** `git diff --quiet 3bf5b66b11 --` over `schemas/demo1a_*`,
`src/hayes_verify/demo1a_*`, `tests/fixtures/demo1a`, `docs/demo1a`, `tests/test_demo1a_*`,
the 27 phase dir, STATE, ROADMAP, REQUIREMENTS, `pyproject.toml` and this phase directory printed
`OFFLIMITS_EXIT=0` before this report was written. No new `src/hayes_verify` module was added.

**Two placement constraints were measured, not assumed.**
- `test_checkpoint_packet_constraint_tables_name_exactly_the_phase_29_schema_tests` pins the
  top-level test functions of `tests/test_demo1b_contracts.py` and the two schema test files
  to the approved packet's rows (31 and 20). A new test function in any of those three files
  would need the packet edited. So CR-01 and CR-02 extend existing functions only, through
  parametrization and a stricter body. WR-01 and WR-02 go into
  `tests/test_demo1b_review_gate_record.py`. WR-03 and WR-04 go into a new file,
  `tests/test_demo1b_contracts_hardening.py`.
- I did not use the isolated worktree. The venv's editable install
  (`_editable_impl_hayes_verify.pth` -> `C:\temp\standars\hayes-verify\src`) means tests run
  from a worktree would import the main tree's `src`. That is the T-1-28 wrong-repository
  hazard. All edits, tests and commits ran in the main tree, with no recovery sentinel. The
  porcelain count was 265 after every commit.

## Fixed Issues

### CR-01: The T-29-08 loader guard opens demo1a schemas through a `demo1b_`-prefixed traversal name

**Files modified:** `src/hayes_verify/demo1b_contracts.py`, `tests/test_demo1b_contracts.py`
**Commit:** a25b34bd61
**Applied fix:** `_read_schema_bytes` now refuses, with `LiveContractSchemaPathError`:
- any name that is not a bare file name: empty, or containing `/`, `\`, `..` or `:` (drive
  letter), absolute, or with `Path(name).name != name`;
- a name without the `demo1b_` prefix;
- a resolved candidate whose parent is not the resolved `schemas/`;
- a resolved file name without the `demo1b_` prefix.

The existing prefix-refusal parametrization gained these negative controls:
`demo1b_x/../demo1a_target_contract.schema.json`, its `\` form, the `demo1a_contract_defs`
traversal, a traversal back to a demo1b file, `demo1b_..`, `demo1b_/..` (IN-03), a drive letter,
an absolute path and `""`. RED before the fix: 6 failed. The four traversal cases gave
`DID NOT RAISE`, `demo1b_..` raised `FileNotFoundError` and `demo1b_/..` raised
`PermissionError`. IN-03 is closed by this commit.

### CR-02: The T-29-09 AST allowlist passes `import hayes_verify.<anything>` and aliased private reaches

**Files modified:** `tests/test_demo1b_contracts.py`
**Commit:** c826e9abb8
**Applied fix:** `_module_import_problems` got a stricter body. The existing checks are kept, and
it now also enforces the following:
- Exact dotted module names, measured from the module's AST:
  - `ALLOWED_PLAIN_IMPORT_MODULES = {json}`;
  - `ALLOWED_FROM_IMPORT_MODULES = {__future__, collections.abc, pathlib, typing, jsonschema,
    referencing, hayes_verify}`.
- A relative import is reported.
- An `as` alias on any `demo1a_contracts` import is reported.
- Every reference to `demo1a_contracts` must be the base of an attribute read whose name is in
  `ALLOWED_DEMO1A_ATTRIBUTES`. This covers the module's own name, any alias bound to it, and a
  dotted `<...>.demo1a_contracts` reach.
- Any other use is reported, including a bare reference such as `d = demo1a_contracts` or
  `getattr(demo1a_contracts, ...)`.

The module-level test also asserts that the measured set of demo1a attributes the module reads
equals `ALLOWED_DEMO1A_ATTRIBUTES`, and that every member is public.

Named RED controls (expected problem string, not just `!= []`) cover:
- the review's three probe sources;
- the assignment alias and `getattr`;
- `import hayes_verify`, `from collections import ...`, and a relative import.

RED before the fix: the first probe returned `[]`. A scratch probe of the old function gave
`[]` for the alias, assignment and `getattr` forms. It gave only `demo1a_contracts is never
imported` for the dotted reach.

### WR-01: Nothing binds the recorded "Approve" rulings to the bytes that were approved

**Files modified:** `tests/test_demo1b_review_gate_record.py`
**Commit:** c040f1befb
**Applied fix:**
- `APPROVAL_COMMIT = 9674daa5e1dd840ca81d33225881b3cb5c2b2020`.
- `APPROVED_BLOBS` holds the four blob ids measured with `git rev-parse 9674daa5e1:<path>`:

  | File | Blob |
  |---|---|
  | target schema | `694b7aa1...` |
  | package schema | `59b61180...` |
  | target fixture | `2076437d...` |
  | package fixture | `03ede87b...` |

- `test_the_approved_contract_bytes_are_unchanged_since_the_approval_commit` re-derives each
  pin through `blob_at_commit` at `APPROVAL_COMMIT`. It then compares each file's current
  raw-byte git blob id (`sha1(b"blob <len>\0" + bytes)`, no filters) with the pin.
- Positive control, `test_the_approved_bytes_check_fires_on_a_mutated_copy`: a mutated
  temporary copy of each file under `tmp_path` goes red, with one appended byte and with
  LF->CRLF. A missing file and an empty mapping also go red.

### WR-02: No monotonicity guard on the now-ruled Phase 29 record

**Files modified:** `tests/test_demo1b_review_gate_record.py`
**Commit:** 36c5b451ac
**Applied fix:** A local mirror of Phase 27's `_unrecorded_ruling_problems` (CR-04), naming
`APPROVAL_COMMIT`. It compares selection, notes, the whole Developer Ruling body (provenance
included), Question as asked and Options offered.

`test_no_recorded_ruling_has_been_unrecorded_or_altered_since_the_approval_commit` reads the
record at `9674daa5e1` through `blob_at_commit` + `read_blob_bytes`. It asserts that both there
and in the working tree, LIVE_TARGET and LIVE_PACKAGE are each ruled `"Approve"` and carry the
verbatim provenance line. It then asserts that `_unrecorded_ruling_problems` is `[]`.

RED control, `test_the_unrecorded_ruling_check_fires_on_a_reverted_or_altered_ruling`, runs in
memory only. For each item it:
- reverts the ruling to `NOT YET RULED`;
- flips it to `"Reject"`;
- alters its provenance.

Each is reported, naming only that item. A fully unruled variant reports both. The record itself
was not touched.

### WR-03: `build_registry` silently accepts duplicate `$id`s

**Files modified:** `src/hayes_verify/demo1b_contracts.py`, `tests/test_demo1b_contracts_hardening.py` (new)
**Commit:** 39cc26218c
**Applied fix:**
- `build_registry` raises `ValueError` ("... is carried by both ...") on a repeated `$id`.
- New `SCHEMA_ID_PREFIX = "https://hayes-verify.local/schemas/"`.
- `load_contract_schemas` raises `ValueError` when a demo1b schema's `$id` is not the prefix
  followed by its own file name.

Tests:
- The `$id` pin, checked for each demo1b schema, plus uniqueness across the loaded set.
- Duplicate-`$id` negative controls: the live target `$id` set to the `$id` of
  `demo1a_target_contract`, `demo1a_contract_defs` or the live package.
- Five wrong-`$id` negative controls through a monkeypatched `load_schema`: the demo1a id, the
  sibling id, a trailing `#`, a foreign host, and removed.

RED before the fix: a probe of the pre-fix module text (commit 36c5b451ac) printed
`build_registry accepted a repeated $id`.

### WR-04: The live package has a shape validator only; its semantic layer is never exercised

**Files modified:** `src/hayes_verify/demo1b_contracts.py`, `tests/test_demo1b_contracts.py`, `tests/test_demo1b_contracts_hardening.py`
**Commit:** 525c47db32
**Applied fix:** `demo1a_contracts.package_semantic_problems` applies to the live package
unchanged. It reads by field name, and the live fixture gives `[]`. So I reused it. The two new
functions are additive:
- `live_package_semantic_problems`, a read-only delegation;
- `live_assessment_package_problems`, which returns schema errors first and semantics otherwise.

Named negative tests use exact expected strings:
- `test_an_inflated_pass_count_in_a_live_package_is_a_semantic_problem`
  (`PER_STATE_COUNTS_DISAGREE_WITH_RESULTS: ['PASS']`);
- `test_a_live_target_id_disagreeing_with_the_embedded_contract_is_a_semantic_problem`;
- `test_a_wrong_live_target_contract_digest_is_a_semantic_problem`.

Each also asserts the mutation is shape-valid. Further tests:
- A schema-before-semantics test.
- A monkeypatch leg proving the delegation is load-bearing.
- `test_the_live_package_fixture_carries_no_semantic_problem`: the committed fixture is clean,
  with its bytes unchanged.

RED before the fix: the pre-fix module has no semantic entry point. `live_assessment_package_errors`
returned `[]` for the inflated count.

**Developer attention:** the measured `ALLOWED_DEMO1A_ATTRIBUTES` in
`tests/test_demo1b_contracts.py` gained `package_semantic_problems`, the module's second
read-only demo1a call. The CR-02 equality assertion proves the set is exactly what the module
reads. It is still a widened allowlist, done because the WR-04 constraint directed the reuse.
The module docstring was updated to name both calls.

## Info findings (out of scope, not addressed)

- IN-01: Gate-record docstrings still describe an unruled skeleton (`tests/test_demo1b_review_gate_record.py`).
- IN-02: The live marker tail admits non-ASCII whitespace and format characters (`schemas/demo1b_live_assessment_package.schema.json`; frozen bytes, needs a new reviewed change).
- IN-03: `load_schema("demo1b_/..")` raised `PermissionError`. **Closed as part of CR-01**, as the developer directed.
- IN-04: Undeclared-key load-bearing legs skip `run_authorization` and the nested `ruling_record` objects.
- IN-05: The constraint-table check never validates the Constraint cell.

## Final runs (one pytest process at a time; pre-run venv interpreter count 0 each time)

| Run | Final line (verbatim) |
|---|---|
| all five `tests/test_demo1b_*.py` (four existing plus the new hardening file) | `147 passed in 3.52s` |
| `tests/test_demo1a_profile_boundaries.py` (includes the SEC-23-01 `len(outside) == 36` pin) | `23 passed in 2.10s` |
| `tests/test_demo1a_certification.py` | `17 passed in 5.77s` |
| `tests/test_demo1a_phase_governance.py` | `8 passed in 1.38s` |
| `tests/test_lint_line_length_regression.py` | `8 passed in 1.73s` |
| every `tests/test_demo0_*.py` | `1 failed, 1118 passed in 6460.19s (1:47:40)` |
| re-run of the one DEMO-0 failure alone | `1 passed in 186.20s (0:03:06)` |

**The DEMO-0 failure.** It was
`tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-22]`.
It failed with `subprocess.TimeoutExpired`: a `git merge-base --is-ancestor 36fa2386...
85ddb928...` call timed out after 30 seconds during the 1 h 47 m run. It is a git-subprocess
timeout under load, not an assertion. That mutant targets `INPUT_CONTRADICTION_CHECKS`, which
has nothing to do with the demo1b surface. The same test passed when re-run alone. The full
DEMO-0 set has not been re-run green in a single invocation.

The H9 command `git diff --quiet 7971cd70aa -- <demo1a paths>` prints `EXIT=1`. The only
difference is the pre-existing Phase 29 commit `c3a816a0a3` (the ruled SEC-23-01 bump in
`tests/test_demo1a_profile_boundaries.py`), not these fixes. The untracked-demo1a count is `0`.

---

_Fixed: 2026-09-28T19:31:19Z_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 1_
