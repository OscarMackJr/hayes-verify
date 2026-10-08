---
status: issues_found
reviewed_commit: ecb91f5a7484531ad6a40ac82d76885c0e246d0d
critical: 0
warning: 4
info: 4
scope: files added after K3 (36-09, 36-10, 36-11 and the R36-E11 repair); src unchanged since K3
---

# Phase 36 phase-close code review

**Provenance.** The reviewer (gsd-code-reviewer, read-only, no pytest, nothing in the repository
written) returned its report as its final message; the orchestrator saved it here from that message,
condensing prose but keeping every finding, figure and table row. Earlier reviews of the source:
`36-REVIEW-PREGATE.md` (K), `36-REVIEW-PREGATE-2.md` (K2), `36-REVIEW-PREGATE-3.md` (K3, clean).
`git diff --quiet 1e27cfa3ee HEAD -- src` exits 0, so the three `demo3_*` modules were not re-reviewed.

Files reviewed: `tests/demo3_criteria_builder.py`, `docs/demo3/CRITERIA_RULING_RECORD.json` and
`.schema.json`, `tests/test_demo3_criteria_ruling_record.py` (36-09);
`tests/test_demo3_ruled_criteria_regime.py` (36-10); the R36-E11 repair in
`tests/test_demo3_pregate_refusals.py`; `tests/demo3_post_criteria_builder.py`,
`docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json`, `.schema.json`, `.md`,
`tests/test_demo3_expected_counts_post_criteria.py` (36-11).

## Headline

- The ruling-to-criteria transcription is correct for all 25 items; a rebuild from the blob at R
  equals the committed JSON byte for byte.
- The post-criteria counts (16 of 21 fixture-evaluable, 0 of 21 live-reachable) are correct and were
  reproduced independently.
- No Critical. Four Warnings: one silent-default path in the builder, two schema-strength gaps, and
  the hygiene coverage gap. All are in test-side helpers, schemas or tests; none is in `src`.

## Findings

### CR36-W1 (Warning): an offered option carrying free-text notes is built as a clean ruling

`tests/demo3_criteria_builder.py:76-87` (`_item_entry`). The checkpoint's rule is that a condition is
recorded as `Other` and free text is never mapped onto an option; the builder neither refuses nor
flags a record that breaks this, and `asked_item_problems` does not report it. Reproduced:
`ruled_variant(raw_at_R, {'CRITERION_010': 'Admit as proposed'}, {'CRITERION_010': 'only if X'})` fed
to `build_criteria_record` is BUILT with decision ADMITTED and no open item; the note survives only in
`free_text_notes_verbatim`. A fail-open on a malformed record. The real record is unaffected: all 25
notes are `none`. Fix, described: raise `CheckpointMalformedError` (or route to NOT_RULED and list it
open) when the selection is not `Other` and notes are present; add a negative test.

### CR36-W2 (Warning): the criteria-ruling schema validates a ruled value with no ask or selection provenance

`tests/demo3_criteria_builder.py:175-201` (`_item_schema`). The item schema constrains each field
independently, with no coupling between `selection_kind` and the other fields. Reproduced, each
validates: an item with `selection_kind=NOT_ASKED`, an unasked question and `ruled_value='ADMITTED'`;
`NOT_RULING_NOW` beside a selected "Admit as proposed"; `ruled_value='NOT_ADMITTED'` beside the
selection "Admit as proposed"; a `criteria` decision that contradicts its item; an item listed both
open and ruled. All are caught only by the rebuild-equality in
`test_criteria_record_binds_to_the_ruling_commit`. Fix, described: per-item if/then coupling, or state
that cross-field consistency is enforced by rebuild and add a test naming that.

### CR36-W3 (Warning): the post-criteria counts schema constrains shape only

`tests/demo3_post_criteria_builder.py:200-284`. `controls[].control_id` is a free pattern (no 21-id
enum, uniqueness or order); `fixture_evaluable.value` is not coupled to its reason; counts are not
constrained against the controls. Reproduced, each validates: a duplicated control id;
`fixture_evaluable_count` 5; a control with `value: false` and reason
`FIXTURE_EVALUABLE_UNDER_RULING`; a `ruling_commit` of forty zeros. The reason enums are built from
the record itself. All are caught only by the byte-rebuild test. Fix, described: a 21-id ordered
enum, value/reason coupling, and reason enums taken from the derivation's constants.

### CR36-W4 (Warning): the hygiene sweeps do not cover the files 36-07, 36-09, 36-10 and 36-11 added

`tests/test_demo3_layer_hygiene.py:27-64`. The discovery-token and bare-word sweeps cover 21 files;
the Hayes-EMS value sweep covers 4. Not covered by any of the three sweeps (7 under `tests/`, 5 under
`docs/demo3/`): `tests/demo3_criteria_gate.py`, `tests/demo3_criteria_builder.py`,
`tests/demo3_post_criteria_builder.py`, `tests/test_demo3_criteria_gate.py`,
`tests/test_demo3_criteria_ruling_record.py`, `tests/test_demo3_ruled_criteria_regime.py`,
`tests/test_demo3_expected_counts_post_criteria.py`, `docs/demo3/CRITERIA_RULING_RECORD.json`,
`docs/demo3/CRITERIA_RULING_RECORD.schema.json`, `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json`,
`.schema.json` and `.md`. The reviewer ran the sweeps' own predicates over these 12 files: 0
discovery-token hits, 0 Hayes-EMS-value hits, 1 bare-word hit at
`tests/test_demo3_expected_counts_post_criteria.py:290` (a test-control string literal inside an
assertion; the other new tests build the word from fragments). The D36-07 synthetic-value sweep
covers `src` and `CRITERIA_RULING_RECORD.json` only; the reviewer ran its six patterns over every
file in `docs/demo3/`: 0 hits. Fix, described: add the 12 files to the hygiene lists, build the word
at line 290 from fragments, and update the pinned counts.

### Info

- **CR36-I1:** `_control_of` in the post-criteria builder matches only `CRITERION_NNN`, so a value
  item in `open_items` would carry an empty control id. Latent (`open_items` is empty); read from
  code, not reproduced.
- **CR36-I2:** the post-criteria builder's variant paths have no committed test. The reviewer checked
  them by hand against the evaluators with zero mismatches (fixture/live: ruled 16/0; 009 not
  admitted 15/0; threshold unruled 15/0; reading unruled 15/0; 042 not ruled 15/0; nothing ruled
  0/0). The agreement test runs only the ruled record.
- **CR36-I3:** `test_the_built_record_transcribes_the_checkpoint_verbatim` uses the same parser as
  the builder, so a shared parser defect would pass in both. The reviewer compared all 25 selections
  by independent reading of the blob at R: no defect today. The R36-E11 repair pins R as a literal.
- **CR36-I4:** `$` in the schema string patterns accepts a trailing newline under Python's
  `jsonschema` (a 40-hex `ruling_commit` plus a newline validates). Repository-wide convention.

## Item-by-item transcription (selection at R against the built record)

Whole-record checks: a rebuild from R equals the committed JSON byte for byte; the sha256 of the blob
at R equals the cited value; the working tree equals the blob; the record is LF only and canonical.

| Items | Selection at R | Built value | Type | Match |
|---|---|---|---|---|
| CRITERION_009, 010, 011, 012, 013, 014, 015, 017, 018, 019, 020, 021, 022, 039, 042, 079 (16 rows) | Admit as proposed | ADMITTED (kind OFFERED_OPTION) | str | yes, each |
| REVIEW_COUNT_010 | "1" | 1 at EMS-CTRL-010 REVIEW_COUNT | int (not str or bool) | yes |
| REVIEW_COUNT_039 | "1" | 1 at EMS-CTRL-039 REVIEW_COUNT | int | yes |
| TAG_PATTERN_013 | "refs/tags/*" | "refs/tags/*" at EMS-CTRL-013 TAG_PATTERN | str | yes |
| SAMPLE_SIZE_014 | "5" | 5 at EMS-CTRL-014 SAMPLE_SIZE | int | yes |
| LINK_MINIMUM_014 | "1" | 1 at EMS-CTRL-014 LINK_MINIMUM | int | yes |
| READING_013 | "Every entry" | "EVERY" at EMS-CTRL-013 AGGREGATION | str | yes |
| READING_014 | "Every pull request" | "EVERY" at EMS-CTRL-014 AGGREGATION | str | yes |
| READING_039 | "Every environment" | "EVERY" at EMS-CTRL-039 AGGREGATION | str | yes |
| PATTERN_042 | "checkov" | "checkov" at EMS-CTRL-042 PATTERN | str | yes |

All 25 notes are `none`; `ruled_items` lists 25 and `open_items` is empty. No cross-control leakage:
the three AGGREGATION values and the two REVIEW_COUNT values land on their own controls. For each
criterion, `comparison_kind` and `expected` equal the design row's proposal.

## Builder attack results (variant records through `ruled_variant`)

| Variant | Outcome |
|---|---|
| Skeleton (NOT_PERFORMED) | refused, `CheckpointNotPerformedError` |
| `Other` with notes | built: kind OTHER_FREE_TEXT, decision NOT_RULED, item listed open |
| `Other` without notes | refused (malformed) |
| `Not ruling now` | NOT_RULED, listed open |
| `Do not admit` | NOT_ADMITTED; ruled values retained |
| Admitted criterion with its value item unruled | that value is NOT_RULED; listed open; other controls untouched |
| Selection not offered | refused, `CheckpointMalformedError` |
| Partially ruled record | the ruled items resolve, the rest read NOT_RULED |
| Working-tree text differing from R | refused as an unoffered selection |
| Offered option plus notes | built silently (CR36-W1) |

## Post-criteria counts

Independently recomputed: the rebuild equals the committed JSON; 16 and 0 of 21. The five not
evaluable are 030 and 052 (OWNER_ISSUED_RECORD_ONLY), 062 (SHAPE_UNKNOWN), 075
(EMS_ISSUED_RECORD_ONLY) and 033 (CTRL_033_UNSUPPORTED_BY_DESIGN_RULED). Live-reachable: all 21 real
applicability records are unresolved with EMS_NOT_APPLICABLE_RULE_ABSENT. Every figure is the output
of one `derive` call over the transformed rows; no parallel computation. `docs/demo3/EXPECTED_COUNTS.json`
sha256 `ae2c49c0...f46e` matches, and the byte-unchanged test compares the working tree with the
pinned digest and the HEAD blob id (not a self-comparison). The statement says the figures are an
expectation and not a measurement; a test pins it. A grep for compliance, certification, conformance
and assurance wording across the new files found nothing; nothing reads as live evidence.

## Requirement to test

| Requirement | Tests | Load-bearing |
|---|---|---|
| EVAL-01 / SC1 | `test_demo3_control_evaluators.py` (compare-or-recorded-reason, presence-only, criterion availability, unruled values), `test_demo3_comparison_kinds.py`, `test_demo3_control_collectors.py`; 36-10 `test_each_control_follows_its_recorded_decision`, `test_no_presence_only_control_emits_pass_under_the_ruled_record`, `test_the_ruled_record_is_the_evaluators_criteria_input` | Yes |
| EVAL-02 / SC2 | `test_demo3_degraded_inputs.py` (126 refusals, 126 disarm legs, completeness), mirrored under the ruled record in 36-10, `test_demo3_chain_load_bearing.py` | Yes |
| EVAL-03 / SC3 | `test_demo3_seam_isolation.py` (closure walk, planted imports, non-vacuity, name sweep, stamp tests); 36-10 real-authority test with a spy proving no evaluator is reached | Yes |
| D36-01 ruling and record | `test_demo3_criteria_ruling_record.py`, the R36-E11 repair | Binding, rebuild, label map: yes. Schema strength: see CR36-W2 |
| D36-06 pre-registration | `test_demo3_expected_counts_post_criteria.py` | Yes for the ruled record; see CR36-W3, CR36-I2 |

## Disposition (orchestrator, 2026-10-08; not a developer ruling)

No Critical, so nothing is gap-closed under the developer's standing ruling that a Critical is always
closed. The four Warnings and four Info findings are **carried as disclosed debt** into the phase
record and are put to the developer in the close report. Orchestrator reasoning, stated so it can be
corrected: none is in `src`; none affects the committed records, which the reviewer rebuilt and
re-derived independently; CR36-W1 is a fail-open only on a record shape the committed, never-edited
record at R does not have; CR36-W2 and CR36-W3 are caught today by the rebuild-equality tests; the
files CR36-W4 names were swept by the reviewer by hand with one hit, a test-control literal. Each
should be closed before Phase 37 consumes these builders and schemas for anything but the committed
record.
