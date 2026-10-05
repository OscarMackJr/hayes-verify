---
phase: 34-per-control-evidence-design-w1-request-blocking-design-rulin
reviewed: 2026-10-05T00:00:00Z
depth: standard
files_reviewed: 18
files_reviewed_list:
  - src/hayes_verify/demo3_support_derivation.py
  - tests/demo3_counts_builder.py
  - tests/demo3_design_builder.py
  - tests/demo3_design_gate.py
  - tests/demo3_design_row_specs.py
  - tests/demo3_field_measurement.py
  - tests/demo3_ruling_builder.py
  - tests/demo3_schema_checks.py
  - tests/demo3_w1_builder.py
  - tests/test_demo1a_profile_boundaries.py
  - tests/test_demo3_design_gate.py
  - tests/test_demo3_design_record.py
  - tests/test_demo3_design_ruling_record.py
  - tests/test_demo3_expected_counts.py
  - tests/test_demo3_field_measurement.py
  - tests/test_demo3_support_derivation.py
  - tests/test_demo3_w1_reach.py
  - tests/test_demo3_w1_request.py
findings:
  critical: 0
  warning: 7
  info: 6
  total: 13
status: issues_found
---

# Phase 34: Code Review Report

**Reviewed:** 2026-10-05
**Depth:** standard
**Files Reviewed:** 18 (profile-boundaries file limited to the Phase 34 hunk)
**Status:** issues_found

## Summary

No Critical finding. The derivation module is genuinely pure (imports `__future__` and `typing`
only, and `test_demo3_derivation_imports_only_allowlist` enforces it). `NOT_RULED` is in no
enabling set, and `test_not_ruled_resolves_conservatively` runs all 3^7 rulings with a planted
mutant. The profile-boundaries hunk is consistent (44 to 45, module listed in the pre-registered
set). All writers emit LF-only bytes, and no test file mutates a committed artifact.

The defects are fail-open or self-referential checks in the gate and ruling helpers, one
validation gap in `derive`, and several binding tests that read the bound value from the record
under test. None of them is exercised by the committed (ruled) record today, which is why no
test is red.

## Warnings

### CR34-01: `derive` treats an UNSUPPORTED_REASON row with an empty `code` as fixture-evaluable

**File:** `src/hayes_verify/demo3_support_derivation.py:145,214-215,226`
**Issue:** `_row_problems` accepts any `str` for `proposal.code`, including `""`. In `derive`,
`fixture_block = proposal["code"] if unsupported else None` is then `or`-ed with
`_blocking_reason(...)`. An empty code is falsy, so an unsupported row with `code == ""` falls
through to the fork check. Such a row depends only on `NO_CRITERION_OUTCOME` (non-gating) and
possibly `EMS_ACQUISITION`, so it can come out `fixture_evaluable True`. The live branch at line
226 does the same (`live_block = proposal["code"]`, then `if live_block`). The function documents
that it refuses malformed rows, yet `test_derive_refuses_malformed_input` never tries an empty or
ill-formed proposal code. `_code_is_well_formed` is applied only to applicability records, never
to proposal codes.
**Fix:**
```python
if kind == _UNSUPPORTED_KIND:
    code = proposal.get("code")
    if not (isinstance(code, str) and _code_is_well_formed(code)):
        raise DerivationInputError(f"{control_id}: proposal.code absent or malformed")
```
Add `""` and `"lower"` proposal codes to the refusal test. In `derive`, branch on
`unsupported` rather than on the truthiness of the code.

### CR34-02: A malformed ruled body is silently downgraded instead of refused

**File:** `tests/demo3_design_gate.py:616-631,682-693,696-703,706-732`; `tests/demo3_ruling_builder.py:64-102`
**Issue:** The `CheckpointMalformedError` path is only reachable through `asked_item_problems`,
and that function does `if selected is None: continue` (line 722). `ruled_selection` returns
`None` for any body that is not the sentinel but fails to parse. Examples are a typo in the
`**Option selected (verbatim):**` line, two option lines, or a body with the quotes missing. Such
an item is therefore reported as no problem, `checkpoint_state` says PERFORMED (the body is not
the sentinel), and `_item_entry` records it as `ASKED_UNANSWERED` or `NOT_ASKED` with
`NOT_RULED`. A developer ruling is dropped with no error, contradicting the builder docstring.
Three related silent drops:
- `_NOTES_LINE_RE` (258) forbids `"` inside the notes. A note containing a quote on an offered
  option makes `free_text_notes` return `None`, which `_item_entry` records as `"none"` (83).
  The developer's verbatim text is lost.
- `_item_blocks` (624-625) silently discards any item whose heading appears more than once. A
  duplicated or mis-typed heading makes its ruling vanish into `NOT_ASKED`.
- The real checkpoint file is never passed to `ruling_record_problems` in these tests (only
  synthetic variants are), so structural completeness of the committed record rests on the same
  helpers the builder uses.

The direction is fail-safe (`NOT_RULED` never admits a control), but it breaks the "transcribed
verbatim, malformed refused" contract.
**Fix:** In `asked_item_problems`, when `bodies[item]` is not the sentinel and `selections[item]
is None`, append `f"{item}: ruled body does not parse"`. Report items whose heading count is not
exactly 1. Let notes hold any single-line text (parse after the fixed prefix, no `"`-exclusion).
Add a negative control for each case.

### CR34-03: The agent-conclusion scan does not cover most of an item section

**File:** `tests/demo3_design_gate.py:586-606`; `tests/test_demo3_design_gate.py:267-284`
**Issue:** `agent_authored_checkpoint_text` keeps only the header, `## ` headings, and
`**Presented in:**` lines. After the first item heading every other line is dropped. That
includes any agent prose placed between the `Presented in` line and the ruling heading, and
anything appended after a ruling body. In the last item that is end-of-file text.
`test_review_packet_carries_no_agent_conclusion` therefore cannot see a "we recommend ..."
paragraph inside an item. No other test constrains the non-header lines of an item section to
the skeleton shape: `test_checkpoint_record_shape_unruled_and_ruled` compares only
`checkpoint_header`. This is the "a refusal that passes vacuously" shape the phase set out to
prevent, and it also leaves a gap where agent text could pose as developer text inside a ruling
body.
**Fix:** Add a structural test that every item section outside `### Developer Ruling` consists
exactly of the skeleton's lines, with Question and Options lines either `NOT YET ASKED` or equal
to the pinned text. Require each ruling body to consist only of the three grammar lines (option,
notes, provenance). Add a planted-sentence negative control for an item section and for text
appended after the last ruling.

### CR34-04: Ruling-commit and ruling-record bindings are read from the record under test

**File:** `tests/test_demo3_design_ruling_record.py:87-109,205-219`; `tests/test_demo3_expected_counts.py:76-93`
**Issue:** `PINNED_DIGEST` (design record) and `PACKET_COMMIT_K` are pinned as literals, but the
ruling commit and `sha256_at_ruling_commit` are not. Every test takes `ruling` from
`record["checkpoint"]["ruling_commit"]`. It checks that the commit is an ancestor of HEAD, has
one parent, and changed only the checkpoint path, then rebuilds from that same commit. Re-running
`write_outputs` with a different qualifying commit (for example a later single-file amendment to
the checkpoint) regenerates the ruling record, and the counts record binds to the ruling record's
file digest, which is also computed from the file. All tests stay green. Nothing pins the digest
of `DESIGN_RULING_RECORD.json` or `EXPECTED_COUNTS.json`. The `drifted` blocks (ruling test
106-109, counts test 91-93) assert `raw != canonical_text(deepcopy-with-flipped-digest)`, which
is always true and proves nothing about binding.
**Fix:** Pin `RULING_COMMIT` and the checkpoint blob digest as literals, as is done for
`PACKET_COMMIT_K`. Optionally pin the sha256 of `DESIGN_RULING_RECORD.json` and
`EXPECTED_COUNTS.json`. Replace the tautological drift assertions with a rebuild from a
different commit or digest that must disagree with the committed bytes.

### CR34-05: "v5.0 adds no network-capable import" is asserted to the developer without an enforcing check

**File:** `tests/demo3_design_gate.py:234-236,324`; `tests/test_demo3_w1_request.py:247-252`
**Issue:** `NETWORK_STATEMENT` is rendered into the review packet as a measured fact. The only
checks are the allowlist test on the derivation module and `_network_import_problems` applied to
`demo3_w1_builder.py` alone. It scans direct imports only. The other builders (design, counts,
ruling, field-measurement, gate) are not scanned, and the transitive closure of
`demo3_field_measurement` (which imports `demo1b_sealed_package`, the git reader and `yaml`) is
not examined. This is the CLAUDE.md "prose asserting a control" pattern. Further,
`test_demo3_design_gate.py` itself imports `subprocess`, which `FORBIDDEN_IMPORT_HEADS` lists.
**Fix:** Extend the test to `tests/demo3_*.py` plus the derivation module, with a documented
exception list for the test files. Alternatively, reword `NETWORK_STATEMENT` to state only what
is enforced and name the test that enforces it.

### CR34-06: Builders stamp the frozen digest constant without verifying the file they loaded

**File:** `tests/demo3_counts_builder.py:140-154`; `tests/demo3_ruling_builder.py:152-163`
**Issue:** `build_inputs` passes `g.FROZEN_DESIGN_RECORD_SHA256` as `design_record_sha256` while
`design_record` is `g.load_design_record()`. `build_from_commits` does the same. If the record
file differs from the constant, the counts are derived from the changed record and labelled with
the old digest. The "bound to a different design record" check compares the ruling record's
digest to the same constant, so it cannot notice. The tests do assert `g.file_sha256() ==
FROZEN`, but only after the fact, and `write_outputs` can already have been run.
**Fix:** In both builders, compute `file_sha256()` of the loaded bytes and raise if it differs
from the constant before building.

### CR34-07: No independent oracle for the derived counts

**File:** `tests/test_demo3_expected_counts.py:96-104,178-189`; `tests/test_demo3_support_derivation.py:140-180`
**Issue:** The committed expected counts are compared to a rebuild by the same `derive`, and
`test_live_reachable_comes_from_the_real_resolution` compares `derive` to `derive`. The
derivation suite pins reason-code sets, conservatism and live movement. It never pins the
fixture-evaluable count under the permissive ruling (17 appears only inside a packet-line
literal) or, say, that every UNSUPPORTED_REASON row is not fixture-evaluable under every
ruling. A logic regression in the code-precedence branch (see CR34-01) would be mirrored into
the counts, the packet and the schema together.
**Fix:** Add hand-derived expected values to `test_demo3_support_derivation.py`. Under
`PERMISSIVE` with applicable records: the fixture count equals the number of CRITERION rows, and
every UNSUPPORTED row is False with its code as reason. Under every ruling no UNSUPPORTED row is
ever True.

## Info

### CR34-08: Tautological assertions that cannot fail

**File:** `tests/test_demo3_expected_counts.py:261,175`; `tests/test_demo3_w1_request.py:128-132`; `tests/test_demo3_design_ruling_record.py:105-109`
**Issue:** `assert widened != schema` follows a deepcopy plus append, so it is always true.
`Draft202012Validator(cb.build_counts_schema(planted)).is_valid(planted)` validates a record
against a schema generated from itself. The `drifted ... != ...` asserts compare a mutated copy
to the original. Each reads as a check but exercises nothing.
**Fix:** Delete them or turn them into real negative controls: validate `planted` against the
committed schema and expect a rejection, and validate `widened` expecting acceptance followed by
the equality test failing.

### CR34-09: Generated closed schemas are fitted to the record under test, and the counts schema ties nothing to `fork_id`

**File:** `tests/demo3_counts_builder.py:204-207,251,262-272`; `tests/demo3_design_builder.py:409-419,444-445,452-454`
**Issue:** Reason, evidence-class, slot-id and control-name enums are generated from the record
being validated, which the code comment concedes. In the counts schema, `fork_value` is the
union of all admitted values and `blocked_work` is any of the seven texts, so
`{"fork_id": "SEAM", "fork_value": "CTRL_033_NARROWER_CLAIM"}` validates. The ruling schema
ties values per fork through `prefixItems`, but the counts schema does not. `ruled_forks` and
`open_forks` can also overlap or be incomplete.
**Fix:** Use a per-fork `oneOf` (or `if`/`then`) in the counts schema. Pin the reason sets from
`derive`'s fixed reason vocabulary, not from the record.

### CR34-10: Tests shell out to bare `git` where the repo uses a pure-Python git reader

**File:** `tests/test_demo3_design_gate.py:17,302-308`
**Issue:** `subprocess.run(["git", "cat-file", ...])` resolves `git` from `PATH`, which is
inconsistent with the phase's own `reader.read_blob_bytes`/`blob_at_commit` approach and with
the `subprocess` ban applied to the builders (CR34-05).
**Fix:** Use `rb.blob_bytes_at(m.REPO_ROOT HEAD, ...)` or `reader.read_blob_bytes`, and drop the
`subprocess` import.

### CR34-11: Writers overwrite committed artifacts in place with no guard

**File:** `tests/demo3_design_builder.py:525-538`; `tests/demo3_field_measurement.py:248-257`; `tests/demo3_counts_builder.py:410-415`; `tests/demo3_ruling_builder.py:254-258`; `tests/demo3_w1_builder.py:327-332`
**Issue:** `write_*` functions rewrite the frozen design record, measurement, ruling record and
counts directly with `write_bytes`. They are non-atomic (a failure after the record write leaves
schema and view stale) and, for the design record, silently replace the file whose digest is
frozen. The digest test catches it later, only if the suite is run.
**Fix:** Build all outputs in memory first, then write. For the frozen design record, refuse to
overwrite when the existing digest equals the frozen constant, unless an explicit flag is passed.

### CR34-12: Edge cases in the shared checks

**File:** `tests/demo3_schema_checks.py:205-209`; `tests/demo3_w1_builder.py:94-101,306-311`; `src/hayes_verify/demo3_support_derivation.py:202-208`
**Issue:**
- `_measured_basis_problems` compares `node["maxLength"] < longest` where `longest` is `None`
  if the field lacks `max_length`, so a `TypeError` is raised instead of a problem string.
- The `\s*+` possessive quantifiers in `HAYES_EMS_VALUE_PATTERNS` need Python 3.11+, and an
  older interpreter raises `re.error` rather than failing the sweep. The `docs/demo3/*` glob is
  non-recursive, so subdirectories would not be swept. The sweep is text-only and key-specific
  (JSON form), so a YAML `not_applicable_rule: x` is not matched.
- `derive([], ..., [])` returns a zero-total result without refusal. Only tests assert 21.
**Fix:** Guard `None` bounds, use `docs/demo3/**/*` and add a YAML-form pattern, and assert the
row count in `build_expected_counts`.

### CR34-13: Minor style and duplication

**File:** `tests/test_demo3_support_derivation.py:34`; `tests/demo3_counts_builder.py:142,161`; `tests/demo3_design_builder.py:59-67`
**Issue:** `REFUSING_CODE ="..."` (missing space, ruff E225). `json` and `hashlib` are imported
inside functions, with `RULING_PATH` defined after its first use. `FORK_IDS` is duplicated in
the design builder and the derivation module (an equality test guards the copy, but one source
would be simpler). The `PREFERENCE_RE` carve-out `prefer(?!ence\.)` exempts any sentence
containing "preference." from the preference scan.
**Fix:** Move the imports and constant to module scope, import `FORK_IDS` from the derivation
module, and anchor the carve-out to the exact "No option carries a preference." sentence.

---

_Reviewed: 2026-10-05_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
