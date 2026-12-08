---
phase: 76-results-contract-schema-read-model-labels
scope: gap-closure plans 76-07, 76-08, 76-09 (diff b4c431aa3e..HEAD)
reviewed: 2026-12-08T00:00:00Z
depth: standard
files_reviewed: 7
files_reviewed_list:
  - src/hayes_verify/demo5_labels.py
  - src/hayes_verify/demo5_read_model.py
  - tests/demo5_run_fixtures.py
  - tests/test_demo5_labels.py
  - tests/test_demo5_read_model.py
  - tests/test_demo5_purity.py
  - tests/suite_shards.json
findings:
  critical: 0
  warning: 2
  info: 7
  total: 9
status: issues_found
---

# Phase 76 (gap closure): Code Review Report

**Reviewed:** 2026-12-08
**Depth:** standard
**Files Reviewed:** 7
**Status:** issues_found

Finding ids use GR- (critical), GW- (warning) and GI- (info), so they cannot be confused with the
CR-/WR-/IN- ids of 76-REVIEW.md, which this file does not replace.

## Narrative Findings (AI reviewer)

## Summary

I reviewed the three gap plans against the developer's rulings G76-01..04 and the 76-09 checkpoint
ruling (option-b). Each ruled behaviour is implemented as worded:

- Origin is decided per cited entry, by digest (G76-01).
- Every condition code resolves to its own row, and R043 is used only for codes no outcome row
  names (G76-02).
- The fixture manifest is bound in every state. Undisclosed placeholders are refused in every
  state, and over-disclosure is carried for non-SEALED runs (G76-03 and option-b).
- A null `control_result` gets a coded refusal (G76-03, its WR-01 part).
- Kind, version and id shape are checked (G76-04).

I traced every field the brief names. Inside `build_results`, each MISSING, EMPTY, null or
wrong-type input either gets a coded refusal or raises an uncoded exception. None of them builds.
In several cases, though, the read model fails closed only because it validates its **output**
against `RESULTS.schema.json` at the end (`READ_OUTPUT_INVALID`). The decision functions
themselves are not closed. The clearest case is the G76-01 digest predicate: it takes any
non-equal value as proof of retention, so null, `""`, an int and an uppercase copy of the base
digest all read `target-fetched` in `labels.evidence_origins` (GW-01).

I ran an in-memory probe (`.../scratchpad/review/probe.py`) to confirm these behaviours.

Load-bearing tests: each in-memory disarm patches a module-global name that the code path under
test looks up at call time:
- `_replaced_by_retained_set` (looked up in `_cited_kind`);
- `_kind_and_version_match` and `_authorization_id_well_formed` (in `_well_formed`);
- `_resolve_condition_codes`, `_package_outcome`, `_require_control_result`,
  `_check_fixture_binding` and `_check_placeholders` (in `build_results`, `_check_binding` and
  `_evaluated_row`).

So each disarm reaches the path it claims, and each restore is asserted.

Existing assertions: `git diff -U0` shows only these removed lines:
- the contrast leg of `test_the_phase_75_origin_rule_contrast` (76-07 named change 1);
- the `SYNTHETIC_RECORD_KIND` constant (76-07 named change 2);
- the signature of `test_no_synthetic_only_result_is_presented_as_about_the_target`, whose new
  assertions are additive and named in 76-07 Task 1;
- the clean-corpus comparison in `test_the_placeholders_agree_with_the_terminal_synthetic_controls_label`
  (named in 76-09 / G76-03).

No other existing assertion changed. The shard-1 count of +16 matches the 16 new test functions.
The v4.1 sweep `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`,
which no plan in scope ran, passes over the new test sources (1 passed, 26 s).

No blocker was found.

## Warnings

### GW-01: The G76-01 digest predicate treats any value that is not equal to the base digest as "replaced", so a null, empty, wrong-type or wrong-case cited digest reads `target-fetched`

**File:** `src/hayes_verify/demo5_labels.py:307-322` (`_replaced_by_retained_set`, `_cited_kind`)
**Issue:** `return cited_sha256 != base` is true for every value except the exact lowercase base
digest. The probe used a workflow-slot record with `retained_set_sha256` non-null and measured
`labels.evidence_origins`:

| cited `content_sha256` | origin returned |
|---|---|
| base digest | `synthetic fixture` |
| `None` | `target-fetched` |
| `""` | `target-fetched` |
| `5` | `target-fetched` |
| `base.upper()` (the same digest) | `target-fetched` |
| key missing | uncoded `KeyError` |

Each malformed value is resolved in the one direction D5LABEL-02 and Q7 forbid: synthetic or
unknown evidence presented as fetched from the target.

`build_results` is closed today only by accident. Every evaluated row copies `cited_records`, and
the output schema's `sha256_hex` pattern then raises `READ_OUTPUT_INVALID`. As a result:
- the refusal code names the output, not the input;
- `evidence_origins`, a public function, stays fail-open;
- any later change that drops or reshapes `cited_records` in the output silently re-opens the
  hole.

No test plants a malformed cited digest. The 76-07 plants change one character of a valid
lowercase digest, or set it to the base digest.
**Fix:** Close the predicate on shape. An agent pick of a new refusal code would need to be
recorded as such.
```python
_SHA256_HEX = re.compile(r"[0-9a-f]{64}")

def _cited_kind(entry, kinds, base_records):
    kind = kinds[entry["evidence_record_id"]]
    if kind != "fetched" or base_records is None:
        return kind
    cited = entry.get("content_sha256")
    if type(cited) is not str or _SHA256_HEX.fullmatch(cited) is None:
        raise LabelRefused(ORIGIN_RECORD_UNKNOWN, f"record {entry['evidence_record_id']} cites no well-formed digest")
    ...
```
Add plants for null, `""`, int, uppercase-base and a missing key, each asserting the coded
refusal. Also assert that none of them yields `ORIGIN_TARGET` from `evidence_origins` directly.

### GW-02: G76-03 binding makes ruled BLOCKED terminals R018/R019 unreadable, and the docstring's "sentinel digest" explanation is wrong

**File:** `src/hayes_verify/demo5_read_model.py:50-63` (docstring), `:205-210`, `:374`
**Issue:** The docstring says the one unreadable case left is "a BLOCKED run whose fixture manifest
is unreadable (sentinel digest) still fails at parsing, uncoded". That is not how those runs are
sealed:
- A stored BLOCKED `SVC_FIXTURE_MANIFEST_UNREADABLE` (R018) or `SVC_FIXTURE_CORPUS_MISMATCH` (R019)
  terminal comes from `_INPUT_CHECKS` (`run_service_entry.py:309-313`, `:1682`, `:2149`) after
  the manifest is stored.
- Its `fixture_corpus_sha256` is therefore the original read's real digest. The `"0"*64` sentinel
  appears only in the fresh manifest that `_resume_drift` builds for comparison
  (`run_service_entry.py:1220`), and it is never stored.
- By construction, the fixture directory of such a run no longer reads as the bound corpus: it is
  unreadable, or another corpus.
- So after 76-09, every R018/R019 run is refused. The refusal is `READ_RECORDS_NOT_BOUND` when the
  caller passes any parseable manifest, and an uncoded `JSONDecodeError` otherwise. The only
  exception is a caller who kept the original corpus bytes.

Before 76-09 these runs could be read (with unbound placeholders, the WR-03 defect). The G76-03
question did not put this consequence to the developer. Two ruled rows become unreachable through
the read model, as R048 already is, and no test or written record says so beyond the inaccurate
docstring sentence.
**Fix:** Correct the docstring: the run binds a real digest, and the corpus that was read is gone
or changed. Record R018/R019 as unreachable through the read model next to the existing R048 note.
If the developer wants them reportable, ask, as a new question. G76-03 does not cover it.

## Info

### GI-01: Wrong-type and empty shapes still escape as uncoded exceptions in the new code (IN-02 lineage)

**File:** `src/hayes_verify/demo5_read_model.py:230-245`, `:213-227`, `:265-280`;
`src/hayes_verify/demo5_labels.py:239-241`
**Issue:** These cases were measured. Each fails closed, but none carries a code:
- `control_result` set to `{}`: `KeyError`.
- `control_result` set to `[]`, `0` or `"x"`: `TypeError`. `_require_control_result` returns
  each of them unchanged, because it checks only `is None`.
- `condition_codes` given as a dict: `KeyError: slice(1, None)`.
- `synthetic_controls_label` set to `None` or `5`: `TypeError` in `re.findall`.
- `manifest` with no `fixture_corpus_sha256` key: `KeyError` in `fixture_manifest_bound`.

G76-03 ruled a coded refusal for **null** only, so this is not a deviation from the ruling.
**Fix:** In `_require_control_result` and `_package_outcome`, check `type(result) is dict`.
Type-check `codes` (a list or None) and the label (a str), and map failures to existing codes.

### GI-02: `_resolve_condition_codes` accepts a null element and duplicate codes; only the output schema rejects them

**File:** `src/hayes_verify/demo5_read_model.py:256-280`
**Issue:**
- `_ruled_outcomes_of(table, None)` matches R011, whose qualifier is null. So
  `NOT_APPLICABLE` with `[None]` or `[None, None]` is accepted by the resolver. A trailing `None`
  on PASS is refused, but with the misleading reason "ruled only for outcome(s)
  ['NOT_APPLICABLE']".
- `["CRITERION_MATCHED", "CRITERION_MATCHED"]` is accepted.

`READ_OUTPUT_INVALID` (the `condition_code` pattern and `uniqueItems`) catches all of these
later.
**Fix:** Refuse any element that is not a string matching the condition-code pattern, and refuse
repeats, before the lookups.

### GI-03: R043 still accepts trailing tokens ruled under other fields (`SEALED`, `SVC_*`, `EVIDENCE_BUNDLE_MALFORMED`)

**File:** `src/hayes_verify/demo5_read_model.py:256-262`
**Issue:** "Ruled for a different outcome" counts only `control_result.outcome` rows (an agent
pick that the docstring discloses). PASS + `SEALED`, PASS + `SVC_FIXTURE_CORPUS_MISMATCH` and
PASS + `EVIDENCE_BUNDLE_MALFORMED` all build through R043 (probe). R043's reason text speaks only
of the Gate-1 applicability code. `test_an_unruled_trailing_code_resolves_through_r043_as_ruled`
pins this reach as an observation for the developer. That is correct practice, but the
observation has not yet been put to the developer.
**Fix:** Raise it with the developer. Do not narrow it without a ruling.

### GI-04: For AUTHORITY_GAP and NOT_APPLICABLE, the first condition code is checked against rows keyed by something else

**File:** `src/hayes_verify/demo5_read_model.py:269-270`
**Issue:**
- AUTHORITY_GAP rows R008-R010 are keyed by `authority_gap_reason`. So a first condition code
  passes when it equals *any* gap reason, even one that contradicts the control's own
  `authority_gap_reason`. For example, codes `["EVIDENCE_AUTHORITY_CANDIDATE_ONLY"]` with reason
  `EVIDENCE_AUTHORITY_MISSING` resolves to R010.
- NOT_APPLICABLE has only R011 (qualifier null). So any NOT_APPLICABLE result that carries a code
  is refused. Yet `_evaluator_answer` (`demo3_control_evaluators.py:994-1001`) only accepts an
  answer with at least one code.
- The positive test legs (`AUTHORITY_GAP` with `[]` → R008, `NOT_APPLICABLE` with `[]` → R011)
  pin shapes the evaluator cannot produce. Its `_control_result_of` also always writes
  `authority_gap_reason: None`, which has no AUTHORITY_GAP row.

No evaluator emits either outcome today, so nothing breaks now.
**Fix:** Record these consequences of G76-02 for the developer before any evaluator emits these
outcomes.

### GI-05: A cited digest that differs from the bound corpus without being a retained replacement is labelled "synthetic fixture", silently

**File:** `src/hayes_verify/demo5_labels.py:41-48`, `:313-322`
**Issue:** When R76-P3 or the slot rule fails, a differing digest is labelled synthetic and no
refusal is raised (an agent pick, disclosed as "the safe direction"). But a differing digest in a
plain run, or in a non-workflow slot, means the package cites content that is not the bound
corpus. Labelling it "synthetic fixture" states something the read model has not verified.
Cited digests are never checked against the fixture or materialised records. G76-01 now rests on
the truth of those digests.
**Fix:** For a cited entry that is not fetched, require its digest to equal the base or
materialised record's digest, or refuse. Record that as an agent pick.

### GI-06: The new omit-only check inherits the placeholder prefix match (IN-05)

**File:** `src/hayes_verify/demo5_labels.py:123`, `:231-236`
**Issue:** `placeholders_the_label_omits(["EMS-CTRL-030"], "EMS-CTRL-0301")` returns `[]`
(probe). For BLOCKED and FAILED runs this function is now the only placeholder guard, so the
carried IN-05 defect has more reach.
**Fix:** Use `r"\bEMS-CTRL-[0-9]{3}\b"`, as IN-05 proposed.

### GI-07: Smaller consistency points

**File:** `tests/suite_shards.json:21`; `src/hayes_verify/demo5_labels.py:391-394`
**Issue:**
- Shard-1 `seconds` stays 2992.53 although each of two modules adds a module-scoped
  `partial_retained_run` (a full run-service run), and the manifest says `measured: true`.
- `build_results` now refuses an unbound fixture manifest with `READ_RECORDS_NOT_BOUND` before
  `evidence_origins` runs. So `ORIGIN_FIXTURE_NOT_BOUND` can no longer be reached through the read
  model; only direct label tests reach it.
**Fix:** Re-measure or annotate `seconds`. Note the shadowed code in the read-model docstring.

---

_Reviewed: 2026-12-08_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
