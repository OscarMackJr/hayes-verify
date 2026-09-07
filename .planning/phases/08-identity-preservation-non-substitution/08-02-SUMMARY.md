---
phase: 08-identity-preservation-non-substitution
plan: 02
subsystem: stream_portfolio_envelope schema + stream_manifest + three stream adapters (identity map)
tags: [ident-01, three-state-presence, schema-1.1.0, manifest-cross-check, non-substitution]
dependency-graph:
  requires:
    - "08-01: CR-01 closed in stream_adapter_cpp3.py -- declared_fields derives review_git_blob_oid
       presence from primary_record by membership, so this plan's evidence identity binding to
       that same field does not inherit a fail-open arm"
  provides:
    - "identity field on the portfolio envelope schema (1.0.0 -> 1.1.0): 12-entry root required
       list, identity_entry $def with label/declared_by/field_path/presence/value, RESOLVED-to-
       five-entries coupling, NOT_DECLARED/DECLARED_NULL null-smuggling refusal"
    - "IDENTITY_SOURCES Final constant on all three adapters: five (label, artifact_path,
       field_path) pairs per stream, cross-checked against schemas/stream_manifest.json's own
       per-stream identity block by a dedicated test observed failing on an induced divergence"
    - "Live per-stream presence classes: 8 DECLARED, 1 DECLARED_NULL, 6 NOT_DECLARED across the
       three streams -- all three of D8-05's states carry real coverage"
  affects:
    - "08-03/08-04 (D8-03's independent-re-read byte comparison, D8-06's runtime provenance
       binding): both build directly on IDENTITY_SOURCES and the identity field this plan ships"
tech-stack:
  added: []
  patterns:
    - "_classify_identity_presence: thin wrapper over the shipped _walk_dotted_field producing
       D8-05's three-state classification (DECLARED / DECLARED_NULL / NOT_DECLARED), duplicated
       per adapter file following the existing _walk_dotted_field duplication convention"
    - "All-or-nothing identity list construction: an unreadable artifact abandons the whole
       five-entry list (identity = []) rather than partially populating it, so an unreadable
       artifact can never masquerade as a stream that structurally declares fewer identity kinds"
    - "A NOT_DECLARED entry nulls declared_by/field_path regardless of why it resolved NOT_DECLARED
       -- whether IDENTITY_SOURCES names no field_path at all, or a real record unexpectedly lacks
       a field IDENTITY_SOURCES does name. Both cases produce identical schema-valid output; the
       schema's identity_entry allOf (Task 1) enforces this uniformly by presence, not by why"
key-files:
  created: []
  modified:
    - schemas/stream_portfolio_envelope.schema.json
    - schemas/stream_manifest.json
    - src/hayes_verify/stream_adapter_aa4.py
    - src/hayes_verify/stream_adapter_ruby.py
    - src/hayes_verify/stream_adapter_cpp3.py
    - tests/test_stream_portfolio_envelope_schema.py
    - tests/test_stream_adapter_aa4.py
    - tests/test_stream_adapter_ruby.py
    - tests/test_stream_adapter_cpp3.py
decisions:
  - "Rule 1 bugfix (found running Task 2's own verify command): when IDENTITY_SOURCES names a
     field_path but the parsed record unexpectedly lacks that key, _classify_identity_presence
     correctly resolves NOT_DECLARED, but the identity-list construction was still stamping
     declared_by/field_path to the intended binding -- violating Task 1's own identity_entry
     schema constraint that a NOT_DECLARED entry must never carry declared_by or field_path
     (T-8-07). Fixed by nulling both whenever presence resolves NOT_DECLARED, regardless of
     whether IDENTITY_SOURCES itself declared no field_path (structural) or the classifier
     discovered the field missing at read time (measured-absent). Applied identically across all
     three adapters."
requirements-completed: []
metrics:
  duration: ~90min
  completed: 2026-09-02
---

# Phase 8 Plan 02: Per-stream identity map on the portfolio envelope Summary

`identity` is now a required field on every portfolio envelope (schema `1.0.0` -> `1.1.0`): five
labeled entries per RESOLVED stream (target, authorization, reviewer, evidence, certification),
each in one of exactly three presence states (`DECLARED` / `DECLARED_NULL` / `NOT_DECLARED`),
bound to per-stream `(artifact_path, field_path)` pairs that are declared twice -- once as a
`Final` adapter constant, once in `schemas/stream_manifest.json` -- and cross-checked against each
other by a dedicated test observed failing on an induced divergence before being trusted.

## What Was Built

**Task 1** edited `schemas/stream_portfolio_envelope.schema.json`: `schema_version` const moved
`1.0.0` -> `1.1.0`; `identity` joined the root `required` list (12 entries) and root `properties`
as an array of the new `identity_entry` `$def` (`label`/`declared_by`/`field_path`/`presence`/
`value`, `additionalProperties: false`); a fourth root `allOf` clause pins `identity` to exactly
five entries when `read_state` is `RESOLVED`; and `identity_entry`'s own `allOf` refuses a
`NOT_DECLARED` or `DECLARED_NULL` entry from smuggling a non-null `value`, and refuses a
`NOT_DECLARED` entry from smuggling a non-null `declared_by`/`field_path`. The schema's
`description` was extended with the 1.1.0 compatibility statement the plan specifies, naming plan
`08-02` and stating that no `1.0.0` envelope instance can exist anywhere in this tree.
`tests/test_stream_portfolio_envelope_schema.py` moved both inline `"schema_version": "1.0.0"`
fixture literals to `"1.1.0"`, added an `_identity()` fixture builder (one representative of each
of the three presence states), and added eight negative controls plus one positive control (a
`BLOCKED` record with `identity: []` still validates) -- 9 -> 18 tests in that file.

**Task 2** declared a per-stream `identity` block in `schemas/stream_manifest.json` (fifteen pairs:
five labels times three streams, `null`/`null` where a stream declares no such kind) and an
`IDENTITY_SOURCES: Final[tuple[tuple[str, str | None, str | None], ...]]` constant on all three
adapters, each a five-entry `(label, artifact_path, field_path)` tuple in fixed label order,
populated from this plan's own `<identity_bindings>` table. Each adapter also gained
`_classify_identity_presence` (a thin wrapper over the shipped `_walk_dotted_field`) and identity-
list construction inserted immediately after each adapter's `stream_recorded_state` loop, wired
into both of that module's return sites (`build_*_stream_envelope`'s normal path and
`_blocked_provider_unavailable_envelope`, which now emits `"identity": []`). `SCHEMA_VERSION` was
bumped `1.0.0` -> `1.1.0` on all three adapters (implied by Task 1's schema edit, not spelled out
as its own numbered action item in the plan text, but required for the envelopes these adapters
build to validate). No new `PORT_` reason code was introduced.

A real bug surfaced running Task 2's own verify command (see § Deviations) and was fixed before
the task was considered complete.

**Task 3** added `test_the_identity_sources_match_the_manifest_identity_block` to all three
adapter test files: asserts the manifest's `identity` block key order equals the fixed five-label
order, the adapter's `IDENTITY_SOURCES` label order matches, every `(artifact_path, field_path)`
pair matches by equality, a binding is never half-null, and every non-null `artifact_path` is a
member of that adapter's own `ARTIFACT_PATHS`. The CPP3 test asserts only the reviewer field's
*path* (`review_authorization.approver`), never its value, per this plan's personal-identifier
rule.

## Live Presence-Class Output (Task 2's acceptance criterion)

```
aa4:   target=DECLARED, authorization=DECLARED, reviewer=DECLARED_NULL,
       evidence=NOT_DECLARED, certification=DECLARED
ruby:  target=NOT_DECLARED, authorization=NOT_DECLARED, reviewer=NOT_DECLARED,
       evidence=DECLARED, certification=DECLARED
cpp3:  target=NOT_DECLARED, authorization=DECLARED, reviewer=DECLARED,
       evidence=DECLARED, certification=NOT_DECLARED
```

All three envelopes read `RESOLVED` with exactly 5 identity entries, matching the plan's measured
binding table exactly. Totals: 8 `DECLARED`, 1 `DECLARED_NULL`, 6 `NOT_DECLARED` -- all three of
D8-05's states carry live coverage.

## Non-Vacuity Observation (Task 3's required demonstration)

Mutated `schemas/stream_manifest.json`'s `cpp3.identity.evidence.field_path` from
`"review_git_blob_oid"` to a synthetic offender string. `tests/test_stream_adapter_cpp3.py -k
identity -x` failed immediately on the `field_path` equality assertion:

```
AssertionError: assert 'mutated_fiel...vacuity_check' == 'review_git_blob_oid'
  - review_git_blob_oid
  + mutated_field_path_for_non_vacuity_check
```

Restored via `git checkout -- schemas/stream_manifest.json`; `git diff --quiet -- schemas/
stream_manifest.json` confirmed clean against the Task 2 committed state before proceeding.

## Verification Performed

**Task 1:** `tests/test_stream_portfolio_envelope_schema.py -x -q` -> 18 passed (9 -> 18, +9).
`grep -c '"1.0.0"' schemas/stream_portfolio_envelope.schema.json` -> 0. Schema `required` length
12, `schema_version` const `1.1.0`, `identity_entry.presence` enum sorted
`['DECLARED', 'DECLARED_NULL', 'NOT_DECLARED']`. Root `allOf` length 4. Description contains both
`1.1.0` and `08-02`. `ruff check tests/test_stream_portfolio_envelope_schema.py` -> all checks
passed.

*Measured discrepancy, not a defect:* the plan's literal acceptance command
`grep -c '1.0.0' tests/test_stream_portfolio_envelope_schema.py` returns `2`, not `0` as the plan
states. Both matches are false positives from the unescaped regex (`.` matches any character)
against unrelated pinned commit-hash literals (`c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b`,
`b51c050f639b1c8dfe9440296021b928f6f8aec6`) that happen to contain a `1`-anychar-`0`-anychar-`0`
substring. A literal (escaped) search for `1\.0\.0` in that file returns zero matches. No
`schema_version: "1.0.0"` literal remains anywhere in the file.

**Task 2:** `tests/test_stream_adapter_aa4.py tests/test_stream_adapter_ruby.py
tests/test_stream_adapter_cpp3.py tests/test_stream_portfolio_reader.py
tests/test_stream_portfolio_envelope_schema.py -q` -> 99 passed (first run: 5 failed on the
declared_by-nulling bug described in § Deviations; second run after the fix: 99 passed, 0 failed).
`grep -c IDENTITY_SOURCES` on all three adapters -> nonzero for each. `git diff --quiet --
pyproject.toml src/hayes_verify/contracts.py` -> exits 0. `ruff check` on all three adapters ->
all checks passed. No `PORT_..._: Final[str] =` declaration line appears among added lines in any
adapter (confirmed by `git diff -U0` filtered to added `PORT_` matches -- the only hits are
existing-code comment references, not new declarations). `tests/test_stream_phase_governance.py
-q` -> 11 passed (T-7-18 approver sweep and interpreter-binding gate both green over the enlarged
surface).

**Task 3:** `tests/test_stream_adapter_{aa4,ruby,cpp3}.py -k identity -q` -> 3 passed. Each file
contains exactly one `test_the_identity_sources_match_the_manifest_identity_block`. Wave-boundary
sweep (`test_stream_portfolio_reader.py test_stream_phase_governance.py
test_aa4_suite_structural_map.py test_aa4_suite_lint.py test_aa4_suite_offline.py
test_aa4_suite_credential_sweep.py -q`) -> 108 passed. `ruff check` on the three adapter test
files -> all checks passed.

**Full suite, before this plan (measured at 08-01 close):** 947 passed, 0 failed.
**Full suite, after this plan:** **959 passed, 0 failed**, 223.71s -- exactly 947 + 12 (Task 1's
9 fixture controls + Task 3's 3 cross-check tests), nothing else regressed.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] NOT_DECLARED entries were smuggling declared_by/field_path when a field
IDENTITY_SOURCES expects turned out absent from the real parsed record**
- **Found during:** Task 2, first run of its own verify command
- **Issue:** `_classify_identity_presence` correctly classified an absent-but-expected field as
  `NOT_DECLARED`, but the identity-list construction always set `declared_by`/`field_path` to the
  `IDENTITY_SOURCES` tuple's own values regardless of the classifier's result -- literal-shaped
  per the plan's action-item 4 text, but this violates the `identity_entry` schema's own
  `NOT_DECLARED` clause (Task 1, T-8-07), which requires both fields null whenever `presence` is
  `NOT_DECLARED`. This tripped 5 tests: four synthetic AA4 fixture tests whose minimal snapshots
  omit `target_id`/`authorization_id` (fields legitimately absent from those specific synthetic
  records, though present in the real pinned artifact), and CPP3's own `test_a_record_that_no_
  longer_declares_review_git_blob_oid_diverges` (08-01's CR-01 regression test, which deletes
  `review_git_blob_oid` from the parsed record precisely to exercise the divergence code -- the
  same deletion now also legitimately makes the evidence identity entry `NOT_DECLARED`).
- **Fix:** `declared_by`/`field_path` are now set to `None` whenever the classifier's returned
  `presence` is `NOT_DECLARED`, regardless of whether `IDENTITY_SOURCES` itself names no field at
  all (structural) or the classifier discovered the named field missing at read time
  (measured-absent). Both cases produce identical, schema-valid output -- consistent with D8-05's
  own framing that presence state is what the schema constrains, not the reason a value resolved
  that way.
- **Files modified:** `src/hayes_verify/stream_adapter_aa4.py`,
  `src/hayes_verify/stream_adapter_ruby.py`, `src/hayes_verify/stream_adapter_cpp3.py`
- **Commit:** `ed7c641201` (folded into Task 2's commit, since it is a fix to code introduced in
  this same task and discovered while turning that task's own verify command green)

No other deviations. The schema, manifest, and adapter edits otherwise match the plan's action
text.

## Threat Model Resolution

| Threat ID | Disposition | Verified |
|---|---|---|
| T-8-06 | mitigate | Task 2's acceptance run (schema + all three adapters + reader together) passed 99/99; each adapter test already ends in `_validator().validate(envelope)` |
| T-8-07 | mitigate | `identity_entry`'s two `allOf` clauses (Task 1), driven by `test_a_not_declared_identity_entry_with_a_non_null_value_is_rejected` and `test_a_not_declared_identity_entry_with_a_non_null_declared_by_is_rejected`, both observed raising `ValidationError` -- and, per the Rule 1 fix above, now genuinely enforced against a real runtime-discovered NOT_DECLARED case, not only the synthetic fixture case |
| T-8-08 | mitigate | Task 2's all-or-nothing rule (unreadable artifact -> `identity = []`) plus the root `allOf`'s `minItems: 5, maxItems: 5` clause (Task 1), driven by `test_a_resolved_record_carrying_four_identity_entries_is_rejected` / `..._six_identity_entries_is_rejected` |
| T-8-09 | mitigate | `tests/test_stream_adapter_{aa4,ruby,cpp3}.py::test_the_identity_sources_match_the_manifest_identity_block` (Task 3), observed failing against an induced manifest divergence (§ Non-Vacuity Observation above) before being trusted |
| T-8-10 | mitigate | `tests/test_stream_phase_governance.py::test_no_phase_seven_file_carries_the_cpp3_approver_identifier` re-run as a named acceptance criterion in Tasks 2 and 3, both green; CPP3's own identity cross-check test asserts field paths only, never the reviewer field's value |
| T-8-11 | mitigate | No new `PORT_` reason code was added in this plan (confirmed via `git diff -U0` filtered to `PORT_[A-Z]` on added lines -- only pre-existing-code comment references appear, no `Final[str] =` declaration) |
| T-8-12 | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0 in both Task 2 and Task 3; no `git clean`/`reset`/`stash`/`checkout --` (blanket) was run; the one scoped `git checkout -- schemas/stream_manifest.json` in Task 3's non-vacuity demonstration restores a file this plan itself modified, per the plan's own explicit instruction |
| T-8-13 | mitigate | Every command in this plan used `./.venv/Scripts/python.exe`; `tests/test_stream_phase_governance.py`'s interpreter-binding gate re-run green in Tasks 2 and 3 |
| T-8-14 | accept | Nothing in this plan aggregates across streams; `read_all_streams` still returns a tuple of three envelopes, each independently built |
| T-8-SC | accept | No package installed; `pyproject.toml` byte-unchanged per T-8-12's check |

## Self-Check: PASSED

- `schemas/stream_portfolio_envelope.schema.json` -- FOUND
- `schemas/stream_manifest.json` -- FOUND
- `src/hayes_verify/stream_adapter_aa4.py` -- FOUND
- `src/hayes_verify/stream_adapter_ruby.py` -- FOUND
- `src/hayes_verify/stream_adapter_cpp3.py` -- FOUND
- `tests/test_stream_portfolio_envelope_schema.py` -- FOUND
- `tests/test_stream_adapter_aa4.py` -- FOUND
- `tests/test_stream_adapter_ruby.py` -- FOUND
- `tests/test_stream_adapter_cpp3.py` -- FOUND
- Commit `6df9236fc8` (Task 1) -- FOUND in `git log --oneline --all`
- Commit `ed7c641201` (Task 2) -- FOUND in `git log --oneline --all`
- Commit `7535e269b7` (Task 3) -- FOUND in `git log --oneline --all`
