---
phase: 36-collectors-evaluators-21-controls
review: pre-gate (stage-1 machinery, before the D36-01 criteria checkpoint)
reviewed: 2026-10-07
depth: deep
reviewed_commit: b75c7036e8bd8bd96aedc9259a4b30613b75fca9
status: issues_found
critical: 2
warning: 10
info: 6
total: 18
files_reviewed: 22
files_reviewed_list:
  - src/hayes_verify/demo3_comparison_kinds.py
  - src/hayes_verify/demo3_control_collectors.py
  - src/hayes_verify/demo3_control_evaluators.py
  - docs/demo3/EVALUATOR_OUTPUT.schema.json
  - tests/demo3_criteria_gate.py
  - tests/demo3_evaluator_output_builder.py
  - tests/demo3_fixture_content.py
  - tests/demo3_applicability_seam.py
  - tests/demo3_synthetic_criteria.py
  - tests/demo3_degraded_matrix.py
  - tests/test_demo3_fixture_content.py (skimmed)
  - tests/test_demo3_module_surface.py (skimmed)
  - tests/test_demo3_comparison_kinds.py
  - tests/test_demo3_synthetic_criteria_sweep.py
  - tests/test_demo3_control_collectors.py
  - tests/test_demo3_control_evaluators.py
  - tests/test_demo3_degraded_inputs.py
  - tests/test_demo3_chain_load_bearing.py
  - tests/test_demo3_seam_isolation.py (skimmed)
  - tests/test_demo3_evaluator_output.py (skimmed)
  - tests/test_demo3_layer_hygiene.py (skimmed)
  - tests/test_demo3_criteria_gate.py
---

# Phase 36 pre-gate review (stage-1 machinery)

Read-only. No repository file was edited; no pytest was run. Every Critical and Warning below was
reproduced with a scratch script outside the repository (scratchpad `review-pregate/`, run with
`./.venv/Scripts/python.exe`). The scripts import the real modules through the test-side helpers
(`demo3_fixture_content.build_case`, `collect_control_evidence`, `evaluate_control`). Nothing here
rules on, proposes or implies an answer to any checkpoint item.

What held up under attack (so the developer knows what was tried and did not break):
- 12,196 single-point mutations (delete or replace with 16 hostile values) of every node of the clean
  `acquisition_output` and `observed_content`, each run through all 21 collectors and evaluators:
  zero raises; the only positive-or-FAIL result with a non-empty problem list or a non-ACQUIRED
  status is PG-CR-01.
- The restated constants (`CRITERION_DESIGN`, `CONTROL_SLOTS`, `READ_DESCRIPTIONS`, `CONTROL_CLASS`)
  equal the design record for all 21 rows (script `s01_design.py`, every cell OK).
- `docs/demo3/EVALUATOR_OUTPUT.schema.json` equals the builder's canonical output byte for byte; the
  12 frozen `$defs` equal the certified sources; the live variant rejects `TEST_ONLY_SEAM`, an array,
  an object, `'EMS_AUTHORITY '`, `'ems_authority'`, `0` and a null source on a positive outcome;
  every object level is `additionalProperties: false` (probes in `s07_schema2.py`).
- Totality at depth 900 to 200000, a 5000-digit integer, a BOM, invalid UTF-8, NaN, 2.0, bool-as-int:
  all UNSUPPORTED or correct, no raise (`s10_deep.py`, `s03_shape.py`).
- Criterion gate: bool, zero, negative, float, empty string and the literal marker for a ruled value
  are each malformed or unruled and never reach the comparison; `comparison_kind`/`expected` are
  checked against the design's own and a differing entry is `CRITERIA_MALFORMED`.
- `tests/demo3_criteria_gate.py` `LABEL_TO_VALUE`: all 25 items map to exactly the stated value
  (ints are `type is int`, `Every`/`Any` to EVERY/ANY, patterns equal the label, `Other`, an unoffered
  label and `None` to NOT_RULED); `ITEM_TARGETS` agrees with `REQUIRED_VALUE_IDS`.

## Structural Findings (fallow)

None supplied.

## Narrative Findings (AI reviewer)

## Critical Issues

### PG-CR-01: A class status outside the twelve Phase 35 tokens (absent, non-string, unknown) passes the evidence-quality chain, and four presence controls emit FAIL

**File:** `src/hayes_verify/demo3_control_evaluators.py:358-399, 405-412`; cause in
`src/hayes_verify/demo3_control_collectors.py:494, 502-511, 528-535`
**Invariant violated:** "evidence quality refuses before any comparison" and "injected content is
verified against its Phase 35 digest before it is read"; D36-16 says the collectors consume output
"validated against ACQUISITION_OUTPUT.schema.json", but nothing in the collectors validates it.

**Cause.** Gate 2 is a deny-list over the twelve known statuses. A status that is `None`, not a
string, or any other string matches no predicate. In the collector, `content_bearing` is False, so
no `_entry_problems` call runs at all (no digest check, `bundle.problems == []`), `blocked` is True
and `observed` is None. The evaluator sees no problem, `_missing_evidence` is False because the
slot has injected content, and gate 4 compares `None`. For `ARTIFACT_PRESENT` a None is MISMATCH,
which `_outcome_for_verdict` maps to FAIL.

**Reproduction** (`s02_status.py`):
```python
base = fc.clean_case(); cls = 'EMS_REPOSITORY_EVIDENCE'
c = copy.deepcopy(base); c['acquisition_output']['classes'][cls]['status'] = 'BOGUS'
b, r = run('EMS-CTRL-011', c)      # collect_control_evidence + evaluate_control
```
Output (identical for `status` deleted, `status = 7`, `'acquired'`, `'ACQUIRED '`, `''`, `'x'`, and the
whole class entry replaced by `{}`):
```
BOGUS EMS-CTRL-011 -> FAIL ['ARTIFACT_NOT_OBSERVED'] ... bundle.problems= [] observed= None
BOGUS EMS-CTRL-017 -> FAIL ['ARTIFACT_NOT_OBSERVED'] ... bundle.problems= [] observed= None
BOGUS EMS-CTRL-020 -> FAIL ['ARTIFACT_NOT_OBSERVED'] ... bundle.problems= [] observed= None
BOGUS EMS-CTRL-021 -> FAIL ['ARTIFACT_NOT_OBSERVED'] ... bundle.problems= [] observed= None
BOGUS EMS-CTRL-079/009/010 -> UNSUPPORTED ['COMPARISON_NOT_COMPARABLE']
```
Affected: exactly four controls (011, 017, 020, 021). 079 and the field controls land on
UNSUPPORTED only because their None is NOT_COMPARABLE, so they are correct by accident rather than by
a gate. The fuzz (`s05_fuzz.py`) found no other path to a positive or FAIL with a non-empty problem
list.

A hand-built bundle with no `class_status` key, `slots=[{has_content: True}]`, `problems=[]` and
`observed=True` also yields PASS for control 009: the evaluator never requires an affirmative status.

**Consequence.** A FAIL, a negative finding against the target, is emitted with no verified evidence,
for any acquisition output that is not exactly Phase 35's. The design forbids this; a refusal is
required. Under the stated threat model (hostile or damaged input) this is the one reproduced route
to a forbidden FAIL.

**Fix (described).** Make gate 2 allow-list-first: add a first predicate (or fold into
`_unsupported_evidence`) that applies unless `class_status` is a `str` in
`collectors.PHASE_35_STATUSES`; and have `_collect` add `ACQUISITION_OUTPUT_MALFORMED` when the entry
has no recognised status. Add a degraded-matrix row for "absent / unknown / non-string status" over
all 21 controls with its own disarm leg.

---

### PG-CR-02: Control 013 silently drops a malformed tag-target ruleset, so PASS is reachable with a tag ruleset that names nothing

**File:** `src/hayes_verify/demo3_control_collectors.py:437-446` (with the aggregation at
`src/hayes_verify/demo3_control_evaluators.py:566-577`)
**Invariant violated:** a structurally odd reply must produce a safe result; the question put to the
developer (`READING_013`) says "Every include entry of every tag-target ruleset must equal the ruled
pattern".

**Cause.** For each ruleset with `target == "tag"`, `_walk(..., ("conditions","ref_name","include"))`
must be found AND a `list`; otherwise the ruleset contributes nothing and no problem is recorded.
Non-dict members of the reply are skipped the same way. Whether a tag ruleset without `include`
counts therefore depends on whether some other ruleset happens to exist.

**Reproduction** (`s09_readings.py`; criteria are the test-only all-admitted set, `TAG_PATTERN` ruled):
```
013 EVERY tag ruleset w/o conditions                -> FAIL  ['FIELD_VALUE_MISMATCH']
013 EVERY one good + one tag ruleset w/o conditions -> PASS  ['CRITERION_MATCHED']
013 ANY   one good + one tag ruleset w/o conditions -> PASS  ['CRITERION_MATCHED']
```
and in `s03_shape.py` the same PASS for a second tag ruleset whose `include` is the string
`"bad-not-list"` and for one whose `include` is `[]`; `[1, 2, 3]` yields FAIL, not UNSUPPORTED.

**Consequence.** Under the `EVERY` reading a PASS is emitted over a tag-target ruleset that was not
read. Under `ANY` the extra unreadable ruleset is also ignored, which is at least consistent with
"at least one". The `EVERY` PASS is a positive outcome the design forbids for a malformed member.

**Fix (described).** In the collector, return `(None, True)` (READ_PATH_ABSENT, hence
EVIDENCE_MALFORMED) when any element of the reply is not a dict, or when a `target == "tag"` ruleset
lacks a list `include` of strings; keep "no tag ruleset at all" as an empty list. Add a hostile-shape
case for 013 to the collectors test.

## Warnings

### PG-WR-01: Presence controls 020, 021 and 079 read any non-object reply, error body or junk-typed value as an observation

**File:** `src/hayes_verify/demo3_control_collectors.py:427-436`; `src/hayes_verify/demo3_comparison_kinds.py:143-151`
**Issue.** For 020, 021 and 079 a missing path is not READ_PATH_ABSENT (the collectors test pins
`{}` to `observed None, problems []` on purpose). The consequence is wider than `{}`: a list, a GitHub
error body, or an unrelated object is all "path absent". And `artifact_present` treats every
non-None, non-False, non-empty value as present, whatever its type.

**Reproduction** (`s03_shape.py`, appended output):
```
020 b'{"message": "Not Found"}'                 -> FAIL ARTIFACT_NOT_OBSERVED
020 b'[]'                                       -> FAIL ARTIFACT_NOT_OBSERVED
021 b'{"message": "x"}'                         -> FAIL ARTIFACT_NOT_OBSERVED
079 b'[]' / b'{"message": "x"}'                 -> FAIL ARTIFACT_NOT_OBSERVED  observed [null,null]
020 {"license":{"spdx_id":0}}                   -> HUMAN_REVIEW_REQUIRED
020 {"license":{"spdx_id":{"a":1}}}             -> HUMAN_REVIEW_REQUIRED
021 {"sbom":{"packages":5}} / "x" / [null]      -> HUMAN_REVIEW_REQUIRED
079 {"files":{"readme":7,"security":true}}      -> HUMAN_REVIEW_REQUIRED
```
Three controls (020, 021, 079) are affected; 011 and 017 read a blob and are not.
**Fix.** Treat a non-dict document root (and a present parent whose type is not a dict) as
READ_PATH_ABSENT while keeping `{}`/null-valued-key as "not observed"; have the collector emit a
presence boolean for the value (non-empty `str` for 020, non-empty `list` for 021, non-empty `dict`
for each 079 file) instead of passing arbitrary JSON to `artifact_present`.

### PG-WR-02: Control 039 counts any `reviewers` list entries (including null and duplicates) and reads a wrong-typed `protection_rules` as zero

**File:** `src/hayes_verify/demo3_control_collectors.py:458-473`
**Issue.** `total += len(rule["reviewers"])` with no check of the members; a non-list
`protection_rules` silently counts 0. Reproduction (`s03_shape.py`, REVIEW_COUNT 2, EVERY):
```
039 reviewers [null, null]               -> PASS  observed [2]
039 reviewers [{"id":1},{"id":1}]        -> PASS  observed [2]
039 protection_rules "junk"              -> FAIL  observed [0]
```
The question text defines the count as "the number of reviewers entries", so the null/duplicate cases
match the literal wording; the wrong-typed `protection_rules` reading as 0 (FAIL, not UNSUPPORTED) does
not match any stated rule.
**Fix.** Count only `dict` entries carrying a `reviewer` dict (or state the literal-count rule in the
packet), and return READ_PATH_ABSENT when `protection_rules` is present but not a list.

### PG-WR-03: The slot a piece of content belongs to is the injector's claim; nothing binds a verified record to its slot

**File:** `src/hayes_verify/demo3_control_collectors.py:362-381, 385-407`
**Issue.** `_select_entries` takes `slot_id` from the injected item. `_entry_problems` verifies the
digest and the class but not that the Phase 35 record is the slot's record, although every fixture
record's `source` is `fixture:synthetic/<slot>/<record id>`. A record of one slot of the same class,
re-keyed to another slot whose original is omitted, is accepted and read.

**Reproduction** (`s06_misc.py`):
```python
del oc['EV-0003']                              # S011_CODEOWNERS_BLOB omitted
oc['EV-0009']['slot_id'] = 'S011_CODEOWNERS_BLOB'   # S017_STANDARD_BLOB's record
```
```
011 -> HUMAN_REVIEW_REQUIRED PRESENCE_OBSERVED_HUMAN_REVIEW  problems []  records ['EV-0004','EV-0009']
017 -> UNSUPPORTED EVIDENCE_MISSING
```
(A cross-class re-key is caught: SLOT_CLASS_MISMATCH -> EVIDENCE_CONFLICTING. A same-class re-key
between unlike shapes is caught only by READ_PATH_ABSENT.) The existing test
`test_content_is_selected_by_slot_id` re-keys S010 to S012 but leaves the original S012 in place
(duplicate) and excludes both controls from its assertion; the omitted-original case is untested.
**Fix.** Bind slot to record from Phase 35 data (compare the record's `source` slot token, or have
acquisition emit the slot id), add `SLOT_RECORD_MISMATCH` to the verification problems, and add a test
with the original omitted.

### PG-WR-04: A FAIL can carry a `mismatch_detail` that its own schema rejects

**File:** `src/hayes_verify/demo3_control_evaluators.py:618-636`; `docs/demo3/EVALUATOR_OUTPUT.schema.json:500-537`
**Issue.** The schema requires each of read/expected/observed to match `^\S(?:[^\r\n\t]*\S)?$`
(non-empty, no leading or trailing whitespace). `_observed_text` only JSON-escapes control characters.

**Reproduction** (`s04_schema.py`, control 018, `status` set to the value):
```
observed ''        FAIL detail.observed=''        schema errs: ["{... 'observed': ''} is not valid ..."]
observed ' enabled' FAIL detail.observed=' enabled' schema errs: [...]
observed '\xa0'    FAIL detail.observed='\xa0'    schema errs: [...]
```
Any field-equality control whose observed string is empty, padded or NBSP produces schema-invalid
output (and a `summary` containing it). The clean/mismatch corpus never exercises this.
**Fix.** Normalise `read`/`expected`/`observed` in `_mismatch_detail` (JSON-escape any string with
leading or trailing whitespace or empty, as is already done for control characters).

### PG-WR-05: Repository content other than file text reaches the output in `mismatch_detail.observed` and `rationale.summary`

**File:** `src/hayes_verify/demo3_control_evaluators.py:618-636` (R36-E6 scope)
**Issue.** R36-E6 digests only the text of a TEXT_PATTERN_PRESENT read. Every other observed fact is
rendered by `canonical_text` up to 2000 characters. Reproduced (`s07_schema2.py`):
```
079 FAIL observed: [{"html_url":"https://example.invalid/xyyyy...(300 chars of repository-controlled data)
013 FAIL observed: ["refs/tags/repo-controlled-qqqqqqq...","SYNTHETIC_ONLY_TAG_PATTERN"]
```
013 (every ruleset include entry), 079 (the whole readme object) and any string status are repository
content in the output. The schema sets no `maxLength` on these fields (structural pattern only, per
D34-02), so the cap is only the evaluator's own `_DETAIL_MAX_LENGTH = 2000`.
**Fix.** Either extend the R36-E6 rule (digest or length-bound a non-scalar observed value, show only
the type and count) or record that the invariant "no repository content reaches the output" is
limited to file text. This needs a developer decision under D36-17 because R36-E6's scope names only
text.

### PG-WR-06: The applicability record is not bound to the control, and its `code` and citations are echoed unvalidated

**File:** `src/hayes_verify/demo3_control_evaluators.py:234-251, 289-308`
**Issue.** `_applicability_malformed` requires non-empty `applicability` and `code` strings and a list
of citation dicts with exactly the three keys. It does not read `control_id`, and it does not validate
the citation values or the `code`. Reproduced (`s04_schema.py`, `s06_misc.py`):
```
record with control_id='EMS-CTRL-777' under control 009                  -> PASS
{"applicability":"NOT_APPLICABLE","code":"free text with\nnewline zzz..."} ->
    condition_codes ['EVALUATOR_NOT_INVOKED','free text with\nnewline zzz...']  (schema rejects)
record with an extra key and source EMS_AUTHORITY                         -> PASS, live schema valid
```
The EMS-authority stamp is a string the record carries about itself, so a record naming another control
or carrying extra keys is accepted as this control's authority. An arbitrary `code` becomes a
condition code and part of the summary.
**Fix.** Require `record["control_id"] == control_id` when present in the resolver's shape (the real
resolver records carry it), reject unknown record keys, and validate `code` against
`^[A-Z][A-Z0-9_]{2,63}$` before echoing it.

### PG-WR-07: Duplicate evidence record ids in a class entry are silently first-wins

**File:** `src/hayes_verify/demo3_control_collectors.py:321-327, 397-406`
**Issue.** `_by_record_id` uses `setdefault`. Phase 35 reports `EVIDENCE_RECORD_ID_NOT_UNIQUE` as a
status, but the collector relies on that and records nothing itself. Reproduction (`s06_misc.py`):
a second record with the same id and a different digest appended to an ACQUIRED class entry gives
control 009 `PASS`, `problems []`.
**Fix.** In `_by_record_id` callers, add `SLOT_CONTENT_DUPLICATED`/a new problem when an id repeats
with a different body, and test it.

### PG-WR-08: The checkpoint parser reads a ruled-but-unparseable body as unruled and reports no problem

**File:** `tests/demo3_criteria_gate.py:1177-1188, 1201-1227`
**Issue.** `ruled_selection` returns None when the body does not hold exactly one option line, and
`asked_item_problems` does `if selected is None: continue`. A body that is not the sentinel but is
ambiguous therefore reads as unruled with no problem. Reproduced (`s08_gate.py`): a multi-line note
carrying a line `**Option selected (verbatim):** "Admit as proposed"` on an item whose real selection
was `Do not admit`:
```
2 sel009 None None        (asked_item_problems -> [])
```
and a multi-line note carrying `## CRITERION_010 -- fake` makes the real CRITERION_010 heading
duplicate, so its genuine ruling reads `None` (`1 sel010 None`). No wrong positive results (the
direction is fail-safe), but a genuine ruling can be silently discarded, and `checkpoint_state` says
PERFORMED while the parser says unruled.
**Fix.** In `asked_item_problems`, report `"<item>: ruling body is neither the sentinel nor exactly
one option line"` when the body is not the sentinel and `selected is None`; likewise report an item
heading that is duplicated or missing.

### PG-WR-09: Three statements the developer will read describe what the evaluators do inexactly

**File:** `tests/demo3_criteria_gate.py:244-251` (READING_014), `221-230` (READING_013), `_criterion_section` 699-775
**Issue.**
1. READING_014: "With an empty sample the comparison does not match under either option." With a ruled
   `SAMPLE_SIZE` of any offered value (5, 10, 25) an empty `nodes` list gives
   `UNSUPPORTED / EVIDENCE_INSUFFICIENT`, never a comparison (`s09_readings.py`:
   `014 empty nodes size 5/10/25 -> UNSUPPORTED ['EVIDENCE_INSUFFICIENT']`).
2. READING_013: "Every include entry of every tag-target ruleset must equal the ruled pattern" omits
   that a tag ruleset without a usable `include` contributes no entry (PG-CR-02).
3. The criterion sections for 020, 021 and 079 show `MISMATCH gives FAIL with ARTIFACT_NOT_OBSERVED`
   without saying that a non-object reply or an error body also lands there, and that any non-empty
   value of any type is a MATCH (PG-WR-01).
**Fix.** Reword after PG-CR-02 / PG-WR-01 are decided, or state the behaviours. The packet is
test-pinned by `test_review_packet_is_the_renderers_output` and the questions by a digest, so any
reword is a forced assertion change and a D36-17 stop.

### PG-WR-10: The hostile-input tests assert only "did not raise"; nothing pins refusal of an out-of-contract status

**File:** `tests/test_demo3_control_evaluators.py:622-670`; `tests/test_demo3_control_collectors.py:461-511`
**Issue.** `test_evaluators_never_raise_on_hostile_input` asserts `isinstance(wrapper, dict)` for six
hostile bundles and never an outcome. The collectors' hostile test asserts `observed is None` only
when `classes` is falsy. The degraded matrix (126 + 11 status rows) and the chain legs exercise the
twelve known statuses only. Mutating gate 2 to an allow-list, or deleting the only guard against an
unknown status, would fail no test: PG-CR-01 passes the whole suite as written. Other invariants with
no test that would fail if broken: slot-to-record binding (PG-WR-03), malformed ruleset members
(PG-CR-02), wrong-shape documents for 020/021/079 (the collectors test pins `{}` as accepted and
nothing else).
**Fix.** Add a parametrised row set over all 21 controls for class status in {absent, None, 7, "",
"BOGUS", lowercase "acquired"} asserting UNSUPPORTED with an evidence-quality code, each with a
disarm/restore leg, and change the hostile test to assert the outcome is not PASS/FAIL/HUMAN_REVIEW.

## Info

### PG-IN-01: Known item: `_carried_citations` raises KeyError only when `_applicability_malformed` is disarmed or the record's `.get` differs from `[]`

**File:** `src/hayes_verify/demo3_control_evaluators.py:289-293`
**Assessment.** `_carried_citations` re-calls the same global predicate that gate 1 already passed,
so on a plain-data record the key and a list/tuple value are guaranteed. Reproduced: an exhaustive
product of 800 applicability/code/citations/source combinations (None, [], (), [{}], one valid
citation, a string, 0, key missing) through `evaluate_control` raised nothing (`s06_misc.py`, `D2
combos ok 800`). It is reachable only with a `dict` subclass whose `get()` disagrees with `[]`:
```python
class D(dict):
    def get(self, k, d=None): return [] if k == 'applicability_rule_citations' else dict.get(self, k, d)
-> D RAISED KeyError 'applicability_rule_citations'
```
No real (JSON-derived) path reaches it. But it means "`evaluate_control` never raises" is not enforced
structurally: `_evaluate`/`evaluate_every_control` have no outer `try`. Fix: wrap the `_evaluate` body in
`try/except Exception` returning `EVIDENCE_BUNDLE_MALFORMED`/`EVALUATOR_BINDING_ABSENT`, or use
`record.get("applicability_rule_citations") or []` in `_carried_citations`.

### PG-IN-02: A type-strict FAIL can show identical expected and observed text

`{"status": "204"}` for 019 gives `FAIL`, `expected '204'`, `observed '204'` (`s03_shape.py`); likewise
`is_template: "true"` and `secret_scanning.status: true`. The type difference is pinned in the
comparison tests, but `canonical_text` hides it from the detail. Fix: include the JSON type in
`observed`.

### PG-IN-03: Duplicate JSON keys read last-wins

`{"enforce_admins":{"enabled":false},"enforce_admins":{"enabled":true}}` gives control 009 PASS
(`s10_deep.py`). The digest binds the bytes, so this is the producer's document; use
`object_pairs_hook` to refuse duplicates as `CONTENT_NOT_JSON`.

### PG-IN-04: The evaluator-output schema does not couple outcome, code and detail

Valid under the fixture variant (`s07_schema2.py`): wrapper `control_id` differing from the result's;
UNSUPPORTED without `unresolved_condition`; FAIL without `mismatch_detail`; PASS with a
`mismatch_detail` and a `FIELD_VALUE_MISMATCH` code; HUMAN_REVIEW_REQUIRED with no citations (the
frozen `control_result` allows the last). Phase 37's package schema should not rely on this contract
for those couplings.

### PG-IN-05: A criteria entry carries no control id, so entries are interchangeable across 009, 012 and 015

Their design pair is the same `(FIELD_EQUALS, "true")` with `ruled_values {}`; an entry filed under the
wrong control validates. The mapping key is the only binding, and `evaluate_control` takes a bare
entry. Detectable only in the ruled-criteria record builder (36-09); noted for that plan.

### PG-IN-06: Control 010 refuses when `required_pull_request_reviews` is absent

An unprotected-reviews branch protection reply (no such key) is `READ_PATH_ABSENT` and so UNSUPPORTED,
never a count of 0 and FAIL. Fail-safe; stated so the developer is not surprised by 010's unsupported
rate on real replies. Also: `_DETAIL_MAX_LENGTH = _SUMMARY_MAX_LENGTH = 2000` is a magic cap that is
not sized from the Phase 34 measurement, though D34-03 says new caps cite it.

---

## Invariant to enforcing test

| Key invariant | Enforcing test (or NONE) | Load-bearing? |
|---|---|---|
| Applicability checked first; only a recognised, stamped, resolved-applicable record proceeds | `test_applicability_precedes_evidence_quality_and_criterion`, `test_an_unstamped_or_unknown_stamped_record_is_refused`, `test_real_ems_authority_refuses_every_control_at_applicability`, four applicability legs of `test_the_check_is_load_bearing` | Yes for the four recognised conditions. NONE for binding a record to its control (PG-WR-06). |
| Evidence quality refuses before any comparison | `test_degraded_input_never_yields_a_positive_outcome` (126), `test_each_control_each_kind_is_load_bearing` (126, disarm/restore), `test_every_phase_35_status_maps_to_one_degraded_code` (11) | Yes for the twelve known statuses. NONE for an absent/unknown/non-string status: a mutation to an allow-list or its removal fails nothing (PG-CR-01, PG-WR-10). |
| Injected content verified against its Phase 35 digest before it is parsed | `test_the_injected_content_is_verified_against_the_phase_35_digest`, `test_unbound_content_is_reported`, `test_a_digest_mismatch_is_tampered_for_every_class`, `Watched`/`JsonRecorder` in `test_supplied_artifact_bytes_are_hashed_but_never_parsed` | Yes. The recorder positive control proves `json.loads` is observed. NONE for slot-to-record binding (PG-WR-03). |
| 030, 052, 062, 075 and 033 emit their recorded reason and never compare | `test_each_control_compares_or_emits_its_recorded_reason` (spy asserts `calls == []`), `RECORDED_REASON` leg | Yes. |
| Compare only when ADMITTED and every required value is ruled and valid; each other state has its own code | `test_a_criterion_not_admitted_or_not_ruled_emits_its_reason`, `test_an_unruled_value_emits_its_distinct_reason`, `test_a_malformed_criteria_entry_is_refused_never_raised`, `test_criterion_availability_code_agrees_with_the_full_evaluation`, six criterion legs | Yes. Reproduced: bool, 0, negative, float, "", marker string all refused. |
| Presence-only controls never emit PASS | `test_no_presence_only_control_emits_pass` (clean, mismatch, forced 033, disarm leg `_is_presence_only`) | Yes for the verdict mapping. Does not cover what feeds `artifact_present` (PG-WR-01). |
| Evaluators total on hostile input | `test_evaluators_never_raise_on_hostile_input`, `test_collectors_never_raise_on_hostile_input`, `test_every_kind_is_total_on_hostile_input` | Kinds: yes. Evaluators: weak (asserts `isinstance(dict)` only, no outcome). My fuzz of 12,196 mutations found no raise. |
| No repository content or synthetic/test value reaches output or src | `test_no_synthetic_criterion_value_in_src` (with planted control); `test_no_src_file_spells_a_test_only_module_name` | Synthetic half: yes. Repository-content half: NONE (PG-WR-05). |
| TEST_ONLY_SEAM result rejected by the live schema | `test_demo3_evaluator_output.py` (stamped-result rejection; the const-widening and one-byte REDs were shown in memory under R36-E7) | Yes; independently confirmed here for array, object, case and whitespace variants. |
| Frozen `control_result` copies equal certified source | `test_demo3_evaluator_output.py` and `frozen_copy_defs` | Yes; independently confirmed equal. |
| 25 questions pinned; labels map to the contract values the text states | `test_the_value_questions_are_the_plans_verbatim_text` (separately typed copy), `test_questions_are_pinned_neutral_and_within_tool_limits` (digest), `test_every_offered_label_maps_to_a_contract_value`, `test_items_target_exactly_the_sixteen_controls_and_their_value_ids` | Yes. The expected values are typed in the test, not computed by the code under test. |
| Packet shown equals what code acts on | `test_review_packet_is_the_renderers_output`, `test_the_packet_states_each_reading_from_the_evaluators_own_constants`, `test_the_packet_shows_the_questions_exactly_as_they_will_be_asked` | Yes for equality with the renderer. A true-to-code but inexact statement (PG-WR-09) is not detectable by these. |
| Checkpoint parser: a selection cannot be attributed to another item; unruled never reads as ruled | `test_checkpoint_record_shape_unruled_and_ruled`, `test_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other`, `test_checkpoint_state_is_not_performed_until_a_ruling_exists` | Wrong-positive direction: held under my attacks. The reverse (ruled reads unruled, silently) has NONE (PG-WR-08). |
| Presence of a malformed ruleset/environment member is refused | NONE (013, 039) | n/a (PG-CR-02, PG-WR-02). |

_Reviewed: 2026-10-07_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
