---
phase: 29-live-contracts-schema-widening
reviewed: 2026-09-28T00:00:00Z
depth: standard
files_reviewed: 10
files_reviewed_list:
  - src/hayes_verify/demo1b_contracts.py
  - schemas/demo1b_live_target_contract.schema.json
  - schemas/demo1b_live_assessment_package.schema.json
  - tests/fixtures/demo1b/contracts/live_target_contract.valid.json
  - tests/fixtures/demo1b/contracts/live_assessment_package.valid.json
  - tests/test_demo1b_contracts.py
  - tests/test_demo1b_live_target_contract_schema.py
  - tests/test_demo1b_live_assessment_package_schema.py
  - tests/test_demo1b_review_gate_record.py
  - tests/test_demo1a_profile_boundaries.py
findings:
  critical: 2
  warning: 4
  info: 5
  total: 11
status: issues_found
---

# Phase 29: Code Review Report

**Reviewed:** 2026-09-28
**Depth:** standard
**Files Reviewed:** 10
**Status:** issues_found

## Narrative Findings (AI reviewer)

## Summary

I reviewed the Phase 29 surface (diff base `7971cd70aa`): the demo1b loader, both live schemas and
their fixtures, the three demo1b test files, the gate-record test, and the tripwire change in
`tests/test_demo1a_profile_boundaries.py`. I did not run pytest. Every behavioural claim below comes
from a read-only probe run with `./.venv/Scripts/python.exe` from the session scratchpad, which wrote
nothing into the repository.

**The live contracts, as committed, admit what was ruled and nothing more.** I found no admission
gap in the live target contract. Every object level is closed, either directly or through
`ruling_record_citation`'s own `additionalProperties: false` and `required: [path, commit]`. The
repository tuple, the commit, and the ruling path, commit and item ids are all consts. A `fixture:`
record is refused by the live package, and a `live_github_api:` record is refused by the unmodified
demo1a package. Every `$ref` resolves to the intended `$id`.

**Both Criticals are fail-opens in the guards named by `mitigate` rows T-29-08 and T-29-09.** They
are not defects in the current module, which is clean. Each guard admits exactly the thing its
threat row says it refuses, through ordinary non-adversarial syntax, and I reproduced both.

**The main Warning concerns the gate record now that it has been ruled.** Nothing pins the approved
bytes, and nothing prevents the rulings being un-recorded.

## Critical Issues

### CR-01: The T-29-08 loader guard opens demo1a schemas through a `demo1b_`-prefixed traversal name

**File:** `src/hayes_verify/demo1b_contracts.py:64-72`

**Issue:** The prefix check runs on the raw `name` string, and the containment check only
requires the resolved path to sit somewhere under `SCHEMA_DIR`. Nothing checks that the resolved
file itself is a `demo1b_` file. Reproduced with the venv interpreter:

```
LOADED demo1b_x/../demo1a_target_contract.schema.json -> https://hayes-verify.local/schemas/demo1a_target_contract.schema.json
LOADED demo1b_x/../demo1a_contract_defs.schema.json   -> https://hayes-verify.local/schemas/demo1a_contract_defs.schema.json
LOADED demo1b_x\..\demo1a_target_contract.schema.json -> (same)
```

T-29-08's threat text is "The demo1b loader opens a demo1a name or a path outside `schemas/`". The
first half of that is admitted.

The named tests do not reach this path:
- `test_the_loader_refuses_a_name_outside_the_demo1b_prefix` only tries names without a separator.
- `test_the_loader_refuses_a_name_resolving_outside_the_schema_directory` only tries a traversal
  that leaves `schemas/`.

The docstring's promise that it "never reaches demo1a other than through
`load_contract_schemas()`" does not hold for this function.

**Fix:** Refuse any name that is not a bare file name, and check the prefix on the resolved name:

```python
if Path(name).name != name or "/" in name or "\\" in name:
    raise LiveContractSchemaPathError(f"schema name is not a bare file name: {name!r}")
resolved_dir = SCHEMA_DIR.resolve()
candidate = (SCHEMA_DIR / name).resolve()
if candidate.parent != resolved_dir or not candidate.name.startswith("demo1b_"):
    raise LiveContractSchemaPathError(...)
```

Add `"demo1b_x/../demo1a_target_contract.schema.json"` to the prefix-refusal parametrization.

### CR-02: The T-29-09 AST allowlist passes `import hayes_verify.<anything>` and aliased private reaches

**File:** `tests/test_demo1b_contracts.py:79-106`

**Issue:** The `ast.Import` branch (79-83) checks only the import root. `hayes_verify` is an allowed
root, so any `import hayes_verify.<submodule>` passes, and the `hayes_verify` restriction at 89-99
applies only to `ImportFrom`. The attribute check (100-106) fires only when `node.value` is a bare
`Name` whose id is `demo1a_contracts`. A dotted reach, or an `as` alias, is therefore invisible.

`_module_import_problems` returns `[]` for each of these ordinary, non-adversarial sources:

```
from hayes_verify import demo1a_contracts
import hayes_verify.demo1a_git_reader                          -> []

import hayes_verify.demo1a_contracts
hayes_verify.demo1a_contracts._read_schema_bytes('x')          -> []

from hayes_verify import demo1a_contracts as d
d._read_schema_bytes('x')                                      -> []
```

T-29-09's threat is "reaches into demo1a privately". The guard stays green on the plainest spellings
of exactly that.

This is not the adversarial-test-code class T-28-48 accepted:
- The code being scanned is the production module.
- These import forms are ordinary Python.

The positive control `test_the_module_allowlist_check_fires_on_a_planted_import` exercises only
`from`-imports and bare-name attributes, so it cannot see this gap. The `getattr(demo1a_contracts,
"...")` form is also missed, but that one is arguably deliberate evasion.

**Fix:** In the `ast.Import` branch, report any `alias.name` whose root is `hayes_verify`. The only
permitted form is the single `from hayes_verify import demo1a_contracts`. Report any
`alias.asname` on that import, and report any `ast.Attribute` whose `attr` is not in
`ALLOWED_DEMO1A_ATTRIBUTES` when its value chain ends in `demo1a_contracts`. Add the three sources
above to `planted_sources`.

## Warnings

### WR-01: Nothing binds the recorded "Approve" rulings to the bytes that were approved

**File:** `tests/test_demo1b_review_gate_record.py:153-176, 885-892`

**Issue:** Both gate items were ruled "Approve" at `9674daa5e1` ("Do you approve ... as committed?").

No test pins the digest of either approved schema:
- `schemas/demo1b_live_target_contract.schema.json` is sha256 `c08eac6f...`.
- `schemas/demo1b_live_assessment_package.schema.json` is sha256 `376e1d37...`.

The two fixture digests in `PACKET_REQUIRED_STATEMENTS` (`5a5aebce...`, `3c8e99a0...`) are only
substring-checked against the packet text. Nothing compares them to the on-disk bytes.

As a result, a post-approval edit to either schema or either fixture leaves every Phase 29 test
green, and the record still reads "Approve". This is a named value that is never verified, which
is the class CLAUDE.md § Threat models warns about.

**Fix:** Add a test that recomputes sha256 over both schemas and both fixtures and compares each to
a pinned constant. For the fixtures, the constant is the packet's own digest. For the schemas, the
constant is the digest at the approval commit, derived through `blob_at_commit` at `9674daa5e1`
rather than typed in. Fail when either differs.

### WR-02: No monotonicity guard on the now-ruled Phase 29 record; the parser test's expected set is derived from the record under test

**File:** `tests/test_demo1b_review_gate_record.py:685-718`

**Issue:** `test_checkpoint_parser_reads_exactly_the_unruled_items_as_not_yet_ruled` builds
`expected` from `ruled_selection(text)` over the same committed text it passes to
`ruling_record_problems`. That text may be ruled or unruled. The committed-record leg therefore
proves only that the two parsers agree, not what state the record is in.

Every other committed-record test is written to pass in both states. So reverting both
`### Developer Ruling` bodies to `NOT YET RULED` stays green across all 19 tests, which un-records
a genuine ruling (CLAUDE.md § Never re-open a genuinely-performed checkpoint).

Phase 27 closed the identical gap with `_unrecorded_ruling_problems` (CR-04). Phase 29 did not
import or mirror it.

**Fix:** Add a test that calls `_unrecorded_ruling_problems` with two texts:
- the record read at `9674daa5e1` through `blob_at_commit`/`read_blob_bytes`;
- the working-tree record.

Assert the result is `[]`. Add an in-memory negative control that un-rules one item and asserts a
problem.

### WR-03: `build_registry` silently accepts duplicate `$id`s, so a `$ref` can resolve to the wrong schema

**File:** `src/hayes_verify/demo1b_contracts.py:103-111`

**Issue:** Resources are collected by `$id` with no duplicate check. I set the live target
contract's `$id` equal to `demo1a_target_contract`'s in an in-memory copy, and `build_registry`
still returned a registry without error. Which resource then wins depends on dict order.

The live target `$id` is also never pinned to its file name. Only the package's is, at
`test_demo1b_live_assessment_package_schema.py:379`.

Today a collision would surface later as an `Unresolvable` exception. However, the loader's whole
purpose is to put both namespaces into one registry, so a silent shadowing is exactly the
wrong-schema resolution this registry must not permit.

**Fix:** In `build_registry`, raise `ValueError` on a repeated `$id`. In
`load_contract_schemas`, assert
`schema["$id"] == "https://hayes-verify.local/schemas/" + name` for every demo1b name. Add a
negative control for each.

### WR-04: The live package has a shape validator only; its semantic layer is never exercised

**File:** `src/hayes_verify/demo1b_contracts.py:141-146`; `tests/test_demo1b_live_assessment_package_schema.py`

**Issue:** `live_assessment_package_errors` is shape-only. These all return `[]`:
- `per_state_counts.PASS` inflated by 5;
- `target_binding.target_id` changed to `TARGET-something-else`;
- `target_binding.target_contract_sha256` set to `"0"*64`.

demo1a pairs its schema with `package_semantic_problems` (CONTRACT-03). That function does catch
the inflated count (`PER_STATE_COUNTS_DISAGREE_WITH_RESULTS`), but no demo1b test ever runs it over
the live fixture or a live mutation, and the demo1b module exposes no semantic entry point.

A Phase 30 builder that trusts the module's public API would admit a package whose counts, target
id or embedded digest disagree with its own content. D29-06 ("no code gate") covers the marker
refusal, not this.

**Fix:** At minimum, add a test asserting
`demo1a_contracts.package_semantic_problems(live_fixture) == []`, plus one mutation per semantic
code. Either expose `live_package_semantic_problems` in `demo1b_contracts` delegating to it, or
record the omission as an `accept` row with its rationale.

## Info

### IN-01: Gate-record docstrings still describe an unruled skeleton

**File:** `tests/test_demo1b_review_gate_record.py:7-9, 645-647, 722-723`

**Issue:** These docstrings say the record "is a skeleton", that "every body is exactly
`NOT_YET_RULED_SENTINEL`", and that the asked-item test "holds vacuously". Since `9674daa5e1`, both
items are asked and ruled.

**Fix:** Update the docstrings. Do not touch the record.

### IN-02: The live marker tail admits non-ASCII whitespace and format characters

**File:** `schemas/demo1b_live_assessment_package.schema.json:289-294`

**Issue:** `live_github_api:x<U+00A0>y`, `live_github_api:x<U+2028>y` and `live_github_api:<U+200B>`
all validate. The tail class `[^ \t\r\n]` and `no_control_characters` (C0 and DEL only) do not
cover them. This is inherited verbatim from `fixture:`'s rules, as D29-04 requires, so it is not a
regression. It matters more for a live source string that Phase 30 will derive from API data.

**Fix:** Consider an ASCII-only tail (`[!-~]+`) in a later reviewed change.

### IN-03: `load_schema("demo1b_/..")` raises `PermissionError`, not `LiveContractSchemaPathError`

**File:** `src/hayes_verify/demo1b_contracts.py:68`

**Issue:** `candidate != resolved_dir` deliberately admits the directory itself, so reading it fails
with an OS error instead of the documented refusal. The CR-01 fix (`candidate.parent ==
resolved_dir`) closes this too.

### IN-04: Undeclared-key load-bearing legs skip `run_authorization` and the nested `ruling_record` objects

**File:** `tests/test_demo1b_live_target_contract_schema.py:760-767`

**Issue:** Only `()`, `repository` and `owner_approval` are parametrized. `run_authorization` is
covered by the `_open_object_problems` sweep. The `ruling_record` closure lives in the shared
demo1a def and is only asserted present, at line 741. Neither has a leg proving that removing the
closure admits the key.

**Fix:** Add `("run_authorization",)`, plus a leg that deletes `additionalProperties` from the
shared `ruling_record_citation` in the in-memory schema set.

### IN-05: The constraint-table check never validates the Constraint cell

**File:** `tests/test_demo1b_review_gate_record.py:566`

**Issue:** `_constraint_cell` is discarded. A row whose Constraint cell is empty or unrelated passes
as long as the test name and RED cite are valid.

**Fix:** At least require the cell to be non-empty.

---

_Reviewed: 2026-09-28_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
