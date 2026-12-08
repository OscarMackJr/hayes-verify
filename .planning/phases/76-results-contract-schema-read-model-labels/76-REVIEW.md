---
phase: 76-results-contract-schema-read-model-labels
reviewed: 2026-12-07T00:00:00Z
depth: standard
files_reviewed: 14
files_reviewed_list:
  - src/hayes_verify/demo5_labels.py
  - src/hayes_verify/demo5_read_model.py
  - src/hayes_verify/demo5_semantics.py
  - docs/demo5/RESULTS.schema.json
  - docs/demo5/SEMANTICS_TABLE.json
  - tests/demo5_run_fixtures.py
  - tests/test_demo5_disclosure_record.py
  - tests/test_demo5_labels.py
  - tests/test_demo5_purity.py
  - tests/test_demo5_read_model.py
  - tests/test_demo5_results_schema.py
  - tests/test_demo5_semantics_checkpoint.py
  - tests/test_demo5_semantics_draft.py
  - tests/test_demo5_semantics_table.py
findings:
  critical: 1
  warning: 4
  info: 7
  total: 12
status: issues_found
---

# Phase 76: Code Review Report

**Reviewed:** 2026-12-07
**Depth:** standard
**Files Reviewed:** 14
**Status:** issues_found

## Narrative Findings (AI reviewer)

## Summary

I reviewed the three `demo5_` modules, the results schema, the semantics table data file, and the
Phase 76 tests (the 76-01 debt files were skimmed for reliability defects only). The table lookup
(`demo5_semantics`) is sound: there is no default branch, it refuses an ambiguous key, and its open
patterns are anchored by `fullmatch`. The label wording is carried verbatim and is not questioned
here (D76-14). The R76-P3 deviation is treated as ruled.

The main defect is in the evidence-origin rule that runs when no retained set is supplied. That rule
treats every workflow slot as fetched whenever `retained_set_sha256` is non-null. But a retained
set may legally serve only one slot (`run_service_retained._set_serves_a_record` requires at least
one). So for a partial set, synthetic controls are labelled "target-fetched", which is the exact
outcome D5LABEL-02 and Q7 forbid. Supplying the retained set does not give a correct label either:
the read model refuses instead.

Secondary issues:
- An EVALUATED control with a null `control_result` fails with an uncoded `TypeError`.
- The trailing open-pattern row works as a catch-all for every condition code after the first.
- Placeholders in non-SEALED runs are neither bound nor cross-checked, so a FAILED run's results
  contradict their own terminal label.
- The consumption record's kind and authorization id are not checked.

No test covers a partial retained set, a null `control_result`, or a condition code after the
first that is well-formed but wrong.

## Critical Issues

### CR-01: A partial retained set makes synthetic controls read as "target-fetched" (or blocks every label)

**File:** `src/hayes_verify/demo5_labels.py:213-224` (`_record_kinds`), `:304-307`
(`evidence_origins`); used by `src/hayes_verify/demo5_read_model.py:311-316`
**Issue:** `fetched_allowed = manifest["retained_set_sha256"] is not None` marks every record in
all three `WORKFLOW_SLOTS` as `"fetched"`. It does not ask whether the retained set actually served
that slot. The run service accepts a retained set that serves only a subset of the slots
(`run_service_retained.py:369-371`, `_set_serves_a_record`: `len(entries) > 0`, CR45R2-W2). Records
it does not serve stay `FIXTURE_SUPPLIED` with their synthetic source (`materialise`, `:617-632`).

Failure scenario: a retained run serves only `S039_WORKFLOW_BLOB`.
- With `retained_set=None` (the read model's default): EMS-CTRL-033 and EMS-CTRL-042 are labelled
  `target-fetched`, displayed as "Evidence fetched from the target repository". Their evidence is
  the Phase 30 synthetic corpus. This is a synthetic-only result presented as a finding about the
  target, which D5LABEL-02 and Q7 forbid.
- With the retained set supplied: `_retained_origins` derives the correct `synthetic fixture` from
  the materialised sources. That disagrees with the first derivation, so the read model raises
  `ORIGIN_RETAINED_DISAGREES`.

So a legal partial-retained run can never get a correct label. The tests only use stage 1's
fully-served set (3 of 3 retained, `test_demo5_labels.py:263`). The with/without equality at
`test_demo5_read_model.py:658-662` therefore passes by construction.
**Fix:** Decide fetched-ness per record, not per run. The package's cited `content_sha256` is
already bound through the terminal's `package_sha256`. A workflow-slot record is fetched only when
its cited digest differs from the digest of the base fixture's own `content_text`:
```python
def _record_kinds(fixture_manifest: dict, fetched_allowed: bool, cited: dict[str, str]) -> dict[str, str]:
    ...
    base_digest = hashlib.sha256(record["content_text"].encode("utf-8")).hexdigest()
    fetched = (
        fetched_allowed
        and record["slot_id"] in workflow
        and cited.get(record_id) not in (None, base_digest)
    )
```
The other option is to refuse (a new code, e.g. `ORIGIN_RETAINED_SET_REQUIRED`) when
`retained_set_sha256` is non-null and no retained set is given. In that case, derive only from the
materialised sources. Both options touch D76-17's "same rule as the Phase 75 disclosure", so the
developer must rule on them. Either way, add a planted single-slot retained set as the negative
control.

## Warnings

### WR-01: An EVALUATED control with a null `control_result` fails with an uncoded `TypeError`

**File:** `src/hayes_verify/demo5_read_model.py:164-167` (`_check_binding`), `:190-194`
(`_evaluated_row`)
**Issue:** The run service writes such rows deliberately. `run_service_terminal.control_accounting_for`
(`:294-296`) gives "outcome None when there is no control result". `demo3_control_evaluators:1019`
emits a null result with `input_problem` `EVIDENCE_BUNDLE_MALFORMED`, and the ruled row R048 and
the schema's nullable `outcome` on `control_row_evaluated` both anticipate it. But
`output["control_result"]["outcome"]` at line 166 raises
`TypeError: 'NoneType' object is not subscriptable` before anything else runs. D76-04 does rule a
refusal for this case, because `demo3_fixture_run._assemble` gives such a control no
`cited_records`. But the module docstring promises that refusal as `ORIGIN_NO_EVIDENCE_CITED`, and
the caller gets an uncoded crash instead. R048 can never be reached through the read model. No test
plants a null `control_result`.
**Fix:** In `_check_binding`, compare against `None` when `control_result` is null:
```python
result = output["control_result"]
package_outcome = None if result is None else result["outcome"]
if row["outcome"] != package_outcome or ...
```
That lets the coded `ORIGIN_NO_EVIDENCE_CITED` fire. Add a plant that sets one control's
`control_result` to `None`, clears its `cited_records`, rebinds, and asserts that code. Separately,
record for the developer that R048 is unreachable under D76-04.

### WR-02: The trailing-code open pattern works as a catch-all for every condition code after the first

**File:** `src/hayes_verify/demo5_read_model.py:197-198`; also `:175-180`
**Issue:** `for code in (codes or [])[1:]: lookup(table, FIELD_TRAILING_CODE, code, None)` resolves
every code after the first, on every outcome, through R043. R043 matches any
`[A-Z][A-Z0-9_]{2,63}`. R043 was ruled for one case only: "the applicability record's own code
follows the Gate-1 code". Failure scenario: a FAIL control with codes
`["FIELD_VALUE_MISMATCH", "EVIDENCE_TAMPERED"]`, or a PASS control with
`["CRITERION_MATCHED", "ANYTHING_AT_ALL"]`, passes the read model with no refusal. That is the
"catch-all branch" D76-07 forbids. Also, for AUTHORITY_GAP and NOT_APPLICABLE, `codes[0]` is never
resolved at all. The only unknown-token test of a trailing code (`test_demo5_read_model.py:542-550`)
uses a lowercase token, which the pattern rejects anyway.
**Fix:** Accept a trailing code only when the first code is a Gate-1 applicability code, i.e. one
whose own row is in cluster C9 with qualifier in `APPLICABILITY_CODES`. Otherwise raise
`UnknownToken` for `len(codes) > 1`. Add a plant using a well-formed but unruled second code on a
PASS row.

### WR-03: Placeholders in non-SEALED runs are unbound and unchecked; a FAILED run's results contradict its own label

**File:** `src/hayes_verify/demo5_read_model.py:284-290`, `:307`; `src/hayes_verify/demo5_labels.py:157-165`
**Issue:** The fixture manifest is checked against `manifest.fixture_corpus_sha256` only inside
`evidence_origins`, which runs only when the run is SEALED. The placeholder cross-check also runs
only when SEALED. For BLOCKED or FAILED runs, `run.placeholder_controls` therefore comes from
whatever `fixture_manifest` bytes the caller passes. Concrete case already in the tests: the FAILED
fixture run's results carry `placeholder_controls == [052, 062, 075]`
(`test_demo5_read_model.py:785`), while the same results' `synthetic_controls_label` names 030 as
well (`test_demo5_labels.py:753`). Phase 77 would render both side by side. The labels test masks
this by checking the failed terminal against the *clean* corpus's placeholders (`:749-754`), not
against the failed run's own fixture.

There is a second problem. The read model requires `fixture_manifest` to be JSON with a `supplied`
key for every run. A ruled BLOCKED run with `SVC_FIXTURE_MANIFEST_UNREADABLE` (R018) cannot be read:
it fails with `JSONDecodeError` or `KeyError`, uncoded. That run's manifest carries the `"0"*64`
sentinel digest (`run_service_entry.py:1220`).
**Fix:** In `_check_binding`, verify
`fixture_run.fixture_corpus_sha256(fixture_dict) == manifest["fixture_corpus_sha256"]` for every
terminal state, or refuse with `READ_RECORDS_NOT_BOUND`. Either apply
`placeholder_label_problems` in every state, or emit `placeholder_controls` only for SEALED runs.
Allow `fixture_manifest=None` when the manifest carries the sentinel digest, and give that run
`placeholder_controls: []`. Change `test_the_placeholders_agree_with_the_terminal_synthetic_controls_label`
to use each run's own `fixture_manifest`.

### WR-04: Case c accepts any 7-key record: kind, version and authorization id are not checked

**File:** `src/hayes_verify/demo5_labels.py:108-114`, `:145-153`
**Issue:** `_well_formed` checks the key set and types only. `record_kind` may be any string; the
test fixture itself uses `"DEMO5_SYNTHETIC_AUTHORIZATION_RECORD"` (`tests/demo5_run_fixtures.py:36`)
and is accepted as authorizing. `schema_version` may be any int, and `authorization_id` any
non-empty text. The results schema adds only `minLength: 1`. Failure scenario: a record with
`authorization_id` set to `"X\n\n# Authorized live assessment"` matches `run_id` and
`manifest_sha256` and becomes the case-c label text verbatim. That injects Markdown and the word
"live" into the Phase 77 report through a record the run service never wrote.
**Fix:** Inside `_well_formed`, which keeps such records in case b as R76-P2 requires, add:
`authorization_id` fully matches `run_service_request`'s `AUTHORIZATION_ID_PATTERN`,
`schema_version == 1`, and `record_kind` is in an explicit allowlist that includes the committed
v6.7 record's kind. The synthetic records in `demo5_run_fixtures.write_matching_record` must then
carry an allowed kind. D76-18 says synthetic records copy the committed record's seven keys, so the
developer should confirm whether they may copy its kind too.

## Info

### IN-01: The retained index is barely bound to the run

**File:** `src/hayes_verify/demo5_labels.py:266-289`
**Issue:** The index is tied to the run only by `base_fixture_corpus_sha256`. It is not checked
against its own `materialised_manifest_sha256`, nor against the manifest's `retained_set_sha256`.
Any index over the same base with the same set of retained ids passes, so the D76-17 "agree with
retained_index" check proves little beyond the materialised manifest, which is bound.
**Fix:** Also compare `index["materialised_manifest_sha256"]` with the digest of the materialised
manifest given.

### IN-02: Malformed inputs fail with uncoded exceptions

**File:** `src/hayes_verify/demo5_read_model.py:261-266`, `:135-155`, `:327`;
`src/hayes_verify/demo5_labels.py:163`, `:248`
**Issue:** Malformed inputs escape as `JSONDecodeError`, `KeyError`, `TypeError` or
`AttributeError` (for example a `provenance: null` entry). The `ReadModelRefused` code contract
covers only the planned cases.
**Fix:** Wrap parsing and shape access, and map failures to a coded refusal such as
`READ_RECORDS_UNREADABLE`.

### IN-03: The `schema` and `table` overrides can bypass fail-closed validation

**File:** `src/hayes_verify/demo5_read_model.py:256-269`
**Issue:** These are public keyword parameters. `build_results(..., schema={})` validates anything,
which sidesteps D76-08.
**Fix:** Make them private test seams (e.g. `_schema`), or validate the override with
`Draft202012Validator.check_schema` and require its `$id` to match.

### IN-04: A retained set is silently ignored for non-SEALED runs

**File:** `src/hayes_verify/demo5_read_model.py:312-316`
**Issue:** A retained set given for a BLOCKED or FAILED run is ignored. For a SEALED fixture-only
run, the same input is refused (`ORIGIN_RETAINED_WITHOUT_DIGEST`).
**Fix:** Refuse it consistently, or document that it is ignored.

### IN-05: The placeholder regex can match a prefix

**File:** `src/hayes_verify/demo5_labels.py:97`, `:172`
**Issue:** `EMS-CTRL-\d{3}` matches `EMS-CTRL-030` inside `EMS-CTRL-0301`, and `\d` matches
non-ASCII digits.
**Fix:** Use `r"\bEMS-CTRL-[0-9]{3}\b"`.

### IN-06: Mixed-origin edge cases fit the ruled displays imperfectly

**File:** `src/hayes_verify/demo5_labels.py:181-190`
**Issue:**
- A control citing a fetched record and a supplied placeholder is labelled `mixed`, whose ruled
  display says "part synthetic fixture".
- A control citing a synthetic record and a placeholder is labelled `synthetic fixture`, which
  hides the placeholder.

Neither case occurs in the fixtures.
**Fix:** Leave the label words alone (they are ruled). Either refuse these combinations or raise
them with the developer.

### IN-07: Schema hygiene

**File:** `docs/demo5/RESULTS.schema.json:3`, `:146-222`, `:231-241`, `:275-290`
**Issue:**
- `$id` names `READ_MODEL.schema.json`, but the file is `RESULTS.schema.json`.
- `run_label` `text` is not tied to `case`, so a `fixture` case with any text validates.
- The `category` enum duplicates `SEMANTICS_TABLE.json` `categories` with no test linking the two.
- `outcome_display` is not tied to `outcome`.
- `_evaluated_row` repeats the accounting lookup already done at `demo5_read_model.py:282-283`
  (line 203).

**Fix:**
- Rename the `$id`.
- Add a test asserting the schema's category enum equals the table's `categories`.
- Consider `if`/`then` on `case`. Pinning the text in the schema would spell the label words
  outside `demo5_labels`, so the developer would have to rule on it under D76-14.

---

_Reviewed: 2026-12-07_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
