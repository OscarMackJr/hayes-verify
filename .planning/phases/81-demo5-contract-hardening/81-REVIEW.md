---
phase: 81-demo5-contract-hardening
reviewed: 2026-12-09T00:00:00Z
depth: standard
files_reviewed: 11
files_reviewed_list:
  - src/hayes_verify/demo5_read_model.py
  - src/hayes_verify/demo5_labels.py
  - src/hayes_verify/demo5_report.py
  - docs/demo5/RESULTS.schema.json
  - tests/test_demo5_read_model.py
  - tests/test_demo5_labels.py
  - tests/test_demo5_report.py
  - tests/test_demo5_results_schema.py
  - tests/test_demo5_citations.py
  - tests/test_demo5_report_hygiene.py
  - tests/demo5_report_support.py
findings:
  critical: 0
  warning: 5
  info: 7
  total: 12
status: issues_found
---

# Phase 81: Code Review Report

**Reviewed:** 2026-12-09
**Depth:** standard (phase diff `22f7c56b04..HEAD`, read in full-file context)
**Files Reviewed:** 11
**Status:** issues_found

## Summary

The phase diff is small and mostly sound. The new refusal details in `demo5_read_model.py` are fixed
string literals. The IN-04 and IN-01 details are fixed too. The `render_report` wrapper catches only
`citations.CitationRefused` and re-raises it with a fixed detail. The `$id` rename touches no other
reference in the tree.

I found no BLOCKER. There are five WARNINGs:

- The new IN-02 parse refusal still leaves deeply nested JSON uncoded.
- `_loads` blames the run records when the packaged schema fails to parse.
- Two of the new "load-bearing" legs prove less than they claim: GI-02 and CR77-WR-04.
- The CR77-IN-06 redaction pattern still misses several absolute-path forms.

Answers to the points the orchestrator flagged:

- **GI-02 leg (81-01 deviation 2).** The leg shows only that the repeat branch changes the refusal
  code. It does not show that the rule refuses before any lookup, and it does not exercise the null,
  non-str or pattern branches. Removing those branches would turn
  `test_a_null_or_repeated_condition_code_is_refused_before_lookup` red, so the suite as a whole
  still guards them. The leg itself does not. See WR-03.
- **Detail interpolation.** None of the new read-model, IN-01, IN-04 or wrapper details interpolates
  a value. The GI-05 detail interpolates `evidence_record_id`, as the existing GR76-01 detail does.
  See IN-07.
- **Posix-root pattern.** It has false negatives (WR-05) and false positives (IN-04). The real render
  and the seven fixture renders are reported clean, so nothing trips today.
- **`render_report` wrapper.** It catches only `CitationRefused`. That is correct. `LabelRefused` and
  `ReadModelRefused` still propagate as their own classes, and the contrast leg pins that.
- **GI-01 disclosure.** It is accurate, but it does not mention the retained pair. See IN-02. Nothing
  is worse than disclosed.

## Warnings

### CR81-WR-01: `_loads` leaves deeply nested JSON uncoded (IN-02 gap)

**File:** `src/hayes_verify/demo5_read_model.py:163-168`
**Issue:** `_loads` catches only `ValueError`. For deeply nested input, CPython's `json.loads` raises
`RecursionError`, which is a `RuntimeError`, not a `ValueError`. I measured this with the venv
interpreter: `json.loads(b'[' * 200000)` gives `RecursionError`. Parsing runs before any binding
check, so any bytes passed to `build_results` reach `_loads`. A record of this kind therefore still
fails uncoded, which IN-02 exists to stop. `_parse_consumption` (:222-229) has the same gap; that one
is older than this phase.
**Fix:**
```python
def _loads(data: bytes) -> object:
    try:
        return json.loads(data)
    except (ValueError, RecursionError):
        raise ReadModelRefused(READ_RECORDS_UNREADABLE, "a run record is not JSON") from None
```
Then add a `deeply_nested` plant (`b"[" * 200000`) to `UNREADABLE_PLANTS`.

### CR81-WR-02: A corrupt packaged schema is reported as an unreadable run record

**File:** `src/hayes_verify/demo5_read_model.py:485`
**Issue:** `schema = _loads(SCHEMA_PATH.read_bytes())` sends the module's own installed schema
through the run-record parser. If `docs/demo5/RESULTS.schema.json` is corrupt, the caller gets
`READ_RECORDS_UNREADABLE: a run record is not JSON`. That blames the caller's input for an
installation defect, and a caller branching on the code would conclude the records are bad. Before
this phase the same failure was an uncoded `JSONDecodeError`, which was at least not misattributed.
D81-04 asks that a reused code never be ambiguous. This is an ambiguous use of the one new code.
**Fix:** load the schema with plain `json.loads(SCHEMA_PATH.read_bytes())`, as at BASE. Or give it a
distinct, fixed detail outside `_loads`, for example wrap it to raise `READ_OUTPUT_INVALID` "the
results schema is not JSON". Either way, keep `_loads` for run records only.

### CR81-WR-03: The GI-02 load-bearing leg uses the one branch a downstream net already covers

**File:** `tests/test_demo5_read_model.py:1557-1571`
**Issue:** `test_the_condition_code_shape_rule_is_load_bearing` disarms `_condition_code_problem`
with only the repeat plant `["CRITERION_MATCHED", "CRITERION_MATCHED"]`. Disarmed, that plant is
still refused, later, by the results schema's `uniqueItems` (`READ_OUTPUT_INVALID`). The leg
therefore shows only that the rule changes the refusal code for repeats. It does not show:

- that the rule refuses before any lookup, which is the D81-01 property. Disarmed, the repeat passes
  every lookup, so lookup order is never tested;
- anything about the null, non-str and pattern-mismatch branches. For those branches the rule is the
  only coded defence. Disarmed, `["CRITERION_MATCHED", 7]` reaches `semantics.lookup` on
  `FIELD_TRAILING_CODE` with an int.

The ordering property is guarded only by the recorder assertion in
`test_a_null_or_repeated_condition_code_is_refused_before_lookup` (:1523). No disarm leg shows that
assertion going red. A mutant that keeps only the repeat branch would pass this leg.
**Fix:** run the leg over a branch with no downstream net as well, and assert on the recorder:
```python
for codes in (["CRITERION_MATCHED", 7], ["CRITERION_MATCHED", "criterion_matched"]):
    planted = _with_result(plain, "EMS-CTRL-009", "PASS", codes)
    monkeypatch.setattr(read_model, "_condition_code_problem", no_problem)
    monkeypatch.setattr(read_model, "_category_qualifier", qualifier_recorder)
    raised = _raised_by(_build, planted)
    assert getattr(raised, "code", None) != "READ_RECORDS_UNREADABLE"
    assert ("qualifier", codes) in seen          # the codes reached a lookup when disarmed
    monkeypatch.undo()
    assert _code_of(_build, planted) == "READ_RECORDS_UNREADABLE"
```

### CR81-WR-04: The CR77-WR-04 leg exercises a test-local copy of the predicate, not the parity gate

**File:** `tests/test_demo5_citations.py:195-205` (and the unchanged :55-57)
**Issue:** CR77-WR-04 reported that the planted control in `test_the_claim_form_is_demo0_reports`
never runs the parity predicate. Its fix was to "run the predicate on the plant". The phase instead
adds a new helper, `_claim_form_parity()`, which duplicates the equality on :50, and puts a leg on
that helper. Three problems follow:

- The gate `test_the_claim_form_is_demo0_reports` does not call `_claim_form_parity`. Weakening or
  deleting :50 leaves the new leg green, so the leg does not bind the gate it is meant to protect.
- The vacuous plant at :55-57, which CR77-WR-04 was about, is still in place. It is true by
  construction, and the module docstring now points to a different test as "the leg".
- Only the pattern-text equality is covered. The behavioural parity of `render_claim` and
  `render_claim_value` (:51-53) has no leg.

**Fix:** have `test_the_claim_form_is_demo0_reports` assert `_claim_form_parity()` in place of the
inline equality, so the leg and the gate share one predicate. Drop :55-57, which are now dead
assertions. An R-ruling is needed if the byte-unchanged rule for that test is to stand.

### CR81-WR-05: The CR77-IN-06 redaction pattern still misses common absolute-path forms

**File:** `tests/demo5_report_support.py:216`
**Issue:** `(?<![\w#:/.~-])/[A-Za-z0-9._~-]+(?:/|\b|$)` is the absolute-path class of a redaction
gate, and `scripts/demo5_real_render.py` imports it. I probed it with the venv interpreter, and these
inputs are not detected:

- `" /données"`: in a str pattern `\b` is Unicode-aware, so no boundary falls between `n` and `é`,
  and the ASCII class stops there.
- `"host:/srv/x"` and `"PATH=/usr/bin:/home/u"` (second element): the `:` look-behind, which exists
  to spare URLs, also spares scp-style and colon-separated paths.
- `"~root/.ssh"`: "home tilde" matches only `~/`, and the posix class is blocked by the `\w`
  look-behind.

The two-segment pattern before this phase missed these too, so this is not a regression. But
CR77-IN-06 was the place to close the class. The `(?:/|\b|$)` tail also adds almost nothing: through
backtracking, `\b` fires inside any ASCII word run. The detector is in effect "a `/` after a non-path
character, followed by a path character".
**Fix:**

- Spare only URL schemes, not every `:`. For example, replace the `:` in the look-behind with a
  separate `(?<!:/)` that covers `scheme://`.
- Drop the tail and require one path character, Unicode included: `/(?=[^\s/<>()\[\]"'`])`.
- Add `~[A-Za-z_][\w.-]*/` to "home tilde".

D81-05 binds any change, so re-run the three R81-P3 nodes and the pin. The real render must stay at
0 hits.

## Info

### CR81-IN-01: The IN-01 binding uses a different digest definition from the run service

**File:** `src/hayes_verify/demo5_labels.py:419-421, 436-447`
**Issue:** The run service defines the index's `materialised_manifest_sha256` as the sha256 of the
stored bytes (`run_service_retained.py:397-400`, `_materialised_bytes_match`). Labels compare it
with `fixture_run.fixture_corpus_sha256(materialised)`, a digest of the re-serialised parsed dict.
The two agree only while the stored bytes are exactly `serialize_record` output. Bytes that are not
canonical but parse to the same dict pass IN-01, although the run service would refuse them. If the
run service ever stored other bytes, a real retained set would be refused `ORIGIN_RETAINED_NOT_BOUND`.
**Fix:** bind on bytes. In `build_results`, compare `hashlib.sha256(retained_set[0]).hexdigest()` with
the parsed index's digest, or pass that digest into `evidence_origins`. If not, record the
canonical-form assumption in the IN-01 docstring paragraph.

### CR81-IN-02: The GI-01 disclosure does not mention the retained pair

**File:** `src/hayes_verify/demo5_read_model.py:536`; `src/hayes_verify/demo5_labels.py:286-294, 426-448`
**Issue:** The retained-set bytes go through `_loads`, but their parsed shapes are never checked.
The ruled `provenance_null` plant is closed for the fixture manifest only. The same shape in the
materialised manifest raises `AttributeError` in `_supplied_kinds`
(`entry.get("provenance", {}).get(...)`). A non-dict index raises `TypeError` at
`index["base_fixture_corpus_sha256"]`. This is the same class as the disclosed gap, but the 81-01
disclosure lists examples only for the five primary records.
**Fix:** add "the retained pair's shapes are not checked" to the disclosure, or extend
`_records_shape_problem` to the parsed retained pair.

### CR81-IN-03: A stale docstring statement about R043

**File:** `src/hayes_verify/demo5_read_model.py:39`
**Issue:** The G76-02 bullet still says R043 "still refuses a code its pattern rejects". Under
R81-E1, that refusal is no longer reachable through the read model. The new paragraph at :80-86 says
otherwise, so the docstring now contradicts itself.
**Fix:** reword :39 to say that the read model refuses such codes first (GI-02, R81-E1).

### CR81-IN-04: False positives in the posix-root pattern

**File:** `tests/demo5_report_support.py:216`
**Issue:** I probed these with the venv interpreter, and each is flagged "posix root": `</details>`,
a Markdown root link `[x](/docs)`, a query `?a=/b`, and `" 1 /2"`. The current renders contain none
of them. A future report that emits inline HTML or root-relative links would fail hygiene for
reasons unrelated to path leakage.
**Fix:** add `<`, `(`, `]` and `=` to the context the pattern spares, or document these known
false positives beside the pattern.

### CR81-IN-05: Fragile oracles in two new report tests

**File:** `tests/test_demo5_report.py:671-685, 695-717`
**Issue:**

- `derivation_count_problems` treats every digit run on a line that names `DERIVATION_NAMES` as a
  count. A ruling id on that line, such as `D77-02`, would be reported as "miscount 77" and "miscount
  2".
- `_is_content_digest_call` counts only `hashlib.sha256(...)` written as an attribute call. A second
  formula written with `from hashlib import sha256` or `hashlib.new("sha256", ...)` would escape the
  "one formula" count.

**Fix:** match only number words or digits next to "names", for example
`r"\b(\w+) names of `DERIVATION_NAMES`"`. Also count bare `sha256(` calls and `hashlib.new` calls.

### CR81-IN-06: The whole-id pattern no longer reports malformed id tokens in the label

**File:** `src/hayes_verify/demo5_labels.py:143`
**Issue:** With `\bEMS-CTRL-[0-9]{3}\b`, the label tokens `EMS-CTRL-0991`, `xEMS-CTRL-099` and
`EMS-CTRL-099_a` name nothing. Under the old prefix pattern they produced a "names non-placeholder"
problem, which was a refusal. The omits direction stays fail-closed, but a malformed id in the
terminal's label now passes without notice. That is the intent of GI-06; the refusal it gives up is
recorded here.
**Fix:** none required. Optionally, add a separate check that refuses any `EMS-CTRL-` token that is
not a whole id.

### CR81-IN-07: The GI-05 refusal detail interpolates an input-derived id

**File:** `src/hayes_verify/demo5_labels.py:368-371`
**Issue:** `f"record {entry['evidence_record_id']} cites a digest other than its base record's"`
carries a string from the bound fixture manifest. This follows the existing GR76-01 detail (:358-360),
and the test asserts that no digest appears. The id itself is not validated against a pattern here,
however. Through `render_report`, `LabelRefused` is not wrapped, so the message reaches the caller
whole. `scripts/demo5_real_render.py` prints only `.code`, which keeps this benign today.
**Fix:** none required now. If ids are not pattern-checked upstream, check them, or drop the id from
the detail.

---

_Reviewed: 2026-12-09_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
